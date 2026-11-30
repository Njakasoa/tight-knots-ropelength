"""Directed finite-radius certificates for the refined endpoint-tangent gain."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from experiments.certify_tangent_packing import number, quadrature, radius_cells
from experiments.certify_visual_packing import (
    cross,
    hull,
    integral_lower,
    perimeter_upper,
    semicircle_bins,
)
from src.certification.arb_backend import arb, arb_precision


COUNTS = (89, 91, 94, 95, 102)
QUADRATURE_CELLS = {89: 96, 91: 384, 94: 96, 95: 384, 102: 128}

# Coordinates are in the triangular lattice basis (2,0),(1,sqrt(3)).
WITNESSES = {
    89: (
        [
            (-5, 1), (-4, -1), (-1, -4), (1, -5),
            (4, -5), (5, -4), (5, 0), (3, 3),
            (2, 4), (0, 5), (-4, 5), (-5, 4),
        ],
        Fraction(5861201073, 100000000),
    ),
    91: (
        [
            (-5, 1), (-4, -1), (-1, -4), (1, -5),
            (4, -5), (5, -4), (5, 0), (4, 2),
            (2, 4), (0, 5), (-5, 5),
        ],
        Fraction(593205081, 10000000),
    ),
    94: (
        [
            (-5, 1), (-4, -1), (-1, -4), (1, -5),
            (4, -5), (5, -4), (5, 0), (4, 2),
            (2, 4), (-2, 6), (-4, 6), (-5, 5),
        ],
        Fraction(3012435567, 50000000),
    ),
    95: (
        [
            (-5, 1), (-4, -1), (-1, -4), (1, -5),
            (4, -5), (5, -4), (5, 0), (4, 2),
            (2, 4), (-1, 6), (-4, 6), (-5, 5),
        ],
        Fraction(6061201073, 100000000),
    ),
    102: (
        [
            (-5, 1), (-4, -1), (-1, -4), (1, -5),
            (5, -5), (6, -4), (6, -1), (5, 1),
            (1, 5), (-1, 6), (-4, 6), (-5, 5),
        ],
        Fraction(1569615243, 25000000),
    ),
}


def refined_gain(lower_r: arb, upper_r: arb, left: arb, right: arb) -> arb:
    """Bound the relative angular gain throughout one cell of (r, R)."""

    root = (2 * right).sqrt()
    if upper_r < root:
        a_min = (2 / upper_r + (upper_r - 2) / right).lower()
    elif lower_r > root:
        a_min = (2 / lower_r + (lower_r - 2) / right).lower()
    else:
        a_min = (2 * (2 / right).sqrt() - 2 / right).lower()

    a_max = min(
        arb(1),
        max(
            (2 / lower_r + (lower_r - 2) / left).upper(),
            (2 / upper_r + (upper_r - 2) / left).upper(),
        ),
    )
    s_min = (3 + a_min * a_min).sqrt()
    s_max = (3 + a_max * a_max).sqrt()
    k_min = 2 / ((1 + a_min) * (s_min + a_min + 1))

    # q_lo bounds a*S from below, while shi bounds S from above.  The
    # factor bounds the quadratic loss on both sides of h=0 when R>=16.
    q_lo = (
        2 * a_min * k_min / right
        * (1 - (1 + (s_min - a_min - 1) / 2) / lower_r)
    ).lower()
    s_hi = (
        2 * k_min / left
        * (1 - (1 + (s_max - a_max - 1) / 2) / upper_r)
    ).upper()

    factor = arb(1)
    if left >= 16:
        w0 = max(arb(0), ((4 * a_min - 1) / (4 - a_min)).lower())
        factor = max(a_max, (1 - w0 * w0).upper())
    return max(arb(0), (q_lo - (s_hi * factor) ** 2 / 2).lower())


def radial_lower(
    lower_radius: Fraction,
    upper_radius: Fraction,
    cells,
) -> arb:
    """Jensen radial lower bound with ``refined_gain`` on every cell."""

    left = number(lower_radius)
    right = number(upper_radius)
    value = arb(0)
    for base, x, y in radius_cells(lower_radius, cells):
        value += base * (1 + refined_gain(x, y, left, right))
    return value.lower()


def check_witness(count: int) -> Fraction:
    polygon, expected = WITNESSES[count]
    if hull(polygon) != polygon:
        raise ArithmeticError(f"The n={count} polygon is not its CCW hull.")
    edges = list(zip(polygon, polygon[1:] + polygon[:1]))
    sites = sum(
        all(cross(a, b, point) >= 0 for a, b in edges)
        for point in product(range(-9, 10), repeat=2)
    )
    if sites < count:
        raise ArithmeticError(f"The n={count} witness has only {sites} sites.")
    perimeter = perimeter_upper(polygon)
    if perimeter != expected:
        raise ArithmeticError(f"Unexpected n={count} perimeter {perimeter}.")
    return perimeter


def certificate(counts=COUNTS) -> dict:
    counts = tuple(counts)
    if not counts or any(count not in WITNESSES for count in counts):
        raise ValueError("Choose counts from the five explicit witnesses.")

    with arb_precision(110):
        pi = arb.pi()
        end = Fraction(128)
        tail = integral_lower(end, semicircle_bins(32))
        records = {}
        for count in counts:
            perimeter = check_witness(count)
            target = number(perimeter) - 2 * pi
            if not tail > target:
                raise ArithmeticError(f"The radius tail is not covered for n={count}.")

            cells = quadrature(QUADRATURE_CELLS[count])
            pending = [(Fraction(4), end)]
            leaves = 0
            while pending:
                low, high = pending.pop()
                bound = 2 * pi * count / number(high) + radial_lower(
                    low, high, cells
                )
                if bound > target:
                    leaves += 1
                    continue
                if high - low < Fraction(1, 8192):
                    raise ArithmeticError(
                        f"Unresolved n={count}, R in [{low},{high}]."
                    )
                middle = (low + high) / 2
                pending.extend(((low, middle), (middle, high)))

            records[count] = {
                "center_hull_perimeter_upper": str(perimeter),
                "lattice_hull": WITNESSES[count][0],
                "quadrature_cells": QUADRATURE_CELLS[count],
                "finite_radius_intervals": leaves,
            }

    return {"counts": list(counts), "witnesses": records}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
