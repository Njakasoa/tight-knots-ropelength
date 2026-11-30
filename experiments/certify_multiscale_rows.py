"""Exact rational bounds for the mixed-subdivision component packing theorem."""

from fractions import Fraction as F
import json
from math import factorial, isqrt


THRESHOLD = 2**36
ROOT_MIN, ROOT_MAX = 7350, 7382
ARITIES = (3, 3) + (5,) * 8
JUMPS = tuple(F(x, 10000) for x in (758, 614, 810, 791, 808)) + (F(0),) * 5
PI_LO, PI_HI = F("3.14159"), F(355, 113)


def sqrt_bounds(value):
    """Outward square-root bounds to nine decimal places."""
    value = F(value)
    scale = 10**9
    low = isqrt(value.numerator * scale**2 // value.denominator)
    return F(low, scale), F(low + 1, scale)


def sin_lower(x):
    return x - x**3 / 6 + x**5 / 120 - x**7 / 5040


def loss_by_depth():
    scale = 1
    bounds = []
    for arity, jump in zip(ARITIES, JUMPS):
        low, high = F(ROOT_MIN, scale), F(ROOT_MAX, scale)
        z = max(jump / sqrt_bounds(arity - 1)[1], F("0.30") / high)
        bounds.append(F("0.184") * high / z + (82 + 188 / low) / z**2)
        scale *= arity
    return bounds


def certificate():
    root = isqrt(THRESHOLD)
    length = F("6.58") * root
    radius = length / (2 * PI_HI)
    delta = 290 / length
    if not (root**2 == THRESHOLD and 8 * PI_LO * F("1.732") > F("6.59")**2
            and F("6.59") * root - 42 * PI_HI > length and 92 * PI_HI < 290):
        raise ArithmeticError("Length and deficit envelope failed.")

    gram = 6 * delta + sqrt_bounds(6 * delta)[1]
    frame = gram / (1 + sqrt_bounds(1 - gram)[0])
    high_mode = sqrt_bounds(2 * delta)[1]
    half_angle = ROOT_MAX / (2 * radius)
    position = high_mode + frame
    repaired = position + F(ROOT_MAX**2, 8) / radius**2
    phase = F("0.027")
    # The exponential lower sum implies -log(2*phase/pi) < 4.1.
    exp_lower = sum(F("4.1")**k / factorial(k) for k in range(13))
    mean_multiplier = 1 + phase * F("5.1") / PI_LO
    if not (exp_lower > PI_HI / (2 * phase) and 290 * mean_multiplier < 304
            and frame < F("0.0166") and position < F("0.035")
            and ROOT_MIN / (1 - ROOT_MIN / length) < ROOT_MAX
            and 2 * half_angle < phase and half_angle < F("0.01345")
            and repaired < F("0.0351")
            and sqrt_bounds(F(304, ROOT_MIN))[1] + F("0.0166")
                + half_angle**2 / 6 < F("0.2203")):
        raise ArithmeticError("The root Fourier or position bound failed.")

    allowance = F("0.2203") + sum(JUMPS)
    division = 1
    for arity in ARITIES:
        division *= arity
    epsilon, slope = F("0.0351"), F("0.79")
    radial = 2 * epsilon / (1 - epsilon)
    normal = (sqrt_bounds(slope**2 - radial**2)[0]
              * sqrt_bounds(1 - epsilon**2)[0] - radial * epsilon)
    c = sqrt_bounds(1 + slope**2)[1]
    if not (allowance == F("0.5984")
            and allowance + F(ROOT_MAX, 2 * division) < F("0.600")
            and normal / c > F("0.600") + half_angle
            and (F("0.600") + half_angle)**2 + epsilon**2 < 1):
        raise ArithmeticError("Termination, azimuth or cone slope failed.")

    r, height, cheap, split = F(1, 4), F(8, 5), F("0.15"), F(1, 10)
    asin_r, asin_split = F("0.2527"), F("0.358")
    volume = 4 * PI_LO * r**3 / 3
    beta = (1 / split - split) / (2 * PI_LO) + 2 * split * asin_split / volume
    wall = 2 * height * 2 * asin_r / volume
    capsule = (2 + 2 * r) * c + 2
    if not (r + height + cheap == 2 and c * (1 + r) < height
            and r + c * (1 + r) < 2 - cheap
            and sin_lower(asin_r) > r and sin_lower(asin_split) > r + split
            and beta < F("2.7") and 2 * (beta + wall + capsule**2 / 2) < 82
            and F(4, 3) * capsule**3 < 188
            and PI_LO * F("1.732") * F("0.184") > 1):
        raise ArithmeticError("Passage or signed area coefficient failed.")

    theta = F("0.875")
    # acos(0.035) > pi/2 - 0.0351 and asin(0.599) < 0.643.
    saving = F("0.107")
    sin_upper = theta - theta**3 / 6 + theta**5 / 120
    energy = 2 * (1 + 2 * (F("2.017") / F("1.983"))**2) * 290
    if not (sin_lower(F("0.0351")) > F("0.035")
            and sin_lower(F("0.643")) > F("0.599")
            and PI_LO / 2 - F("0.0351") - half_angle - F("0.643") > theta
            and theta - sin_upper > saving and theta * saving / 2 > cheap**2
            and frame < F("0.017") and energy + (PI_HI * ROOT_MAX)**2 / length < 2500):
        raise ArithmeticError("Reversal saving or total saving bound failed.")

    costs = loss_by_depth()
    hull = F("6.26") * root
    ratio = 8 * PI_HI * 54000 / (hull - 2) + 8 * sqrt_bounds(2 * PI_HI / hull)[1] / saving
    if not (max(costs) < 54000 and 54000 * 2500 < F("0.002") * THRESHOLD
            and 2 * PI_LO * (sqrt_bounds(F("0.998"))[0] - F(1, root)) > F("6.26")
            and ratio < 1):
        raise ArithmeticError("Center retention or row insertion failed.")
    return {
        "exact_for_all_n_from": THRESHOLD,
        "root_lengths": [ROOT_MIN, ROOT_MAX],
        "worst_depth": costs.index(max(costs)),
        "loss_per_saved_length_ceiling": -(-max(costs).numerator // max(costs).denominator),
        "positive_saving_lower": str(saving),
        "insertion_fraction_upper": str(ratio),
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
