"""Independent checks for the all-count local-cluster certificate."""

from fractions import Fraction as F

from experiments.certify_cluster_localization import (
    BAD_PAIR,
    CLASS_SEPARATION,
    DIAMETER,
    PI_HI,
    REMOTE_SEPARATION,
    certificate,
    defect_squared,
    endpoint_margin,
    insertion_area_upper,
    insertion_gap_upper,
    oler_all_reps_margin,
    remote_oler_data,
    sqrt_lower,
    stadium_oler_upper,
    stadium_oler_coefficients,
)


def test_endpoint_windows_and_pair_defects():
    quarter = PI_HI / 4
    assert endpoint_margin(DIAMETER, quarter) > 0
    assert endpoint_margin(CLASS_SEPARATION, quarter) > 0
    assert 2 * DIAMETER < CLASS_SEPARATION
    assert endpoint_margin(BAD_PAIR, F(580, 1000)) > 0
    assert endpoint_margin(REMOTE_SEPARATION, F(206, 1000)) > 0
    assert endpoint_margin(REMOTE_SEPARATION, F(240, 1000)) > 0
    assert PI_HI / 4 - F(580, 1000) < F(206, 1000)
    assert F(580, 1000) + F(240, 1000) > PI_HI / 4
    # The squared defect is concave in d^2, so endpoint checks cover each
    # closed interval used by the localization argument.
    assert defect_squared(DIAMETER) > quarter * quarter


def test_oler_bounds_and_polynomial_margins():
    assert stadium_oler_upper() < 13
    stadium_a, stadium_b = stadium_oler_coefficients()
    assert stadium_a < 1
    assert stadium_b < F(165, 100)
    assert oler_all_reps_margin() == F(639, 250)
    remote = remote_oler_data()
    assert remote["a"] < F(921, 1000)
    assert remote["b"] < F(1583, 1000)
    assert remote["difference_at_11_96"] > 0
    assert remote["derivative_at_11_96"] > 0


def test_143_insertion_gap_and_complete_record():
    gap = insertion_gap_upper()
    assert gap < F(14, 2500)
    assert F("0.0055") < gap
    assert insertion_area_upper() < F(853, 1000)
    record = certificate()
    assert record["n_lower"] == 142
    assert record["lost_representatives_upper"] == 12
    assert F(record["bad_pair_budget_left_upper"]) < F(206, 1000)
    assert F(580, 1000) + F(240, 1000) > F(record["tube_threshold_upper"])
    assert F(record["budget_gap_143_upper"]) < F(68, 1000)
    assert F(record["uniform_budget_upper"]) < F(86, 100)
    assert F(record["uniform_shift_upper"]) < F(32, 25)
    assert record["insertion_gap_upper_decimal"] < 0.00560


def test_rational_sqrt_direction():
    lower = sqrt_lower(F(577))
    assert lower * lower <= 577
    assert F(299, 25) ** 2 < F(573, 4)
