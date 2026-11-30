from fractions import Fraction

from experiments.certify_eventual_packing import (
    MAX_LOST_PER_BLOCK,
    MAX_MARKED_BLOCKS,
    THRESHOLD,
    certificate,
    insertion_fits,
)


def test_fixed_and_per_repair_margins():
    record = certificate()
    assert Fraction(record["saving_per_mark_lower"]) > Fraction(2, 10**6)
    assert Fraction(record["saving_in_reversal_block_lower"]) > Fraction(1, 50)
    assert Fraction(record["boundary_perimeter_loss_upper"]) < Fraction(1, 100)
    assert record["threshold_margin_verified"]


def test_worst_case_packing_budget_and_lower_limit():
    assert insertion_fits(THRESHOLD, MAX_MARKED_BLOCKS)
    assert insertion_fits(THRESHOLD, 1)
    assert not insertion_fits(MAX_LOST_PER_BLOCK, 1)
    assert not insertion_fits(10**190, 1)
