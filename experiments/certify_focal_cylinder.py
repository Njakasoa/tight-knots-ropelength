"""Exact bounds in the twice-linked cylinder example of Theorem 017."""

from fractions import Fraction
import json


def certificate():
    scale = 1024
    matrix_norm_bound = 4
    # H and its inverse have the same squared Frobenius norm.
    frobenius_squared = 1 + 3**2 + 1
    if frobenius_squared >= matrix_norm_bound**2:
        raise ArithmeticError("The ellipse distortion bound failed.")

    ellipse_error = Fraction(matrix_norm_bound**3, 2 * scale)
    # An ambient chord below two has a parameter chord below sqrt(8).
    # Its half-angle has sine at most 6/R, so its cosine exceeds 1/2.
    if Fraction(6, scale)**2 >= Fraction(3, 4):
        raise ArithmeticError("The short chord need not use the shorter arc.")
    # The square of the midpoint cosine is below 1/2, hence |cot| < 1.
    if Fraction(8, scale)**2 >= Fraction(1, 2):
        raise ArithmeticError("The midpoint tangent estimate failed.")
    near_error = Fraction(1, 1 + (3 - 1)**2)
    far_error = Fraction(1, 1 + 16)
    chord_error = ellipse_error + max(near_error, far_error)
    if chord_error >= Fraction(1, 4):
        raise ArithmeticError("The tangent balls do not certify unit reach.")

    projection_radius_squared = Fraction(scale**2, 2 * matrix_norm_bound**2)
    if projection_radius_squared <= (10 + 2)**2:
        raise ArithmeticError("The second interior stem lacks clearance.")
    return {
        "ellipse_scale": scale,
        "tangent_remainder_per_squared_parameter_chord": str(chord_error),
        "required_upper_bound": "1/4",
        "projected_boundary_radius_squared_lower_bound": str(projection_radius_squared),
        "focal_cost": str(Fraction(1, 2)),
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
