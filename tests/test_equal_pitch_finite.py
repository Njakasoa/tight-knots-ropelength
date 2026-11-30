"""Replay Theorem 005 and independently check its moment and finite bounds."""

import json
from fractions import Fraction
from pathlib import Path
from flint import arb

from experiments.certify_equal_pitch import certificate
from src.certification.arb_backend import arb_precision


def test_certified_leading_improvement_over_constant_pitch():
    _, coefficient = certificate()
    assert arb(1044417) / 100000 < coefficient < arb(1044483) / 100000
    archive = Path(__file__).resolve().parents[1] / "results"
    old = json.loads((archive / "certificate_shell_N512M1024_noguard" / "certificate.json").read_text())
    endpoint = old["optional_staggered_rescaling"]["alpha2"]["lower"]
    assert Fraction(int(endpoint["numerator"]), int(endpoint["denominator"])) > Fraction(1061338, 100000)


def pitch_scale_upper(x):
    """Algebraic upper bound on s(x) from the mean and variance of q_x²."""
    x2 = x * x
    disc = 4 - x2
    root = disc.sqrt()
    mean = 2 * x2 / (disc * root)
    second = x2**2 * (8 + 3 * x2) / (disc**3 * root)
    max_q2 = (x / (2 - x))**2
    min_speed_squared = 1 + mean - max_q2
    assert min_speed_squared > 0
    return (1 + mean + (second - mean**2) / (4 * min_speed_squared)).sqrt()


def test_leading_bound_from_moments_alone():
    with arb_precision(128):
        cells = 4096
        lower_sum = arb(0)
        for j in range(cells):
            # Entire radial cell [j/cells, (j+1)/cells] in ball arithmetic.
            x = arb(2 * j + 1, 1) / (2 * cells)
            lower_sum += (arb(j) / cells) / pitch_scale_upper(x).upper()
        lower_integral = lower_sum / cells
        assert lower_integral > 0
        assert 2 * arb.pi() * arb(3).sqrt() < (arb(1047) / 100)**2 * lower_integral**3


def test_explicit_quarter_million_shell_construction():
    with arb_precision(160):
        b = 500
        delta = arb(3).sqrt()
        pi = arb.pi()
        scale = delta * b**2 + (2 - delta) * b + 1
        # Here the first term of the maximum in lambda_T dominates.
        assert (delta * b + 2) / scale < arb(2) / b
        reserve = 1 - arb(2) / b
        assert scale > 108 * pi and scale > 216  # self-thickness conditions

        count = 2  # core and radius-two strand in one bundle
        length_upper = 4 * pi * scale + 2 * pi * (2 * scale + 4)
        for block in range(b):
            radius = delta * (1 + block * b) + (2 - delta) * (block + 1)
            if block == 0:
                assert radius < b
                continue
            assert radius > b
            upper_s = pitch_scale_upper(radius / scale)
            proposed = pi * reserve * radius / upper_s
            lower_floor = int(proposed.lower().floor().unique_fmpz())
            upper_floor = int(proposed.upper().floor().unique_fmpz())
            assert lower_floor == upper_floor and lower_floor >= 2
            count += b * lower_floor
            # First shell length <= 4 pi S upper_s. At radial offset h,
            # the length changes by at most 2 pi sqrt(3) h.
            block_length = 4 * pi * scale * upper_s * b
            block_length += pi * delta**2 * b * (b - 1)
            length_upper += lower_floor * block_length

        count *= 2
        assert count == 313_390_901_004
        assert (2 * length_upper)**4 < (arb(21) / 2)**4 * (count * (count - 1))**3
