"""Independent rational grid comparison for the clipped union in Theorem 027."""

from fractions import Fraction

from experiments.certify_three_passages import certificate, clipped_disk
from src.certification.arb_backend import arb, arb_precision


def test_clipped_domain_by_vertical_sections():
    # The upper half-height is the max of the unit disk and the clipped
    # satellite. All three square-root profiles are monotone on either
    # side of their own centers; the grid splits exactly at x=0 and x=1.
    with arb_precision(140):
        step = arb(1)/1024

        def profiles(x):
            def height(square):
                return square.sqrt() if square > 0 else arb(0)
            return (height(1-x*x), height(arb(9)/16-(x-1)**2), height(arb(9)/4-x*x))

        def envelope(unit, satellite, clip):
            return max(unit, min(satellite, clip))

        lower, upper = arb(0), arb(0)
        left = profiles(arb(-1))
        for i in range(-1024, 1536):
            right = profiles((i+1)*step)
            lower += 2*step*envelope(*map(min, left, right))
            upper += 2*step*envelope(*map(max, left, right))
            left = right
        area, _ = clipped_disk()
        assert lower < area < upper
        assert upper-lower < arb("0.013")


def test_directed_witness_and_residual_bounds():
    values = certificate()

    def endpoint(key, side):
        q = values[key][side]
        return Fraction(int(q["numerator"]), int(q["denominator"]))

    assert endpoint("clipped_disk_loss", "lower") > Fraction("0.9981")
    assert endpoint("finite_residual", "lower") > Fraction("0.1047")
    assert endpoint("148_budget", "upper") < Fraction("1.08163")
    assert endpoint("147_gap_upper", "upper") < Fraction("0.01374")
