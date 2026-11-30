"""Regression tests for the five refined endpoint-tangent certificates."""

from fractions import Fraction

from experiments.certify_sharp_tangent import (
    COUNTS,
    WITNESSES,
    certificate,
    check_witness,
    refined_gain,
)
from experiments.certify_tangent_packing import number
from src.certification.arb_backend import arb, arb_precision


def test_explicit_lattice_witnesses():
    assert COUNTS == (89, 91, 94, 95, 102)
    expected = {
        89: Fraction(5861201073, 100000000),
        91: Fraction(593205081, 10000000),
        94: Fraction(3012435567, 50000000),
        95: Fraction(6061201073, 100000000),
        102: Fraction(1569615243, 25000000),
    }
    for count in COUNTS:
        assert check_witness(count) == expected[count]
        assert len(WITNESSES[count][0]) >= 6


def test_refined_gain_is_positive_in_an_active_cell():
    with arb_precision(100):
        left = number(Fraction(193, 10))
        right = left
        gain = refined_gain(arb(10), arb(10), left, right)
        assert gain > 0


def test_all_refined_certificates():
    result = certificate()
    assert result["counts"] == list(COUNTS)
    assert {
        count: result["witnesses"][count]["finite_radius_intervals"]
        for count in COUNTS
    } == {89: 100, 91: 296, 94: 121, 95: 566, 102: 198}


def test_packing_hull_exceeds_the_cone_budget_at_424():
    with arb_precision(160):
        pi = arb.pi()
        root = arb(424).sqrt()
        c = pi * arb(3).sqrt()
        hull_lower = (3*pi**2 + 8*c*423).sqrt() - c
        budget_upper = 2*pi*root + pi/4 + 4*(1/root).asin()
        assert hull_lower - budget_upper > arb(1)/160
