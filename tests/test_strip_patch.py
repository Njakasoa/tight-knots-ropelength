"""Independent finite checks for the explicit strip witness."""

from fractions import Fraction as F

from experiments.certify_strip_patch import (
    ARC, angle_gap, boundary_turns, certificate, convex_graph, degree,
    extremal_chains, g, inradius_margins, mixed_chains, side_phase, witness,
)
from src.certification.arb_backend import arb, arb_precision


def test_rational_kink_witness_and_degree() -> None:
    L = F(16, 5)
    points, values, midpoint, midpoint_value = witness(L)
    assert values == (F(9881, 10000), F(4957, 5000))
    assert midpoint_value == F(10069, 10000)
    assert all(value < 1 for value in values) and midpoint_value > 1
    assert g(L + F(1, 2), L) == L + F(1, 2)
    assert g(L + F(3, 5), L) - L == F(11, 20)
    assert side_phase(1, "upper", F(0)) == F(1, 2)
    assert side_phase(1, "upper", F(1)) == -F(1, 2)
    assert side_phase(1, "lower", F(0)) == -F(1, 2)
    assert side_phase(1, "lower", F(1)) == F(1, 2)
    assert boundary_turns(1) == (F(1), F(1), F(1), F(1))
    assert degree(1) == 2
    assert points[0][0] < midpoint[0] < points[1][0]


def test_zero_interval_and_strip_margin() -> None:
    assert degree(2) == 3 and degree(5) == 6
    with arb_precision(160):
        assert arb.pi() * arb(5) / arb(16) < arb(1)


def test_extremal_and_mixed_circular_chains() -> None:
    extremal = extremal_chains()
    assert len(extremal) == 8
    assert all(chain[0] == ARC[0] and chain[-1] == ARC[-1] for chain in extremal)
    assert all(x * x + y * y == 1 for x, y in ARC)
    assert all(ARC[i][0] * ARC[i + 1][1] - ARC[i][1] * ARC[i + 1][0] > 0 for i in range(4))
    assert all(convex_graph(chain) for chain in extremal)
    assert all(angle_gap(chain).lower() <= 0 <= angle_gap(chain).upper() for chain in extremal)
    mixed = mixed_chains()
    assert len(mixed) == 3
    assert all(convex_graph(chain) and angle_gap(chain).lower() > 0 for chain in mixed)


def test_repeated_edge_and_sharp_cases() -> None:
    repeated = angle_gap((ARC[0], ARC[0], ARC[-1]))
    assert repeated.lower() <= 0 <= repeated.upper()
    with arb_precision(192):
        sharp = angle_gap((ARC[0], ARC[-1]))
        assert sharp.lower() <= 0 <= sharp.upper()
        diameter = 2 * (arb(2) / 2).asin() - arb.pi()
        assert diameter.lower() <= 0 <= diameter.upper()


def test_public_certificate() -> None:
    result = certificate()
    assert result["degree"] == 2 and result["two_separated_count"] == 2
    assert set(result["chains"]) == {"extremal", "mixed", "repeated"}
    assert len(result["chains"]["mixed"]) == 3


def test_inradius_corollary_margins_are_directed_positive() -> None:
    # Each displayed lower bound in Theorem 030, followed by an upper bound
    # on the same margin to distinguish the witnesses at 149 and 150.
    ranges = (("0.0001136", "0.0001137"), ("0.0001535", "0.0001536"), ("0.03259", "0.03260"))
    with arb_precision(192):
        for margin, (lower, upper) in zip(inradius_margins(), ranges, strict=True):
            assert arb(lower) < margin < arb(upper)
