"""Check the uniform parameter covers and compare a box with direct angular areas."""

from experiments.certify_bilateral_windows import SCALE, box_lower, certificate
from src.certification.arb_backend import arb, arb_precision


def test_all_free_parameters_are_covered():
    results = certificate()
    assert set(results) == {"12160000", "13000000", "16000000", "22000000", "32000000"}
    for band in results.values():
        assert set(band) == {"low_D", "high_D"}
        for result in band.values():
            assert result["boxes"] > 0 and result["lower_millionths"] > 315_000


def test_fixed_point_lower_bound_against_asymmetric_direct_areas():
    with arb_precision(150):
        t, h, d = arb("0.36"), arb("1.04"), arb("11.14")
        cap, floor = arb("0.875"), arb("0.35")
        lower = box_lower(360_000, 360_000, 1_040_000, 1_040_000,
                          (120_000, 145_000, 517_000), 83_000, 98_000)

        def extremes(phase):
            individual = t*(2*phase).sqrt()
            both = 2*t*(phase+arb("0.367")*phase*phase).sqrt()
            return individual, both-individual

        for swap in (False, True):
            # Direct left radial endpoints give upper bounds on the integral
            # for this particular feasible asymmetric pair of error profiles.
            total = t*t
            for k in range(110):
                r = 1+arb(k)/200
                right = 1+arb(k+1)/200
                R = r+3/r
                inner = extremes(arb("0.120") if k < 50 else arb("0.145"))
                outer = extremes(arb("0.517"))
                for i, o in zip(inner, outer[::-1] if swap else outer):
                    u = (h-i)/r+((h-i)**2-r*r)/(2*d*r)
                    v = (h+1+o)/R+((h+1+o)**2-R*R)/(2*d*R)
                    hi, lo = min(cap, u), max(floor, v)
                    if hi > lo:
                        total += (right**2-r**2)/2*(hi.asin()-lo.asin())
            assert 0 < arb(lower)/SCALE < total
