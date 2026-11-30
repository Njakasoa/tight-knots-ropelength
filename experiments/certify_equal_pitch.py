"""Enclose both sides of the implicit integral in Theorem 005 using Arb."""

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.certification.arb_backend import arb, arb_precision, arb_record


def propose_scale(x, cosines):
    """Float proposal only. Its residual is subsequently bounded with Arb."""
    sampled = [(x / (2 + x * c))**2 for c in cosines]
    scale = math.sqrt(1 + 2 * x**2 / (4 - x**2)**1.5)
    for _ in range(3):
        speeds = [math.sqrt(scale**2 - v) for v in sampled]
        residual = math.fsum(speeds) - len(speeds)
        derivative = scale * math.fsum(1 / v for v in speeds)
        scale -= residual / derivative
    return max(1 << 40, round(scale * (1 << 40)))


def enclose_scale(x, proposed, rule, angular_error):
    """The average has slope at least one, hence the residual bounds root error."""
    trial = arb(proposed) / (1 << 40)
    trial2 = trial**2
    min_speed_squared = trial2 - (x / (2 - x))**2
    if not min_speed_squared > arb(1) / 9:
        raise ArithmeticError("The trial does not meet the Simpson derivative bound.")
    weighted_speed = arb(0)
    for cosine, weight in rule:
        v = (x / (2 + x * cosine))**2
        weighted_speed += weight * (trial2 - v).sqrt()
    mean = weighted_speed / (3 * (len(rule) - 1))
    error = (abs(mean - 1) + angular_error).upper()
    return trial + arb(0, error)


def certificate(radial_cells=8192, angular_cells=256):
    if radial_cells < 1 or angular_cells < 2 or angular_cells % 2:
        raise ValueError("Use positive radial and positive even angular cell counts.")
    with arb_precision(128):
        pi = arb.pi()
        rule = []
        for j in range(angular_cells + 1):
            weight = 4 if j % 2 else 2
            if j in (0, angular_cells):
                weight = 1
            rule.append(((pi * j / angular_cells).cos(), weight))
        # Average over [0,pi]. Theorem 005 bounds the fourth derivative by 54435.
        angular_error = 54435 * (pi / angular_cells)**4 / 180
        proposal_cosines = [math.cos(math.pi * (j + 0.5) / 32) for j in range(32)]
        lower, upper = arb(0), arb(0)
        previous = arb(1)
        for j in range(1, radial_cells + 1):
            x = arb(j) / radial_cells
            guess = propose_scale(j / radial_cells, proposal_cosines)
            current = enclose_scale(x, guess, rule, angular_error)
            if not current > 0:
                raise ArithmeticError("The scale enclosure must be positive.")
            # s increases. Integrate x exactly between consecutive radial nodes.
            mass = arb(2 * j - 1) / (2 * radial_cells**2)
            lower += mass / current.upper()
            upper += mass / previous.lower()
            previous = current
        integral = lower.union(upper)
        if not integral > 0:
            raise ArithmeticError("Failed to enclose a positive integral.")
        bound = (2 * pi * arb(3).sqrt() / integral**3).sqrt()
        return integral, bound


if __name__ == "__main__":
    integral, coefficient = certificate()
    if not (arb(1044417) / 100000 < coefficient and coefficient < arb(1044483) / 100000):
        raise ArithmeticError("The expected strict coefficient bounds did not certify.")
    print(json.dumps({
        "radial_cells": 8192,
        "angular_cells": 256,
        "precision_bits": 128,
        "I": arb_record(integral),
        "C": arb_record(coefficient),
    }, indent=2))
