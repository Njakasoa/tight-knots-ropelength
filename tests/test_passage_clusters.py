"""Check the directed rational comparisons against independent Arb bounds."""

from fractions import Fraction

from experiments.certify_passage_clusters import certificate
from src.certification.arb_backend import arb, arb_precision


def test_142_deficit_and_length_comparisons():
    result = certificate()
    with arb_precision(140):
        p = 44 + 18 * arb(3).sqrt()
        pi = arb.pi()
        excess = p**2 / (4 * pi) - 143 * pi
        margin = 2 * pi - arb(7) / 200 * p
        assert excess < arb("0.48979") and margin > arb("3.65")
        assert Fraction(result["excess_upper"]) < Fraction("0.48979")
        assert Fraction(result["length_margin_lower"]) > Fraction("3.65")


def test_pair_interval_and_oler_count():
    result = certificate()
    with arb_precision(140):
        for d in [arb(51) / 100, arb(193) / 100]:
            assert d * (1 - d**2 / 4).sqrt() > arb("0.49")
        sigma = arb(193) / 100
        a = 2 * arb.pi() / (arb(3).sqrt() * sigma**2)
        b = arb.pi() / sigma
        assert a < arb("0.975") and b < arb("1.63")
    assert Fraction(result["separation_squared_margin"]) > Fraction("0.003")
    assert Fraction(result["oler_difference_at_11"]) > 0
    assert Fraction(result["oler_derivative_at_11"]) > 0
