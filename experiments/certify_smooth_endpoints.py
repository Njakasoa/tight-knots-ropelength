"""Certify a positive-reach rounded representative for the three M2 endpoints.

The topology certificate for the variable-pitch refinement endpoints is a
polygonal certificate.  This checker supplies the missing (deliberately
non-optimal) smooth upper certificate.  At every polygon vertex we replace
variable trims on the two incident edges by a fixed-radius minor circular
fillet tangent to both edges.  The proof uses only exact decimal VECT
coordinates and directed Arb inequalities:

* every pair outside a five-edge local carrier window is separated by a fixed
  exact binary-rational projection axis.  The axis is proposed in floating
  point, but its endpoint projection gap is rechecked with Arb;
* each fillet half is carried by its incident edge, at distance less than
  ``497/200000``, so the non-local gap loses less than twice that value;
* every tangent direction in a seven-index local window lies in one positive
  tangent cone, which rules out doubly-critical local pairs; and
* the curvature radius of each fillet is the fixed explicit value ``497/1000``.

The displayed tube radius is therefore a radius certificate, not a sampled
smooth-thickness estimate.  It is intentionally not a claim of optimality.
The archived topology certificates are checked by source hash and linked in
the output; this script does not silently reclassify an endpoint from a
numerical invariant.
"""

from __future__ import annotations

if not __debug__:  # assertions are not the proof mechanism here, but this is
    raise RuntimeError("the smooth endpoint checker must not run under python -O")

import argparse
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Sequence

import numpy as np
from flint import arb, ctx

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.certification.arb_backend import arb_record

DEFAULT_SOURCE = ROOT / "results" / "variable_pitch_20260912T224501767133Z"
DEFAULT_TOPOLOGY = ROOT / "results" / "topology_path_20260912T231158562188Z"
DEFAULT_OUTPUT = ROOT / "results" / "smooth_endpoints.json"
SEEDS = (1729, 2718, 3141)
FILLET_RADIUS = Fraction(497, 1000)
HALF_TURN_COSINE_FLOOR = Fraction(199, 200)
TURN_COSINE_FLOOR = 2 * HALF_TURN_COSINE_FLOOR * HALF_TURN_COSINE_FLOOR - 1
TRIM_UPPER = Fraction(51, 1000)
CARRIER_DISPLACEMENT_UPPER = FILLET_RADIUS * (1 - HALF_TURN_COSINE_FLOOR)
NONLOCAL_GAP = Fraction(9999, 10000)
LOCAL_EDGE_SEPARATION = 5
LOCAL_TANGENT_SEPARATION = LOCAL_EDGE_SEPARATION + 2
LOCAL_TANGENT_DOT_FLOOR = Fraction(1, 10)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_text_digest(path: Path) -> str:
    """Hash text geometry independent of a checkout's CRLF policy."""

    payload = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(payload).hexdigest()


def relative_name(path: Path) -> str:
    return str(path.relative_to(ROOT)).replace("\\", "/")


def parse_vect(path: Path) -> tuple[list[tuple[Fraction, Fraction, Fraction]], list[int]]:
    """Parse an exact-decimal closed VECT file.

    VECT decimals are not converted through binary floating point.  The
    trailing colour rows are consumed and checked so an accidental truncated
    or extended file cannot be accepted as a geometry source.
    """

    tokens: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        tokens.extend(line.split("#", 1)[0].split())
    if len(tokens) < 4 or tokens[0] != "VECT":
        raise ValueError(f"{path}: malformed VECT header")
    components, vertices, colors = map(int, tokens[1:4])
    if components <= 0 or vertices <= 0 or colors < 0:
        raise ValueError(f"{path}: invalid VECT sizes")
    cursor = 4
    if len(tokens) < cursor + components:
        raise ValueError(f"{path}: missing component counts")
    raw_counts = list(map(int, tokens[cursor : cursor + components]))
    cursor += components
    if any(value >= 0 for value in raw_counts) or sum(-value for value in raw_counts) != vertices:
        raise ValueError(f"{path}: only non-empty closed components are supported")
    counts = [-value for value in raw_counts]
    if len(tokens) < cursor + components:
        raise ValueError(f"{path}: missing colour counts")
    color_counts = list(map(int, tokens[cursor : cursor + components]))
    cursor += components
    if any(value < 0 for value in color_counts) or sum(color_counts) != colors:
        raise ValueError(f"{path}: inconsistent colour counts")
    coordinate_tokens = tokens[cursor : cursor + 3 * vertices]
    if len(coordinate_tokens) != 3 * vertices:
        raise ValueError(f"{path}: incomplete coordinate block")
    cursor += 3 * vertices
    tail = tokens[cursor:]
    if len(tail) not in (3 * colors, 4 * colors):
        raise ValueError(f"{path}: unexpected trailing VECT tokens")
    for token in tail:
        Fraction(token)  # validate colour syntax too
    points = [
        (Fraction(coordinate_tokens[3 * i]), Fraction(coordinate_tokens[3 * i + 1]), Fraction(coordinate_tokens[3 * i + 2]))
        for i in range(vertices)
    ]
    return points, counts


def f_dot(a: Sequence[Fraction], b: Sequence[Fraction]) -> Fraction:
    return sum((x * y for x, y in zip(a, b)), Fraction(0))


def f_sub(a: Sequence[Fraction], b: Sequence[Fraction]) -> tuple[Fraction, Fraction, Fraction]:
    return tuple(x - y for x, y in zip(a, b))  # type: ignore[return-value]


def arb_fraction(value: Fraction) -> arb:
    return arb(value.numerator) / arb(value.denominator)


def arb_point(point: Sequence[Fraction]) -> tuple[arb, arb, arb]:
    return tuple(arb_fraction(value) for value in point)  # type: ignore[return-value]


def arb_dot(a: Sequence[arb], b: Sequence[arb]) -> arb:
    return sum((x * y for x, y in zip(a, b)), arb(0))


def rational_record(value: Fraction) -> dict[str, str]:
    return {"numerator": str(value.numerator), "denominator": str(value.denominator), "fraction": str(value)}


def edge_layout(counts: Sequence[int]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return edge starts, ends and component labels in VECT indexing."""

    starts: list[int] = []
    ends: list[int] = []
    labels: list[int] = []
    offset = 0
    for component, count in enumerate(counts):
        for local in range(count):
            starts.append(offset + local)
            ends.append(offset + ((local + 1) % count))
            labels.append(component)
        offset += count
    return np.asarray(starts, dtype=int), np.asarray(ends, dtype=int), np.asarray(labels, dtype=int)


def pair_indices(counts: Sequence[int]) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Enumerate all non-adjacent original edge pairs.

    The returned arrays contain the two edge indices and their endpoint vertex
    indices.  All pairs are retained across distinct components.
    """

    starts, ends, labels = edge_layout(counts)
    edge_local = np.concatenate([np.arange(count, dtype=int) for count in counts])
    i, j = np.triu_indices(len(starts), 1)
    same = labels[i] == labels[j]
    component_sizes = np.asarray(counts, dtype=int)
    local_distance = np.abs(edge_local[i] - edge_local[j])
    local_distance = np.minimum(local_distance, component_sizes[labels[i]] - local_distance)
    # Pairs through five carrier edges are handled by the positive tangent
    # cone check.  Splitting each fillet between its two incident carriers
    # extends a carrier window by one edge direction at each end, hence the
    # separate tangent check through seven cyclic index differences below.
    same_adjacent = same & (local_distance <= LOCAL_EDGE_SEPARATION)
    keep = ~same_adjacent
    return i[keep], j[keep], starts, ends


def closest_axes(
    points: np.ndarray,
    first: np.ndarray,
    second: np.ndarray,
    edge_ends: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Propose one closest-point axis per pair using float arithmetic.

    These values are witnesses only.  The returned axes are immediately
    reinterpreted as exact binary rationals and every projection inequality is
    decided by Arb in :func:`projection_certificate`.
    """

    a = points[first]
    b = points[edge_ends[first]]
    c = points[second]
    d = points[edge_ends[second]]
    u = b - a
    v = d - c
    w = a - c
    aa = np.einsum("ij,ij->i", u, u)
    bb = np.einsum("ij,ij->i", u, v)
    cc = np.einsum("ij,ij->i", v, v)
    dd = np.einsum("ij,ij->i", u, w)
    ee = np.einsum("ij,ij->i", v, w)
    denominator = aa * cc - bb * bb
    candidates: list[tuple[np.ndarray, np.ndarray, np.ndarray]] = []
    for x, y, z in ((a, c, v), (b, c, v), (c, a, u), (d, a, u)):
        parameter = np.clip(np.einsum("ij,ij->i", x - y, z) / np.einsum("ij,ij->i", z, z), 0.0, 1.0)
        projection = y + parameter[:, None] * z
        candidates.append((np.linalg.norm(x - projection, axis=1), x, projection))
    s = np.zeros(len(first))
    t = np.zeros(len(first))
    good = denominator > 1e-18
    s[good] = (bb[good] * ee[good] - cc[good] * dd[good]) / denominator[good]
    t[good] = (aa[good] * ee[good] - bb[good] * dd[good]) / denominator[good]
    good &= (s >= 0.0) & (s <= 1.0) & (t >= 0.0) & (t <= 1.0)
    point_a = a + s[:, None] * u
    point_b = c + t[:, None] * v
    candidates.append((np.where(good, np.linalg.norm(point_a - point_b, axis=1), np.inf), point_a, point_b))
    distances = np.stack([item[0] for item in candidates])
    selected = np.argmin(distances, axis=0)
    index = np.arange(len(first))
    p = np.stack([item[1] for item in candidates])[selected, index]
    q = np.stack([item[2] for item in candidates])[selected, index]
    axes = p - q
    norms = np.linalg.norm(axes, axis=1)
    if not np.all(np.isfinite(norms)) or np.any(norms <= 1e-12):
        raise ArithmeticError("a non-adjacent edge pair has no positive floating witness axis")
    axes = axes / norms[:, None]
    return distances[selected, index], axes, selected


def projection_certificate(
    points: Sequence[Sequence[Fraction]],
    first: np.ndarray,
    second: np.ndarray,
    edge_ends: np.ndarray,
    axes: np.ndarray,
    *,
    threshold: Fraction,
) -> tuple[arb, dict[str, int]]:
    """Check every exact endpoint projection gap with directed Arb."""

    arb_points = [arb_point(point) for point in points]
    threshold_value = arb_fraction(threshold)
    threshold_endpoint = threshold_value.upper()
    minimum: arb | None = None
    failures = 0
    for row, (i, j) in enumerate(zip(first, second)):
        axis = [arb_fraction(Fraction.from_float(float(value))) for value in axes[row]]
        pa = [arb_dot(arb_points[int(k)], axis) for k in (int(i), int(edge_ends[int(i)]))]
        pb = [arb_dot(arb_points[int(k)], axis) for k in (int(j), int(edge_ends[int(j)]))]
        a_lo = min(value.lower() for value in pa)
        a_hi = max(value.upper() for value in pa)
        b_lo = min(value.lower() for value in pb)
        b_hi = max(value.upper() for value in pb)
        gap_a = arb(a_lo) - arb(b_hi)
        gap_b = arb(b_lo) - arb(a_hi)
        raw_gap = gap_a if gap_a.lower() >= gap_b.lower() else gap_b
        # The axis entries are exact binary rationals, so their exact norm is
        # not mathematically forced to be one after the float proposal is
        # decoded.  Normalize the projection gap again with Arb before using
        # it as a Euclidean distance lower bound.
        norm_sq = arb_dot(axis, axis)
        gap = raw_gap / norm_sq.sqrt()
        if gap.lower() <= threshold_endpoint:
            failures += 1
        if minimum is None or gap.lower() < minimum.lower():
            minimum = gap
    if minimum is None:
        raise ArithmeticError("empty non-local pair set")
    if failures:
        raise ArithmeticError(f"{failures} exact projection gaps failed the {threshold} lower bound")
    return minimum, {"pairs_checked": len(first), "failed_pairs": failures}


def corner_bounds(
    points: Sequence[Sequence[Fraction]], counts: Sequence[int], *, radius: Fraction
) -> dict[str, object]:
    """Verify edge/turning hypotheses, local tangent cones, and length data."""

    starts, ends, _ = edge_layout(counts)
    edge_vectors = [f_sub(points[int(b)], points[int(a)]) for a, b in zip(starts, ends)]
    edge_squared = [f_dot(vector, vector) for vector in edge_vectors]
    edge_floor = Fraction(2, 5)
    if not all(value > edge_floor * edge_floor for value in edge_squared):
        raise ArithmeticError("an archived endpoint edge is not strictly longer than 2/5")
    if not edge_floor > 2 * TRIM_UPPER:
        raise ArithmeticError("the trim upper bound is not below the half-edge floor")

    # The half-angle bound controls the half-arc carrier displacement.
    # Independently check every trim; cos(turn/2)>199/200 does NOT imply
    # tan(turn/2)<1/10.
    cos_turn_floor = TURN_COSINE_FLOOR
    turns: list[arb] = []
    trims: list[arb] = []
    rounded_length = arb(0)
    polygon_length = arb(0)
    radius_arb = arb_fraction(radius)
    trim_upper_arb = arb_fraction(TRIM_UPPER)
    displacement_upper_arb = arb_fraction(CARRIER_DISPLACEMENT_UPPER)
    offset = 0
    for count in counts:
        for local in range(count):
            vertex = offset + local
            previous = offset + ((local - 1) % count)
            following = offset + ((local + 1) % count)
            incoming = f_sub(points[vertex], points[previous])
            outgoing = f_sub(points[following], points[vertex])
            aa = f_dot(incoming, incoming)
            bb = f_dot(outgoing, outgoing)
            dd = f_dot(incoming, outgoing)
            if dd <= 0 or dd * dd <= cos_turn_floor * cos_turn_floor * aa * bb:
                raise ArithmeticError(f"corner {vertex} failed the strict half-angle bound")
            c = arb_fraction(dd) / (arb_fraction(aa).sqrt() * arb_fraction(bb).sqrt())
            if c.lower() <= arb(0) or c.upper() >= arb(1):
                raise ArithmeticError(f"corner {vertex} produced an invalid cosine interval")
            turns.append(c)
            trim_value = radius_arb * ((arb(1) - c) / (arb(1) + c)).sqrt()
            if trim_value.upper() >= trim_upper_arb.lower():
                raise ArithmeticError(f"corner {vertex} trim is not strictly below {TRIM_UPPER}")
            displacement = radius_arb * (1 - ((1 + c) / 2).sqrt())
            if displacement.upper() >= displacement_upper_arb.lower():
                raise ArithmeticError(f"corner {vertex} half-arc carrier displacement failed")
            trims.append(trim_value)
        offset += count

    # Every pair of edge directions through seven index differences has a positive dot
    # product.  Any fillet tangent is a positive spherical interpolation of
    # its two endpoint edge directions, so this is the exact local tangent-cone
    # check used to omit carrier pairs through five edges from the nonlocal
    # projection enumeration.
    tangent_checks = 0
    offset = 0
    tangent_floor_sq = LOCAL_TANGENT_DOT_FLOOR * LOCAL_TANGENT_DOT_FLOOR
    for count in counts:
        for local in range(count):
            i = offset + local
            aa = edge_squared[i]
            for delta in range(1, LOCAL_TANGENT_SEPARATION + 1):
                j = offset + ((local + delta) % count)
                bb = edge_squared[j]
                dd = f_dot(edge_vectors[i], edge_vectors[j])
                if dd <= 0 or dd * dd <= tangent_floor_sq * aa * bb:
                    raise ArithmeticError(f"edge tangent cone failed for {i},{j}")
                tangent_checks += 1
        offset += count

    # Retained edge i has length |e_i|-trim(i)-trim(i+1).  The variable trims
    # are enclosures, so this Arb expression is an upper enclosure for the
    # exact rounded length.  The fillet radius is the fixed construction
    # radius, and its angle is c.acos().
    for i, sq in enumerate(edge_squared):
        polygon_length += arb_fraction(sq).sqrt()
        rounded_length += arb_fraction(sq).sqrt() - trims[i] - trims[int(ends[i])]
    for angle in turns:
        rounded_length += radius_arb * angle.acos()

    return {
        "edge_count": len(edge_squared),
        "corner_count": len(turns),
        "edge_length_lower": rational_record(edge_floor),
        "turn_cosine_lower": rational_record(cos_turn_floor),
        "half_turn_cosine_lower": rational_record(HALF_TURN_COSINE_FLOOR),
        "local_tangent_dot_lower": rational_record(LOCAL_TANGENT_DOT_FLOOR),
        "local_tangent_separation": LOCAL_TANGENT_SEPARATION,
        "local_tangent_checks": tangent_checks,
        "trim_upper": rational_record(TRIM_UPPER),
        "carrier_displacement_upper": rational_record(CARRIER_DISPLACEMENT_UPPER),
        "curvature_radius_lower": rational_record(radius),
        "polygon_length_upper": polygon_length,
        "rounded_length_upper": rounded_length,
    }


def certify_seed(source: Path, topology: Path, seed: int) -> dict[str, object]:
    topology_record_path = topology / f"seed{seed}.json"
    if not topology_record_path.exists():
        raise FileNotFoundError(topology_record_path)
    topology_record = json.loads(topology_record_path.read_text(encoding="utf-8"))
    if topology_record.get("status") != "PASS" or int(topology_record.get("seed", -1)) != seed:
        raise ArithmeticError(f"topology certificate for seed {seed} is not a PASS record")
    final = source / f"seed{seed}.rr" / f"seed{seed}.final.vect"
    expected_final = ROOT / topology_record["final"]
    if final.resolve() != expected_final.resolve():
        raise ArithmeticError(f"seed {seed} is not the archived final endpoint named by its topology certificate")
    raw_final_hash = digest(final)
    final_hash = canonical_text_digest(final)
    if final_hash != topology_record.get("final_sha256"):
        raise ArithmeticError(f"seed {seed} final endpoint hash does not match its topology certificate")
    points, counts = parse_vect(final)
    if counts != [48] * 12:
        raise ValueError(f"seed {seed}: expected twelve 48-vertex closed components")
    float_points = np.asarray([[float(value) for value in point] for point in points], dtype=float)
    first, second, starts, ends = pair_indices(counts)
    _, axes, _ = closest_axes(float_points, first, second, ends)
    minimum_gap, pair_summary = projection_certificate(points, first, second, ends, axes, threshold=NONLOCAL_GAP)
    bounds = corner_bounds(points, counts, radius=FILLET_RADIUS)
    nonlocal_chord = NONLOCAL_GAP - 2 * CARRIER_DISPLACEMENT_UPPER
    tube_radius = min(FILLET_RADIUS, nonlocal_chord / 2)
    if tube_radius <= 0:
        raise ArithmeticError("rounded tube radius is not positive")
    rounded_length = bounds["rounded_length_upper"]
    assert isinstance(rounded_length, arb)
    ropelength = rounded_length / arb_fraction(tube_radius)
    polygon_length = bounds["polygon_length_upper"]
    assert isinstance(polygon_length, arb)
    return {
        "seed": seed,
        "status": "PASS",
        "source_final": relative_name(final),
        "source_final_sha256": final_hash,
        "source_final_raw_sha256": raw_final_hash,
        "topology_certificate": relative_name(topology_record_path),
        "topology_certificate_sha256": canonical_text_digest(topology_record_path),
        "topology_certificate_raw_sha256": digest(topology_record_path),
        "topology_claim": topology_record.get("claim"),
        "component_count": len(counts),
        "vertices_per_component": counts[0],
        "nonlocal_edge_pairs_required": int(len(first)),
        "nonlocal_projection": {
            "pairs_checked": pair_summary["pairs_checked"],
            "failed_pairs": pair_summary["failed_pairs"],
            "required_lower_bound": rational_record(NONLOCAL_GAP),
            "minimum_observed_gap": arb_record(minimum_gap, digits=40, label="minimum exact projection gap"),
            "axis_semantics": "closest-point float proposal; normalized float entries reinterpreted as exact binary rationals, then divided by Arb sqrt(axis dot axis); endpoint extrema decided by Arb",
        },
        "fillet": {
            "construction": "minor circular arc of fixed radius tangent to the two variably trimmed incident edges",
            "fillet_radius": rational_record(FILLET_RADIUS),
            "trim_formula": "fillet_radius*tan(turn/2)",
            "arc_length_formula": "fillet_radius*turn",
            "all_edge_lengths_strictly_exceed": rational_record(Fraction(2, 5)),
            "all_half_turn_cosines_strictly_exceed": rational_record(HALF_TURN_COSINE_FLOOR),
            "trim_upper": bounds["trim_upper"],
            "carrier_assignment": "split each arc at its midpoint; assign each half to its incident edge",
            "carrier_displacement_upper": bounds["carrier_displacement_upper"],
            "nonlocal_gap_after_2displacement_lower": rational_record(nonlocal_chord),
            "curvature_radius_lower": bounds["curvature_radius_lower"],
            "local_tangent_dot_lower": bounds["local_tangent_dot_lower"],
            "local_tangent_separation": bounds["local_tangent_separation"],
            "local_tangent_checks": bounds["local_tangent_checks"],
        },
        "polygon_length_upper": arb_record(polygon_length, digits=40, label="polygon length"),
        "rounded_length_upper": arb_record(rounded_length, digits=40, label="rounded length"),
        "tube_radius_lower": rational_record(tube_radius),
        "smooth_ropelength_upper": arb_record(ropelength, digits=40, label="smooth ropelength"),
        "thickness_limiting_bound": "fillet curvature radius 497/1000; half the post-displacement nonlocal gap exceeds this radius",
        "scope": "explicit C1,1 fillet representative; no global optimum or novelty claim",
    }


def run(source: Path, topology: Path, output: Path) -> dict[str, object]:
    ctx.prec = 192
    records = [certify_seed(source, topology, seed) for seed in SEEDS]
    result: dict[str, object] = {
        "status": "PASS",
        "claim": "The three archived final variable-pitch endpoints admit explicit C1,1 fixed-radius circular-fillet representatives with certified tube radius at least 497/1000 and finite smooth ropelength upper bounds.",
        "normalization": "tube radius",
        "construction": {
            "fillet_radius": rational_record(FILLET_RADIUS),
            "trim_upper": rational_record(TRIM_UPPER),
            "carrier_assignment": "split each arc at its midpoint; assign each half to its incident edge",
            "carrier_displacement_upper": rational_record(CARRIER_DISPLACEMENT_UPPER),
            "nonlocal_original_edge_gap_lower": rational_record(NONLOCAL_GAP),
            "local_tangent_dot_lower": rational_record(LOCAL_TANGENT_DOT_FLOOR),
            "local_tangent_separation": LOCAL_TANGENT_SEPARATION,
            "curvature_radius_lower": rational_record(FILLET_RADIUS),
            "tube_radius_lower": rational_record(FILLET_RADIUS),
            "topology_preservation": "fillet interpolation stays embedded by the positive local tangent cones and nonlocal projection bounds; ambient isotopy extension preserves the archived T(12,12) endpoint type up to common mirror",
        },
        "records": records,
        "precision_bits": int(ctx.prec),
        "source_search": relative_name(source),
        "topology_bundle": relative_name(topology),
        "proof": "proofs/SMOOTH_ENDPOINTS.md",
        "script_sha256": canonical_text_digest(Path(__file__).resolve()),
        "script_raw_sha256": digest(Path(__file__).resolve()),
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE, help="archived variable-pitch search directory")
    parser.add_argument("--topology", type=Path, default=DEFAULT_TOPOLOGY, help="hardened endpoint topology bundle")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="JSON certificate path")
    args = parser.parse_args()
    source = args.source.resolve()
    topology = args.topology.resolve()
    output = args.output.resolve()
    record = run(source, topology, output)
    print(json.dumps({"status": record["status"], "output": str(output), "records": [item["seed"] for item in record["records"]]}, indent=2))


if __name__ == "__main__":
    main()
