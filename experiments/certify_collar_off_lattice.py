"""Verify rational free-center witnesses for the collar perimeter criterion."""

import argparse
import csv
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments.certify_collar_counts import SCALE, budget_bounds, ceil_sqrt, check_pi
from experiments.certify_visual_packing import hull


DIRECTORY = Path(__file__).with_name("witnesses") / "collar_off_lattice"
DENOMINATOR = 10000


def verify_points(n, points):
    if len(points) != n or n < 2:
        raise ValueError(f"Expected {n} centers, got {len(points)}.")
    shortest = min((x-u)**2+(y-v)**2 for i, (x, y) in enumerate(points)
                   for u, v in points[:i])
    if shortest < (2*DENOMINATOR)**2:
        raise ValueError(f"The witness at {n} overlaps.")
    boundary = hull(points)
    upper = sum(ceil_sqrt(((x-u)**2+(y-v)**2)*SCALE**2)
                for (x, y), (u, v) in zip(boundary, boundary[1:]+boundary[:1]))
    upper = (upper+DENOMINATOR-1)//DENOMINATOR
    lower = budget_bounds(n)[0]
    if upper > lower:
        raise ValueError(f"The witness at {n} exceeds the collar budget.")
    return {"n": n, "minimum_squared_distance_numerator": shortest,
            "coordinate_denominator": DENOMINATOR, "hull_vertices": len(boundary),
            "perimeter_upper_scaled": upper, "margin_lower_scaled": lower-upper,
            "perimeter_scale": SCALE}


def verify_file(path):
    with path.open(newline="", encoding="ascii") as stream:
        points = [tuple(map(int, row)) for row in csv.reader(stream)]
    return verify_points(int(path.stem), points)


def certificate(counts=None):
    check_pi()
    paths = (sorted(DIRECTORY.glob("*.csv"), key=lambda path: int(path.stem))
             if counts is None else [DIRECTORY/f"{n}.csv" for n in counts])
    if not paths:
        raise ValueError("No witness files found.")
    return [verify_file(path) for path in paths]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("counts", type=int, nargs="*")
    print(json.dumps(certificate(parser.parse_args().counts or None), indent=2))
