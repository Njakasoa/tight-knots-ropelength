from fractions import Fraction

from experiments.certify_block_partitions import certificate as finite_certificate
from experiments.certify_nonuniform_correction import certificate as correction_certificate


def endpoint(record, side):
    point = record[side]
    return Fraction(int(point["numerator"]), int(point["denominator"]))


def test_all_twelve_shell_partitions():
    finite = finite_certificate()
    assert finite["partitions"] == 2048
    assert finite["unique_minimizing_block_sizes"] == [1] * 7 + [2, 3]
    assert finite["components"] == 794
    assert endpoint(finite["coefficient"], "upper") < Fraction("11.47385")
    assert endpoint(finite["other_coefficients_lower_bound"], "lower") > Fraction("11.48963")


def test_correction_intervals_are_separated():
    result = correction_certificate(radial=256, angular=128)
    assert endpoint(result["nonuniform"], "upper") < endpoint(result["best_uniform"], "lower")
