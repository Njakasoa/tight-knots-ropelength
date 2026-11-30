"""Independent checks for the 142-site triangular-lattice certificate."""

from itertools import combinations

from experiments.certify_collar_counts import SCALE, cap_upper_bounds, polygon_sites
from experiments.certify_lattice_142 import (
    HEXAGON, TARGET, WITNESS, compare_bounds, cut_polygon,
    directed_gap, hexagon_capacity, lattice_certificate, lattice_points,
    projection_cutoff, width_lower_bound, witness_count_and_length,
)
from experiments.certify_visual_packing import norm_squared
from src.certification.arb_backend import arb, arb_precision


def test_exact_witness_and_six_cuts():
    assert witness_count_and_length() == (142, TARGET)
    assert polygon_sites(HEXAGON) == 154
    assert polygon_sites(WITNESS) == 142
    assert cut_polygon() == list(WITNESS)
    assert len(set(lattice_points(HEXAGON)) - set(lattice_points(WITNESS))) == 12


def test_all_10011_witness_pairs_have_separation():
    points = lattice_points(WITNESS)
    pairs = combinations(points, 2)
    checked = 0
    for first, second in pairs:
        checked += 1
        di, dj = first[0] - second[0], first[1] - second[1]
        assert norm_squared(di, dj) >= 1
    assert checked == 142 * 141 // 2 == 10011


def test_width_bounds_and_projection_are_above_the_witness():
    assert hexagon_capacity(38) == 140
    assert hexagon_capacity(39) == 147
    assert hexagon_capacity(40) == 154
    assert hexagon_capacity(42) == 169
    assert width_lower_bound(38) is None
    assert width_lower_bound(40) == (1, TARGET)
    assert width_lower_bound(42) == (12, ((1, 217), (3, 396)))
    for width in (39, 40, 41, 42, 43):
        assert compare_bounds(width_lower_bound(width), (1, TARGET)) >= 0
    assert compare_bounds(projection_cutoff(), (1, TARGET)) > 0


def test_existing_corner_dp_reproduces_the_finite_width_exclusion():
    """Use the independent rounded DP, not the certificate's radical formulas."""
    savings = cap_upper_bounds(34)
    with arb_precision(120):
        target = arb(44) + 18 * arb(3).sqrt()
        for width in (39, 40, 41, 42, 43):
            removed = hexagon_capacity(width) - 142
            dp_lower = arb(2 * width * SCALE - savings[removed]) / SCALE
            # The DP rounds each edge in the saving upward, so allow its
            # explicit 1e-6 directed-rounding margin at W=39,40.
            assert dp_lower > target - arb("1e-6")


def test_directed_collar_gap_and_cli_certificate():
    lower, upper = directed_gap()
    assert "0.040946335" in lower
    assert "0.040946335" in upper
    record = lattice_certificate()
    assert record["sites"] == 142
    assert record["hexagon_sites"] == 154
    assert record["removed_sites"] == 12
    assert record["radical_coefficients"] == {1: 44, 3: 18}
