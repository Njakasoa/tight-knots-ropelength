"""Rational margins for the geometric estimates of Theorem 020."""

from fractions import Fraction
import json


THRESHOLD = 10**200
BLOCK_LENGTH = 10**15
MAX_MARKED_BLOCKS = 10**20
MAX_LOST_PER_BLOCK = 2 * 10**42
TRANSLATION_RADIUS = Fraction(1, 1000)


def insertion_fits(n: int, blocks: int) -> bool:
    """Test the variable part of the saving at the worst allowed loss."""
    lost = blocks * MAX_LOST_PER_BLOCK
    if not (blocks > 0 and n > lost):
        return False
    allocated = Fraction(blocks, 10**6)
    return (9 * lost) ** 4 < (n - lost) * allocated**4


def certificate() -> dict:
    # pi < 22/7 < 4, sqrt(3) < 2 and pi > 3, sqrt(3) > 3/2.
    sqrt_n = 10**100
    kappa_squared_upper = 8 * Fraction(22, 7) * 2
    length_lower = 6 * sqrt_n - kappa_squared_upper * 912914 / 2
    if length_lower <= 5 * sqrt_n or Fraction(15, 2) ** 2 <= kappa_squared_upper:
        raise ArithmeticError("The physical length bounds do not follow.")
    if Fraction(15, 2) * sqrt_n + 16 >= 8 * sqrt_n:
        raise ArithmeticError("The upper length estimate is too large.")
    deficit_numerator = 32 + 16 * 4 * 912912
    radius_floor = 10**23
    if length_lower / 8 < radius_floor or 16**2 * 10**8 * 1000**2 >= length_lower:
        raise ArithmeticError("The comparison circle is too small or too far away.")
    energy = 10**11
    if deficit_numerator >= 10**8 or 16**2 * deficit_numerator >= energy:
        raise ArithmeticError("The physical tangent energy exceeds its budget.")

    disturbed_tangent = Fraction(3, 64)
    mark_interval = Fraction(1, 128)
    if MAX_MARKED_BLOCKS * mark_interval * disturbed_tangent**2 < energy:
        raise ArithmeticError("The tangent-energy bound permits too many marks.")
    mean_error = Fraction(11, 1000)
    variation = Fraction(2 * BLOCK_LENGTH, radius_floor)
    if variation >= mean_error or (mean_error - variation) ** 2 <= Fraction(energy, BLOCK_LENGTH):
        raise ArithmeticError("The chord direction has insufficient accuracy.")
    chord_error = 2 * mean_error
    mark_saving = mark_interval * (disturbed_tangent - chord_error) ** 2 / 2
    reversal_saving = (Fraction(7, 5) - Fraction(1, 8) - chord_error) ** 2 / 32
    if mark_saving <= Fraction(2, 10**6) or reversal_saving <= Fraction(1, 50):
        raise ArithmeticError("A geometric length saving misses its target.")

    losses_per_block = 400 * (2 * BLOCK_LENGTH + 10) ** 2 / TRANSLATION_RADIUS**3
    if losses_per_block > MAX_LOST_PER_BLOCK:
        raise ArithmeticError("The translated exceptional area costs too many turns.")
    if Fraction(44, 7) * TRANSLATION_RADIUS >= Fraction(1, 100):
        raise ArithmeticError("The translation costs more than the fixed saving.")
    # After cancelling blocks^4, the insertion test is hardest at the
    # largest number of blocks and smallest n. This covers the entire tail.
    if not insertion_fits(THRESHOLD, MAX_MARKED_BLOCKS):
        raise ArithmeticError("The variable saving does not pay for disk insertion.")
    return {
        "sufficient_multiplicity": "10^200",
        "physical_tangent_energy_upper": energy,
        "maximum_lost_turns_per_repair": str(MAX_LOST_PER_BLOCK),
        "translation_radius": str(TRANSLATION_RADIUS),
        "saving_per_mark_lower": str(mark_saving),
        "saving_in_reversal_block_lower": str(reversal_saving),
        "boundary_perimeter_loss_upper": str(Fraction(44, 7) * TRANSLATION_RADIUS),
        "threshold_margin_verified": True,
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
