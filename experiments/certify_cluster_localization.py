"""Directed rational certificate for the all-count local cluster argument.

The pair defect is ``F(d)=d*sqrt(1-d*d/4)``.  With tube deficit ``Q < pi/4``, endpoint
checks and concavity in ``d*d`` give the class diameter/separation window
``d<.88`` and ``d>1.795``.  A bad pair below ``1.905`` spends more than
``.580`` of the defect budget, leaving less than ``.206``; a remote pair
spends more than ``.24``.  The 143-site insertion closes the remaining case,
and the uniform budget ``pi/4+1/16`` gives ``x^2 <= n+1.28``.
"""

from fractions import Fraction as F
from math import isqrt
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments.certify_collar_counts import PI_DEN, PI_HI, PI_LO, check_pi


PI_LO = F(PI_LO, PI_DEN)
PI_HI = F(PI_HI, PI_DEN)
SQRT3_LO = F(1732050807568, 10**12)
SQRT3_HI = F(1732050807570, 10**12)

DIAMETER = F(88, 100)
CLASS_SEPARATION = F(1795, 1000)
BAD_PAIR = F(1905, 1000)
REMOTE_SEPARATION = F(1985, 1000)


def _sqrt_floor(x: F, scale: int = 10**12) -> int:
    return isqrt(x.numerator * scale * scale // x.denominator)


def sqrt_lower(x: F, scale: int = 10**12) -> F:
    return F(_sqrt_floor(x, scale), scale)


def sqrt_upper(x: F, scale: int = 10**12) -> F:
    q = _sqrt_floor(x, scale)
    return F(q if F(q, scale) ** 2 == x else q + 1, scale)


def defect_squared(d: F) -> F:
    return d * d * (1 - d * d / 4)


def endpoint_margin(d: F, budget: F) -> F:
    """Squared margin for F(d)>budget."""
    return defect_squared(d) - budget * budget


def oler_all_reps_margin() -> F:
    """Margin at x=11.96 for q=(x-1)^2+1.65(x-1)+1<n."""
    x = F(299, 25)
    return x * x - F(32, 25) - ((x - 1) ** 2 + F(165, 100) * (x - 1) + 1)


def stadium_oler_upper() -> F:
    """Oler upper bound for 1.795-separated points in the bad-pair stadium."""
    s, r = CLASS_SEPARATION, BAD_PAIR
    area = 4 * PI_HI + 4 * r
    perimeter = 4 * PI_HI + 2 * r
    return 2 * area / (SQRT3_LO * s * s) + perimeter / (2 * s) + 1


def stadium_oler_coefficients() -> tuple[F, F]:
    """The area/perimeter coefficients at the 1.905 endpoint."""
    d = BAD_PAIR
    return (2 * PI_HI / (SQRT3_LO * d * d), PI_HI / d)


def remote_oler_data() -> dict[str, F]:
    """Coefficient and endpoint margins for the remote Oler contradiction."""
    s = REMOTE_SEPARATION
    a = 2 * PI_HI / (SQRT3_LO * s * s)
    b = PI_HI / s
    aa, bb = F(921, 1000), F(1583, 1000)
    x = F(299, 25)  # sqrt(143.25)>11.96
    difference = x * x - F(32, 25) - (13 + aa * (x - 1) ** 2 + bb * (x - 1))
    derivative = 2 * (1 - aa) * x + 2 * aa - bb
    return {"a": a, "b": b, "difference_at_11_96": difference,
            "derivative_at_11_96": derivative, "a_slack": aa - a,
            "b_slack": bb - b}


def insertion_gap_upper() -> F:
    """Upper-bound p_143 - 2*pi*sqrt(144+1/4) by rational radicals."""
    # p_143 = 46+14*sqrt(3)+2*sqrt(K),
    # K = 14-2*sqrt(3)-2*sqrt(2*sqrt(3)).
    t_lo = sqrt_lower(2 * SQRT3_LO)
    k_hi = F(14) - 2 * SQRT3_LO - 2 * t_lo
    p_upper = 46 + 14 * SQRT3_HI + 2 * sqrt_upper(k_hi)
    target_lower = PI_LO * sqrt_lower(F(577))
    return p_upper - target_lower


def insertion_area_upper() -> F:
    """Upper-bound p_143^2/(4*pi)-144*pi."""
    t_lo = sqrt_lower(2 * SQRT3_LO)
    k_hi = F(14) - 2 * SQRT3_LO - 2 * t_lo
    p_upper = 46 + 14 * SQRT3_HI + 2 * sqrt_upper(k_hi)
    return p_upper * p_upper / (4 * PI_LO) - 144 * PI_LO


def certificate() -> dict[str, object]:
    """Run all local-cluster, Oler, and 143 insertion checks."""
    check_pi()
    pi_quarter = PI_HI / 4
    bad_pair_budget_left = pi_quarter - F(580, 1000)
    area_143 = insertion_area_upper()
    budget_gap_143 = F(853, 1000) - PI_LO / 4
    uniform_budget = PI_HI / 4 + F(1, 16)
    uniform_shift = F(5, 4) + F(1, 16) / PI_LO
    diameter_margin = endpoint_margin(DIAMETER, pi_quarter)
    class_margin = endpoint_margin(CLASS_SEPARATION, pi_quarter)
    bad_margin = endpoint_margin(BAD_PAIR, F(580, 1000))
    remote_margin = endpoint_margin(REMOTE_SEPARATION, F(24, 100))
    remote = remote_oler_data()
    stadium = stadium_oler_upper()
    stadium_a, stadium_b = stadium_oler_coefficients()
    insertion = insertion_gap_upper()
    checks = (
        diameter_margin > 0 and class_margin > 0 and 2 * DIAMETER < CLASS_SEPARATION
        and bad_margin > 0 and remote_margin > 0
        and bad_pair_budget_left < F(206, 1000)
        and F(580, 1000) + F(240, 1000) > pi_quarter
        and stadium_a < 1 and stadium_b < F(165, 100)
        and stadium < 13
        and remote["a"] < F(921, 1000) and remote["b"] < F(1583, 1000)
        and remote["difference_at_11_96"] > 0
        and remote["derivative_at_11_96"] > 0
        and F(299, 25) ** 2 < F(573, 4)
        and area_143 < F(853, 1000) and budget_gap_143 < F(68, 1000)
        and F(68, 1000) < F(7, 80) and uniform_budget < F(86, 100)
        and uniform_shift < F(32, 25) and 1 + F(86, 100)/PI_LO < F(32, 25)
        and SQRT3_LO**2 < 3 < SQRT3_HI**2 and insertion < F(14, 2500)
    )
    if not checks or oler_all_reps_margin() <= 0:
        raise ArithmeticError("the local cluster/Oler certificate failed")
    return {
        "tube_threshold_upper": str(pi_quarter),
        "diameter": str(DIAMETER),
        "class_separation": str(CLASS_SEPARATION),
        "bad_pair": str(BAD_PAIR),
        "remote_separation": str(REMOTE_SEPARATION),
        "diameter_squared_margin": str(diameter_margin),
        "class_squared_margin": str(class_margin),
        "bad_pair_squared_margin": str(bad_margin),
        "remote_squared_margin": str(remote_margin),
        "bad_pair_budget_left_upper": str(bad_pair_budget_left),
        "area_143_upper": str(area_143),
        "budget_gap_143_upper": str(budget_gap_143),
        "uniform_budget_upper": str(uniform_budget),
        "uniform_shift_upper": str(uniform_shift),
        "lost_representatives_upper": 12,
        "stadium_oler_upper": str(stadium),
        "stadium_oler_coefficients": [str(stadium_a), str(stadium_b)],
        "all_reps_oler_margin_at_11_96": str(oler_all_reps_margin()),
        "remote_oler": {key: str(value) for key, value in remote.items()},
        "insertion_gap_upper": str(insertion),
        "insertion_gap_upper_decimal": float(insertion),
        "n_lower": 142,
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
