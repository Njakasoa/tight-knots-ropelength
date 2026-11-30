"""Certify the finite multiplicities in the boundary-visibility packing theorem."""

from fractions import Fraction
from functools import lru_cache
from itertools import product
import json
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.certification.arb_backend import arb, arb_precision, exact_rational


COUNTS = (*range(1, 76), 79, 85)
SCALE = 10**8
# Vertices in lattice coordinates with basis (2,0), (1,sqrt(3)).
POLYGONS = {
    72: [(-4,1), (-3,-1), (-1,-3), (1,-4), (4,-4), (5,-3),
         (5,0), (4,2), (2,4), (0,5), (-2,5), (-4,3)],
    79: [(-4,1), (-3,-1), (0,-4), (2,-5), (4,-5), (5,-4),
         (5,0), (4,2), (2,4), (0,5), (-3,5), (-4,4)],
}


def norm_squared(a, b):
    return a*a + a*b + b*b


def cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def hull(points):
    ordered = sorted(points)
    if len(ordered) < 2:
        return ordered

    def chain(sequence):
        boundary = []
        for point in sequence:
            while len(boundary) >= 2 and cross(boundary[-2], boundary[-1], point) <= 0:
                boundary.pop()
            boundary.append(point)
        return boundary[:-1]

    return chain(ordered) + chain(reversed(ordered))


def perimeter_upper(polygon):
    """Ceil the length of each lattice displacement to one unit of 1/SCALE."""
    total = 0
    for a, b in zip(polygon, polygon[1:] + polygon[:1]):
        radicand = 4*SCALE**2 * norm_squared(a[0]-b[0], a[1]-b[1])
        root = isqrt(radicand)
        total += root + (root*root != radicand)
    return Fraction(total, SCALE)


def packing_witnesses(counts):
    # Every distinct lattice pair has squared physical distance at least four.
    # Sorting proposes a finite set; the upper bound uses its actual convex hull.
    grid = list(product(range(-8, 9), repeat=2))
    best = {}
    for a, b in product(range(13), repeat=2):
        nearest = sorted(grid, key=lambda p: norm_squared(12*p[0]-a, 12*p[1]-b))
        for n in counts:
            polygon = hull(nearest[:n])
            length = perimeter_upper(polygon)
            if n not in best or length < best[n][0]:
                best[n] = length, polygon
    for n, polygon in POLYGONS.items():
        if n not in best:
            continue
        edges = list(zip(polygon, polygon[1:] + polygon[:1]))
        if hull(polygon) != polygon:
            raise ArithmeticError("Listed lattice polygon is not its own CCW hull.")
        inside = sum(all(cross(a, b, p) >= 0 for a, b in edges) for p in grid)
        if inside < n:
            raise ArithmeticError("The additional lattice polygon has too few sites.")
        length = perimeter_upper(polygon)
        if length < best[n][0]:
            best[n] = length, polygon
    return best


def semicircle_bins(count):
    """Exact formulas for mass and conditional mean of sqrt(u(1-u)) du."""
    if count < 1:
        raise ValueError("The quadrature needs a positive number of bins.")
    pi = arb.pi()
    bins = []
    for i in range(count):
        a, b = pi*i/count, pi*(i+1)/count
        # u=(1-cos(t))/2 turns the measure into sin(t)^2 dt / 4.
        mass = (b-a)/8 - ((2*b).sin() - (2*a).sin())/16
        mean = arb(1)/2 - (b.sin()**3-a.sin()**3)/(24*mass)
        if not (mass > 0 and mean > 0 and mean < 1):
            raise ArithmeticError("Unresolved semicircle cell.")
        bins.append((mass, mean))
    return bins


def integral_lower(radius, bins):
    """Lower bound I(R) by Jensen on every weighted cell, with Arb rounding."""
    rmax = exact_rational(radius.numerator, radius.denominator)
    span = rmax - 2
    total = arb(0)
    for mass, mean in bins:
        r = 2 + span*mean
        # g(r) is the Euclidean norm of (1,sqrt(R-2)/sqrt(r),sqrt(2R)/r).
        # All three coordinates are nonnegative and convex, hence so is g.
        total += mass*(1 + span/r + 2*rmax/r**2).sqrt()
    return (2*span**2 / rmax * total).lower()


def certificate(counts=COUNTS):
    counts = tuple(counts)
    if not counts or any(not 1 <= n <= 85 for n in counts):
        raise ValueError("Select one or more counts from 1 to 85.")
    witnesses = packing_witnesses(counts)
    with arb_precision(100):
        pi = arb.pi()
        bins = semicircle_bins(32)

        @lru_cache(maxsize=None)
        def lower(radius):
            return integral_lower(radius, bins)

        records = {}
        for n in counts:
            per, polygon = witnesses[n]
            target = exact_rational(per.numerator, per.denominator) - 2*pi
            # Compare 2*pi*n/R + I(R) against per-2*pi. On every [a,b]
            # evaluate the decreasing term at b and the increasing I at a.
            # For R>=128 drop the nonnegative first term altogether.
            end = Fraction(128)
            if not lower(end) > target:
                raise ArithmeticError("The unbounded radius interval is not covered.")
            pending = [(Fraction(4), end)]
            leaves = 0
            while pending:
                left, right = pending.pop()
                bound = 2*pi*n * right.denominator/right.numerator + lower(left)
                if bound > target:
                    leaves += 1
                    continue
                if right-left < Fraction(1, 4096):
                    raise ArithmeticError(f"Unresolved n={n}, R in [{left},{right}].")
                middle = (left+right)/2
                pending.extend(((left, middle), (middle, right)))
            records[n] = {"center_hull_perimeter_upper": str(per),
                          "lattice_hull": polygon, "finite_radius_intervals": leaves}
        return {"counts": list(counts), "quadrature_cells": len(bins), "witnesses": records}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
