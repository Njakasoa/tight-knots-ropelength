"""Directed comparisons for the three-disk passage and angular excess bounds."""

from itertools import combinations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments.certify_144_clusters import insertion_clearance
from experiments.certify_lattice_142 import cut_polygon, lattice_points, polygon_length
from experiments.certify_visual_packing import norm_squared
from src.certification.arb_backend import arb, arb_precision, arb_record


def lens_angles(t, h):
    """Half-angles of the overlap at centers separated by one."""
    return ((1 + t*t - h*h)/(2*t)).acos(), ((1 + h*h - t*t)/(2*h)).acos()


def clipped_disk():
    """Area and perimeter of B(0,1) union (B((1,0),3/4) intersect B(0,3/2))."""
    h, clip = arb(3)/4, arb(3)/2
    a, b = lens_angles(arb(1), h)
    c, d = lens_angles(clip, h)
    inner_lens = a + h*h*b - a.sin()
    outer_lens = clip*clip*c + h*h*d - clip*c.sin()
    area = arb.pi() + outer_lens - inner_lens
    perimeter = 2*(arb.pi()-a) + 2*h*(d-b) + 2*clip*c
    return area, perimeter


def defect(d):
    return d*(1-d*d/4).sqrt()


def certificate():
    with arb_precision(180):
        pi, root3 = arb.pi(), arb(3).sqrt()
        budget, alpha, sigma = map(arb, ("0.98", "1.27", "1.54"))

        def seam(d):
            return (defect(d) + d*(sigma*sigma-d*d).sqrt()/2)/2

        area, perimeter = clipped_disk()
        local_gain = area-perimeter/2+pi/4
        if not (defect(alpha) > budget and defect(sigma) > budget
                and 2*seam(alpha) > 1 and seam(alpha)+seam(sigma-alpha) > 1):
            raise ArithmeticError("Separation and transitivity checks failed")
        if not (alpha*alpha < 2 and 3*(1-alpha*alpha/4).sqrt()/2 > budget
                and 2*pi+4*(alpha/2).asin() < 3*pi
                and defect(arb("0.2"))+pi/4 > budget and defect(alpha)+pi/4 > budget):
            raise ArithmeticError("The two-disk degree comparison failed")
        if not (1-budget/pi > arb("0.68") > arb(39)/64 and 2*pi < perimeter < 3*pi
                and local_gain > arb("0.998")):
            raise ArithmeticError("The clipped-disk degree comparison failed")
        sep = arb("1.91")
        if not (2*sigma*sigma > 4 and sigma**3/2 > budget and sigma*sigma > 2
                and 2*defect(sep) > budget and 2*pi/(root3*sep**2) < 1
                and pi/sep < arb("1.65") and arb("0.35")*arb(143).sqrt() > arb("2.85")
                and arb("1.1")/pi < arb("0.5")):
            raise ArithmeticError("Triple disjointness or Oler comparison failed")

        residual, cap, c = arb("0.104"), arb("1.1"), arb("0.9999")
        delta = residual/(arb(143).sqrt()+arb(1)/2)
        e = (2*residual/pi).sqrt()
        if not (delta < arb("0.009") and delta.cos() > c
                and e < arb("0.26") and (143-residual/pi).sqrt() > arb("11.9")
                and (149+cap/pi).sqrt()+e-c < arb("11.9") and c-2*e > arb("0.47")):
            raise ArithmeticError("Offset circle or cap control failed")
        H = arb("0.18")
        midpoint_sq = (1+H/2)**2
        w = midpoint_sq/(3+midpoint_sq)
        uniform = 2*H*(c-(1+c)*w) - 8*H**2/pi
        finite = uniform + H*(3+arb("0.47")**2-4*w)/arb("11.9")
        if not (uniform > arb("0.07") and finite > residual):
            raise ArithmeticError("Uncovered area comparison failed")

        rise = (2*root3).sqrt()-1
        extra = 2 + 2*((2*root3-1)**2+rise**2).sqrt()-4*root3
        budgets = {}
        for n, cuts, linear, radical, insert in (
            (145, (2, 2, 1, 1, 1, 1), 48, 16, True),
            (147, (2, 1, 1, 1, 1, 1), 52, 14, True),
            (148, (1, 1, 1, 1, 1, 1), 56, 12, False),
        ):
            polygon = cut_polygon(cuts)
            sites = lattice_points(polygon)
            if len(sites)+int(insert) != n or polygon_length(polygon) != ((1, linear), (3, radical)):
                raise ArithmeticError(f"Incorrect lattice hull at {n}")
            if any(norm_squared(i-k, j-l) < 1 for (i, j), (k, l) in combinations(sites, 2)):
                raise ArithmeticError(f"Invalid lattice separation at {n}")
            p = linear + radical*root3
            if insert:
                insertion_clearance(polygon, root3, rise)
                p += extra
            budgets[n] = p*p/(4*pi)-(n+1)*pi
            if n == 147:
                gap = p - 2*(pi*((n+1)*pi+arb("1.084"))).sqrt()
        if not (budgets[145] < arb("1.030") and budgets[148] < arb("1.082")
                and 0 < gap < arb("0.01374")):
            raise ArithmeticError("Planar length comparison failed")
        values = {"clipped_disk_loss": local_gain, "uniform_residual": uniform,
                  "finite_residual": finite, "147_gap_upper": gap}
        values.update({f"{n}_budget": x for n, x in budgets.items()})
        return {key: arb_record(value, label=key) for key, value in values.items()}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
