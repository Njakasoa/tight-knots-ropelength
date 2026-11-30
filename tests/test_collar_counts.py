"""Check the independent lattice and continuous cutoffs of the collar test."""

from collections import Counter
from functools import lru_cache
from itertools import product

from experiments.certify_collar_counts import (
    AXIAL_CUTS, SCALE, budget_bounds, cap_upper_bounds, certificate, check_pi,
    oler_cutoff, witnesses,
)
from src.certification.arb_backend import arb, arb_precision


@lru_cache(maxsize=1)
def proposed():
    return witnesses()


def direct_sites(polygon):
    """Independent containment count, including sites on the supporting lines."""
    edges = list(zip(polygon, polygon[1:]+polygon[:1]))
    xs, ys = zip(*polygon)
    return sum(all((u-x)*(j-y) >= (v-y)*(i-x) for (x, y), (u, v) in edges)
               for i, j in product(range(min(xs), max(xs)+1),
                                   range(min(ys), max(ys)+1)))


def squared_lattice_steps(polygon):
    return Counter((x-u)**2+(x-u)*(y-v)+(y-v)**2
                   for (x, y), (u, v) in zip(polygon, polygon[1:]+polygon[:1]))


def test_witness_92_and_four_supplementary_hulls():
    _, hull92 = proposed()[92]
    assert direct_sites(hull92) == 92
    assert squared_lattice_steps(hull92) == {3: 4, 4: 4, 12: 2, 16: 2}
    with arb_precision(120):
        margin = 2*arb.pi()*arb(93).sqrt()-(32+16*arb(3).sqrt())
        assert arb(88003)/100000 < margin < arb(88004)/100000
    for n, polygon in AXIAL_CUTS.items():
        assert direct_sites(polygon) == n


def test_first_lattice_failure_and_recovery():
    _, h140 = proposed()[140]
    _, h141 = proposed()[141]
    assert direct_sites(h140) == 140
    assert direct_sites(h141) == 141
    assert squared_lattice_steps(h140) == {3: 5, 25: 3, 16: 2, 9: 1, 7: 1}
    assert squared_lattice_steps(h141) == {3: 6, 16: 3, 25: 3}
    with arb_precision(120):
        gap = 52+10*arb(3).sqrt()+2*arb(7).sqrt()-2*arb.pi()*arb(141).sqrt()
        assert arb(33189)/10**7 < gap < arb(33190)/10**7
        assert 54+12*arb(3).sqrt() < 2*arb.pi()*arb(142).sqrt()
    record = certificate()
    assert record["triangular_lattice_counts"] == [*range(1, 140), 141]
    assert record["first_uncovered_count"] == 140
    assert record["largest_corner_site_budget"] == 64
    assert 331890 < record["gap_140_scaled_lower"] <= record["gap_140_scaled_upper"] < 331901
    assert record["unrestricted_oler_exclusion_from"] == 326


def test_directed_budget_cutoff_and_small_cap_bounds():
    check_pi()
    assert oler_cutoff() == 326
    with arb_precision(120):
        for n in (92, 140, 325, 326):
            lo, hi = budget_bounds(n)
            assert lo < SCALE*2*arb.pi()*arb(n+1).sqrt() < hi
        for n in (325, 326):
            p = 2*arb.pi()*arb(n+1).sqrt()
            deficit = n-1-p/4-p*p/(8*arb.pi()*arb(3).sqrt())
            assert (deficit > 0) == (n == 326)
    # With six deleted sites, opening six corners by one primitive (1,1)
    # step each attains the upper-rounded unit saving at every budget 0..6.
    small = cap_upper_bounds(6)
    assert small == [k*small[1] for k in range(7)]
