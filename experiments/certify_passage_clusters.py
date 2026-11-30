"""Rational comparisons for the 142-site passage bound and its Oler corollary."""

from fractions import Fraction
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments.certify_collar_counts import PI_DEN, PI_HI, PI_LO, check_pi


SIGMA = Fraction(193, 100)
ALPHA = Fraction(51, 100)
ETA = Fraction(49, 100)


def squared_defect(distance):
    """Squared area minus half-perimeter for two overlapping unit disks."""
    return distance**2 * (1 - distance**2 / 4)


def certificate():
    check_pi()  # Machin's formula with alternating series error bounds.
    pi_lo, pi_hi = Fraction(PI_LO, PI_DEN), Fraction(PI_HI, PI_DEN)
    root_lo, root_hi = Fraction("1.732050807568"), Fraction("1.732050807570")
    if not root_lo**2 < 3 < root_hi**2:
        raise ArithmeticError("sqrt(3) bracket failed")

    perimeter = 44 + 18 * root_hi
    excess = perimeter**2 / (4 * pi_lo) - 143 * pi_lo
    pair_margin = min(map(squared_defect, (ALPHA, SIGMA))) - ETA**2
    length_margin = 2 * pi_lo - (1 - SIGMA / 2) * perimeter
    if not (excess < ETA and pair_margin > 0 and 2 * ALPHA < SIGMA and length_margin > 0):
        raise ArithmeticError("142-site comparison failed")

    # For x = sqrt(n+1+.49/pi), the Oler count is bounded by
    # a(x-1)^2 + b(x-1) + 1, whereas n > x^2 - 1.16.
    a, b = Fraction("0.975"), Fraction("1.63")
    if not (2 * pi_hi / (root_lo * SIGMA**2) < a and pi_hi / SIGMA < b
            and ETA / pi_lo < Fraction("0.16")):
        raise ArithmeticError("Oler coefficient comparison failed")
    value = 11**2 - Fraction("1.16") - (100 * a + 10 * b + 1)
    slope = 22 - 20 * a - b
    if not (value > 0 and slope > 0 and 1 - a > 0):
        raise ArithmeticError("Oler comparison does not hold on [11,infinity)")
    return {
        "excess_upper": str(excess),
        "separation_squared_margin": str(pair_margin),
        "length_margin_lower": str(length_margin),
        "oler_difference_at_11": str(value),
        "oler_derivative_at_11": str(slope),
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
