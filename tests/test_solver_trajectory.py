import gzip
from fractions import Fraction

import numpy as np
import pytest

from experiments.certify_solver_trajectory import (
    GRID_BITS, TrajectoryCheck, c_hex, grid_cells, raw_trace_digest, read_frames, sha256,
)


def triangle():
    return np.array([[0., 0., 0.], [1., 0., 0.], [0., 1., 0.]])


def test_signed_enclosure_near_grid_planes():
    coords = [np.nextafter(-1., -2.), np.nextafter(1., 0.), np.nextafter(0., -1.)]
    q = grid_cells(np.array([[coords]]))[0, 0]
    for value, lower in zip(coords, q):
        exact = Fraction(float(value)) * 2**GRID_BITS
        assert int(lower) <= exact <= int(lower) + 1


def test_separated_oblique_triangles_across_all_frames():
    # These triangles have overlapping coordinate boxes and a separating diagonal.
    a = triangle()
    b = np.array([[.8, .8, 0.], [1.5, .6, 0.], [.6, 1.5, 0.]])
    frames = np.array([np.concatenate([a, b]) + .002*i for i in range(45)])
    stats = TrajectoryCheck(frames, (3, 3)).certify()
    assert stats["nonadjacent_edge_pairs_per_block"] == 9
    assert stats["adjacent_corners_per_block"] == 6
    assert stats["transitions"] == 44


def test_two_embedded_states_cross_between_frames():
    a = triangle()
    above = np.concatenate([a, a + [0., 0., 1.]])
    below = np.concatenate([a, a + [0., 0., -1.]])
    with pytest.raises(ValueError, match="uncertified"):
        TrajectoryCheck(np.array([above, below]), (3, 3)).certify()


def test_corner_fold_even_when_there_are_no_nonadjacent_edge_pairs():
    start = triangle()
    stop = start.copy()
    stop[2, 1] = -1.
    with pytest.raises(ValueError, match="uncertified"):
        TrajectoryCheck(np.array([start, stop]), (3,)).certify()


def test_hash_and_shape_are_checked(tmp_path):
    trace = tmp_path / "frames.npy.gz"
    with gzip.open(trace, "wb") as stream:
        np.save(stream, np.array([triangle(), triangle()]), allow_pickle=False)
    with pytest.raises(ValueError, match="hash mismatch"):
        read_frames(trace, "0" * 64)
    with pytest.raises(ValueError, match="shape"):
        read_frames(trace, sha256(trace.read_bytes()))


def test_reconstruction_of_labelled_c_hex_trace():
    assert c_hex(-0.0) == "-0x0p+0"
    assert c_hex(np.nextafter(0., 1.)) == "0x0.0000000000001p-1022"
    assert c_hex(4.25) == "0x1.1p+2"
    frames = np.zeros((602, 1, 3))
    frames[517, 0, 2] = 4.25
    data = "input -1\n0x0p+0 0x0p+0 0x0p+0\nautoscaled -1\n0x0p+0 0x0p+0 0x0p+0\n"
    for i in range(300):
        data += f"pre {i}\n0x0p+0 0x0p+0 0x0p+0\n"
        z = "0x1.1p+2" if i == 257 else "0x0p+0"
        data += f"post {i}\n0x0p+0 0x0p+0 {z}\n"
    data += "done 300\n"
    assert raw_trace_digest(frames) == sha256(data.encode("ascii"))
    frames[[516, 517]] = frames[[517, 516]]
    assert raw_trace_digest(frames) != sha256(data.encode("ascii"))
