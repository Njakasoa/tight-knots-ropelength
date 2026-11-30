"""Certify a uniform radius for rounded links along a captured Ridgerunner motion."""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from experiments.certify_solver_trajectory import (
    COUNTS, GRID_BITS, SEEDS, TrajectoryCheck, check_seed, integer_axes, propose_axes, read_frames,
)

GRID = 2**16
GAP = 15 * GRID // 16
LOCAL_EDGES = 4


def norm_upper(vectors):
    """Integer upper bound on Euclidean norm. Check the integer square before use."""
    squares = (vectors * vectors).sum(axis=-1)
    roots = np.sqrt(squares).astype(np.int64)
    roots += roots * roots < squares
    if np.any(roots * roots < squares):
        raise ArithmeticError("uncertified integer square-root upper endpoint")
    return roots


class TubeCheck(TrajectoryCheck):
    def __init__(self, frames, counts):
        super().__init__(frames, counts)
        # floor(floor(2^25 x)/2^9) = floor(2^16 x), also for negative x.
        self.q //= 2**GRID_BITS // GRID
        labels = np.repeat(np.arange(len(counts)), counts)
        sizes = np.array(counts)[labels[self.left]]
        offset = self.right - self.left
        keep = ((labels[self.left] != labels[self.right]) |
                ((offset > LOCAL_EDGES) & (offset < sizes - LOCAL_EDGES)))
        self.left = self.left[keep]
        self.right = self.right[keep]
        self.near = []
        nxt = self.successor
        for _ in range(LOCAL_EDGES + 2):
            self.near.append(nxt)
            nxt = self.successor[nxt]

    def local_directions(self, edges):
        # Coordinate errors are bounded by 3 grid units per edge component.
        linear_error = 3 * np.abs(edges).sum(axis=2)
        for other in self.near:
            neighbor = edges[:, other]
            neighbor_error = linear_error[:, other]
            for left, right in ((slice(None), slice(None)), (slice(None, -1), slice(1, None)),
                                (slice(1, None), slice(None, -1))):
                products = (edges[left] * neighbor[right]).sum(axis=2)
                if np.any(products <= linear_error[left] + neighbor_error[right] + 27):
                    return False
        return True

    def corner_bounds(self, edges, middle):
        v = middle[self.successor] - middle
        lengths = np.linalg.norm(v, axis=1, keepdims=True)
        u = np.divide(v, lengths, where=lengths > 0, out=np.zeros_like(v))
        axes = integer_axes(u + u[self.predecessor])
        axis_lengths = norm_upper(axes)
        errors = 3 * np.abs(axes).sum(axis=1)
        edge_lengths = norm_upper(np.abs(edges) + 3)
        for idx in (np.arange(len(axes)), self.predecessor):
            lower = (edges[:, idx] * axes).sum(axis=2) - errors
            # Both incident edges project further than 1/3 along this axis,
            # and both directions lie in its cone of half-angle acos(99/100).
            if np.any(3 * lower <= GRID * axis_lengths):
                return False
            if np.any(100 * lower <= 99 * axis_lengths * edge_lengths[:, idx]):
                return False
        return True

    def nonlocal_separation(self, q, middle):
        end = self.successor
        lo = q.min(axis=0) - 1
        hi = q.max(axis=0) + 2
        edge_lo = np.minimum(lo, lo[end])
        edge_hi = np.maximum(hi, hi[end])
        left = self.left
        right = self.right
        for coordinate in range(3):
            possible = ((edge_hi[left, coordinate] + GAP >= edge_lo[right, coordinate]) &
                        (edge_hi[right, coordinate] + GAP >= edge_lo[left, coordinate]))
            left, right = left[possible], right[possible]
        if not len(left):
            return True
        with np.errstate(invalid="ignore"):
            axes = integer_axes(propose_axes(middle[left], middle[end[left]], middle[right], middle[end[right]]))
        threshold = GAP * norm_upper(axes) + 3 * np.abs(axes).sum(axis=1)
        # Projection differences at synchronous times are linear. Independent
        # extrema across different times could discard a large uniform scaling.
        a0 = (q[:, left] * axes).sum(axis=2)
        a1 = (q[:, end[left]] * axes).sum(axis=2)
        b0 = (q[:, right] * axes).sum(axis=2)
        b1 = (q[:, end[right]] * axes).sum(axis=2)
        ab = np.minimum(a0, a1) - np.maximum(b0, b1)
        ba = np.minimum(b0, b1) - np.maximum(a0, a1)
        return bool(np.all(np.all(ab > threshold, axis=0) | np.all(ba > threshold, axis=0)))

    def check_block(self, a, b):
        q = self.q[a:b+1]
        edges = q[:, self.successor] - q
        middle = (self.frames[(a+b)//2] + self.frames[(a+b+1)//2]) * 0.5
        return (self.corner_bounds(edges, middle) and self.local_directions(edges)
                and self.nonlocal_separation(q, middle))


def certify_capture(directory, expected_seed=None):
    report = json.loads((directory / "capture.json").read_text())
    seed = report["seed"]
    if seed not in SEEDS:
        raise ValueError("unexpected seed")
    if expected_seed is not None and seed != expected_seed:
        raise ValueError("supplied seed disagrees with the capture record")
    name = f"seed{seed}"
    trace = directory / f"{name}.npy.gz"
    terminal = directory / f"{name}.rr" / f"{name}.final.vect"
    polygon = check_seed(trace, report, terminal)
    frames = read_frames(trace, polygon["trace_sha256"])
    statistics = TubeCheck(frames, COUNTS).certify()
    return {
        "status": "PASS", "seed": seed, "packed_trace_sha256": polygon["trace_sha256"],
        "transitions": statistics["transitions"], "blocks": statistics["certified_blocks"],
        "nonlocal_pairs_per_block": statistics["nonadjacent_edge_pairs_per_block"],
        "corners_per_block": statistics["adjacent_corners_per_block"],
        "fillet_curvature_radius": "1/2", "raw_carrier_gap_lower": "15/16",
        "reach_lower": "371/800", "closed_tube_radius": "23/50",
        "polygon": polygon,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path, help="Directory containing a captured seed and its manifest")
    parser.add_argument("--seed", type=int, choices=SEEDS, help="Require a particular archived seed")
    args = parser.parse_args()
    print(json.dumps(certify_capture(args.capture, args.seed), indent=2))


if __name__ == "__main__":
    main()
