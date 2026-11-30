"""Bound the ropelength of every ordered smooth interpolant of the T44 samples."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from experiments.certify_refinement_topology import parse_vect
from src.certification.arb_backend import arb, arb_precision, arb_record


def distance(p, q):
    return sum(((a-b)**2 for a, b in zip(p, q)), arb(0)).sqrt()


def certificate():
    with arb_precision(128):
        points, _, counts = parse_vect(ROOT / "data/reference/aae862esupp1/T44.vect")
        if counts != [200] * 4:
            raise ValueError("Expected four closed components with 200 ordered samples each.")
        length = arb(0)
        offset = 0
        for count in counts:
            loop = points[offset:offset+count]
            length += sum((distance(loop[i-1], loop[i]) for i in range(count)), arb(0))
            offset += count
        pair = distance(points[59], points[sum(counts[:2]) + 138])
        lower = 2*length / pair
        if not lower > arb(779742) / 10000:
            raise ArithmeticError("The interpolant comparison did not certify.")
        return {"length_lower_bound": arb_record(length), "cross_component_distance": arb_record(pair),
                "ropelength_lower_bound": arb_record(lower)}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
