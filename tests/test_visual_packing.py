"""Replay the radius certificate and check the weighted integral independently."""

from fractions import Fraction
from math import gcd

from experiments.certify_visual_packing import (
    COUNTS, certificate, integral_lower, norm_squared, semicircle_bins,
)
from src.certification.arb_backend import arb, arb_precision


def test_semicircle_weights_moment_and_convex_refinement():
    with arb_precision(100):
        cells = semicircle_bins(12)
        total_mass = sum(weight for weight, _ in cells)
        first_moment = sum(weight*mean for weight, mean in cells)
        assert total_mass.overlaps(arb.pi()/8)
        assert first_moment.overlaps(arb.pi()/16)
        r = Fraction(9)
        coarse = integral_lower(r, semicircle_bins(1))
        fine = integral_lower(r, cells)
        assert coarse < fine < 14


def test_all_certified_counts_and_lattice_witnesses():
    result = certificate()
    assert result["counts"] == list(range(1, 76)) + [79, 85] == list(COUNTS)
    for n, record in result["witnesses"].items():
        polygon = record["lattice_hull"]
        assert record["finite_radius_intervals"] >= 1
        # Independently recount the lattice sites via Pick's theorem.
        edges = list(zip(polygon, polygon[1:] + polygon[:1]))
        area2 = sum(a*d-c*b for (a, b), (c, d) in edges)
        boundary = sum(gcd(abs(a-c), abs(b-d)) for (a, b), (c, d) in edges)
        assert 1 + (area2+boundary)//2 >= n
        assert all(norm_squared(a-c, b-d) >= 1 for (a, b), (c, d) in edges if n > 1)
