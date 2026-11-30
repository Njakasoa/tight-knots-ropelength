"""Replay the two sides of the separation and the quantitative smoothing step."""

import json
from fractions import Fraction
from pathlib import Path

from experiments.certify_circular_obstruction import circular_lower_bound, local_bound
from experiments.certify_stadium import certificate
from src.certification.arb_backend import arb


def endpoint(record, side):
    point = record[side]
    return Fraction(int(point["numerator"]), int(point["denominator"]))


def test_stadium_and_fixed_smooth_witness():
    fresh = certificate()
    path = Path(__file__).resolve().parents[1] / "results/stadium_006.json"
    archived = json.loads(path.read_text(encoding="utf-8"))
    epsilon = Fraction(1, 10**8)
    for run in (archived, fresh):
        assert endpoint(run["sheet_distance_squared_lower_bound"], "lower") > (
            2 * Fraction(849, 1000) + 2 * epsilon
        )**2
        assert endpoint(run["integral"], "lower") > Fraction(48, 100)
        coefficient = endpoint(run["coefficient"], "upper")
        assert Fraction("10.26485") < endpoint(run["coefficient"], "lower") <= coefficient
        assert coefficient < Fraction("10.26817")
        assert (coefficient * (1 + 3 * epsilon))**2 < (
            Fraction("10.26820")**2 * (1 - 128 * epsilon)**3
        )


def test_circular_obstruction_and_interpolation_direction():
    # The two supports cross at v=1/3. At slope two the optimum is there.
    lines = [(Fraction(1), Fraction(0)), (Fraction(4), Fraction(1))]
    assert local_bound(lines, Fraction(1), Fraction(2)) == Fraction(1, 3)
    assert circular_lower_bound() > arb(1031) / 100
