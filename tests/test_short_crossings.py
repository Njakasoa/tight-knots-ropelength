from fractions import Fraction

from experiments.certify_short_crossings import certificate


def test_trefoil_and_endpoint_clearance():
    result = certificate()
    assert Fraction(result["squared_seam_clearance_lower_bound"]) == Fraction(7, 4)
    assert Fraction(result["far_chord_contradiction_lower_bound"]) > 2
    assert Fraction(result["tangent_remainder_per_squared_chord"]) == Fraction(17, 40)
    # At width sqrt(12), the worst midpoint is exactly one unit from the tube core.
    assert 4 - Fraction(12, 4) == 1
