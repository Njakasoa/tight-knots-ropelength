"""Upper-bound mass cubed over energy squared in the circular-shell relaxation."""

import json
import math
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.certification.arb_backend import arb, arb_precision, arb_record

LINE_SCALE = 1_000_000


def proposals(x):
    """Untrusted trial supports. Only their rounded rational values are used."""
    rho = 2 + x * np.cos((np.arange(48) + 0.5) * (math.pi / 48))
    v2 = (x / rho)**2
    lo, hi = 1.0, 2.0
    for _ in range(24):
        s = (lo + hi) / 2
        if np.sqrt(s**2 - v2).mean() > 1:
            hi = s
        else:
            lo = s
    v = np.linspace(0.12, 1, 24)[:, None] / hi
    cap = np.sqrt(1 / v**2 - v2)
    low, high = np.zeros_like(v), np.full_like(v, 4)
    for _ in range(24):
        c = (low + high) / 2
        p = np.minimum(cap, x * c / (rho * np.sqrt(np.maximum(1e-20, rho**2 - c**2))))
        short = p.mean(axis=1)[:, None] < 1
        low, high = np.where(short, c, low), np.where(short, high, c)
    pairs = list(zip((x * v).ravel(), high.ravel()))
    pairs.extend((x / hi, value) for value in (2 + x, 3.5, 4))
    return {(round(k * 65536), round(c * 65536)) for k, c in pairs}


def radial_supports(j, n, cosines):
    """Certified lines E_x/x >= A v - B, valid on the whole radial cell."""
    left, right = arb(j) / n, arb(j + 1) / n
    xball = left.union(right)
    # cos is decreasing on [0,pi]. The phase measure of each bin is equal.
    ranges = []
    for cos_left, cos_right in zip(cosines, cosines[1:]):
        rho = 2 + xball * cos_right.union(cos_left)
        ranges.append((rho.lower(), rho.upper()))
    lines = []
    for ki, ci in sorted(proposals((j + 0.5) / n)):
        b, c = arb(ki) / 65536, arb(ci) / 65536
        if not (b >= 0 and b < 2 - right and c >= 0):
            raise ArithmeticError("Support lies outside the certified domain.")
        slope_sum, intercept_sum = arb(0), arb(0)
        for rlo, rhi in ranges:
            wl, wh = (rlo**2 - b**2).sqrt(), (rhi**2 - b**2).sqrt()
            # sqrt(1-(z/rho)^2) = max(b/rho, sqrt(max(0,1-(c/rho)^2))).
            base = (1 - (c / rlo)**2).max(0).sqrt().max(b / rhi)
            slope_sum += base + (c - wh).max(0) * b / (rhi * wh)
            intercept_sum += (c - wl).max(0) * rlo / wl
        slope = c + left * slope_sum / len(ranges)
        intercept = intercept_sum / len(ranges)
        # Rounding is directed, with A rounded down and B up.
        a_down = int((slope.lower() * LINE_SCALE).floor().unique_fmpz())
        b_up = int((intercept.upper() * LINE_SCALE).ceil().unique_fmpz())
        lines.append((Fraction(a_down, LINE_SCALE), Fraction(b_up, LINE_SCALE)))
    return lines


def local_bound(lines, vmax, mu):
    """Upper bound for mu*v - e/x from the supports on [0,vmax]."""
    bounds = [b + max(0, mu - a) * vmax for a, b in lines]
    below = [(a, b) for a, b in lines if a < mu]
    above = [(a, b) for a, b in lines if a > mu]
    if below and above:
        left_a, left_b = max(below)
        right_a, right_b = min(above)
        weight = (mu - left_a) / (right_a - left_a)
        bounds.append((1 - weight) * left_b + weight * right_b)
    return min(bounds)


def circular_lower_bound(radial=256, angular=128):
    if radial < 1 or angular < 1:
        raise ValueError("Positive radial and angular cell counts are required.")
    taus = [Fraction(i, 40) for i in range(16, 41)]
    totals = [Fraction(0) for _ in taus]
    with arb_precision(96):
        cosines = [(arb.pi() * i / angular).cos() for i in range(angular + 1)]
        for j in range(radial):
            lines = radial_supports(j, radial, cosines)
            left = arb(j) / radial
            mean_q_squared = 2 * left**2 / (4 - left**2).sqrt()**3
            vbar = 1 / (1 + mean_q_squared).sqrt()
            vmax = Fraction(int((vbar.upper() * LINE_SCALE).ceil().unique_fmpz()), LINE_SCALE)
            mass = Fraction(2 * j + 1, 2 * radial**2)
            for i, tau in enumerate(taus):
                totals[i] += 2 * tau**3 * mass * local_bound(lines, vmax, 3 / (2 * tau))
        # For t*=K/E >=2/5 the nearest grid point differs by at most 1/80.
        penalty = 1 - Fraction(1, 32)**2 * (3 + Fraction(2, 32))
        maximum = max(Fraction(2, 25), max(totals) / penalty)
        return (2 * arb.pi() * arb(3).sqrt() * maximum.denominator / maximum.numerator).sqrt()


if __name__ == "__main__":
    lower = circular_lower_bound()
    if not lower > arb(1031) / 100:
        raise ArithmeticError("Separation threshold did not certify.")
    print(json.dumps({"radial_cells": 256, "angular_cells": 128, "precision_bits": 96,
                      "lower_bound_on_circular_coefficient": arb_record(lower)}, indent=2))
