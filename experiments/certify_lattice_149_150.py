"""Small exact triangular-lattice certificates for 149 and 150 sites."""

from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments.certify_collar_counts import SCALE, cap_upper_bounds, ceil_sqrt
from experiments.certify_lattice_142 import hexagon_capacity, lattice_points, polygon_length
from experiments.certify_lattice_92 import add, compare
from experiments.certify_visual_packing import hull
from src.certification.arb_backend import arb, arb_precision, arb_record


WITNESSES = {
    149: ((0, 9), (2, 5), (5, 2), (9, 0), (12, 0), (14, 2),
          (14, 5), (13, 7), (7, 13), (5, 14), (1, 14), (0, 13)),
    150: ((-7, 3), (-6, 0), (-5, -2), (-2, -5), (2, -7), (5, -7),
          (7, -5), (7, -2), (5, 2), (2, 5), (-2, 7), (-5, 7),
          (-7, 5)),
}
TARGETS = {149: ((1, 46), (3, 18)),
           150: ((1, 34), (3, 22), (7, 2))}
WIDTHS = range(40, 45)

CRITICAL_WIDTH = {149: 41, 150: 42}


def witness_count_and_length(n: int):
    polygon = WITNESSES[n]
    return len(lattice_points(polygon)), polygon_length(polygon)


def symbolic_bound(n: int, width: int):
    """Evaluate the proved side-deletion bound and the odd-corner correction."""
    if width != CRITICAL_WIDTH[n]:
        raise ValueError("Use the enumerated bound for this width")
    total_legs = hexagon_capacity(width) - n + 6
    base = ((1, 2*width-2*total_legs), (3, total_legs))
    return base if n == 149 else add(base, ((3, -3), (7, 2)))


def _arb_length(length):
    return sum((arb(coefficient) if radical == 1
                else arb(coefficient) * arb(radical).sqrt())
               for radical, coefficient in length)


def directed_gap(n: int):
    """Enclose p_n - 2 sqrt(pi (pi(n+1) + 1.295))."""
    with arb_precision(180):
        perimeter = _arb_length(TARGETS[n])
        gap = perimeter - 2 * (arb.pi() *
                               (arb.pi() * (n + 1) + arb("1.295"))).sqrt()
        limits = ("0.11826", "0.11827") if n == 149 else ("0.08223", "0.08224")
        if not arb(limits[0]) < gap < arb(limits[1]):
            raise ArithmeticError(f"The p_{n} comparison gap was not enclosed.")
        return arb_record(gap, label=f"lattice excess at {n}")


def free_center_witness():
    path = Path(__file__).with_name("witnesses") / "150_center_hull.csv"
    points = [tuple(map(int, line.split(","))) for line in path.read_text("ascii").splitlines()]
    denominator = 100_000
    if len(points) != 150 or any(len(row) != 2 for row in points):
        raise ArithmeticError("Expected 150 rational planar centers")
    minimum = min((x-a)**2+(y-b)**2 for (x,y), (a,b) in combinations(points, 2))
    if minimum < 4*denominator**2:
        raise ArithmeticError("Two free-center unit disks overlap")
    boundary = hull(points)
    upper = sum(ceil_sqrt(((x-a)**2+(y-b)**2)*10**12)
                for (x,y), (a,b) in zip(boundary, boundary[1:]+boundary[:1]))
    with arb_precision(180):
        p = arb(upper)/(denominator*10**6)
        gain = _arb_length(TARGETS[150])-p
        saving = p-2*(arb.pi()*(151*arb.pi()+arb("1.295"))).sqrt()
        if not (gain > arb("0.00558") and 0 < saving < arb("0.07666")):
            raise ArithmeticError("Free-center comparison failed")
    return {"pairs": len(points)*(len(points)-1)//2, "min_squared_numerator": minimum,
            "hull_vertices": len(boundary), "coordinate_denominator": denominator,
            "perimeter_upper_numerator": upper, "perimeter_denominator": denominator*10**6}


def lattice_certificate():
    max_budget = max(hexagon_capacity(44) - n for n in WITNESSES)
    savings = cap_upper_bounds(max_budget)
    result = {"scale": SCALE, "witnesses": {}}
    for n, target in TARGETS.items():
        count, perimeter = witness_count_and_length(n)
        if count != n or perimeter != target:
            raise ArithmeticError(f"The explicit {n}-site witness failed.")
        if hexagon_capacity(39) >= n:
            raise ArithmeticError("The W<=39 capacity cutoff failed.")
        if compare(((3, 45),), target) <= 0:
            raise ArithmeticError("The W>=45 projection cutoff failed.")

        with arb_precision(180):
            target_arb = _arb_length(target)
            bounds = {}
            for width in WIDTHS:
                removed = hexagon_capacity(width) - n
                lower_scaled = 2 * width * SCALE - savings[removed]
                lower = arb(lower_scaled) / SCALE
                critical = width == CRITICAL_WIDTH[n]
                if critical:
                    if symbolic_bound(n, width) != target:
                        raise ArithmeticError("The critical-width lower bound missed its witness.")
                elif not lower > target_arb:
                    raise ArithmeticError(f"The W={width} bound misses p_{n}.")
                bounds[str(width)] = {"removed": removed,
                                      "scaled_lower": lower_scaled,
                                      "analytic_bound": critical}
        result["witnesses"][str(n)] = {
            "sites": count,
            "radical_coefficients": dict(perimeter),
            "width_bounds": bounds,
            "lattice_excess": directed_gap(n),
        }
    result["free_center_150"] = free_center_witness()
    return result


if __name__ == "__main__":
    print(json.dumps(lattice_certificate(), indent=2))
