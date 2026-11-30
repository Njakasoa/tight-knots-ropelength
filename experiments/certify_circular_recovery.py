"""A feasible angular flux for each radial cell of the circular variational problem."""

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.certification.arb_backend import arb, arb_precision, arb_record


def propose_profile(x, cosines):
    """Choose an angular speed with reduced occupancy. The checker only uses integers."""
    rho = 2 + x * cosines
    squared_ratio = (x / rho)**2
    lo, hi = 1.0, math.sqrt(2)
    for _ in range(30):
        s = (lo + hi) / 2
        if np.sqrt(s*s - squared_ratio).mean() >= 1:
            hi = s
        else:
            lo = s
    occupancy = np.linspace(0.80, 1, 65)[:, None] / hi
    cap = np.sqrt(1 / occupancy**2 - squared_ratio)
    lo = np.zeros_like(occupancy)
    hi = np.full_like(occupancy, 4.0)
    for _ in range(25):
        price = (lo + hi) / 2
        unconstrained = x * price / (rho * np.sqrt(np.maximum(1e-24, rho**2 - price**2)))
        speed = np.minimum(cap, unconstrained)
        short = speed.mean(axis=1)[:, None] < 1
        lo, hi = np.where(short, price, lo), np.where(short, hi, price)
    speed /= speed.mean(axis=1)[:, None]
    energy = np.sqrt(x*x + (rho * speed)**2).mean(axis=1)
    # This trial price only selects a feasible witness.
    row = int(np.argmax(occupancy[:, 0] * (3.23 - energy)))
    return np.maximum(1, np.rint((1 << 24) * speed[row])).astype(np.int64).tolist()


def certificate(radial=512, angular=512):
    if radial < 1 or angular < 1:
        raise ValueError("Cell counts must be positive.")
    with arb_precision(96):
        pi = arb.pi()
        edges = [(pi * i / angular).cos() for i in range(angular + 1)]
        angular_ranges = [lo.union(hi) for lo, hi in zip(edges[1:], edges)]
        guesses = np.cos((np.arange(angular) + 0.5) * math.pi / angular)
        mass, energy = arb(0), arb(0)
        for i in range(radial):
            left, right = arb(i) / radial, arb(i + 1) / radial
            x = left.union(right)
            weights = propose_profile((i + 0.5) / radial, guesses)
            normalizer = sum(weights)
            if min(weights) <= 0:
                raise ArithmeticError("Positive angular weights are required.")
            inverse_capacity, length = arb(0), arb(0)
            for weight, cosine in zip(weights, angular_ranges):
                p = arb(angular * weight) / normalizer
                rho = 2 + x * cosine
                inverse_capacity = inverse_capacity.max(((right / rho.lower())**2 + p**2).sqrt())
                length += (right**2 + (rho.upper() * p)**2).sqrt()
            # A rational feasible v is shared between the mass and energy estimates.
            units = int(((1 << 28) / inverse_capacity.upper()).floor().unique_fmpz())
            v = arb(units) / (1 << 28)
            area = arb(2 * i + 1) / (2 * radial**2)
            mass += area * v
            energy += area * v * length / angular
        bound = (2*pi*arb(3).sqrt()).sqrt() * energy / (mass * mass.sqrt())
        if radial == 512 and angular == 512 and not bound < arb(10411) / 1000:
            raise ArithmeticError("The upper witness did not attain its advertised bound.")
        return {"radial_cells": radial, "angular_cells": angular, "precision_bits": 96,
                "mass": arb_record(mass), "energy_upper": arb_record(energy),
                "coefficient_upper": arb_record(bound)}


if __name__ == "__main__":
    from experiments.certify_circular_obstruction import circular_lower_bound

    upper = certificate()
    lower = circular_lower_bound(512, 256)
    if not lower > arb(10346) / 1000:
        raise ArithmeticError("The lower endpoint did not certify.")
    print(json.dumps({"circular_upper": upper, "circular_lower": {
        "radial_cells": 512, "angular_cells": 256, "precision_bits": 96,
        "coefficient_lower": arb_record(lower)}}, indent=2))
