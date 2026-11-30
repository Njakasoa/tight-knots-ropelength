from fractions import Fraction

from experiments.certify_bounded_packing import certificate


def test_uniform_error_and_curvature_margin():
    result = certificate()
    assert result["count_linear_coefficient"] == 912914
    assert result["collar_width"] == 208
    lower = Fraction(result["energy_lower_over_pi"])
    upper = Fraction(result["energy_upper_over_pi"])
    assert upper == Fraction(41, 75)
    assert lower-upper > Fraction(1, 1000)
    assert result["lower_additive_error_less_than"] == 20_000_000
