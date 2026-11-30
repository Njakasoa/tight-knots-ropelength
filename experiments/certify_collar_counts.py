"""Classify triangular-lattice witnesses for p <= 2*pi*sqrt(n+1).

p is the perimeter of the hull of centers of mutually interior-disjoint unit
disks. Four nearest-site orderings and four additional polygons give the
positive cases. The negative lattice certificate relaxes the six corner cuts
of the tight axial hexagon as in proofs/TRIANGULAR_WITNESS_92.md. Oler's
inequality excludes all planar witnesses from 326 onward. The intermediate
negative results concern a single triangular lattice of spacing two.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import product
import json
from math import gcd, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments.certify_visual_packing import hull, norm_squared


SCALE = 10**8
PI_DEN = 10**15
PI_LO = 3141592653589793
PI_HI = PI_LO + 1
COUNTS = (*range(1, 140), 141)
AXIAL_CUTS = {
    124: ((0,8), (1,6), (5,2), (9,0), (11,0), (13,2),
          (13,4), (11,8), (8,11), (4,13), (2,13), (0,11)),
    128: ((0,8), (1,6), (5,2), (9,0), (11,0), (13,2),
          (13,4), (11,8), (7,12), (5,13), (1,13), (0,12)),
    134: ((0,8), (1,6), (6,1), (8,0), (12,0), (13,1),
          (13,5), (12,7), (7,12), (5,13), (1,13), (0,12)),
    139: ((0,7), (1,5), (4,2), (8,0), (12,0), (13,1),
          (13,5), (12,7), (7,12), (5,13), (1,13), (0,12)),
}


def ceil_sqrt(n):
    root = isqrt(n)
    return root + (root*root < n)


def check_pi():
    """Machin's identity and alternating-series brackets."""
    def arctan_bounds(q):
        partial = sum(Fraction((-1)**i, (2*i+1)*q**(2*i+1))
                      for i in range(14))
        return partial, partial + Fraction(1, 29*q**29)

    a0, a1 = arctan_bounds(5)
    b0, b1 = arctan_bounds(239)
    if not (Fraction(PI_LO, PI_DEN) < 16*a0-4*b1
            < 16*a1-4*b0 < Fraction(PI_HI, PI_DEN)):
        raise ArithmeticError("The rational bounds for pi failed.")


def budget_bounds(n):
    """Integer lower and upper bounds for SCALE times the collar budget."""
    factor = 4*(n+1)*SCALE**2
    lower = isqrt(PI_LO**2*factor)//PI_DEN
    upper = (ceil_sqrt(PI_HI**2*factor)+PI_DEN-1)//PI_DEN
    return lower, upper


def oler_cutoff():
    # Oler and isoperimetry give n <= p²/(8*pi*sqrt(3)) + p/4 + 1.
    # With x = sqrt(n+1), feasibility requires g(x) = a*x²-b*x-2 <= 0.
    root3 = isqrt(3*SCALE**2)
    a_lo = 1-Fraction(PI_HI*SCALE, 2*PI_DEN*root3)
    a_hi = 1-Fraction(PI_LO*SCALE, 2*PI_DEN*(root3+1))
    b_lo = Fraction(PI_LO, 2*PI_DEN)
    b_hi = Fraction(PI_HI, 2*PI_DEN)
    x_lo = Fraction(isqrt(327*SCALE**2), SCALE)
    x_hi = Fraction(ceil_sqrt(327*SCALE**2), SCALE)
    previous_lo = Fraction(isqrt(326*SCALE**2), SCALE)
    if not (a_lo > 0 and 2*a_lo*x_lo-b_hi > 0
            and 327*a_lo-b_hi*x_hi-2 > 0
            and 326*a_hi-b_lo*previous_lo-2 < 0):
        raise ArithmeticError("The first universal Oler exclusion was not isolated.")
    return 326


def polygon_sites(polygon):
    """Pick's formula for a strictly convexly ordered lattice polygon."""
    if len(polygon) < 3 or hull(polygon) != list(polygon):
        raise ValueError("Expected a CCW hull starting at its least vertex.")
    edges = list(zip(polygon, polygon[1:]+polygon[:1]))
    twice_area = sum(x*v-y*u for (x, y), (u, v) in edges)
    boundary = sum(gcd(abs(x-u), abs(y-v)) for (x, y), (u, v) in edges)
    return (twice_area+boundary)//2+1


@lru_cache(maxsize=None)
def edge_upper(i, j):
    return ceil_sqrt(4*norm_squared(i, j)*SCALE**2)


def perimeter_upper(polygon):
    return sum(edge_upper(x-u, y-v)
               for (x, y), (u, v) in zip(polygon, polygon[1:]+polygon[:1]))


def witnesses():
    """Return a verified hull for each positive case and a competitor at 140."""
    grid = list(product(range(-12, 13), repeat=2))
    best = {}
    for a, b in ((4, 0), (2, 5), (3, 3), (1, 5)):
        order = sorted(grid, key=lambda p: norm_squared(12*p[0]-a, 12*p[1]-b))
        polygon = []
        for n, site in enumerate(order[:142], 1):
            polygon = hull([*polygon, site])
            p = perimeter_upper(polygon)
            if n not in best or p < best[n][0]:
                best[n] = p, polygon
    for n, polygon in AXIAL_CUTS.items():
        if polygon_sites(polygon) < n:
            raise ArithmeticError(f"Too few lattice sites at {n}.")
        p = perimeter_upper(polygon)
        if p < best[n][0]:
            best[n] = p, polygon
    for n in COUNTS:
        if best[n][0] > budget_bounds(n)[0]:
            raise ArithmeticError(f"Missing a positive witness at {n}.")
    return best


def possible_widths(n):
    """Return tight axial width sums and upper budgets on discarded sites."""
    _, limit = budget_bounds(n)
    # Each edge has 2*sqrt(i²+ij+j²) >= sqrt(3)/2*(|i|+|j|+|i+j|).
    # Summing gives p >= sqrt(3)*W for the sum W of the three widths.
    max_w = isqrt(limit**2//(3*SCALE**2))
    for w in range(1, max_w+1):
        # For widths a,b,c and opposing cuts h+k=a+b-c the axial hexagon has
        # area ab-(h²+k²)/2 <= W²/12 in lattice coordinates, since
        # W²/12-ab+(a+b-c)²/4 = ((a-b)²+(b-c)²+(c-a)²)/6.
        # There are W lattice boundary intervals, so use Pick's formula.
        max_sites = (w*w+6*w+12)//12
        if max_sites >= n:
            yield w, max_sites-n


def cap_upper_bounds(budget):
    """Round up every possible perimeter saving by six independent cuts.

    A positive-step chain at a genuine corner runs from (-u,0) to (0,v) in
    the incoming/outgoing unit-step basis. Its primitive directions (i,j)
    have positive entries and strictly increasing slopes after grouping equal
    steps. At each untouched or degenerate corner the chain is empty.
    A retained chain with twice-cap-area A and boundary-step gcd sum G removes
    (A+u+v-G)/2 sites (Pick). Different corners discard disjoint sites even
    when their remaining side-contact intervals degenerate to a single site.
    The geometric decomposition and its disjointness are proved in
    proofs/TRIANGULAR_WITNESS_92.md, 'Corner chains and site accounting'.
    """
    directions = [(i, j) for i in range(1, budget+1) for j in range(1, budget+1)
                  if gcd(i, j) == 1 and i*j+i+j-1 <= 2*budget]
    directions.sort(key=lambda ij: Fraction(ij[1], ij[0]))
    # Per corner, track (sites removed, cumulative outgoing coordinate).
    # Both coordinates of a nonempty cut are <= the removal budget:
    # the open parts of its two axial sides already discard u+v-1 sites.
    dp = [[-1]*(budget+1) for _ in range(budget+1)]
    dp[0][0] = 0
    for i, j in directions:
        saving = 2*(i+j)*SCALE-isqrt(4*norm_squared(i, j)*SCALE**2)
        for removed in range(budget, -1, -1):
            for v, prior in enumerate(dp[removed][:removed+1]):
                if prior < 0:
                    continue
                k = 1
                while True:
                    # Append k(i,j). The twice-area increases by 2kiv+k²ij;
                    # the change in u+v-G is k(i+j-1).
                    total = removed+k*i*v+(k*k*i*j+k*(i+j-1))//2
                    if total > budget:
                        break
                    outgoing = v+k*j
                    dp[total][outgoing] = max(dp[total][outgoing], prior+k*saving)
                    k += 1
    one = [max(row) for row in dp]
    # Dropping all side compatibility conditions enlarges the bound.
    # Initial zero for every budget allows unused sites.
    six = [0]*(budget+1)
    for _ in range(6):
        six = [max(six[t-lost]+one[lost] for lost in range(t+1) if one[lost] >= 0)
               for t in range(budget+1)]
    return six


def lattice_exclusions():
    """Exclude every nonlisted count up to the Oler cutoff on this lattice."""
    first, end = 140, oler_cutoff()
    widths = {n: list(possible_widths(n)) for n in range(first, end)}
    budget = max(b for choices in widths.values() for _, b in choices)
    savings = cap_upper_bounds(budget)
    excluded = {}
    for n, choices in widths.items():
        _, target = budget_bounds(n)
        # A collinear lattice configuration has perimeter at least 4(n-1).
        if 4*(n-1)*SCALE <= target:
            raise ArithmeticError("Collinear configurations require a separate check.")
        # A hull passing the collar test must occur among the listed widths;
        # other widths already fail p >= sqrt(3)*W. Within the list the
        # original axial perimeter is 2W and cuts can save at most savings[b].
        if all(2*w*SCALE-savings[b] > target for w, b in choices):
            excluded[n] = True
    expected = set(range(first, end))-{141}
    if set(excluded) != expected:
        raise ArithmeticError("The relaxed six-corner bounds left an unresolved count.")
    # Also bound the actual perimeter at 140, including widths above the
    # feasibility threshold, for an independently reproducible strict gap.
    candidate_lower = min(2*w*SCALE-savings[b] for w, b in widths[first])
    next_width = max(w for w, _ in widths[first])+1
    all_width_lower = min(candidate_lower, isqrt(3*next_width**2*SCALE**2),
                          4*(first-1)*SCALE)
    return budget, all_width_lower


def certificate():
    check_pi()
    best = witnesses()
    budget, lower = lattice_exclusions()
    limit_lo, limit_hi = budget_bounds(140)
    return {
        "triangular_lattice_counts": list(COUNTS),
        "first_uncovered_count": 140,
        "gap_140_scaled_lower": lower-limit_hi,
        "gap_140_scaled_upper": best[140][0]-limit_lo,
        "scale": SCALE,
        "largest_corner_site_budget": budget,
        "unrestricted_oler_exclusion_from": oler_cutoff(),
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
