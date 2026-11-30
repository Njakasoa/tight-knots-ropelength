"""Verify the 144-site lattice hull and the 143-site boundary insertion."""

from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments.certify_lattice_142 import WITNESS, cut_polygon, lattice_points, polygon_length
from experiments.certify_passage_clusters import squared_defect
from experiments.certify_visual_packing import norm_squared
from src.certification.arb_backend import arb, arb_precision, arb_record


def insertion_clearance(polygon, root3, rise):
    """Replace (1,6) by the two points (8-rise, 6*sqrt(3) +/- 1)."""
    old = set(lattice_points(polygon))
    if sorted((i, j) for i, j in old if 2*i + j == 8) != [(0, 8), (1, 6), (2, 4)]:
        raise ArithmeticError("Missing three consecutive sites on the supporting row")
    if any(2*i + j < 8 for i, j in old):
        raise ArithmeticError("Insertion is not on a supporting row")
    old.remove((1, 6))
    contacts = []
    for i, j in sorted(old):
        x = 2*i + j - 8
        y = 6 - j
        for sign in (-1, 1):
            if x == 1 and abs(y) == 1 and y * sign == -1:
                # (1+rise)^2 + (sqrt(3)-1)^2 = 2*sqrt(3) + 4-2*sqrt(3).
                contacts.append((i, j, sign))
            elif not (x + rise)**2 + (y * root3 + sign)**2 > 4:
                raise ArithmeticError(f"Unproved inserted-to-old clearance at {(i, j, sign)}")
    if len(contacts) != 2:
        raise ArithmeticError("Unexpected number of exact contacts")
    # The inserted points have identical x and differ by exactly 2 in y.
    return contacts


def certificate():
    polygon = cut_polygon((2, 2, 1, 1, 1, 1))
    sites = lattice_points(polygon)
    if len(sites) != 144 or polygon_length(polygon) != ((1, 48), (3, 16)):
        raise ArithmeticError("144-site witness or exact perimeter failed")
    for (i, j), (k, l) in combinations(sites, 2):
        if norm_squared(i-k, j-l) < 1:
            raise ArithmeticError("Invalid lattice spacing")

    with arb_precision(180):
        root3 = arb(3).sqrt()
        pi = arb.pi()
        p144 = 48 + 16*root3
        excess = p144**2/(4*pi) - 145*pi
        if not excess < arb("0.642"):
            raise ArithmeticError("144-site excess exceeds cluster budget")
        rise = (2*root3).sqrt() - 1
        contacts = insertion_clearance(WITNESS, root3, rise)
        insertion_clearance(polygon, root3, rise)
        extra = 2 + 2*((2*root3 - 1)**2 + rise**2).sqrt() - 4*root3
        p143 = 44 + 18*root3 + extra
        rows = [("0.642", "0.69", "1.87", p144), ("0.729", "0.8", "1.835", p143)]
        for budget, inner, outer, perimeter in rows:
            eta, alpha, sigma = map(Fraction, (budget, inner, outer))
            if not (2*alpha < sigma and min(map(squared_defect, (alpha, sigma))) > eta**2):
                raise ArithmeticError("Distance interval failed")
            if not (pi/4 > arb(budget) and 2*pi > (1-arb(outer)/2)*perimeter):
                raise ArithmeticError("Degree or length comparison failed")
        gap = p143 - 2*pi*(arb(577)/4).sqrt()  # 143 + 5/4 = 577/4
        if not 0 < gap < arb("0.00560"):
            raise ArithmeticError("Uncoupled 143-site comparison failed")
        gap145 = p144 + extra - 2*(pi*(pi*(145+arb(5)/4)+arb(1)/16)).sqrt()
        if not 0 < gap145 < arb("0.0150"):
            raise ArithmeticError("145-site comparison failed")
        hull146 = cut_polygon((2, 1, 1, 1, 1, 1))
        if len(lattice_points(hull146)) != 146 or polygon_length(hull146) != ((1, 52), (3, 14)):
            raise ArithmeticError("146-site lattice witness failed")
        excess146 = (52+14*root3)**2/(4*pi) - 147*pi
        if not excess146 < arb("0.839") < pi/4+arb(1)/16:
            raise ArithmeticError("146-site comparison failed")
        return {
            "sites": len(sites),
            "lattice_pairs": len(sites)*(len(sites)-1)//2,
            "144_hull": polygon,
            "144_excess": arb_record(excess, label="144 excess upper comparison"),
            "143_contacts": contacts,
            "143_perimeter_upper": arb_record(p143, label="143 insertion perimeter"),
            "143_uncoupled_gap": arb_record(gap, label="143 uncoupled comparison"),
            "145_gap_upper": arb_record(gap145, label="145 saving comparison"),
            "146_hull": hull146,
            "146_excess": arb_record(excess146, label="146 lattice comparison"),
        }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
