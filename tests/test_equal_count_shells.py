"""Exact finite checks of the equal-count shell construction. Standard library only."""

import json
from fractions import Fraction
from math import isqrt
from pathlib import Path


RESULTS = Path(__file__).resolve().parents[1] / "results"


def endpoints(record):
    return tuple(
        Fraction(int(record[side]["numerator"]), int(record[side]["denominator"]))
        for side in ("lower", "upper")
    )


def sqrt_bounds(value):
    """Positive square root rounded outward to consecutive decimal rationals."""
    scale = 10**9
    lower = isqrt(int(value * scale**2))
    return Fraction(lower, scale), Fraction(lower + 1, scale)


def pi_bounds():
    # Machin's identity; each arctan lies between successive partial sums.
    def arctan(q):
        lower = sum(Fraction((-1)**j, (2*j + 1) * q**(2*j + 1)) for j in range(8))
        return lower, lower + Fraction(1, 17 * q**17)

    a, b = arctan(5)
    c, d = arctan(239)
    return 16 * a - 4 * d, 16 * b - 4 * c


def block_size(t, c):
    return max(1, min(t, isqrt(int(t * c**2))))


def shell_table(t, b):
    """Enclose radii and certify capacity floors without trigonometric floats."""
    delta = sqrt_bounds(3)
    pi = pi_bounds()
    radii = []
    for i in range(1, t + 1):
        block = 1 + (i - 1) // b
        radii.append(tuple(2 * block + (i - block) * d for d in delta))
    major = tuple(2 * r + 2 for r in radii[-1])
    rows = []
    for i, radius in enumerate(radii):
        r_lo, r_hi = radii[i - i % b]
        h_lo, h_hi = major[0] - r_hi, major[1] - r_lo
        assert min(r_lo, h_lo) > 0
        # A^2 is increasing in both positive radii.
        squared = [
            (p * r * h)**2 / (r**2 + h**2)
            for p, r, h in zip(pi, (r_lo, r_hi), (h_lo, h_hi))
        ]
        floors = [isqrt(int(a)) for a in squared]
        assert floors[0] == floors[1] and floors[0] >= 4
        rows.append((radius, 2 * (floors[0] - 1)))  # doubled Hopf bundle
    return major, rows


def crossing(m, c, last_index):
    for t in range(1, last_index + 1):
        major, rows = shell_table(t, block_size(t, c))
        count = 2 + sum(n for _, n in rows)
        if count >= m:
            return t, count, major, rows
    raise AssertionError("no first crossing by the expected index")


def truncated_length(m, major, rows):
    # Keep both cores, then keep components by increasing shell index.
    lengths = [2 * r for r in major]  # units of 2*pi before the return
    remaining = m - 2
    for i, ((r_lo, r_hi), count) in enumerate(rows):
        keep = min(remaining, count)
        if i == 0:
            assert keep == count  # in particular a first-shell/core contact survives
        remaining -= keep
        # Integral triangle inequality and RMS bound for (R+r*cos(t), r).
        lengths[0] += keep * sqrt_bounds(major[0]**2 + r_lo**2)[0]
        lengths[1] += keep * sqrt_bounds(major[1]**2 + Fraction(3, 2) * r_hi**2)[1]
    assert remaining == 0
    return tuple(2 * pi * length for pi, length in zip(pi_bounds(), lengths))


def reviewed_constants():
    audit = json.loads((RESULTS / "reviewer_boundary_20260913.json").read_text())
    return audit["recomputed"]


def test_even_and_odd_equal_count_lengths():
    opt_lo, opt_hi = endpoints(reviewed_constants()["optimal_c"])
    c = Fraction(2, 5)
    # For these indices c=2/5 and every c in the reviewed c* enclosure
    # generate exactly the same family, including the small-T clamp.
    for t in range(1, 10):
        assert block_size(t, opt_lo) == block_size(t, c) == block_size(t, opt_hi)

    for m, opt_interval, base_interval in (
        (375, ("12.91", "13.19"), ("13.25", "13.56")),
        (376, ("12.90", "13.18"), ("13.23", "13.55")),
    ):
        for schedule, index, full_count, bracket in (
            (c, 9, 468, opt_interval),
            (Fraction(1), 10, 450, base_interval),
        ):
            t, count, major, rows = crossing(m, schedule, index)
            assert (t, count) == (index, full_count)
            assert count > m
            low, high = truncated_length(m, major, rows)
            # Fourth powers check length / [m(m-1)]^(3/4) with exact rationals.
            den = (m * (m - 1))**3
            assert Fraction(bracket[0])**4 * den < low**4 <= high**4
            assert high**4 < Fraction(bracket[1])**4 * den
        assert Fraction(opt_interval[1]) < Fraction(base_interval[0])


def test_equal_count_coefficient_from_reviewed_rational_endpoints():
    shell = RESULTS / "certificate_shell_N512M1024_noguard" / "certificate.json"
    q0 = endpoints(json.loads(shell.read_text())["q0"])
    reviewed = reviewed_constants()
    for key, lower, upper in (
        ("optimal_beta", "5.712", "5.744"),
        ("baseline_c1_beta", "7.947", "8.023"),
    ):
        beta = endpoints(reviewed[key])
        # gamma^4 = sqrt(3) q0 beta^4; the count includes both Hopf bundles.
        low, high = [d * q * b**4 for d, q, b in zip(sqrt_bounds(3), q0, beta)]
        assert Fraction(lower)**4 < low <= high < Fraction(upper)**4


def test_first_crossing_before_a_downward_population_jump():
    schedule = Fraction(2, 5)
    t, count, _, _ = crossing(3200, schedule, 26)
    assert (t, count) == (24, 3210)
    for index, expected in ((25, 3156), (26, 3414)):
        _, rows = shell_table(index, block_size(index, schedule))
        assert 2 + sum(n for _, n in rows) == expected


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this checker with assertions enabled.")
    test_even_and_odd_equal_count_lengths()
    test_equal_count_coefficient_from_reviewed_rational_endpoints()
    test_first_crossing_before_a_downward_population_jump()
    print("Equal-count length and coefficient enclosures passed.")
