"""Rational margins for crossing clearance and the slab trefoil."""

from fractions import Fraction
import json


def certificate():
    scale = 40
    vertical_amplitude = Fraction(3, 2)
    double_point_height = 2 * vertical_amplitude
    clearance_squared = 4 - (double_point_height / 2) ** 2
    opposite_chord_lower = double_point_height * (1 - Fraction(9, 2 * scale**2))
    acceleration_upper = 33 * scale + 9 * vertical_amplitude
    tangent_remainder = Fraction(17, scale)
    if clearance_squared < 1 or opposite_chord_lower <= 2:
        raise ArithmeticError("A crossing or a far parameter chord lacks clearance.")
    if acceleration_upper >= 34 * scale or tangent_remainder >= Fraction(1, 2):
        raise ArithmeticError("A local trefoil chord could enter a unit tangent ball.")
    return {
        "slab_width": str(double_point_height),
        "squared_seam_clearance_lower_bound": str(clearance_squared),
        "far_chord_contradiction_lower_bound": str(opposite_chord_lower),
        "tangent_remainder_per_squared_chord": str(tangent_remainder),
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
