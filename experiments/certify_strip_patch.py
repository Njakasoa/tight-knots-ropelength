"""Exact finite checks for the strip example and circular-chain samples."""

from __future__ import annotations

import json
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.certification.arb_backend import arb, arb_precision


Point = tuple[F, F]
ARC: tuple[Point, ...] = (
    (-F(4, 5), -F(3, 5)), (-F(3, 5), -F(4, 5)), (F(0), -F(1)),
    (F(3, 5), -F(4, 5)), (F(4, 5), -F(3, 5)),
)


def g(x: F, L: F) -> F:
    """Horizontal map whose inverse image supplies the kink."""

    q = L + F(1, 2)
    return x if x <= q else q + (x - q) / 2


def witness(L: F) -> tuple[tuple[Point, ...], tuple[F, ...], Point, F]:
    """Return the two exact cap tests and the squared midpoint distance."""

    points = ((L + F(2, 5), F(91, 100)), (L + F(3, 5), F(83, 100)))
    values = tuple((g(x, L) - L) ** 2 + y * y for x, y in points)
    midpoint = (L + F(1, 2), F(87, 100))
    midpoint_value = (g(midpoint[0], L) - L) ** 2 + midpoint[1] ** 2
    return points, values, midpoint, midpoint_value


def side_phase(k: int, side: str, t: F) -> F:
    """Phase divided by pi, with t=x/L and the displayed side formulas."""

    if side == "upper":
        return F(1, 2) - k * t
    if side == "lower":
        return -F(1, 2) + k * t
    raise ValueError("side must be upper or lower")


def boundary_turns(k: int) -> tuple[F, F, F, F]:
    """Oriented boundary increments divided by pi, derived at endpoints."""

    # CCW traversal uses upper L->0 and lower 0->L; both caps contribute +1.
    upper = side_phase(k, "upper", F(0)) - side_phase(k, "upper", F(1))
    lower = side_phase(k, "lower", F(1)) - side_phase(k, "lower", F(0))
    return upper, lower, F(1), F(1)


def degree(k: int) -> int:
    """Compute the degree from the oriented endpoint increments."""

    return int(sum(boundary_turns(k), F(0)) / 2)


def extremal_chains() -> tuple[tuple[Point, ...], ...]:
    """All straight-interpolation chains from subsets of contact points."""

    chains = []
    for mask in range(1 << 3):
        indices = (0,) + tuple(i + 1 for i in range(3) if mask & (1 << i)) + (4,)
        chains.append(tuple(ARC[i] for i in indices))
    return tuple(chains)


def graph_values(chain: tuple[Point, ...]) -> tuple[F, ...]:
    """Evaluate a chain's straight interpolation at every contact abscissa."""

    values = []
    for x, _ in ARC:
        for (x0, y0), (x1, y1) in zip(chain, chain[1:]):
            if x0 <= x <= x1:
                values.append(y0 + (x - x0) * (y1 - y0) / (x1 - x0))
                break
    return tuple(values)


def mixed_chains() -> tuple[tuple[Point, ...], ...]:
    """A few interior convex combinations of distinct extremal graphs."""

    chains = extremal_chains()
    pairs = ((0, 7, F(1, 2)), (1, 6, F(1, 3)), (2, 5, F(2, 3)))
    out = []
    for i, j, lam in pairs:
        yi, yj = graph_values(chains[i]), graph_values(chains[j])
        out.append(tuple((ARC[n][0], (1 - lam) * yi[n] + lam * yj[n]) for n in range(5)))
    return tuple(out)


def convex_graph(chain: tuple[Point, ...]) -> bool:
    slopes = [(q[1] - p[1]) / (q[0] - p[0]) for p, q in zip(chain, chain[1:])]
    return all(a <= b for a, b in zip(slopes, slopes[1:]))


def _length(p: Point, q: Point):
    d2 = (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    return (arb(d2.numerator) / d2.denominator).sqrt()


def angle_gap(chain: tuple[Point, ...]):
    """Arb enclosure of phi(endpoint)-sum(phi(edge lengths))."""

    with arb_precision(192):
        phi = lambda length: 2 * (length / 2).asin()
        total = sum((phi(_length(p, q)) for p, q in zip(chain, chain[1:])), arb(0))
        return phi(_length(chain[0], chain[-1])) - total


def chain_checks() -> dict[str, tuple[object, ...]]:
    extremal = extremal_chains()
    gaps = tuple(angle_gap(chain) for chain in extremal)
    mixed = mixed_chains()
    mixed_gaps = tuple(angle_gap(chain) for chain in mixed)
    repeated = angle_gap((ARC[0], ARC[0], ARC[-1]))
    if not all(gap.lower() <= 0 <= gap.upper() for gap in gaps + (repeated,)):
        raise ArithmeticError("an extremal chain lost its sharp angle equality")
    if not all(convex_graph(chain) and gap.lower() > 0 for chain, gap in zip(mixed, mixed_gaps)):
        raise ArithmeticError("an interior convex combination missed its positive gap")
    return {"extremal": tuple(str(gap) for gap in gaps),
            "mixed": tuple(str(gap) for gap in mixed_gaps), "repeated": str(repeated)}


def inradius_margins() -> tuple[object, object, object]:
    """Directed margins for the two finite inradius comparisons and limit."""

    with arb_precision(192):
        pi = arb.pi()
        rows = (
            (149, arb(90447) / arb(10000), arb(46) + arb(18) * arb(3).sqrt()),
            (150, arb(90877) / arb(10000), arb(7739104) / arb(100000)),
        )
        finite = tuple(pi * ((R - 1) + arb(n) / (R - 1)) - 2 * pi - p
                       for n, R, p in rows)
        limit = (arb(34) / arb(15) - (arb(8) * pi * arb(3).sqrt()).sqrt() / pi) * arb(149).sqrt() - 2
        return finite + (limit,)


def certificate(k: int = 1) -> dict[str, object]:
    """Run the exact strip, degree, zero-packing, and finite chain checks."""

    L = F(16 * k, 5)
    points, values, midpoint, midpoint_value = witness(L)
    if not all(value < 1 for value in values) or not midpoint_value > 1:
        raise ArithmeticError("nonconvex cap witness failed")
    turns = boundary_turns(k)
    if degree(k) != k + 1 or turns != (F(k), F(k), F(1), F(1)):
        raise ArithmeticError("boundary increment ledger failed")
    checks = chain_checks()
    with arb_precision(160):
        omega = arb.pi() * arb(5) / arb(16)
        if not omega < arb(1):
            raise ArithmeticError("strip derivative bound failed")
    margins = inradius_margins()
    if not all(margin.lower() > 0 for margin in margins):
        raise ArithmeticError("inradius corollary margin failed")
    return {"k": k, "L": str(L), "degree": degree(k),
            "boundary_turns": tuple(map(str, turns)),
            "witness": {"points": points, "squared": values, "midpoint": midpoint,
                        "midpoint_squared": midpoint_value},
            "zero_interval": ("0", str(L)), "two_separated_count": (8 * k) // 5 + 1,
            "omega": str(omega), "chains": checks,
            "inradius_margins": tuple(str(margin) for margin in margins)}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, default=str))
