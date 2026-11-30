"""Regression checks for the n=92 triangular-lattice obstruction."""

from math import gcd

from experiments.certify_lattice_92 import (
    TARGET, WITNESS, compare, cone_ceiling, corner_caps, lattice_certificate,
)
from src.certification.arb_backend import arb, arb_precision


def test_witness_by_pick_and_integer_radicals():
    edges = list(zip(WITNESS, WITNESS[1:] + WITNESS[:1]))
    twice_area = sum(x*v-y*u for (x, y), (u, v) in edges)
    boundary = sum(gcd(abs(u-x), abs(v-y)) for (x, y), (u, v) in edges)
    assert (twice_area, boundary) == (158, 24)
    assert (twice_area+boundary)//2+1 == 92
    assert compare(TARGET, ((1, 59),)) > 0
    assert compare(TARGET, ((1, 60),)) < 0


def test_two_edge_corner_counts_exclude_its_retained_chain():
    # (-3,0) -> (-1,1) -> (0,3).  The open removed part consists
    # of (0,0), (-1,0), (-2,0), (0,1), (0,2).
    caps = corner_caps(3, 10)
    cap = next(c for c in caps if (c.incoming, c.outgoing, c.removed) == (3, 3, 5))
    assert cap.saving == ((1, 12), (7, -4))


def test_exhaustive_lower_bound_and_cone_ceiling():
    assert lattice_certificate() == {
        "radical_coefficients": {1: 32, 3: 16}, "sites": 92,
        "candidate_hexagons": 127, "maximum_side": 12, "maximum_removed": 22,
    }
    with arb_precision(160):
        upper = cone_ceiling()
        assert upper < arb(2983)/50
        assert 32+16*arb(3).sqrt()-upper > arb(53)/1000
