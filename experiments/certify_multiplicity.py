"""Check the constants and finite consequences of the triangle-prism bound."""

import json
from fractions import Fraction


def atan_bounds(denominator, terms):
    """Bound atan(1/denominator) between consecutive alternating sums."""
    partial = sum(
        (Fraction((-1)**i, (2*i+1)*denominator**(2*i+1)) for i in range(terms)),
        Fraction(0),
    )
    following = partial + Fraction((-1)**terms, (2*terms+1)*denominator**(2*terms+1))
    return min(partial, following), max(partial, following)


def certificate():
    a_lo, a_hi = atan_bounds(5, 8)
    b_lo, b_hi = atan_bounds(239, 4)
    # Machin's identity pi = 16 atan(1/5) - 4 atan(1/239).
    pi_lo, pi_hi = 16*a_lo - 4*b_hi, 16*a_hi - 4*b_lo
    sqrt3_lo = Fraction(265, 153)
    if not (pi_lo > 3 and sqrt3_lo**2 < 3):
        raise ArithmeticError("Invalid lower bounds for pi or sqrt(3).")
    if not (8/pi_lo < 3 and Fraction(128, 3) < 43):
        raise ArithmeticError("Intersection or neighborhood constant exceeded.")
    if not Fraction(1, 2) + 1/(2*pi_lo) < Fraction(2, 3):
        raise ArithmeticError("Fan radius bound failed.")
    rows = []
    for k, x in [(Fraction("6.5"), 10**4), (Fraction("6.58"), 10**5),
                 (Fraction("6.596"), 10**6)]:
        # x <= n^(1/4), m = ceil(n^(1/4)). Divide (1) by n.
        correction = (3*k**2 + Fraction(56, 3)*k)/x
        correction += Fraction(98, 3)*k/x**2 + Fraction(43, x**3) + Fraction(43, x**4)
        envelope = k**2/(8*pi_lo*sqrt3_lo) + correction
        if not envelope < 1:
            raise ArithmeticError("Finite exclusion threshold was not certified.")
        rows.append({"multiplicity_at_least": x**4, "length_over_sqrt_n_exceeds": str(k),
                     "contradiction_upper": str(envelope)})
    if not 2*sqrt3_lo/pi_hi > Fraction("1.05")**2:
        raise ArithmeticError("The leading improvement did not exceed five percent.")
    return {"finite_bounds": rows, "leading_coefficient": "sqrt(8*pi*sqrt(3))",
            "classical_coefficient": "2*pi"}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
