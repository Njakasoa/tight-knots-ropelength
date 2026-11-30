"""Regression checks for the finite multiplicity mesh."""

from fractions import Fraction

from experiments.certify_whitney_packing import certificate, classify, mesh_certificate, supports


def test_closed_intersections_and_euclidean_distance_threshold():
    rectangle = ((0, 0), (20, 0), (20, 20), (0, 20))
    args = (0, 0, 20, 20), supports(rectangle)
    assert classify((20, 20, 2), *args) == (True, False)  # a single point
    assert classify((20, 8, 2), *args) == (True, False)   # a whole edge
    assert classify((21, 20, 2), *args) == (False, False)
    assert classify((4, 4, 2), *args) == (True, False)    # equality refines
    assert classify((5, 5, 2), *args) == (True, True)

    diamond = ((6, 0), (0, 8), (-6, 0), (0, -8))
    assert classify((5, 6, 2), (-6, -8, 6, 8), supports(diamond)) == (False, False)


def test_area_incidence_and_hanging_nodes_on_two_orientations():
    run = certificate()
    assert run["coefficients"]["edge_error_per_level"] == 3360
    assert run["coefficients"]["face_error"] == 13760
    assert [(row["multiplicity_at_least"], Fraction(row["length_over_sqrt_n_exceeds"]))
            for row in run["finite_bounds"]] == [
                (10**16, Fraction("6.57")), (10**20, Fraction("6.5974")),
                (10**24, Fraction("6.59781"))]
    assert all(Fraction(row["normalized_upper"]) < 1 for row in run["finite_bounds"])
    # The aligned polygon's outer layer has width 1/2 on all four sides.
    assert Fraction(run["rectangle"]["area_excess"]) == Fraction(176, 2) + 1
    assert run["diamond"]["exposed_edges"] == 288
    for name in ("rectangle", "diamond"):
        assert run[name]["hanging_sides"] > 0
        assert len(run[name]["squares_by_side_in_ticks"]) >= 3


def test_thin_polygon_with_no_deep_squares():
    strip = ((-120, -1), (120, -1), (120, 1), (-120, 1))
    result = mesh_certificate(strip)
    assert set(result["squares_by_side_in_ticks"]) == {2}
    assert result["hanging_sides"] == 0
