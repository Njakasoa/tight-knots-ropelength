"""Diagnostic checks for nonuniform staggered block schedules.

This script is deliberately independent of the Arb certificate machinery.  It
uses the exact integer block/radius/floor rules and high-order quadrature for
the analytic shell lengths, then compares the finite quotient with the
continuum first-correction prediction in ``proofs/NONUNIFORM_BLOCKS.md``.

The output is diagnostic only: no floating floor or quadrature value is a
certificate.  It is useful for stressing incomplete blocks and the endpoint-
singular profile beta_*(x).
"""

from __future__ import annotations

import argparse
import math
from dataclasses import dataclass

import numpy as np
from scipy.integrate import quad


DELTA = math.sqrt(3.0)
GAP = 2.0 - DELTA
PI = math.pi


def n(x: float) -> float:
    return 2.0 * PI * x * (2.0 - x) / math.hypot(x, 2.0 - x)


def nprime(x: float) -> float:
    return 4.0 * PI * (1.0 - x) * (x * x - 2.0 * x + 4.0) / (
        x * x + (2.0 - x) ** 2
    ) ** 1.5


def e(x: float) -> float:
    return quad(
        lambda t: math.sqrt((4.0 + 2.0 * x * math.cos(t)) ** 2 + 4.0 * x * x),
        0.0,
        2.0 * PI,
        epsabs=2.0e-11,
        epsrel=2.0e-11,
        limit=160,
    )[0]


def continuum_constants() -> tuple[float, float, float, float, float]:
    q0 = quad(n, 0.0, 1.0, epsabs=2.0e-12, limit=120)[0]
    l0 = quad(lambda x: n(x) * e(x), 0.0, 1.0, epsabs=2.0e-9, limit=120)[0]
    d = 3.0 * n(1.0) / (4.0 * q0) - quad(
        lambda x: nprime(x) * e(x), 0.0, 1.0, epsabs=2.0e-9, limit=120
    )[0] / (2.0 * l0)
    alpha2 = math.sqrt(DELTA / 2.0) * l0 / (math.sqrt(2.0) * q0**1.5)

    def h0(x: float) -> float:
        return 3.0 / (2.0 * q0) - e(x) / l0

    cstar = math.sqrt(2.0 * GAP / DELTA) * quad(
        lambda x: h0(x) * math.sqrt(max(0.0, n(x) * nprime(x))),
        0.0,
        1.0,
        epsabs=2.0e-9,
        limit=120,
    )[0]
    return q0, l0, d, alpha2, cstar


@dataclass(frozen=True)
class Schedule:
    starts: np.ndarray
    lengths: np.ndarray


def beta_star(x: float, *, cutoff: float | None = None) -> float:
    """The pointwise optimizer, optionally clipped for a bounded test profile."""

    if x <= 0.0:
        value = 0.0
    elif x >= 1.0:
        value = math.inf
    else:
        value = math.sqrt(2.0 * GAP / DELTA * n(x) / nprime(x))
    if cutoff is not None:
        value = min(cutoff, max(1.0 / cutoff, value))
    return value


def make_schedule(t_shells: int, *, cutoff: float | None = None) -> Schedule:
    """Round sqrt(T)*beta at each left block endpoint into an integer partition."""

    starts: list[int] = []
    lengths: list[int] = []
    j = 1
    scale = math.sqrt(t_shells)
    while j <= t_shells:
        x = (j - 1) / t_shells
        b = beta_star(x, cutoff=cutoff)
        # At x=0 beta*=0, and the integer grammar forces one shell.
        raw = 1.0 if not math.isfinite(b) or b <= 0.0 else scale * b
        length = max(1, int(round(raw)))
        length = min(length, t_shells - j + 1)
        starts.append(j)
        lengths.append(length)
        j += length
    return Schedule(np.asarray(starts, dtype=int), np.asarray(lengths, dtype=int))


def make_uniform_schedule(t_shells: int, b: int) -> Schedule:
    starts = np.arange(1, t_shells + 1, b, dtype=int)
    lengths = np.minimum(b, t_shells - starts + 1)
    return Schedule(starts, lengths)


def evaluate(t_shells: int, schedule: Schedule, *, nodes: int = 256) -> dict[str, float]:
    """Evaluate the exact finite integer construction (floating arithmetic)."""

    if int(schedule.lengths.sum()) != t_shells:
        raise ValueError("schedule does not partition the shell indices")
    block_index = np.repeat(np.arange(1, len(schedule.starts) + 1), schedule.lengths)
    shell = np.arange(1, t_shells + 1, dtype=float)
    starts = np.repeat(schedule.starts, schedule.lengths).astype(float)
    radius = DELTA * shell + GAP * block_index
    first_radius = DELTA * starts + GAP * block_index
    outer = 2.0 * radius[-1] + 2.0
    hole = outer - first_radius
    capacities = PI * first_radius * hole / np.hypot(first_radius, hole)
    populations = np.floor(capacities).astype(np.int64) - 1
    if populations.min() < 3:
        raise ValueError("inadmissible population")

    leg_x, leg_w = np.polynomial.legendre.leggauss(nodes)
    theta = PI * (leg_x + 1.0)
    weights = PI * leg_w
    speed = np.sqrt(
        (outer + radius[:, None] * np.cos(theta)) ** 2 + radius[:, None] ** 2
    )
    lengths = speed @ weights
    components = int(2 * (1 + populations.sum()))
    total_length = float(2.0 * (2.0 * PI * outer + populations @ lengths))
    denominator = (components * (components - 1)) ** 0.75
    return {
        "T": float(t_shells),
        "blocks": float(len(schedule.starts)),
        "max_block": float(schedule.lengths.max()),
        "outer": float(outer),
        "components": float(components),
        "F": total_length / denominator,
        "min_floor_gap": float(np.min(np.minimum(capacities - np.floor(capacities), np.ceil(capacities) - capacities))),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nodes", type=int, default=256)
    parser.add_argument("--t", type=int, nargs="+", default=[128, 257, 1024, 4099, 16384])
    parser.add_argument("--cutoff", type=float, nargs="*", default=[None, 2.0, 4.0])
    args = parser.parse_args()
    q0, l0, d, alpha2, cstar = continuum_constants()
    print(f"q0={q0:.15g} l0={l0:.15g} alpha2={alpha2:.15g}")
    print(f"uniform_Cmin={2.0 * math.sqrt((GAP / (2.0 * DELTA)) * d):.15g} nonuniform_C*={cstar:.15g}")
    print("T profile cutoff blocks max_block F sqrtT*(F/alpha2-1) floor_gap")
    for t_shells in args.t:
        for cutoff in args.cutoff:
            label = "star" if cutoff is None else f"clip{cutoff:g}"
            row = evaluate(t_shells, make_schedule(t_shells, cutoff=cutoff), nodes=args.nodes)
            residual = math.sqrt(t_shells) * (row["F"] / alpha2 - 1.0)
            print(
                f"{t_shells:6d} {label:7s} {int(row['blocks']):6d} {int(row['max_block']):9d} "
                f"{row['F']:.12f} {residual:.8f} {row['min_floor_gap']:.4g}"
            )
        # A local uniform reference at the fixed-c optimum from Theorem 003.
        b = max(1, int(round(math.sqrt((GAP / (2.0 * DELTA)) / d) * math.sqrt(t_shells))))
        row = evaluate(t_shells, make_uniform_schedule(t_shells, b), nodes=args.nodes)
        residual = math.sqrt(t_shells) * (row["F"] / alpha2 - 1.0)
        print(
            f"{t_shells:6d} {'uniform':7s} {int(row['blocks']):6d} {int(row['max_block']):9d} "
            f"{row['F']:.12f} {residual:.8f} {row['min_floor_gap']:.4g}"
        )


if __name__ == "__main__":
    main()
