"""Interval certificates for the separation and coefficient of Theorem 006."""

import json
import math
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.certification.arb_backend import arb, arb_precision, arb_record


def sheet_clearance(pi, h, a):
    """Cover the whole angle square. Only accepted leaf bounds enter the minimum."""
    @lru_cache(maxsize=None)
    def arc(index, divisions):
        angle = arb(2 * index + 1, 1) * pi / (2 * divisions)
        return 2 * angle.cos(), (2 * angle.sin() - h).max(0)**2

    target = (2 * a)**2
    stack = [(0, 0, 1)]
    minimum = None
    leaves = 0
    while stack:
        i, j, n = stack.pop()
        ct, st_term = arc(i, n)
        cv, sv_term = arc(j, n)
        distance2 = (ct - 2 - cv)**2 + st_term + sv_term
        if distance2 > target:
            lower = distance2.lower()
            minimum = lower if minimum is None else minimum.min(lower)
            leaves += 1
        else:
            if n >= 2**20:
                raise ArithmeticError("Failed to certify the clearance cell.")
            stack.extend((2*i + u, 2*j + v, 2*n) for u in (0, 1) for v in (0, 1))
    return minimum, leaves


def propose_scale(y, extra, cosines):
    """Newton proposal only. No floating approximation enters the proof."""
    m = y + extra
    samples = [(m / (2 + y * c))**2 for c in cosines]
    ends = [(m / (2 - y))**2, (m / (2 + y))**2]
    trial = math.sqrt(1 + (m / 2)**2)
    for _ in range(3):
        p = [math.sqrt(trial**2 - q) for q in samples]
        e = [math.sqrt(trial**2 - q) for q in ends]
        value = y * math.fsum(p) / len(p) + extra * math.fsum(e) / 2 - m
        slope = y * math.fsum(1 / v for v in p) / len(p) + extra * math.fsum(1 / v for v in e) / 2
        trial -= value / (trial * slope)
    return max(1 << 40, round(trial * (1 << 40)))


def integral_and_coefficient(pi, h, a, radial, angular):
    """Validate a root enclosure over every entire radial cell."""
    extra = 2 * h / pi
    width = a / radial
    cosines = [(pi * j / angular).cos() for j in range(angular + 1)]
    guess_nodes = [math.cos(math.pi * (j + 0.5) / 32) for j in range(32)]
    lower, upper = arb(0), arb(0)
    for i in range(radial):
        mid = (i + arb(1) / 2) * width
        y = arb(2 * i + 1, 1) * width / 2
        m = y + extra
        trial = arb(propose_scale(float(mid), float(extra), guess_nodes)) / (1 << 40)
        trial2 = trial**2
        if not trial2 > (m / (2 - y))**2:
            raise ArithmeticError("Trial outside the real increasing branch.")
        speeds = [(trial2 - (m / (2 + y * c))**2).sqrt() for c in cosines]
        # The speed decreases on [0,pi]. Left and right sums enclose its mean.
        interior = sum(speeds[1:-1], arb(0))
        mean = (interior + speeds[-1].union(speeds[0])) / angular
        end_mean = (speeds[0] + speeds[-1]) / 2
        residual = (y * (mean - 1) + extra * (end_mean - 1)) / m
        # The normalized period has slope >=1 between the trial and the root.
        scale = trial + arb(0, abs(residual).upper())
        if not scale > 0:
            raise ArithmeticError("Unable to enclose a positive root.")
        mass = (mid + extra) * width
        lower += mass / scale.upper()
        upper += mass / scale.lower()
    integral = lower.union(upper)
    numerator = (arb(3).sqrt() / (2 * pi)).sqrt() * 2 * (pi * a**2 + 4 * h * a)
    return integral, numerator / (integral * integral.sqrt())


def certificate(radial=4096, angular=512):
    if radial < 1 or angular < 1:
        raise ValueError("Positive radial and angular cell counts are required.")
    with arb_precision(128):
        h, a, pi = arb(3) / 10, arb(849) / 1000, arb.pi()
        distance2_lower, leaves = sheet_clearance(pi, h, a)
        integral, coefficient = integral_and_coefficient(pi, h, a, radial, angular)
        if not (distance2_lower > (2 * a)**2 and coefficient < arb(1027) / 100):
            raise ArithmeticError("The stadium separation or coefficient threshold failed.")
        return {
            "h": "3/10", "a": "849/1000", "precision_bits": 128,
            "radial_cells": radial, "angular_cells": angular, "clearance_leaves": leaves,
            "sheet_distance_squared_lower_bound": arb_record(distance2_lower),
            "integral": arb_record(integral),
            "coefficient": arb_record(coefficient),
        }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
