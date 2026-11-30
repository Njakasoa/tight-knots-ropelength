"""Check the Fourier increment identity and the 151-site comparator independently."""

from fractions import Fraction

from experiments.certify_fourier_phases import certificate
from src.certification.arb_backend import arb, arb_precision


def test_increment_identity_against_fourier_modes():
    with arb_precision(140):
        pi = arb.pi()
        limit = 320
        for x in (arb("0.06"), arb("0.31"), arb("0.62"), pi/2):
            partial = arb(0)
            for k in range(2, limit+1):
                # The modes k and 1-k have the same weight k(k-1).
                partial += (4-2*(k*x).cos()-2*((1-k)*x).cos())/(k*(k-1))
            exact = 2*(1-x.cos())+2*(pi-x)*x.sin()
            assert partial < exact < partial+arb(8)/limit
            assert exact < 2*pi*x-x*x


def test_phase_ranges_and_planar_witness():
    result = certificate()
    assert len(result["phase_bounds"]) == 15
    row = result["phase_bounds"]["12160000 0.315 1.55"]
    for arc, cap in zip(row, (Fraction("0.153"), Fraction("0.554"))):
        q = arc["upper"]
        assert Fraction(int(q["numerator"]), int(q["denominator"])) < cap
    budget = result["151_budget"]["upper"]
    assert Fraction(int(budget["numerator"]), int(budget["denominator"])) < Fraction("1.29428")
