"""Verify that each accepted polygonal motion in a captured Ridgerunner run is an isotopy."""
import argparse
import gzip
import hashlib
import json
import sys
from fractions import Fraction
from io import BytesIO
from pathlib import Path

import numpy as np
from flint import ctx

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from experiments.certify_refinement_topology import A, parse_vect, propose_axes, sampling_proof
from experiments.capture_solver_trajectory import logged_steps


SOURCE = ROOT / "results/variable_pitch_20260912T224501767133Z"
SEEDS = (1729, 2718, 3141)
STEPS = 300
COUNTS = (48,) * 12
GRID_BITS = 25
MAX_COORD = 1024
AXIS_BOUND = 4096
BLOCK_STEPS = 32
UPSTREAM = "4ee3199e737dcd3580d8bfc5deb031cd53f5f554"


def grid_cells(frames):
    """Enclose every coordinate in [q,q+1] times 2**(-GRID_BITS)."""
    if frames.dtype != np.dtype("<f8") or frames.ndim != 3 or frames.shape[-1] != 3:
        raise ValueError("expected an array of binary64 vertex triples")
    if not np.isfinite(frames).all() or np.max(np.abs(frames)) >= MAX_COORD:
        raise ValueError("coordinates must be finite and strictly inside the certified arithmetic range")
    return np.floor(np.ldexp(frames, GRID_BITS)).astype(np.int64)


def integer_axes(vectors):
    """Approximate floating suggestions by bounded integers; only these integers are trusted."""
    largest = np.max(np.abs(vectors), axis=1, keepdims=True)
    good = (largest > 0) & np.isfinite(largest)
    unit = np.divide(vectors, largest, where=good, out=np.zeros_like(vectors))
    return np.rint(unit * AXIS_BOUND).astype(np.int64)


class TrajectoryCheck:
    def __init__(self, frames, counts):
        if any(count < 3 for count in counts) or sum(counts) != frames.shape[1]:
            raise ValueError("the component partition must consist of closed polygons")
        if len(frames) < 2:
            raise ValueError("a path requires at least two frames")
        self.q = grid_cells(frames)
        self.frames = frames
        starts = np.cumsum((0, *counts[:-1]))
        vertices = [np.arange(base, base + n) for base, n in zip(starts, counts)]
        self.successor = np.concatenate([np.roll(v, -1) for v in vertices])
        self.predecessor = np.argsort(self.successor)
        left, right = np.triu_indices(sum(counts), k=1)
        nonadjacent = (self.successor[left] != right) & (self.successor[right] != left)
        self.left = left[nonadjacent]
        self.right = right[nonadjacent]

    def check_block(self, a, b):
        """Return True only if the whole time block is certified by separating projections."""
        q = self.q[a:b+1]
        middle = (self.frames[(a+b)//2] + self.frames[(a+b+1)//2]) * 0.5
        # One extra grid unit on each side also covers the decimal VECT export.
        lo = q.min(axis=0) - 1
        hi = q.max(axis=0) + 2
        end = self.successor
        prev = self.predecessor
        edge_lo = np.minimum(lo, lo[end])
        edge_hi = np.maximum(hi, hi[end])
        left = self.left
        right = self.right
        for coordinate in range(3):
            overlap = ((edge_hi[left, coordinate] >= edge_lo[right, coordinate]) &
                       (edge_hi[right, coordinate] >= edge_lo[left, coordinate]))
            left, right = left[overlap], right[overlap]
        if len(left):
            # Parallel trial segments may have an undefined unconstrained
            # minimizer. The proposer also considers their endpoint candidates.
            with np.errstate(invalid="ignore"):
                vectors = propose_axes(middle[left], middle[end[left]], middle[right], middle[end[right]])
            axes = integer_axes(vectors)
            error = 3 * np.abs(axes).sum(axis=1)
            lo_left, hi_left = self.projection_range(q, left, axes)
            lo_right, hi_right = self.projection_range(q, right, axes)
            if not np.all((lo_left - hi_right > error) | (lo_right - hi_left > error)):
                return False

        # A strictly positive projection of both oriented edges forbids a fold,
        # including when the corner is exactly straight.
        forward = middle[end] - middle
        lengths = np.linalg.norm(forward, axis=1, keepdims=True)
        directions = np.divide(forward, lengths, where=lengths > 0, out=np.zeros_like(forward))
        axes = integer_axes(directions + directions[prev])
        error = 3 * np.abs(axes).sum(axis=1)
        increments = ((q[:, end] - q) * axes).sum(axis=2)
        incoming = ((q - q[:, prev]) * axes).sum(axis=2)
        return bool(np.all(increments > error) and np.all(incoming > error))

    def projection_range(self, q, indices, axes):
        first = (q[:, indices] * axes).sum(axis=2)
        last = (q[:, self.successor[indices]] * axes).sum(axis=2)
        return (np.minimum(first.min(axis=0), last.min(axis=0)),
                np.maximum(first.max(axis=0), last.max(axis=0)))

    def certify(self):
        intervals = [(a, min(a + BLOCK_STEPS, len(self.frames) - 1))
                     for a in range(0, len(self.frames) - 1, BLOCK_STEPS)]
        accepted = []
        while intervals:
            a, b = intervals.pop()
            if self.check_block(a, b):
                accepted.append((a, b))
            elif b == a + 1:
                raise ValueError(f"separation or corner orientation uncertified on frames {a} to {b}")
            else:
                mid = (a + b) // 2
                intervals.extend(((a, mid), (mid, b)))
        accepted.sort()
        if accepted[0][0] or accepted[-1][1] != len(self.frames)-1 or any(
                end != start for (_, end), (start, _) in zip(accepted, accepted[1:])):
            raise RuntimeError("incomplete trajectory interval coverage")
        return {"transitions": len(self.frames)-1, "certified_blocks": len(accepted),
                "nonadjacent_edge_pairs_per_block": len(self.left),
                "adjacent_corners_per_block": len(self.successor)}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def text_hash(path):
    return sha256(path.read_bytes().replace(b"\r\n", b"\n"))


def c_hex(value):
    """Linux C99 %a under the capture's C locale, with insignificant hex zeros removed."""
    head, exponent = float(value).hex().split("p")
    head = head.rstrip("0").rstrip(".")
    return f"{head}p{exponent}"


def raw_trace_digest(frames):
    digest = hashlib.sha256()
    labels = ["input -1", "autoscaled -1"]
    labels += [f"{phase} {i}" for i in range(STEPS) for phase in ("pre", "post")]
    if len(labels) != len(frames):
        raise ValueError("phase count mismatch")
    for label, frame in zip(labels, frames):
        digest.update((label + "\n").encode("ascii"))
        coords = [" ".join(map(c_hex, point)) + "\n" for point in frame]
        digest.update("".join(coords).encode("ascii"))
    digest.update(f"done {STEPS}\n".encode("ascii"))
    return digest.hexdigest()


def read_frames(trace, expected_sha256):
    archive = trace.read_bytes()
    if sha256(archive) != expected_sha256:
        raise ValueError("trajectory archive hash mismatch")
    with gzip.GzipFile(fileobj=BytesIO(archive)) as compressed:
        frames = np.load(compressed, allow_pickle=False)
        if compressed.read(1):
            raise ValueError("trailing trajectory data")
    if frames.shape != (2 + 2 * STEPS, sum(COUNTS), 3) or frames.dtype != np.dtype("<f8"):
        raise ValueError("unexpected trace shape or dtype for this experiment")
    return frames


def verify_export(path, end, expected_hash):
    if text_hash(path) != expected_hash:
        raise ValueError("terminal VECT hash mismatch")
    _, _, counts = parse_vect(path)
    if tuple(counts) != COUNTS:
        raise ValueError("terminal VECT component counts changed")
    tokens = []
    for line in path.read_text().splitlines():
        tokens.extend(line.partition("#")[0].split())
    start = 4 + 2 * len(COUNTS)
    coordinates = tokens[start:start + end.size]
    for token, stored in zip(coordinates, end.flat, strict=True):
        written = Fraction(token)
        if written != Fraction(format(float(stored), ".16g")):
            raise ValueError("terminal VECT differs from plCurve's 16-digit export of the final frame")
        if abs(written - Fraction(float(stored))) > Fraction(1, 2**GRID_BITS):
            raise ValueError("decimal export exceeds the certified grid padding")


def check_seed(trace, report, terminal, expected_sha256=None):
    seed = report["seed"]
    if type(seed) != int or seed not in SEEDS:
        raise ValueError("unexpected seed")
    name = f"seed{seed}"
    records = json.loads((SOURCE / "search.json").read_text())["records"]
    record, = [r for r in records if r["seed"] == seed]
    initial = SOURCE / record["initial"]
    if text_hash(initial) != record["initial_sha256"]:
        raise ValueError("archived analytic seed hash mismatch")
    settings = {
        "upstream_commit": UPSTREAM,
        "patch_sha256_lf": text_hash(ROOT / "scripts/software/ridgerunner-trace.patch"),
        "solver_arguments": [f"{name}.vect", "-a", "-s", str(STEPS), "--StopTime=10",
                             "--NoPNGOutput", "--NoOutputFiles", "--NoLsqrLog"],
        "openblas_num_threads": 1,
        "input_sha256_lf": record["initial_sha256"],
        "frames": 2 + 2 * STEPS, "vertices": sum(COUNTS), "dtype": "<f8",
        "phase_order": ["input -1", "autoscaled -1", "pre i, post i for i = 0..299"],
        "stopping_step": STEPS,
    }
    for field, value in settings.items():
        if report[field] != value:
            raise ValueError(f"capture metadata mismatch for {field}")
    if expected_sha256 and expected_sha256 != report["packed_trace_sha256"]:
        raise ValueError("supplied digest disagrees with the capture record")
    frames = read_frames(trace, report["packed_trace_sha256"])
    if raw_trace_digest(frames) != report["raw_trace_sha256"]:
        raise ValueError("raw C trace digest mismatch for the reconstructed ordered events")
    _, decimal_vertices, counts = parse_vect(initial)
    if tuple(counts) != COUNTS or decimal_vertices.tobytes() != frames[0].tobytes():
        raise ValueError("first frame differs from the archived seed parsed as binary64")
    ctx.prec = 192
    physical = [[A(value) for value in point] for point in frames[0]]
    sampling = sampling_proof(physical, counts, record["parameters"])
    geometry = TrajectoryCheck(frames, counts).certify()
    verify_export(terminal, frames[-1], report["final_vect_sha256_lf"])
    matches = text_hash(terminal) == record["final_sha256"]
    if matches != report["historical_final_vect_matches"]:
        raise ValueError("historical VECT comparison mismatches the capture record")
    rerun_log = logged_steps(trace.parent / "run.log")
    old_log = logged_steps(SOURCE / f"{name}.run.log")
    differences = [int(new[0]) for new, old in zip(rerun_log, old_log, strict=True) if new != old]
    count = len(old_log) - len(differences)
    first = differences[0] if differences else None
    if (report["matching_historical_progress_rows"] != count
            or report["first_different_historical_row"] != first):
        raise ValueError("historical solver progress comparison mismatches the capture record")
    return {"status": "PASS", "seed": seed, "trace_sha256": report["packed_trace_sha256"],
            "steps": STEPS, "frames": len(frames), "initial_sampling": sampling["status"],
            "terminal_decimal_export": "PASS", "historical_final_vect_matches": matches,
            "matching_historical_progress_rows": count,
            **geometry}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path, help="Capture directory or its packed seed trajectory")
    parser.add_argument("--seed", type=int, choices=SEEDS, help="Require a particular seed")
    parser.add_argument("--expected-sha256", help="Require an independently supplied packed trace hash")
    parser.add_argument("--terminal", type=Path, help="Path to the capture's final VECT export")
    args = parser.parse_args()
    directory = args.capture if args.capture.is_dir() else args.capture.parent
    report = json.loads((directory / "capture.json").read_text())
    if args.seed is not None and args.seed != report["seed"]:
        raise ValueError("supplied seed disagrees with the capture record")
    name = f"seed{report['seed']}"
    trace = directory / f"{name}.npy.gz" if args.capture.is_dir() else args.capture
    terminal = args.terminal or directory / f"{name}.rr" / f"{name}.final.vect"
    print(json.dumps(check_seed(trace, report, terminal, args.expected_sha256), indent=2))


if __name__ == "__main__":
    main()
