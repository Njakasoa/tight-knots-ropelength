import numpy as np
import pytest

from experiments.certify_trajectory_tubes import TubeCheck, norm_upper


def rings(separations):
    theta = 2 * np.pi * np.arange(48) / 48
    ring = 5 * np.column_stack([np.cos(theta), .8 * np.sin(theta), -.6 * np.sin(theta)])
    normal = np.array([0., .6, .8])
    return np.array([np.concatenate([ring, ring + gap * normal]) for gap in separations])


def test_oblique_gap_for_moving_two_component_tubes():
    path = rings([1., .95, .96])
    stats = TubeCheck(path, (48, 48)).certify()
    assert stats["transitions"] == 2
    assert stats["nonadjacent_edge_pairs_per_block"] == 48 * 48 + 2 * (48 * 47 // 2 - 48 * 4)
    assert stats["adjacent_corners_per_block"] == 96


def test_just_below_carrier_threshold_is_rejected():
    with pytest.raises(ValueError, match="uncertified"):
        TubeCheck(rings([1., .93749]), (48, 48)).certify()


def test_two_thick_end_states_can_intersect_between_frames():
    with pytest.raises(ValueError, match="uncertified"):
        TubeCheck(rings([1.25, -1.25]), (48, 48)).certify()


def test_collapsing_edge_between_states_is_rejected():
    start = rings([1.25])[0, :48]
    with pytest.raises(ValueError, match="uncertified"):
        TubeCheck(np.array([start, -start]), (48,)).certify()


def test_integer_norm_bounds_at_largest_supported_edge_size():
    vectors = np.array([[0, 0, 0], [2**27+3, 2**27, 2**27-1], [4096, 1, 0]], dtype=np.int64)
    roots = norm_upper(vectors)
    for vector, root in zip(vectors, roots, strict=True):
        square = sum(int(x)**2 for x in vector)
        assert int(root)**2 >= square
        assert root == 0 or (int(root)-1)**2 < square
