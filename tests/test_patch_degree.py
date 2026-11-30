from fractions import Fraction
from itertools import combinations

from experiments.certify_patch_degree import (
    disk_centers, disk_certificate, enlarged_cut_certificate,
)


def test_positive_centers_give_a_packing_and_recover_the_degree():
    for degree in (1, 2, 3, 8, 141, 142, 143):
        record = disk_certificate(degree)
        positive = [p for p in disk_centers(degree) if sum(p) % 2 == 0]
        for p, q in combinations(positive, 2):
            norm = (p[0] - q[0])**2 + (p[1] - q[1])**2
            assert Fraction(81, 25) * norm >= 4
        assert len(positive) >= degree
        assert 2 * len(positive) - record["disks"] == degree
    assert disk_certificate(142) == {
        "degree": 142, "disks": 284, "seams": 283,
        "positive_cells": 213, "negative_cells": 71,
    }


def test_cut_slack_is_uniform_through_valence_four():
    assert enlarged_cut_certificate()["adjacent_pair_cut_upper"] == "11.89"
    # Independent coarse angle bounds from sin x between x-x^3/6 and
    # x-x^3/6+x^5/120 for the positive arguments below.
    original_half_chord_squared = Fraction(19, 100)
    enlarged_half_chord_squared = Fraction(121, 100) * original_half_chord_squared
    for lower, upper, chord_squared in [
        (Fraction(45, 100), Fraction(452, 1000), original_half_chord_squared),
        (Fraction(499, 1000), Fraction(502, 1000), enlarged_half_chord_squared),
    ]:
        assert (lower - lower**3 / 6 + lower**5 / 120)**2 < chord_squared
        assert (upper - upper**3 / 6)**2 > chord_squared
    single = Fraction(11, 10) * 2 * Fraction(22, 7) + 4 * (
        2 * Fraction(502, 1000) - Fraction(11, 10) * 2 * Fraction(45, 100)
    )
    assert 2 * single - 4 * Fraction(499, 1000) < 4 * Fraction(314, 100)
