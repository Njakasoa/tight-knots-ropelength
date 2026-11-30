"""Check the rational constants in the stable-disk and bounded-error proofs."""

from fractions import Fraction
import json

if __package__:
    from .certify_multiplicity import atan_bounds
else:
    from certify_multiplicity import atan_bounds


def certificate():
    # Bound the exponential past its sixteenth Taylor term by a geometric tail.
    term = partial = Fraction(1)
    for k in range(1, 17):
        term *= Fraction(5, k)
        partial += term
    exp5_upper = partial + term*Fraction(5, 17)/(1-Fraction(5, 18))

    search_radius = 50
    curvature_depth = 200
    local_factor = Fraction(search_radius, search_radius-1)
    energy_lower = 1 - Fraction(5, 12)*local_factor**4
    log_width = 5
    energy_upper = (Fraction(4, 3)*(1+2*log_width)-1)/log_width**2
    if search_radius + exp5_upper >= curvature_depth or energy_lower <= energy_upper:
        raise ArithmeticError("The curvature contradiction has insufficient margin.")

    # For a minimal surface |A| bounds each principal curvature by |A|/sqrt(2).
    shape_bound = Fraction(3, 4)
    inverse_bound = 1/(1-shape_bound)
    collar_width = curvature_depth+8
    cutoff_depth = curvature_depth+2+Fraction(1, 4)
    if 2*shape_bound**2 < 1 or collar_width-1-inverse_bound <= cutoff_depth:
        raise ArithmeticError("A normal lift could reach the side of the cylinder.")

    # Wall area per unit boundary length is bounded by the integral of
    # 1+shape_bound*abs(t) over [-1,1]. Coarea bounds length by twice collar area.
    wall_width_bound = 3
    if 2+shape_bound > wall_width_bound:
        raise ArithmeticError("The wall-area factor is too small.")
    a_lo, a_hi = atan_bounds(5, 8)
    b_lo, b_hi = atan_bounds(239, 4)
    pi_lo, pi_hi = 16*a_lo-4*b_hi, 16*a_hi-4*b_lo
    intersection_factor = 3
    if 8/pi_lo >= intersection_factor:
        raise ArithmeticError("The translation bound is too small.")
    collar_area_per_length = collar_width+collar_width**2
    event_budget = intersection_factor*(1+2*wall_width_bound)*collar_area_per_length
    count_constant = event_budget + 2  # Oler adds L/4+1, and L >= 2*pi.
    sqrt3_upper = Fraction(26, 15)
    if sqrt3_upper**2 < 3 or 4*pi_hi*sqrt3_upper*count_constant >= 20_000_000:
        raise ArithmeticError("The stated length error does not follow.")
    return {
        "energy_lower_over_pi": str(energy_lower),
        "energy_upper_over_pi": str(energy_upper),
        "curvature_depth": curvature_depth,
        "collar_width": collar_width,
        "count_linear_coefficient": count_constant,
        "lower_additive_error_less_than": 20_000_000,
        "upper_additive_error": "4*pi",
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
