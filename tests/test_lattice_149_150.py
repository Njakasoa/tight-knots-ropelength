"""Focused arithmetic checks for the 149- and 150-site lattice hulls."""

from fractions import Fraction

from experiments.certify_collar_counts import SCALE
from experiments.certify_lattice_142 import hexagon_capacity
from experiments.certify_lattice_149_150 import (
    TARGETS, WITNESSES, directed_gap, free_center_witness, lattice_certificate,
    symbolic_bound, witness_count_and_length,
)


def test_exact_witness_counts_and_radical_perimeters():
    assert witness_count_and_length(149) == (149, TARGETS[149])
    assert witness_count_and_length(150) == (150, TARGETS[150])
    assert len(WITNESSES[149]) == 12
    assert len(WITNESSES[150]) == 13


def test_width_cutoffs_and_symbolic_roots():
    assert hexagon_capacity(39) == 147
    assert hexagon_capacity(45) == 192
    assert symbolic_bound(149, 41) == TARGETS[149]
    assert symbolic_bound(150, 42) == TARGETS[150]


def test_rounded_corner_bounds_leave_only_the_two_roots():
    record = lattice_certificate()
    for n, root_width in ((149, "41"), (150, "42")):
        bounds = record["witnesses"][str(n)]["width_bounds"]
        assert bounds[root_width]["analytic_bound"]
        assert all(bounds[str(w)]["analytic_bound"] == (str(w) == root_width)
                   for w in range(40, 45))
        assert all(bounds[str(w)]["scaled_lower"] < 2*w*SCALE
                   for w in range(40, 45))


def test_directed_comparison_gaps():
    for n, lo, hi in ((149, "0.118260", "0.118261"), (150, "0.082232", "0.082233")):
        record = directed_gap(n)
        for side in ("lower", "upper"):
            q = record[side]
            assert Fraction(lo) < Fraction(int(q["numerator"]), int(q["denominator"])) < Fraction(hi)


def test_free_centers_improve_the_exact_lattice_minimum():
    result = free_center_witness()
    assert result["pairs"] == 11175 and result["hull_vertices"] == 25
    assert result["min_squared_numerator"] == 40000514112
    assert Fraction(result["perimeter_upper_numerator"], result["perimeter_denominator"]) < Fraction("77.39104")
