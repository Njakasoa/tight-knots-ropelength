from fractions import Fraction

from experiments.certify_focal_cylinder import certificate


def test_focal_encounter_with_room_for_two_interior_stems():
    result = certificate()
    remainder = Fraction(result["tangent_remainder_per_squared_parameter_chord"])
    assert Fraction(result["required_upper_bound"]) - remainder == Fraction(3, 160)
    assert Fraction(result["projected_boundary_radius_squared_lower_bound"]) > 12**2
    assert Fraction(result["focal_cost"]) == Fraction(1, 2)
