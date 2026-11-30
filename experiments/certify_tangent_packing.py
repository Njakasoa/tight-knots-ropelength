"""Certified packing comparisons with tangent clearance at the cone generator's endpoint."""

from fractions import Fraction
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments.certify_visual_packing import (
    cross, hull, integral_lower, packing_witnesses, perimeter_upper, semicircle_bins,
)
from src.certification.arb_backend import arb, arb_precision, exact_rational


COUNTS = (*range(76, 89), 90, 96)
EXTRA_HULL = [(-5,1), (-4,-1), (-1,-4), (1,-5), (4,-5), (5,-4),
              (5,0), (4,2), (3,3), (-1,5), (-4,5), (-5,4)]


def number(value):
    return exact_rational(value.numerator, value.denominator)


def quadrature(count):
    """Semicircle bin mass, mean and interval endpoints in u=(r-2)/(R-2)."""
    cells = semicircle_bins(count)
    edges = [(1-(arb.pi()*i/count).cos())/2 for i in range(count+1)]
    return [(mass, mean, edges[i], edges[i+1]) for i, (mass, mean) in enumerate(cells)]


def angular_cutoffs():
    # q=1 gives the global clearance increment (1-w^2)/4. For w<=q,
    # the exact tangent clearance adds at least k(q)*(1-w^2), with
    # k(q)=2/[(1+q)(sqrt(3+q^2)+q+1)]. Above q we use the angular cost.
    result = []
    for numerator in (60, 70, 75, 80, 85, 90, 95, 98, 100):
        q = arb(numerator)/100
        k = 2/((1+q)*((3+q*q).sqrt()+q+1))
        result.append((q, k))
    return result


def radius_cells(radius, quadrature_cells):
    """Jensen lower area and physical radial range of each cell at fixed radius."""
    rmax = number(radius)
    span = rmax-2
    cells = []
    for mass, mean, lo, hi in quadrature_cells:
        r = 2+span*mean
        base = 2*span**2/rmax * mass * (1+span/r+2*rmax/r**2).sqrt()
        cells.append((base.lower(), 2+span*lo, 2+span*hi))
    return cells


def gain(lower_r, upper_r, left, right, cutoffs):
    """Uniform relative improvement over the basic radial integrand on a cell."""
    # r in [lower_r,upper_r] and maximum radius R in [left,right].
    amin = max((2/upper_r+(lower_r-2)/right).lower(),
               (2*(2/right).sqrt()-2/right).lower())
    # a(r,R) decreases with R and is convex in r.
    amax = max((2/lower_r+(lower_r-2)/left).upper(),
               (2/upper_r+(upper_r-2)/left).upper())
    answer = arb(0)
    for q, k in cutoffs:
        if not lower_r >= 2+k:
            continue
        # For w<=q the lost flux density is at least
        # k*(r-1-k/2)*(1-w^2)*w/r. The dual multiplier is 2/R.
        blo = 2*k*(1-(1+k/2)/lower_r)/right
        bhi = 2*k*(1-(1+k/2)/upper_r)/left
        improved = (blo*(amin-bhi)/(1+2*bhi).sqrt()).lower()
        if q < 1:
            if not amax < q:
                continue
            # For w>=q>a, (1-a*w)/sqrt(1-w^2) increases with w,
            # and its ratio to sqrt(1-a^2) at w=q decreases with a.
            other = ((1-amax*q)/((1-q*q)*(1-amax**2)).sqrt()-1).lower()
            improved = min(improved, other)
        answer = max(answer, improved)
    return answer


def certificate(counts=COUNTS):
    counts = tuple(counts)
    if not counts or any(not 1 <= n <= 100 for n in counts):
        raise ValueError("Select witness counts from 1 to 100.")
    witnesses = packing_witnesses(counts)
    if 88 in witnesses:
        edges = list(zip(EXTRA_HULL, EXTRA_HULL[1:]+EXTRA_HULL[:1]))
        sites = sum(all(cross(a, b, point) >= 0 for a, b in edges)
                    for point in product(range(-6, 7), repeat=2))
        if hull(EXTRA_HULL) != EXTRA_HULL or sites < 88:
            raise ArithmeticError("The additional 88-site lattice witness failed.")
        witnesses[88] = min(witnesses[88], (perimeter_upper(EXTRA_HULL), EXTRA_HULL))
    with arb_precision(110):
        pi = arb.pi()
        cells = quadrature(96)
        cutoffs = angular_cutoffs()

        @lru_cache(maxsize=None)
        def at(radius):
            return radius_cells(radius, cells)

        @lru_cache(maxsize=None)
        def radial_lower(low, high):
            left, right = number(low), number(high)
            value = arb(0)
            for base, x, y in at(low):
                value += base*(1+gain(x, y, left, right, cutoffs))
            return value.lower()

        result = {}
        end = Fraction(128)
        tail = integral_lower(end, semicircle_bins(32))
        for n in counts:
            perimeter, polygon = witnesses[n]
            target = number(perimeter)-2*pi
            if not tail > target:
                raise ArithmeticError("The infinite radius interval is not covered.")
            pending = [(Fraction(4), end)]
            leaves = 0
            while pending:
                low, high = pending.pop()
                if 2*pi*n/number(high)+radial_lower(low, high) > target:
                    leaves += 1
                    continue
                if high-low < Fraction(1, 8192):
                    raise ArithmeticError(f"Unresolved n={n}, R in [{low},{high}].")
                mid = (low+high)/2
                pending.extend(((low, mid), (mid, high)))
            result[n] = {"center_hull_perimeter_upper": str(perimeter),
                         "lattice_hull": polygon, "finite_radius_intervals": leaves}
    return {"counts": list(counts), "quadrature_cells": len(cells), "witnesses": result}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
