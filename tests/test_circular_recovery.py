"""Check the feasible upper witness, archived dual endpoints and finite estimates."""

import json
from fractions import Fraction
from pathlib import Path

from experiments.certify_circular_recovery import certificate
from experiments.certify_stadium_finite import certificate as finite_bounds


def endpoint(record, side):
    point = record[side]
    return Fraction(int(point["numerator"]), int(point["denominator"]))


def test_circular_witness_and_dual_endpoints():
    archive = Path(__file__).resolve().parents[1] / "results" / "circular_007.json"
    data = json.loads(archive.read_text(encoding="utf-8"))
    lower = endpoint(data["circular_lower"]["coefficient_lower"], "lower")
    assert Fraction("10.346") < lower
    for run in (data["circular_upper"], certificate()):
        assert 0 < endpoint(run["mass"], "lower")
        upper = endpoint(run["coefficient_upper"], "upper")
        assert lower < upper < Fraction("10.411")
        assert upper < lower * Fraction("1.0063")


def test_stadium_finite_all_count_thresholds():
    expected = [(2 * 10**18, Fraction("10.30")), (2 * 10**20, Fraction("10.28"))]
    rows = finite_bounds()
    assert [(r["minimum_components"], Fraction(r["target"])) for r in rows] == expected
    for row, (_, target) in zip(rows, expected):
        assert Fraction(row["ratio_fourth_power_upper"]) < target**4
