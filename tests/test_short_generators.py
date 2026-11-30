"""Independent checks for the short-generator area certificate."""

from fractions import Fraction

from experiments.certify_short_generators import (
    N_CELLS,
    certificate,
    RECTANGLE_CELLS,
    rectangular_sector_interval,
    short_area_interval,
    stability_margins,
)


def endpoint(record, side):
    value = record[side]
    return Fraction(int(value["numerator"]), int(value["denominator"]))


def test_additive_stability_exceeds_unused_budget_at_143():
    values = stability_margins()
    assert endpoint(values["uniform"], "lower") > Fraction(1, 16)
    assert endpoint(values["at_143"], "lower") > Fraction(7, 80)
    assert Fraction(7, 80) > Fraction("0.853") - Fraction("3.14159") / 4


def test_short_generators_have_positive_forced_area_margin():
    record = short_area_interval(N_CELLS)
    assert record["n"] == 142
    assert record["cells"] == N_CELLS
    assert endpoint(record["short_area_lower"], "lower") > Fraction("0.63732")
    assert endpoint(record["short_area_upper"], "upper") < Fraction("0.63799")


def test_directed_interval_is_narrow_and_above_point_six():
    record = certificate(2048)
    lower = endpoint(record["short_area_lower"], "lower")
    upper = endpoint(record["short_area_upper"], "upper")
    assert lower > Fraction("0.60")
    assert upper > lower
    assert upper - lower < Fraction("0.01")


def test_explicit_reflected_rectangular_sectors_have_strict_margins():
    record = rectangular_sector_interval(RECTANGLE_CELLS)
    assert record["cells"] == RECTANGLE_CELLS
    assert record["two_reflected_sectors"]
    assert endpoint(record["strict_radius_margin"], "lower") > Fraction("0.03")
    assert endpoint(record["rectangle_area_lower"], "lower") > Fraction("0.60")
