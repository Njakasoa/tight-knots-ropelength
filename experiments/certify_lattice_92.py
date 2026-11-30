"""Exact triangular-lattice perimeter at 92 sites and an upper cone budget."""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments.certify_tangent_packing import quadrature
from experiments.certify_visual_packing import cross, hull, norm_squared
from src.certification.arb_backend import arb, arb_precision


WITNESS = (
    (5, 1), (7, 0), (10, 0), (11, 1), (11, 4), (10, 6),
    (6, 10), (4, 11), (2, 11), (0, 9), (0, 8), (2, 4),
)

# A length is a sorted tuple of (squarefree radicand, signed coefficient).
Length = tuple[tuple[int, int], ...]
ZERO: Length = ()
TARGET: Length = ((1, 32), (3, 16))


@lru_cache(maxsize=65536)
def add(a: Length, b: Length) -> Length:
    terms = dict(a)
    for radical, multiplier in b:
        terms[radical] = terms.get(radical, 0) + multiplier
    return tuple(sorted((k, value) for k, value in terms.items() if value))


def negate(a: Length) -> Length:
    return tuple((k, -value) for k, value in a)


@lru_cache(maxsize=None)
def root_bounds(k: int, scale: int) -> tuple[int, int]:
    n = k * scale**2
    lower = isqrt(n)
    return lower, lower + int(lower**2 != n)


@lru_cache(maxsize=65536)
def compare(a: Length, b: Length) -> int:
    if a == b:
        return 0
    difference = add(a, negate(b))
    scale = 10**7
    while True:
        lower = upper = 0
        for k, coefficient in difference:
            lo, hi = root_bounds(k, scale)
            if coefficient < 0:
                lo, hi = hi, lo
            lower += coefficient * lo
            upper += coefficient * hi
        if lower > 0:
            return 1
        if upper < 0:
            return -1
        # Distinct squarefree radicals are Q-linearly independent.
        scale *= 100


@lru_cache(maxsize=None)
def edge_length(i: int, j: int) -> Length:
    radical = norm_squared(i, j)
    if not radical:
        return ZERO
    multiplier = 2
    candidate = 2
    while candidate**2 <= radical:
        while radical % candidate**2 == 0:
            radical //= candidate**2
            multiplier *= candidate
        candidate += 1
    return ((radical, multiplier),)


def witness_count_and_length() -> tuple[int, Length]:
    start = WITNESS.index(min(WITNESS))
    if hull(WITNESS) != list(WITNESS[start:] + WITNESS[:start]):
        raise ArithmeticError("The witness is not in convex boundary order.")
    edges = list(zip(WITNESS, WITNESS[1:] + WITNESS[:1]))
    count = sum(all(cross(a, b, (i, j)) >= 0 for a, b in edges)
                for i in range(12) for j in range(12))
    length = ZERO
    for a, b in edges:
        length = add(length, edge_length(b[0]-a[0], b[1]-a[1]))
    return count, length


def hexagons():
    """Widths sorted modulo lattice symmetry, inversion used to make h <= k."""
    for a in range(1, 18):
        for b in range(1, a + 1):
            for c in range(1, b + 1):
                if a+b+c > 34:
                    continue
                for h in range(max(0, a-c), min(b, a+b-c) + 1):
                    k = a+b-c-h
                    if h > k:
                        continue
                    sites = (a+1)*(b+1) - (h*(h+1) + k*(k+1))//2
                    if sites >= 92:
                        sides = (a-h, h+c-a, k, h+c-b, b-h, h)
                        yield (a+b+c, sides, sites-92)


@dataclass(frozen=True)
class Cap:
    incoming: int
    outgoing: int
    removed: int
    saving: Length


def corner_caps(max_side: int, max_removed: int) -> list[Cap]:
    """All convex positive-step chains, retaining best saving for each state."""
    best = {}

    def visit(u, v, twice_area, edge_gcd, length, last_i, last_j):
        if u:
            removed = (twice_area+u+v-edge_gcd)//2
            if removed <= max_removed:
                key = u, v, removed
                saving = add(((1, 2*(u+v)),), negate(length))
                if key not in best or compare(saving, best[key]) > 0:
                    best[key] = saving
        for i in range(1, max_side-u+1):
            for j in range(1, max_side-v+1):
                if j*last_i <= last_j*i:
                    continue
                # The old chain starts at (-u,0). Appending (i,j)
                # translates it left by i, adding 2*i*v+i*j to twice area.
                visit(u+i, v+j, twice_area+2*i*v+i*j,
                      edge_gcd+gcd(i, j), add(length, edge_length(i, j)), i, j)

    visit(0, 0, 0, 0, ZERO, 1, 0)
    caps = [Cap(0, 0, 0, ZERO)]
    caps.extend(Cap(u, v, removed, saving)
                for (u, v, removed), saving in best.items())
    return sorted(caps, key=lambda cap: cap.removed)


def best_saving(sides, budget, caps):
    options = [[cap for cap in caps if cap.removed <= budget and
                cap.incoming <= sides[i-1] and cap.outgoing <= sides[i]]
               for i in range(6)]

    @lru_cache(maxsize=None)
    def extend(i, remaining, previous, first_incoming):
        if i == 6:
            return ZERO if previous+first_incoming <= sides[-1] else None
        best = None
        for cap in options[i]:
            if cap.removed > remaining:
                break
            if previous+cap.incoming > sides[i-1]:
                continue
            tail = extend(i+1, remaining-cap.removed, cap.outgoing, first_incoming)
            if tail is not None:
                candidate = add(cap.saving, tail)
                if best is None or compare(candidate, best) > 0:
                    best = candidate
        return best

    best = ZERO
    for cap in options[0]:
        tail = extend(1, budget-cap.removed, cap.outgoing, cap.incoming)
        if tail is not None:
            candidate = add(cap.saving, tail)
            if compare(candidate, best) > 0:
                best = candidate
    extend.cache_clear()
    return best


def lattice_certificate():
    count, witness = witness_count_and_length()
    if count != 92 or witness != TARGET:
        raise ArithmeticError("The explicit witness failed.")
    candidates = list(hexagons())
    max_side = max(max(sides) for _, sides, _ in candidates)
    max_removed = max(budget for _, _, budget in candidates)
    caps = corner_caps(max_side, max_removed)
    lower = None
    for width_sum, sides, budget in candidates:
        bound = add(((1, 2*width_sum),), negate(best_saving(sides, budget, caps)))
        if lower is None or compare(bound, lower) < 0:
            lower = bound
    if lower != TARGET:
        raise ArithmeticError(f"Unexpected lattice lower bound {lower}.")
    return {"radical_coefficients": dict(lower), "sites": count,
            "candidate_hexagons": len(candidates), "maximum_side": max_side,
            "maximum_removed": max_removed}


def cone_ceiling():
    """Directed upper bound at R=97/5, testing the single angle w=a."""
    with arb_precision(160):
        radius = arb(97)/5
        span = radius-2
        total = 2*arb.pi()+2*arb.pi()*92/radius
        for mass, mean, lo, hi in quadrature(512):
            x, y = 2+span*lo, 2+span*hi
            a_hi = min(arb(1), max((2/x+(x-2)/radius).upper(),
                                   (2/y+(y-2)/radius).upper()))
            root = (3+a_hi**2).sqrt()
            k = 2/((1+a_hi)*(root+a_hi+1))
            gain = 2*a_hi*k/radius*(1-(1+(root-a_hi-1)/2)/y)
            gx = (1+span/x+2*radius/x**2).sqrt()
            gy = (1+span/y+2*radius/y**2).sqrt()
            secant = ((hi-mean)*gx+(mean-lo)*gy)/(hi-lo)
            total += 2*span**2/radius*mass*secant*(1+gain)
        if not total < arb(149149)/2500:
            raise ArithmeticError("The single-radius ceiling 59.65960 was not certified.")
        return total.upper()


if __name__ == "__main__":
    print(json.dumps({**lattice_certificate(), "cone_ceiling": str(cone_ceiling())},
                     indent=2))
