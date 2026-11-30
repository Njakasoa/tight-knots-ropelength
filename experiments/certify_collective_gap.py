"""Exact numerical comparisons in the collective torus-link lower bound."""

from fractions import Fraction as F
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments.certify_multiplicity import atan_bounds


def certificate():
    # All length-error comparisons are multiplied by p; their largest
    # upper bounds occur at p=1 when t=10^-12/p² and e=2·10^-5/p.
    t, root_t, e, eta = F(1, 10**12), F(1, 10**6), F(2, 10**5), F(1, 250)
    circle_error = (1+t)*(16*t + 10*root_t) + t
    if root_t**2 != t or not circle_error < e:
        raise ArithmeticError("The circle approximation has insufficient margin.")
    if not (3*e < eta and (1+t)*F(3, 2) < 2):
        raise ArithmeticError("The interval does not fit in the cylinder.")
    pi_lower = 16*atan_bounds(5, 8)[0] - 4*atan_bounds(239, 4)[1]
    sqrt3_upper = F(1351, 780)
    if not sqrt3_upper**2 > 3:
        raise ArithmeticError("Invalid square-root upper bound.")
    required = F(99, 100)*pi_lower/(2*sqrt3_upper)*F(7, 6)*(1-3*e/eta)
    available = (1+e+2*eta)**2
    if not available < F("1.017") < F("1.031") < required:
        raise ArithmeticError("No contradiction for singly linked circles.")
    # Cancel the common pi/p in the volume comparison for p>=2.
    if not (3*e < F(1, 1000) and F(99, 100)/(2*sqrt3_upper) > F(72, 1000)):
        raise ArithmeticError("No contradiction for multiply linked circles.")
    return {"relative_asymptotic_margin": "10^-14 / p^2",
            "single_link_required_lower": str(required),
            "single_link_available_upper": str(available),
            "circle_error_times_p_upper": str(circle_error)}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
