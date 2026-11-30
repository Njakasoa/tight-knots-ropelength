"""Regression checks for the endpoint tangent clearance and the exact finite comparisons."""

from math import gcd, isqrt

from experiments.certify_tangent_packing import COUNTS, certificate, gain, angular_cutoffs
from experiments.certify_visual_packing import SCALE, norm_squared, packing_witnesses, semicircle_bins
from src.certification.arb_backend import arb, arb_precision


def test_original_76_site_witness_exceeds_the_old_visibility_budget():
    _, polygon = packing_witnesses((76,))[76]
    edges = zip(polygon, polygon[1:] + polygon[:1])
    lower_ticks = sum(isqrt(4*SCALE**2*norm_squared(a-c, b-d)) for (a, b), (c, d) in edges)
    assert 100*lower_ticks > 5385*SCALE
    with arb_precision(110):
        pi = arb.pi()
        cells = semicircle_bins(32)
        edges = [(1-(pi*i/32).cos())/2 for i in range(33)]
        # At R=18 the convex g_R lies below its secant on each angular cell.
        radii = [2+16*u for u in edges]
        values = [(1+16/r+36/r**2).sqrt() for r in radii]
        integral = arb(0)
        for i, (mass, mean) in enumerate(cells):
            lo, hi = edges[i:i+2]
            integral += mass*((hi-mean)*values[i]+(mean-lo)*values[i+1])/(hi-lo)
        hull_budget = 2*pi+2*pi*76/18+2*16**2*integral/18
        assert hull_budget < arb(5382)/100


def test_tangent_clearance_on_the_unit_bending_circle():
    with arb_precision(100):
        for n in range(11):
            w = arb(n)/10
            d = (3+w*w).sqrt()-w
            # The endpoint tangent is horizontal and the circle bends away
            # from the radial segment. The displaced point is on its unit tube.
            squared_center_distance = 1+2*d*w+d*d
            assert squared_center_distance.overlaps(arb(4))
            k = 2/((1+w)*((3+w*w).sqrt()+w+1))
            assert (d-1).overlaps(k*(1-w*w))


def test_cellwise_tangent_gain_against_directional_cost():
    with arb_precision(100):
        radial = arb(10)
        maximum = arb(19)
        a = 2/radial+(radial-2)/maximum
        z = (1-a*a).sqrt()
        extra = gain(radial, radial, maximum, maximum, angular_cutoffs())
        assert extra > 0
        for j in range(100):
            w = arb(j)/100
            t = (1-w*w).sqrt()
            delta = (3+w*w).sqrt()-w-1
            actual = (1-a*w + 2*(radial-1-delta/2)*delta*w/(maximum*radial))/t
            assert actual > (1+extra)*z


def test_all_extended_counts_and_independent_lattice_recount():
    result = certificate()
    assert result["counts"] == list(range(76, 89))+[90, 96] == list(COUNTS)
    for n, record in result["witnesses"].items():
        assert record["finite_radius_intervals"] > 0
        vertices = record["lattice_hull"]
        edges = list(zip(vertices, vertices[1:]+vertices[:1]))
        area2 = sum(a*d-b*c for (a, b), (c, d) in edges)
        boundary = sum(gcd(a-c, b-d) for (a, b), (c, d) in edges)
        assert 1+(area2+boundary)//2 >= n
