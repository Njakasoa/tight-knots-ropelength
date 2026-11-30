"""Exact triangular-lattice certificate for 142 sites.

The 142-site witness is cut from the axial hexagon
``0 <= i,j <= 13, 6 <= i+j <= 20``.  Three consecutive corners have
depth two and the other three have depth one.  Lengths use the lattice
basis ``(2,0),(1,sqrt(3))``.
"""

from __future__ import annotations

from itertools import product
from math import gcd
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments.certify_collar_counts import polygon_sites
from experiments.certify_lattice_92 import (
    Length, ZERO, add, compare, edge_length,
)
from experiments.certify_visual_packing import cross, hull
from src.certification.arb_backend import arb, arb_precision


WITNESS = (
    (0, 8), (2, 4), (4, 2), (8, 0), (11, 0), (13, 2),
    (13, 6), (12, 8), (8, 12), (6, 13), (1, 13), (0, 12),
)
HEXAGON = ((0, 6), (6, 0), (13, 0), (13, 7), (7, 13), (0, 13))
CORNER_DEPTHS = (2, 2, 2, 1, 1, 1)
TARGET: Length = ((1, 44), (3, 18))


def lattice_points(polygon):
    """Enumerate all axial lattice sites in a CCW convex polygon."""
    polygon = list(polygon)
    edges = list(zip(polygon, polygon[1:] + polygon[:1]))
    lo_i = min(i for i, _ in polygon)
    hi_i = max(i for i, _ in polygon)
    lo_j = min(j for _, j in polygon)
    hi_j = max(j for _, j in polygon)
    return [(i, j) for i, j in product(range(lo_i, hi_i + 1),
                                        range(lo_j, hi_j + 1))
            if all(cross(a, b, (i, j)) >= 0 for a, b in edges)]


def polygon_length(polygon) -> Length:
    result = ZERO
    for a, b in zip(polygon, polygon[1:] + polygon[:1]):
        result = add(result, edge_length(b[0] - a[0], b[1] - a[1]))
    return result


def witness_count_and_length() -> tuple[int, Length]:
    polygon = list(WITNESS)
    if hull(polygon) != polygon:
        raise ArithmeticError("The witness is not a CCW convex hull.")
    return len(lattice_points(polygon)), polygon_length(polygon)


def _primitive(a, b):
    di, dj = b[0] - a[0], b[1] - a[1]
    d = gcd(abs(di), abs(dj))
    return di // d, dj // d


def cut_polygon(depths=CORNER_DEPTHS):
    """Return the hull after replacing each corner by an equal-step cut."""
    if len(depths) != 6 or any(d < 1 for d in depths):
        raise ValueError("Six positive corner depths are required.")
    points = []
    for index, vertex in enumerate(HEXAGON):
        incoming = _primitive(vertex, HEXAGON[index - 1])
        outgoing = _primitive(vertex, HEXAGON[(index + 1) % 6])
        depth = depths[index]
        first = (vertex[0] + depth * incoming[0],
                 vertex[1] + depth * incoming[1])
        last = (vertex[0] + depth * outgoing[0],
                vertex[1] + depth * outgoing[1])
        step = ((last[0] - first[0]) // depth,
                (last[1] - first[1]) // depth)
        points.extend((first[0] + t * step[0], first[1] + t * step[1])
                      for t in range(depth + 1))
    return hull(points)


def hexagon_capacity(width: int) -> int:
    return (width * width + 6 * width + 12) // 12


# A bound is (denominator, integer-radical expression).  W42 is kept in
# denominator 12 so every coefficient remains an integer.
Bound = tuple[int, Length]


def width_lower_bound(width: int) -> Bound | None:
    """Finite-width perimeter lower bound from the six-corner accounting."""
    capacity = hexagon_capacity(width)
    if width <= 38:
        if capacity >= 142:
            raise ArithmeticError("The width-38 capacity cutoff failed.")
        return None
    if width >= 44:
        return None
    if width == 42:
        # 84 - 33(2-sqrt(3)) + 1/12 = (217+396 sqrt(3))/12.
        return 12, ((1, 217), (3, 396))
    removed = capacity - 142
    coefficient = removed + min(removed, 6)
    # 2W - (2-sqrt(3))(b+min(b,6)).  This also gives W40 exactly.
    return 1, ((1, 2 * width - 2 * coefficient), (3, coefficient))


def _scale(length: Length, factor: int) -> Length:
    return tuple((radical, factor * coefficient)
                 for radical, coefficient in length if coefficient)


def compare_bounds(a: Bound, b: Bound) -> int:
    return compare(_scale(a[1], b[0]), _scale(b[1], a[0]))


def projection_cutoff() -> Bound:
    return 1, ((3, 44),)


def directed_gap() -> tuple[str, str]:
    """Enclose p_142 - 2*pi*sqrt(143) with directed Arb arithmetic."""
    with arb_precision(180):
        gap = arb(44) + 18 * arb(3).sqrt() - 2 * arb.pi() * arb(143).sqrt()
        if not arb("0.04094633") < gap < arb("0.04094634"):
            raise ArithmeticError("The collar gap was not enclosed tightly.")
        if not gap < arb("0.04095"):
            raise ArithmeticError("The collar gap is not below 0.04095.")
        return str(gap.lower()), str(gap.upper())


def _bound_json(bound: Bound):
    denominator, length = bound
    return {"denominator": denominator,
            "radical_coefficients": {radical: coefficient
                                     for radical, coefficient in length}}


def lattice_certificate():
    count, perimeter = witness_count_and_length()
    if (count, perimeter) != (142, TARGET):
        raise ArithmeticError(f"Unexpected witness: {count}, {perimeter}.")
    if cut_polygon() != list(WITNESS):
        raise ArithmeticError("The six prescribed cuts did not recover WITNESS.")

    if polygon_sites(HEXAGON) != 154 or polygon_sites(WITNESS) != 142:
        raise ArithmeticError("The Pick counts failed.")
    hex_points = set(lattice_points(HEXAGON))
    witness_points = set(lattice_points(WITNESS))
    if not witness_points <= hex_points or len(hex_points - witness_points) != 12:
        raise ArithmeticError("The cuts did not remove exactly 12 sites.")

    lower = {}
    for width in (39, 40, 41, 42, 43):
        bound = width_lower_bound(width)
        assert bound is not None
        if compare_bounds(bound, (1, TARGET)) < 0:
            raise ArithmeticError(f"Width W={width} beats the witness bound.")
        lower[str(width)] = _bound_json(bound)
    projection = projection_cutoff()
    if compare_bounds(projection, (1, TARGET)) <= 0:
        raise ArithmeticError("The W>=44 projection cutoff failed.")
    gap_lower, gap_upper = directed_gap()
    return {
        "sites": count,
        "hexagon_sites": len(hex_points),
        "removed_sites": len(hex_points - witness_points),
        "witness_hull": [list(point) for point in WITNESS],
        "radical_coefficients": dict(perimeter),
        "width_lower_bounds": lower,
        "projection_W44_lower": _bound_json(projection),
        "collar_gap_lower": gap_lower,
        "collar_gap_upper": gap_upper,
    }


if __name__ == "__main__":
    print(json.dumps(lattice_certificate(), indent=2))
