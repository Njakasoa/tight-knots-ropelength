"""Directed rational checks for the signed-collar dyadic repair at 10^14."""

from fractions import Fraction as F
import json
from math import isqrt


THRESHOLD = 10**14
ROOT_MIN, ROOT_MAX = 20_000, 20_010
JUMPS = tuple(F(x, 1000) for x in (35, 20, 14, 11, 10, 9, 9, 9, 9, 9))
DEPTH = 19
LOSS = 1_600_000


def loss_by_depth():
    """Upper endpoints enlarge the fan and weaken the costly-chord cutoff."""
    losses = []
    for j in range(DEPTH):
        lo, hi = F(ROOT_MIN, 2**j), F(ROOT_MAX, 2**j)
        jump = JUMPS[j] if j < len(JUMPS) else F(0)
        z = max(jump, F(1, 5) / hi)
        losses.append(F("2.6") * hi / z + (99 + 576 / lo) / z**2)
    return losses


def certificate():
    pi_lo, pi_hi = F("3.14"), F(22, 7)
    root = isqrt(THRESHOLD)
    length = 5 * root
    radius = length / (2 * pi_hi)
    if not (8*pi_lo*F("1.7") > 36 and 8*pi_hi*F("1.733") < 49
            and root > 80*pi_hi):
        raise ArithmeticError("The length envelope is insufficient.")
    delta = F(528, length)
    high = F("0.0046")
    gram = 6*delta + 4*high
    frame = F("0.0095")
    if not (168*pi_hi <= 528 and high**2 > 2*delta
            and 1-gram > F("0.99")**2 and 1+gram < F("1.01")**2
            and gram/F("1.99") < frame and frame+high < F("0.0145")):
        raise ArithmeticError("The first harmonic frame is outside its window.")
    total_energy = 2*(1+2*(F("2.01")/F("1.99"))**2)*528
    if not (total_energy < 3255 and 2*528 < 1060
            and ROOT_MIN/(1-F(ROOT_MIN, length)) < ROOT_MAX):
        raise ArithmeticError("Energy or root length bound failed.")
    half_turn = ROOT_MAX/(2*radius)
    root_tolerance = F("0.242")
    allowance = root_tolerance-frame-half_turn
    tolerance = root_tolerance+sum(JUMPS)
    if not (allowance > 0 and allowance**2 > F(1060, ROOT_MIN)
            and tolerance == F("0.377")
            and tolerance+F(ROOT_MAX, 2**(DEPTH+1)) < F("0.405")):
        raise ArithmeticError("The means or terminal tangents exceed their bounds.")

    chord_error = F("0.386")
    unit_error = F("0.407")
    position = F("0.0145")+2*ROOT_MAX/radius
    if not (1-chord_error**2/2 > 0
            and (1-chord_error**2/2)**2 < 1-tolerance**2
            and F("0.405")+half_turn < unit_error and position < F("0.02")):
        raise ArithmeticError("Position or unit tangent error bound failed.")
    radial = unit_error+2*position
    horizontal = 1-radial**2/2
    slope = 2*position/(1-position)
    angular_slope = (unit_error+slope*radial)/horizontal
    if not (horizontal > 0 and slope**2+angular_slope**2 < F(1, 4)):
        raise ArithmeticError("The graph slope may exceed one half.")
    reversal = F("1.38")
    if not (reversal**2 < 2-4*F("0.0145")
            and reversal-half_turn-tolerance > F("0.88")
            and reversal-half_turn-chord_error > F("0.86")
            and F("0.86")**3/6 > F("0.1")
            and F("1.76")*F("0.1")/2 > F("0.1")**2):
        raise ArithmeticError("The reversal may lack a costly interval.")

    if F("2.6")**2 <= F(9, 2)**2/3:
        raise ArithmeticError("Fan area coefficient was rounded down.")
    losses = loss_by_depth()
    max_loss = max(losses)
    if max_loss >= LOSS:
        raise ArithmeticError("The passage loss can exceed the available budget.")
    saving = total_energy+(pi_hi*ROOT_MAX)**2/length
    if not (saving < 3400 and LOSS*3400 < F(THRESHOLD, 100)):
        raise ArithmeticError("Too few centers may survive.")

    hull = 6*root
    # Short rows with stride 2.01, batch floor(p/100), buffer sqrt(p).
    sqrt_hull_lo = isqrt(hull)
    angle = 2*pi_hi*(F("2.01")/100 + F(2, sqrt_hull_lo))
    if not (F("0.994")**2 < F("0.99") and
            2*pi_lo*(F("0.994")-F(1, root)) > 6
            and angle < F("0.13") and F("2.01")*(1-angle**2/8) > 2
            and hull >= 10100 and sqrt_hull_lo >= 1000
            and 4*pi_hi*F("2.01")+F(34*101, sqrt_hull_lo) < 26):
        raise ArithmeticError("The planar row parameters fail.")
    if not (F(26*LOSS, hull) < F("0.70")
            and F(34, sqrt_hull_lo) < F("0.005")):
        raise ArithmeticError("The insertion can use up the saving.")
    worst = losses.index(max_loss)
    return {
        "threshold": THRESHOLD,
        "terminal_depth": DEPTH,
        "worst_loss_depth": worst,
        "worst_loss_upper": -(-max_loss.numerator//max_loss.denominator),
        "loss_per_costly_saving": LOSS,
        "max_variable_cost_fraction": "0.70",
        "max_additive_cost": "0.005",
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
