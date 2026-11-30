"""Exhaust the ordered block partitions at one small finite shell count."""

import json
import sys
from functools import lru_cache
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.certification.arb_backend import arb, arb_precision, arb_record


def certificate(shells=12, angular=256):
    if shells < 1 or angular < 1:
        raise ValueError("Shell count and quadrature order must be positive.")
    with arb_precision(128):
        delta, pi = arb(3).sqrt(), arb.pi()
        cosines = [(pi * (2*i + 1) / angular).cos() for i in range(angular)]

        @lru_cache(maxsize=None)
        def shell(blocks, block_index, shell_index):
            radius = delta * shell_index + (2 - delta) * block_index
            major = 2 * (delta * shells + (2 - delta) * blocks) + 2
            hole = major - radius
            count = (pi * radius * hole / (radius**2 + hole**2).sqrt()).floor().unique_fmpz()
            if count is None:
                raise ArithmeticError("Unresolved population floor.")
            speed_sum = sum((((major + radius*c)**2 + radius**2).sqrt() for c in cosines), arb(0))
            # The norm's second derivative has modulus at most r+r²/(R-r) <= 2r.
            error = (2*pi)**3 * (2*radius) / (24 * angular**2)
            return int(count) - 1, 2*pi*speed_sum/angular + arb(0, error.upper())

        entries = []
        for blocks in range(1, shells + 1):
            major = 2 * (delta * shells + (2 - delta) * blocks) + 2
            for cuts in combinations(range(1, shells), blocks - 1):
                length, count, start = 2*pi*major, 1, 1
                sizes = []
                for index, stop in enumerate((*cuts, shells), start=1):
                    pop, _ = shell(blocks, index, start)
                    size = stop - start + 1
                    sizes.append(size)
                    count += size*pop
                    length += pop * sum((shell(blocks, index, i)[1] for i in range(start, stop + 1)), arb(0))
                    start = stop + 1
                components = 2 * count
                ratio = 2 * length / (arb(components * (components - 1))**3).sqrt().sqrt()
                entries.append((ratio, sizes, components))
        if len(entries) != 2**(shells-1):
            raise ArithmeticError("Incomplete enumeration.")
        index = min(range(len(entries)), key=lambda i: entries[i][0].upper())
        ratio, sizes, count = entries[index]
        rival = min((row[0].lower() for i, row in enumerate(entries) if i != index), default=None)
        if rival is not None and not ratio.upper() < rival:
            raise ArithmeticError("Increase quadrature order to separate the closest contenders.")
        return {"shells": shells, "angular_cells": angular, "partitions": len(entries),
                "unique_minimizing_block_sizes": sizes, "components": count,
                "coefficient": arb_record(ratio),
                "other_coefficients_lower_bound": arb_record(rival) if rival is not None else None}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
