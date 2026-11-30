"""Independent checks for the lattice cuts, insertion and degree estimate."""

from fractions import Fraction

from experiments.certify_144_clusters import certificate
from experiments.certify_collar_counts import polygon_sites
from src.certification.arb_backend import arb, arb_precision


def endpoint(record, side):
    value = record[side]
    return Fraction(int(value["numerator"]), int(value["denominator"]))


def test_144_witness_count_and_area_budget():
    result = certificate()
    assert polygon_sites(result["144_hull"]) == 144
    assert result["lattice_pairs"] == 10296
    assert Fraction("0.64135") < endpoint(result["144_excess"], "lower")
    assert endpoint(result["144_excess"], "upper") < Fraction("0.64136")


def test_143_insertion_contacts_and_length():
    result = certificate()
    assert set(result["143_contacts"]) == {(2, 5, -1), (1, 7, 1)}
    assert endpoint(result["143_perimeter_upper"], "upper") < Fraction("75.46924")
    assert Fraction("0.00559") < endpoint(result["143_uncoupled_gap"], "lower")
    assert endpoint(result["143_uncoupled_gap"], "upper") < Fraction("0.00560")
    assert endpoint(result["145_gap_upper"], "upper") < Fraction("0.0150")
    assert polygon_sites(result["146_hull"]) == 146
    assert endpoint(result["146_excess"], "upper") < Fraction("0.839")


def test_radial_integral_in_the_signed_degree_estimate():
    # Independently enclose the original integral on sample radius intervals,
    # using the monotonic directions of its two nonnegative factors.
    with arb_precision(150):
        for m, M in [(arb(1)/8, arb(1)), (arb(2)/5, arb(3)/4)]:
            step = (M-m)/256
            lower, upper = arb(0), arb(0)
            for i in range(256):
                a, b = m+i*step, m+(i+1)*step
                # The vanishing factors at the exact endpoints have value zero.
                left = arb(0) if i == 0 else (1-(m/a)**2).sqrt()
                right = arb(0) if i == 255 else (M**2-b**2).sqrt()
                lower += step * left * right
                upper += step * (M**2-a**2).sqrt() * (1-(m/b)**2).sqrt()
            predicted = arb.pi()*(M-m)**2/4
            assert lower < predicted < upper
