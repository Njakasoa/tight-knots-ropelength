"""Propose rational collar witnesses by sequential linear optimization.

Pass a Packomania cciN.txt with columns index, x, y, radius. The objective is
the perimeter of the center hull; the circular container is discarded.
The exact verifier is independent of NumPy, SciPy and the source data.
"""

import argparse
import csv
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.spatial import ConvexHull, cKDTree
from scipy.spatial.distance import pdist

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments.certify_collar_off_lattice import DENOMINATOR, verify_points


def perimeter_gradient(points):
    boundary = ConvexHull(points).vertices
    edges = points[boundary]-points[np.roll(boundary, 1)]
    lengths = np.linalg.norm(edges, axis=1)
    unit = edges/lengths[:, None]
    gradient = np.zeros_like(points)
    gradient[boundary] = unit-np.roll(unit, -1, axis=0)
    return lengths.sum(), gradient


def improve(points, step, iterations):
    """Use supporting half-planes of the forbidden relative-displacement disks."""
    best = points.copy()
    best_length = perimeter_gradient(best)[0]*2/pdist(best).min()
    for _ in range(iterations):
        old, gradient = perimeter_gradient(points)
        pairs = np.array(sorted(cKDTree(points).query_pairs(2+3*step)))
        i, j = pairs.T
        directions = points[i]-points[j]
        lengths = np.linalg.norm(directions, axis=1)
        unit = directions/lengths[:, None]
        rows = np.repeat(np.arange(len(pairs)), 4)
        columns = np.column_stack((2*i, 2*i+1, 2*j, 2*j+1))
        entries = np.column_stack((-unit, unit))
        matrix = coo_matrix((entries.ravel(), (rows, columns.ravel())),
                            shape=(len(pairs), 2*len(points))).tocsr()
        result = linprog(gradient.ravel(), A_ub=matrix, b_ub=lengths-2,
                         bounds=(-step, step), method="highs")
        if not result.success or (result.fun > -1e-8 and lengths.min() >= 2-1e-7):
            break
        move = result.x.reshape(points.shape)
        if lengths.min() < 2-1e-8:
            points = points+move
        else:
            for halving in range(16):
                trial = points+move/2**halving
                if perimeter_gradient(trial)[0] < old-1e-11:
                    points = trial
                    break
            else:
                break
        normalized = perimeter_gradient(points)[0]*2/pdist(points).min()
        if normalized < best_length:
            best_length, best = normalized, points.copy()
    return best*2/pdist(best).min(), best_length


def rational_points(points):
    # In denominator-D coordinates a nearest-integer displacement changes a
    # pair distance by at most sqrt(2); leave two units of rounding allowance.
    integers = np.rint(points*((2*DENOMINATOR+2)/pdist(points).min()))
    return sorted(tuple(map(int, row)) for row in integers)


def search(points, steps=(.16, .08, .035, .015), iterations=100):
    points = np.asarray(points, dtype=float)
    points = points*(2/pdist(points).min())
    for step in steps:
        points, best_length = improve(points, step, iterations)
        candidate = rational_points(points)
        try:
            record = verify_points(len(candidate), candidate)
        except ValueError:
            continue
        return candidate, record
    return None, {"best_numerical_perimeter": best_length}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--iterations", type=int, default=100)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    centers = np.loadtxt(args.source, usecols=(1, 2), ndmin=2)
    accepted, result = search(centers, iterations=args.iterations)
    print(result)
    if accepted is not None and args.output:
        if args.output.stem != str(len(centers)):
            parser.error("Use the number of centers as the output filename stem.")
        with args.output.open("x", newline="", encoding="ascii") as stream:
            csv.writer(stream, lineterminator="\n").writerows(accepted)
