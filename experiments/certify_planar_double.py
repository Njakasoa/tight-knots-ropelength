"""Check the explicit two-pass equality example using exact rational bounds."""

import json
from fractions import Fraction


def certificate():
    # pi < 22/7 bounds both derivatives of the cubic transition.
    pi_upper = Fraction(22, 7)
    slope = 3*pi_upper/32
    acceleration = slope**2 + 6*pi_upper/16**2
    if not (slope < Fraction(1, 3) and acceleration < 1):
        raise ArithmeticError("The twist violates the derivative estimates.")
    # Labels refer to physical stems at z=0; inner stems exchange x at the bottom.
    top = ((0, 2), (1, 3))
    bottom = ((0, 3), (1, 2))
    matches = [dict(pairs + tuple((b, a) for a, b in pairs)) for pairs in (top, bottom)]
    order = [0]
    for step in range(4):
        order.append(matches[step % 2][order[-1]])
    if order[-1] != 0 or len(set(order[:-1])) != 4:
        raise ArithmeticError("The four stems do not make one circuit.")
    orientation = {stem: (-1)**step for step, stem in enumerate(order[:-1])}
    linking_number = orientation[0] + orientation[1]
    if linking_number != 2:
        raise ArithmeticError("The two interior crossings must have the same sign.")
    return {"linking_number": linking_number, "stem_circuit": order,
            "twist_speed_upper": str(slope), "curvature_upper_on_twist": str(acceleration),
            "analytic_conclusions": {"union_reach": 1, "planar_component_length": "4*pi + 4"}}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
