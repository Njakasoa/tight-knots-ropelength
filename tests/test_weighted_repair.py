"""Independent Arb checks for the weighted-repair certificate.

The experiment module deliberately stores the certificate as exact rational
arithmetic.  These tests repeat the analytic inequalities with independent
Arb expressions, so a changed rational transcription cannot make the suite
green by itself.
"""

from __future__ import annotations

from fractions import Fraction as F

from experiments.certify_weighted_repair import (
    certificate,
    loss_by_depth,
    transgression_upper_bound,
    weighted_integral_lower,
)
from src.certification.arb_backend import arb, arb_precision


def _q(numerator: int | F, denominator: int = 1):
    """Create an Arb rational without passing through a binary float."""

    if isinstance(numerator, F):
        return arb(numerator.numerator) / arb(numerator.denominator)
    return arb(numerator) / arb(denominator)


def _directed_riemann_bounds(intervals: int = 512):
    """Bound the integral by products of endpoint bounds on each mesh cell."""

    endpoint = _q(9, 5)
    width = endpoint / intervals
    lower, upper = arb(0), arb(0)
    for index in range(intervals):
        left, right = width * index, width * (index + 1)
        exponent_left = (-_q(25, 32) * left**2).exp()
        exponent_right = (-_q(25, 32) * right**2).exp()
        lower_cell = 2 * left * (1 - right / 11) ** 4 * exponent_right
        upper_cell = 2 * right * (1 - left / 11) ** 4 * exponent_left
        lower += width * lower_cell
        upper += width * upper_cell
    return lower, upper


def test_weighted_integral_is_independently_above_four_fifths() -> None:
    """A directed endpoint mesh independently confirms the Taylor certificate."""

    with arb_precision(192):
        riemann_lower, riemann_upper = _directed_riemann_bounds()
        proof_lower = _q(weighted_integral_lower())
        assert riemann_lower.lower() > _q(4, 5)
        # The Taylor lower bound is below an independently computed upper
        # enclosure of the integral, as required for a consistent certificate.
        assert proof_lower < riemann_upper.upper()
        assert proof_lower > _q(4, 5)


def test_transgression_uses_an_independent_arb_asin_bound() -> None:
    """Check both the actual Arb value and the elementary majorant used in the proof."""

    with arb_precision(192):
        r, a = _q(1, 3), _q(1, 8)
        y = r + a
        pi = arb.pi()
        actual = (1 / a - a) / (2 * pi) + 2 * a * y.asin() / (4 * pi * r**3 / 3)

        # Since y^2+y^4<1, 1/sqrt(1-t^2) <= 1+t^2 on [0,y], hence
        # asin(y) <= y+y^3/3.  Use a lower bound for pi in the majorant.
        assert y**2 + y**4 < 1
        pi_lower = _q(314, 100)
        asin_majorant = y + y**3 / 3
        elementary = (1 / a - a) / (2 * pi_lower) + 2 * a * asin_majorant / (
            4 * pi_lower * r**3 / 3
        )
        assert actual.upper() < _q(21, 10)
        assert elementary.upper() < _q(21, 10)
        assert _q(transgression_upper_bound()) < _q(21, 10)


def test_area_frame_repair_and_cone_angle_margins() -> None:
    """Recompute the scale-free geometric margins with outward Arb bounds."""

    threshold = 10**12
    root_min, root_max = 32_000, 32_160
    with arb_precision(192):
        pi_lower, pi_upper = _q(314, 100), _q(355, 113)
        sqrt3_lower, sqrt3_upper = _q(1732, 1000), _q(1733, 1000)
        assert sqrt3_lower**2 < 3 < sqrt3_upper**2

        area = 26 * (2 * sqrt3_upper / pi_lower - 1) + 5 + 15 * sqrt3_upper / 2
        assert area < 21
        assert 8 * pi_lower * sqrt3_lower > _q(659, 100) ** 2
        assert 92 * pi_upper < 290

        length = _q(658, 100) * _q(threshold).sqrt()
        delta = _q(290) / length
        high_position = _q(94, 10_000)
        gram_error = 6 * delta + 4 * high_position
        frame_error = _q(192, 10_000)
        assert high_position**2 > 2 * delta
        assert 1 - gram_error > _q(98, 100) ** 2
        assert 1 + gram_error < _q(102, 100) ** 2
        assert gram_error / _q(198, 100) < frame_error

        radius_lower = length / (2 * pi_upper)
        original_position = high_position + frame_error
        repaired_position = original_position + _q(root_max**2, 8) / radius_lower**2
        half_turn = _q(root_max) / (2 * radius_lower)
        assert repaired_position < _q(29, 1000)
        assert half_turn < _q(1536, 100_000)

        root_allowance = _q(154, 1000) - frame_error - half_turn**2 / 6
        assert root_allowance**2 > _q(580, root_min)
        assert _q(root_min) / (1 - _q(root_min) / length) < root_max

        jump_numerators = (40, 30, 26, 23, 22, 22, 21, 21, 21, 21, 22)
        exact_tolerance = F(154, 1000) + sum((F(j, 1000) for j in jump_numerators), F(0))
        assert exact_tolerance == F(423, 1000)
        tangent_tolerance = _q(exact_tolerance)
        assert tangent_tolerance + _q(root_max, 2**24) < _q(426, 1000)

        radial_sine = _q(29, 1000)
        g = 2 * radial_sine / (1 - radial_sine)
        cone_normal = (
            (_q(1, 4) - g**2).sqrt() * (1 - radial_sine**2).sqrt() - g * radial_sine
        ) / _q(5, 4).sqrt()
        assert cone_normal > _q(4414, 10_000)
        assert _q(426, 1000) + half_turn < _q(4414, 10_000)


def test_finite_cone_flux_margin_at_142_is_independently_enclosed() -> None:
    """Retain the sharp finite-n flux margin used by the earlier collar check."""

    with arb_precision(192):
        pi = arb.pi()
        margin = (44 + 18 * arb(3).sqrt()) ** 2 / (4 * pi) - 143 * pi
        assert margin.lower() > _q(48_978, 100_000)
        assert margin.upper() < _q(48_979, 100_000)


def test_dyadic_losses_and_reversal_saving_have_the_stated_margins() -> None:
    """Recompute every dyadic loss and the costly-reversal budget independently."""

    root_min, root_max, depth = 32_000, 32_160, 23
    jump_numerators = (40, 30, 26, 23, 22, 22, 21, 21, 21, 21, 22)
    with arb_precision(192):
        independent_losses = []
        for j in range(depth):
            low = _q(root_min, 2**j)
            high = _q(root_max, 2**j)
            jump = _q(jump_numerators[j], 1000) if j < len(jump_numerators) else arb(0)
            reciprocal = 1 / (3 * high)
            z = jump if jump > reciprocal else reciprocal
            value = _q(184, 1000) * high / z + (71 + 380 / low) / z**2
            independent_losses.append(value)
            assert value.upper() < 212_000

        recorded_losses = loss_by_depth()
        assert len(recorded_losses) == depth
        assert max(range(depth), key=lambda j: recorded_losses[j]) == 11
        assert max(_q(value) for value in recorded_losses) < 212_000
        # Check the independently recomputed worst scale against the exact
        # rational emitted by the experiment, without trusting its max search.
        assert independent_losses[11].lower() < _q(recorded_losses[11]) < independent_losses[11].upper()

        pi_upper = _q(355, 113)
        length = _q(658, 100) * _q(10**12).sqrt()
        energy = 2 * (1 + 2 * (_q(202, 100) / _q(198, 100)) ** 2) * 290
        saving = energy + (pi_upper * root_max) ** 2 / length
        assert saving < 3500
        assert 212_000 * 3500 < 10**12 // 1000

        assert _q(139, 100) - _q(1536, 100_000) - _q(434, 1000) > _q(94, 100)
        assert _q(94, 100) ** 3 / 6 > _q(138, 1000)
        assert _q(188, 100) * _q(138, 1000) / 2 > _q(1, 36)


def test_capsule_and_row_bounds_leave_positive_insertion_margin() -> None:
    """Check the repaired-passage constants and the final threshold row estimate."""

    with arb_precision(192):
        r, cheap, height = _q(1, 3), _q(1, 6), _q(3, 2)
        subarc, capsule = _q(8, 3), _q(722, 100)
        pi_lower, pi_upper = _q(314, 100), _q(355, 113)
        sqrt3_lower = _q(1732, 1000)
        beta = (
            1 / _q(1, 8) - _q(1, 8)
        ) / (2 * pi_lower) + 2 * _q(1, 8) * (_q(11, 24) + _q(11, 24) ** 3 / 3) / (
            4 * pi_lower * r**3 / 3
        )
        assert beta < _q(21, 10)
        assert F(1, 3) + F(3, 2) + F(1, 6) == F(2)
        assert _q(5, 4) * (1 + r) ** 2 < min(height, 2 - cheap - r) ** 2
        assert (2 * height) ** 2 > _q(5, 4) * subarc**2
        assert (capsule - subarc - 1) ** 2 > _q(113, 9)
        assert 2 * (capsule**2 / subarc + _q(135, 10) + beta) < 71
        assert 2 * _q(4, 3) * capsule**3 / subarc < 380
        assert _q(184, 1000) * pi_lower * sqrt3_lower > 1

        hull = _q(627, 100) * _q(10**6)
        denominator = 2503
        assert _q(denominator**2) < hull < _q((denominator + 1) ** 2)
        angle = 2 * pi_upper * (_q(201, 100) / 80 + _q(12, 10) / denominator)
        stride = _q(201, 100)
        buffer = 8 * pi_upper * _q(6, 10) + 4 * _q(2001, 1000) / _q(6, 10)
        assert angle < _q(162, 1000)
        assert stride * (1 - angle**2 / 8) > 2
        assert buffer < _q(285, 10)
        assert 4 * pi_upper * stride + 81 * _q(285, 10) / denominator < _q(262, 10)

        insertion_fraction = _q(262, 10) * 212_000 / hull + _q(285, 10) / (
            denominator * _q(138, 1000)
        )
        assert insertion_fraction < 1


def test_public_certificate_reports_the_same_threshold() -> None:
    """Exercise the public JSON-shaped interface without testing a spurious cutoff helper."""

    result = certificate()
    assert result["exact_for_all_n_from"] == 10**12
    assert result["weighted_integral_degree"] == 9
    assert result["terminal_depth"] == 23
    assert result["worst_loss_depth"] == 11
    assert result["worst_loss_upper"] < 212_000
    assert F(result["insertion_fraction_upper"]) < 1
    assert F(result["transgression_upper"]) < F(21, 10)
