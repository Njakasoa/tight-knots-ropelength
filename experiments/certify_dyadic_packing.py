"""Directed rational comparisons for the complete large-count tail in Theorem 022."""

from fractions import Fraction as F
import json
from math import isqrt


THRESHOLD = 10**25
BLOCK = 6 * 10**9
BLOCK_UPPER = 601 * 10**7
ENERGY = 250_000_000
JUMP = F("0.0018")
TURN_ALLOWANCE = F("0.045")
LEAF_LENGTH = F("0.08")


def loss_per_saving():
    fan = BLOCK_UPPER / TURN_ALLOWANCE
    arclength = 2 / JUMP**2
    arcs = arclength / LEAF_LENGTH
    return F(9, 2) * fan + 158 * arclength + 2304 * arcs


def certificate():
    """Use lower endpoints for positive denominators throughout the tail."""
    root = isqrt(THRESHOLD)
    pi_lo, pi_hi = F("3.14"), F(22, 7)
    length = 5 * root
    radius = length / (2 * pi_hi)
    kappa_sq_hi = 8 * pi_hi * F("1.733")
    if not (6**2 < 8 * pi_lo * F("1.7") < kappa_sq_hi < 7**2
            and root > kappa_sq_hi * 912914 / 2 and root > 4 * pi_hi):
        raise ArithmeticError("The physical length envelope is insufficient.")

    deficit_times_length = 8 * pi_hi + 4 * pi_hi * 2 * F("1.733") * 912912
    delta = deficit_times_length / length
    higher = F("0.002281")  # upper bound for sqrt(2 delta)
    gram = 6 * delta + 4 * higher
    rms_factor = 2 * (1 + 2 * (F("2.01") / F("1.99"))**2)
    if not (deficit_times_length < 4 * 10**7 and higher**2 > 2 * delta
            and gram < F("0.0092") and 1 - gram > F("0.99")**2
            and 1 + gram < F("1.01")**2 and rms_factor * deficit_times_length < ENERGY
            and higher + gram / F("1.99") < F("0.007")):
        raise ArithmeticError("The Fourier frame misses its stated accuracy.")

    # L/floor(L/B) <= B/(1-B/L), decreasing with the lower bound on L.
    if BLOCK / (1 - F(BLOCK, length)) >= BLOCK_UPPER:
        raise ArithmeticError("A root interval can exceed the length allowance.")
    half_turn = BLOCK_UPPER / (2 * radius)
    if (F("0.21") - half_turn)**2 <= F(ENERGY, BLOCK):
        raise ArithmeticError("A root mean may exceed the initial tolerance.")
    depth = 0
    while F(BLOCK_UPPER, 2**depth) > LEAF_LENGTH:
        depth += 1
    tolerance = F("0.21") + 2 * TURN_ALLOWANCE + depth * JUMP
    if not (depth <= 37 and tolerance < F("0.367")):
        raise ArithmeticError("The dyadic tolerances exceed their budget.")
    # On a retained leaf the largest mean-to-point error is half its length.
    # At a chord, normalize its velocity using its angle with the root tangent.
    chord_error = F("0.375")
    if (1 - chord_error**2 / 2)**2 >= 1 - tolerance**2:
        raise ArithmeticError("The chord unit direction is insufficiently accurate.")
    unit_error = max(tolerance + LEAF_LENGTH / 2, chord_error) + half_turn
    position = F("0.007") + 2 * BLOCK_UPPER / radius
    phi_error = 2 * position
    horizontal = 1 - unit_error**2 / 2 - phi_error
    slope = 2 * position / (1 - position)
    radial_speed = unit_error + phi_error
    angular_slope = (unit_error + slope * radial_speed) / horizontal
    if horizontal <= 0 or slope**2 + angular_slope**2 >= F(1, 4):
        raise ArithmeticError("The repaired cone graph can be too steep.")
    # In an interval of radius 1/100 about a reversal, every original tangent
    # is far from the reference and thus lies on a replaced interval.
    reversal = F("1.39")
    nearby = reversal - F(1, 100) * (1 + 1 / radius)
    if (reversal**2 >= 2 - 4 * F("0.007") or nearby <= unit_error
            or F(1, 100) * (nearby - unit_error)**2 <= F(1, 1000)):
        raise ArithmeticError("Azimuth reversal may save too little length.")
    saving_upper = ENERGY + (pi_hi * BLOCK_UPPER)**2 / length
    if saving_upper >= 3 * 10**8:
        raise ArithmeticError("The upper bound on saved length is too large.")

    r, c_hi = F(1, 3), F("1.119")
    if not (c_hi**2 > F(5, 4) and c_hi * (1 + r) < F(3, 2)
            and r + c_hi * (1 + r) < 2 and F(3, 2) + r < 2):
        raise ArithmeticError("The original graph fails the translated-prism tests.")
    angle = F("0.34")
    if angle - angle**3 / 6 <= r or 2 * angle >= F(9, 2) * 4 * pi_lo * r**3 / 3:
        raise ArithmeticError("The averaged intersection constant is too small.")
    bound = 620_000_000_000
    if loss_per_saving() >= bound or bound * saving_upper >= F(THRESHOLD, 100):
        raise ArithmeticError("Too many passages can be lost.")
    # m > .99n, and sqrt(.99) > .994. Divide by sqrt(n) first.
    if F("0.994")**2 >= F("0.99") or 2 * pi_lo * (F("0.994") - F(1, root)) <= 6:
        raise ArithmeticError("The starting planar hull is too small.")
    hull_floor = 6 * root
    variable = F(26 * bound, hull_floor)
    if hull_floor < 10**10 or variable >= F("0.86") or 34**2 >= F(1, 10**10) * hull_floor:
        raise ArithmeticError("The cost of a row exceeds the repair saving.")
    return {
        "exact_for_all_n_from": str(THRESHOLD),
        "maximum_dyadic_depth": depth,
        "tangent_energy_upper": ENERGY,
        "lost_turns_per_unit_saved_upper": str(bound),
        "row_variable_cost_per_unit_saved_upper": "0.86",
        "row_fixed_cost_upper": "0.00001",
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
