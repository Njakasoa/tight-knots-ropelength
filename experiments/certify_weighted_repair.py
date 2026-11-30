"""Directed rational bounds for Theorem 025. Run from any directory."""

from fractions import Fraction as F
import json
from math import comb, factorial, isqrt


THRESHOLD = 10**12
ROOT_MIN, ROOT_MAX = 32_000, 32_160
DEPTH = 23
JUMPS = tuple(F(i, 1000) for i in (40, 30, 26, 23, 22, 22, 21, 21, 21, 21, 22))
LOSS = 212_000
PI_LO, PI_HI = F("3.14"), F(355, 113)


def weighted_integral_lower(degree=9):
    """Integrate 2x(1-x/11)^4 times the odd Taylor bound for exp(-25x²/32)."""
    if degree < 1 or degree % 2 == 0:
        raise ValueError("The lower Taylor bound requires a positive odd degree.")
    endpoint = F(9, 5)
    result = F(0)
    for j in range(degree + 1):
        gaussian = F(-25, 32)**j / factorial(j)
        for i in range(5):
            weight = comb(4, i) * F(-1, 11)**i
            power = 2 * j + i + 2
            result += 2 * gaussian * weight * endpoint**power / power
    return result


def transgression_upper_bound():
    """Integrate the angular primitive after splitting tube radii at 1/8."""
    r, a = F(1, 3), F(1, 8)
    y = r + a
    # For t in [0,y], 1/sqrt(1-t²) <= 1+t² by squaring.
    assert y*y + y**4 < 1
    asin_upper = y + y**3 / 3
    return (1/a-a)/(2*PI_LO) + 2*a*asin_upper/(4*PI_LO*r**3/3)


def loss_by_depth():
    losses = []
    for j in range(DEPTH):
        low, high = F(ROOT_MIN, 2**j), F(ROOT_MAX, 2**j)
        jump = JUMPS[j] if j < len(JUMPS) else 0
        z = max(jump, 1/(3*high))
        losses.append(F("0.184")*high/z + (71+380/low)/z**2)
    return tuple(losses)


def certificate():
    integral = weighted_integral_lower()
    if integral <= F(4, 5):
        raise ArithmeticError("The curvature integral does not contradict stability.")
    root = isqrt(THRESHOLD)
    length = F("6.58") * root
    radius = length / (2*PI_HI)
    sqrt3_lo, sqrt3_hi = F("1.732"), F("1.733")
    area_coefficient = 26*(2*sqrt3_hi/PI_LO-1)+5+15*sqrt3_hi/2
    if not (sqrt3_lo**2 < 3 < sqrt3_hi**2 and area_coefficient < 21
            and 8*PI_LO*sqrt3_lo > F("6.59")**2
            and F("6.59")*root-42*PI_HI > length):
        raise ArithmeticError("The curvature collar or length envelope failed.")

    delta = 290/length
    high = F("0.0094")
    gram = 6*delta + 4*high
    frame = F("0.0192")
    if not (92*PI_HI < 290 and high**2 > 2*delta
            and 1-gram > F("0.98")**2 and 1+gram < F("1.02")**2
            and gram/F("1.98") < frame):
        raise ArithmeticError("The first harmonic frame is outside its window.")
    original = high+frame
    repaired = original + F(ROOT_MAX**2, 8)/radius**2
    half_turn = ROOT_MAX/(2*radius)
    root_allowance = F("0.154")-frame-half_turn**2/6
    tolerance = F("0.154")+sum(JUMPS)
    if not (repaired < F("0.029") and half_turn < F("0.01536")
            and ROOT_MIN/(1-ROOT_MIN/length) < ROOT_MAX
            and root_allowance > 0 and root_allowance**2 > F(580, ROOT_MIN)
            and tolerance == F("0.423")
            and tolerance+F(ROOT_MAX, 2**(DEPTH+1)) < F("0.426")):
        raise ArithmeticError("The root arcs or terminal tangents miss their bounds.")

    chord_error = F("0.434")
    radial_sine, cosine_lower = F("0.029"), F("0.9995")
    g = 2*radial_sine/(1-radial_sine)
    normal_lower = F("0.496")*cosine_lower-g*radial_sine
    if not (0 < 1-chord_error**2/2 and (1-chord_error**2/2)**2 < 1-tolerance**2
            and cosine_lower**2 < 1-radial_sine**2 and F("0.496")**2 < F(1,4)-g**2
            and normal_lower > 0 and normal_lower**2 > F(5,4)*F("0.4414")**2
            and F("0.426")+half_turn < F("0.4414")):
        raise ArithmeticError("The cone normal does not exclude slope one half.")

    # Normalizing the horizontal position incurs angle <= asin(original).
    if not ((1-F("0.029")**2/2)**2 < 1-original**2
            and F("1.39")**2 < 2-2*F("0.029")
            and F("1.39")-half_turn-max(chord_error, tolerance) > F("0.94")
            and F("0.94")**3/6 > F("0.138")
            and F("1.88")*F("0.138")/2 > F(1,36)):
        raise ArithmeticError("A reversal might not force a costly chord.")
    energy = 2*(1+2*(F("2.02")/F("1.98"))**2)*290
    saving_upper = energy + (PI_HI*ROOT_MAX)**2/length
    if not (saving_upper < 3500 and LOSS*3500 < THRESHOLD//1000):
        raise ArithmeticError("The retained-center count is insufficient.")

    beta = transgression_upper_bound()
    r, cheap, height = F(1,3), F(1,6), F(3,2)
    subarc, capsule = F(8,3), F("7.22")
    if not (beta < F("2.1") and r+height+cheap == 2
            and F(5,4)*(1+r)**2 < min(height, 2-cheap-r)**2
            and (2*height)**2 > F(5,4)*subarc**2
            and (capsule-subarc-1)**2 > F(113,9)
            and 2*(capsule**2/subarc+F("13.5")+beta) < 71
            and 2*F(4,3)*capsule**3/subarc < 380
            and F("0.184")*PI_LO*sqrt3_lo > 1):
        raise ArithmeticError("The repaired passage estimate failed.")
    losses = loss_by_depth()
    worst = max(losses)
    if worst >= LOSS:
        raise ArithmeticError("A dyadic scale exceeds the loss bound.")

    hull = F("6.27")*root
    denominator = isqrt(hull.numerator//hull.denominator)
    angle = 2*PI_HI*(F("2.01")/80+F("1.2")/denominator)
    buffer = 8*PI_HI*F("0.6")+4*F("2.001")/F("0.6")
    stride = F("2.01")
    if not (F("0.9994")**2 < F("0.999")
            and 2*PI_LO*(F("0.9994")-F(1,root)) > F("6.27")
            and hull >= 80*81 and F("0.6")*denominator >= 1000
            and angle < F("0.162") and stride*(1-angle**2/8) > 2
            and buffer < F("28.5")
            and 4*PI_HI*stride+81*F("28.5")/denominator < F("26.2")):
        raise ArithmeticError("The row geometry failed at the threshold.")
    fraction = F("26.2")*LOSS/hull + F("28.5")/(denominator*F("0.138"))
    if fraction >= 1:
        raise ArithmeticError("The row insertion could exhaust the saving.")
    return {
        "exact_for_all_n_from": THRESHOLD,
        "weighted_integral_lower": str(integral),
        "weighted_integral_degree": 9,
        "stable_power_upper": "4/5",
        "area_coefficient_upper": str(area_coefficient),
        "transgression_upper": str(beta),
        "terminal_depth": DEPTH,
        "worst_loss_depth": losses.index(worst),
        "worst_loss_upper": -(-worst.numerator//worst.denominator),
        "lost_turns_per_unit_saved_upper": LOSS,
        "minimum_costly_saving": "69/500",
        "insertion_fraction_upper": str(fraction),
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
