"""Verify the reflected disk example for a chosen meridional degree."""

import argparse
from itertools import combinations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.certification.arb_backend import arb, arb_precision


def disk_centers(degree):
    """Grid units are 9/5 of the original disk radius."""
    if degree < 1:
        raise ValueError("Degree must be positive.")
    branches = degree // 2
    centers = [(x, 0) for x in range(2 * branches + 1)]
    teeth = [(x, y) for x in range(1, 2 * branches, 2) for y in (-1, 1)]
    if degree % 2 == 0:
        teeth.pop()
    return centers + teeth


def orientation(center):
    return tuple(-1 if coordinate % 2 else 1 for coordinate in center)


def disk_certificate(degree):
    centers = disk_centers(degree)
    signs = {p: orientation(p) for p in centers}
    adjacency = {p: set() for p in centers}
    positives = sum(a * b == 1 for a, b in signs.values())
    for p, q in combinations(centers, 2):
        delta = (q[0] - p[0], q[1] - p[1])
        # Distances squared in units of 1/25. Two unit disks overlap below 100.
        distance_squared = 81 * sum(d * d for d in delta)
        if distance_squared >= 100:
            continue
        adjacency[p].add(q)
        adjacency[q].add(p)
        # On the bisector the two maps must agree at the midpoint and
        # have the same derivative along its tangent. Use twice the midpoint.
        for axis in range(2):
            if signs[p][axis] * delta[axis] != -signs[q][axis] * delta[axis]:
                raise ArithmeticError("Seam midpoint moved under reflection.")
            if delta[axis] == 0 and signs[p][axis] != signs[q][axis]:
                raise ArithmeticError("Maps differ along the common chord.")
    seen = set()
    pending = [centers[0]]
    while pending:
        p = pending.pop()
        if p not in seen:
            seen.add(p)
            pending.extend(adjacency[p] - seen)
    edges = sum(map(len, adjacency.values())) // 2
    if len(seen) != len(centers) or edges != len(centers) - 1:
        raise ArithmeticError("The overlap graph is not a tree.")
    negatives = len(centers) - positives
    if positives - negatives != degree:
        raise ArithmeticError("The local degrees do not sum to the requested degree.")
    return {"degree": degree, "disks": len(centers), "seams": edges,
            "positive_cells": positives, "negative_cells": negatives}


def enlarged_cut_certificate():
    """Scale the patch by 11/10 and keep the target radius equal to one."""
    with arb_precision(160):
        scale = arb(11) / 10
        half_chord = arb(19).sqrt() / 10
        old_angle = 2 * half_chord.asin()
        new_angle = 2 * (scale * half_chord).asin()
        for neighbors in range(5):
            exposed = scale * (2 * arb.pi() - neighbors * old_angle)
            single = exposed + neighbors * new_angle
            if not single < arb("6.944"):
                raise ArithmeticError("The single-cell cut bound failed.")
        if not 2 * arb("6.944") - 2 * new_angle < arb("11.89") < 4 * arb.pi():
            raise ArithmeticError("The adjacent-pair cut cannot exclude equal signs.")
        if not scale * arb(9) / 5 < 2 < scale * arb(9) / 5 * arb(2).sqrt():
            raise ArithmeticError("Candidate-center conflicts have changed.")
    return {"single_cut_upper": "6.944", "adjacent_pair_cut_upper": "11.89"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("degree", nargs="?", type=int, default=142)
    record = disk_certificate(parser.parse_args().degree)
    record.update(enlarged_cut_certificate())
    print(json.dumps(record, indent=2))
