"""Exact regression checks for free-center collar witnesses."""

import csv
from itertools import combinations
from math import isqrt

import pytest

from experiments.certify_collar_counts import AXIAL_CUTS
from experiments.certify_collar_off_lattice import (
    DENOMINATOR, DIRECTORY, certificate, verify_points,
)
from src.certification.arb_backend import arb, arb_precision


def test_140_distances_and_supporting_edges():
    with (DIRECTORY/"140.csv").open(newline="", encoding="ascii") as stream:
        points = [tuple(map(int, row)) for row in csv.reader(stream)]
    assert len(set(points)) == 140
    assert len(list(combinations(points, 2))) == 9730
    assert min((x-u)**2+(y-v)**2 for (x, y), (u, v) in combinations(points, 2)) == 400046810
    # Enumerate supporting lines independently of the verifier's hull routine.
    lengths = []
    for (x, y), (u, v) in combinations(points, 2):
        dx, dy = u-x, v-y
        side = [dx*(b-y)-dy*(a-x) for a, b in points]
        if min(side) < 0 < max(side):
            continue
        on = [dx*(a-x)+dy*(b-y) for (a, b), s in zip(points, side) if s == 0]
        if max(on)-min(on) != dx*dx+dy*dy:
            continue
        lengths.append(dx*dx+dy*dy)
    assert len(lengths) == 22
    scale = 10**8
    raw_upper = sum(isqrt(e*scale**2)+(isqrt(e*scale**2)**2 != e*scale**2)
                    for e in lengths)
    assert (raw_upper+DENOMINATOR-1)//DENOMINATOR == 7454983386
    record, = certificate([140])
    assert record["perimeter_upper_scaled"] == 7454983386
    assert record["margin_lower_scaled"] == 5885787


def test_all_stored_witnesses_pass_and_overlaps_fail():
    records = certificate()
    assert {record["n"] for record in records} == {140}
    for record in records:
        assert record["minimum_squared_distance_numerator"] >= (2*DENOMINATOR)**2
        assert record["margin_lower_scaled"] > 0
    with pytest.raises(ValueError, match="overlaps"):
        verify_points(2, [(0, 0), (2*DENOMINATOR-1, 0)])


def test_exact_edge_insertion_at_139():
    polygon = AXIAL_CUTS[139]
    assert ((4, 2), (8, 0)) in zip(polygon, polygon[1:]+polygon[:1])
    with arb_precision(120):
        root = arb(3).sqrt()
        q = (2*root).sqrt()-1
        cost = 2+2*((2*root-1)**2+q*q).sqrt()-4*root
        baseline = sum(2*arb((u-x)**2+(u-x)*(v-y)+(v-y)**2).sqrt()
                       for (x, y), (u, v) in zip(polygon, polygon[1:]+polygon[:1]))
        assert (baseline-(50+14*root)).contains(0)
        assert baseline+cost < arb(74542)/1000 < 2*arb.pi()*arb(141).sqrt()
