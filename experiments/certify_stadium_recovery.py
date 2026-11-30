"""Certified underfilled stadium-shell witness.

The floating proposal is used only to choose positive integer angular weights.
All feasibility and energy inequalities after that choice are evaluated with
outward-rounded Arb intervals.  The witness uses the limiting stadium
measure: a uniform circular arc of mass ``y`` and two endpoint atoms of mass
``h/pi``.  A positive weight is normalized with the positive numerator

    A = y * mean_arc(weight) + (h/pi) * (weight_plus + weight_minus),

which avoids subtractive cancellation in the radial cells.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.certification.arb_backend import arb, arb_precision, arb_record


H_VALUE = 0.6 / math.pi  # 2h/pi with h=3/10; proposal only
A_VALUE = 849.0 / 1000.0
AMP = 3.0 / 100.0
RAMP_START = 23.0 / 40.0  # .575; proposal only
WEIGHT_BITS = 26
ENERGY_SUBDIVISIONS = 4
FEASIBILITY_SUBDIVISIONS = 4


def _mean_mu(y: float, values: np.ndarray, plus: float, minus: float) -> float:
    """Mean with the stadium measure at a floating proposal point."""

    m = y + H_VALUE
    return (y * float(values.mean()) + 0.3 / math.pi * (plus + minus)) / m


def _q_min(y: float, cosines: np.ndarray) -> float:
    """Bisection proposal for the least feasible inverse spacing."""

    m = y + H_VALUE
    rho = 2.0 + y * cosines

    def cap_mean(q: float) -> float:
        cap = np.sqrt(np.maximum(0.0, q * q - (m / rho) ** 2))
        plus = math.sqrt(max(0.0, q * q - (m / (2.0 + y)) ** 2))
        minus = math.sqrt(max(0.0, q * q - (m / (2.0 - y)) ** 2))
        return _mean_mu(y, cap, plus, minus)

    lo, hi = m / (2.0 - y), 4.0
    while cap_mean(hi) < 1.0:
        hi *= 2.0
    for _ in range(72):
        mid = (lo + hi) / 2.0
        if cap_mean(mid) < 1.0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def _waterfilled_profile(y: float, cosines: np.ndarray, q: float) -> tuple[np.ndarray, float, float]:
    """Choose the least-energy profile for a fixed feasible inverse spacing.

    This is only a proposal.  The certificate later forgets all floating
    values and retains the rounded positive integer weights.
    """

    m = y + H_VALUE
    rho = 2.0 + y * cosines
    cap = np.sqrt(np.maximum(0.0, q * q - (m / rho) ** 2))
    plus_cap = math.sqrt(max(0.0, q * q - (m / (2.0 + y)) ** 2))
    minus_cap = math.sqrt(max(0.0, q * q - (m / (2.0 - y)) ** 2))
    cap_mean = _mean_mu(y, cap, plus_cap, minus_cap)
    if cap_mean <= 1.0 + 1.0e-12:
        return cap, plus_cap, minus_cap

    def inverse_derivative(multiplier: float, radius: np.ndarray) -> np.ndarray:
        result = np.full_like(radius, np.inf)
        mask = multiplier < radius
        result[mask] = multiplier * m / (
            radius[mask] * np.sqrt(radius[mask] * radius[mask] - multiplier * multiplier)
        )
        return result

    def profile(multiplier: float) -> tuple[np.ndarray, float, float]:
        values = np.minimum(cap, inverse_derivative(multiplier, rho))
        plus = plus_cap if multiplier >= 2.0 + y else min(
            plus_cap,
            multiplier * m / ((2.0 + y) * math.sqrt((2.0 + y) ** 2 - multiplier * multiplier)),
        )
        minus = minus_cap if multiplier >= 2.0 - y else min(
            minus_cap,
            multiplier * m / ((2.0 - y) * math.sqrt((2.0 - y) ** 2 - multiplier * multiplier)),
        )
        return values, plus, minus

    lo, hi = 0.0, 2.0 + y
    for _ in range(72):
        mid = (lo + hi) / 2.0
        values, plus, minus = profile(mid)
        if _mean_mu(y, values, plus, minus) < 1.0:
            lo = mid
        else:
            hi = mid
    return profile((lo + hi) / 2.0)


def propose_weights(y: float, angular: int) -> tuple[list[int], int, int]:
    """Return deterministic positive integer arc, plus, and minus weights."""

    angles = (np.arange(angular, dtype=float) + 0.5) * math.pi / angular
    cosines = np.cos(angles)
    q = _q_min(y, cosines)
    ramp = max(0.0, (y - RAMP_START) / (A_VALUE - RAMP_START))
    q += AMP * ramp
    values, plus, minus = _waterfilled_profile(y, cosines, q)
    scale = 1 << WEIGHT_BITS
    arc = np.maximum(1, np.rint(scale * values)).astype(np.int64)
    plus_i = max(1, int(round(scale * plus)))
    minus_i = max(1, int(round(scale * minus)))
    return arc.tolist(), plus_i, minus_i


def _weight_digest(weight_rows: list[tuple[list[int], int, int]]) -> str:
    payload = json.dumps(weight_rows, separators=(",", ":"), ensure_ascii=True).encode()
    return hashlib.sha256(payload).hexdigest()


def certificate(
    radial: int = 2048,
    angular: int = 512,
    *,
    precision: int = 128,
    enforce_target: bool = True,
) -> dict:
    if radial < 1 or angular < 2:
        raise ValueError("Positive radial and angular cell counts are required.")
    if precision < 96:
        raise ValueError("At least 96 Arb bits are required.")

    # Proposal first: this uses only ordinary floating arithmetic and is not a
    # certificate.  The exact integer weights are the sole witness consumed by
    # the Arb loop below.
    rows = [propose_weights((i + 0.5) * A_VALUE / radial, angular) for i in range(radial)]
    digest = _weight_digest(rows)
    effective_radial = radial * FEASIBILITY_SUBDIVISIONS
    expanded_rows = [row for row in rows for _ in range(FEASIBILITY_SUBDIVISIONS)]

    with arb_precision(precision):
        pi = arb.pi()
        h = arb(3) / 10
        a = arb(849) / 1000
        delta = arb(3).sqrt()
        H = 2 * h / pi
        edges = [(pi * i / angular).cos() for i in range(angular + 1)]
        mass = arb(0)
        energy = arb(0)
        min_v_units = None
        max_weight = 0
        min_weight = None

        for i, (arc_weights, plus_weight, minus_weight) in enumerate(expanded_rows):
            left = arb(i) * a / effective_radial
            right = arb(i + 1) * a / effective_radial
            x = left.union(right)
            m = x + H
            bar_weight = arb(sum(arc_weights)) / angular
            atom_weight = plus_weight + minus_weight
            # A is positive and increasing in y.  Keeping it in this form is
            # the key cancellation-free normalizer for the atom/arc mixture.
            normalizer = left * bar_weight + h / pi * atom_weight
            normalizer_hi = right * bar_weight + h / pi * atom_weight
            m_lo = left + H
            m_hi = right + H
            # m/A is monotone on the row: its derivative has the fixed sign
            # of (h/pi)*atom_weight-H*bar_weight.  Endpoint union therefore
            # gives its exact interval without dependency inflation.
            m_over_A = (m_lo / normalizer).union(m_hi / normalizer_hi)
            if not bool(normalizer.lower() > arb(0)):
                raise ArithmeticError("The angular normalizer is not positive.")

            inverse_v = arb(0)
            for bin_index, weight in enumerate(arc_weights):
                # On [0,pi] cosine decreases.  The right endpoint is the
                # smallest rho (worst for feasibility); the left endpoint is
                # the largest rho (worst for the length).  Using endpoint
                # extrema instead of a union over the whole bin removes the
                # O(angular^-1) interval inflation from the energy bound.
                rho_min = 2 + right * edges[bin_index + 1]
                p = weight * m_over_A
                q = ((m_hi / rho_min) ** 2 + p**2).sqrt()
                inverse_v = inverse_v.max(q)

            rho_plus = 2 + right
            rho_minus = 2 - right
            p_plus = plus_weight * m_over_A
            p_minus = minus_weight * m_over_A
            q_plus = ((m_hi / rho_plus) ** 2 + p_plus**2).sqrt()
            q_minus = ((m_hi / rho_minus) ** 2 + p_minus**2).sqrt()
            inverse_v = inverse_v.max(q_plus).max(q_minus)
            units = int(((1 << 30) / inverse_v.upper()).floor().unique_fmpz())
            if units <= 0:
                raise ArithmeticError("The certified dyadic spacing is zero.")
            v = arb(units) / (1 << 30)
            if not bool((v * inverse_v.upper()) <= arb(1)):
                raise ArithmeticError("The dyadic spacing failed the capacity inequality.")
            if min_v_units is None or units < min_v_units:
                min_v_units = units
            max_weight = max(max_weight, max(arc_weights + [plus_weight, minus_weight]))
            row_min = min(arc_weights + [plus_weight, minus_weight])
            min_weight = row_min if min_weight is None else min(min_weight, row_min)

            # Integrate m exactly over the radial cell (with Arb's outward
            # endpoint rounding for H).
            m_integral = (right**2 - left**2) / 2 + H * (right - left)
            mass += v * m_integral

            # Re-enclose only the energy on a few subcells. The population
            # spacing v remains certified on the full radial cell, while this
            # removes the otherwise dominant first-order radial interval
            # inflation from the energy quotient.
            energy_integral = arb(0)
            for sub in range(ENERGY_SUBDIVISIONS):
                sub_left = left + (right - left) * sub / ENERGY_SUBDIVISIONS
                sub_right = left + (right - left) * (sub + 1) / ENERGY_SUBDIVISIONS
                sub_x = sub_left.union(sub_right)
                sub_m = sub_x + H
                sub_normalizer = sub_left * bar_weight + h / pi * atom_weight
                sub_normalizer_hi = sub_right * bar_weight + h / pi * atom_weight
                sub_m_over_A = (
                    (sub_left + H) / sub_normalizer
                ).union((sub_right + H) / sub_normalizer_hi)
                sub_arc_energy = arb(0)
                for bin_index, weight in enumerate(arc_weights):
                    # rho=2+y*cos(theta): use the right radial endpoint on
                    # the positive-cosine half and the left endpoint on the
                    # negative-cosine half.
                    # The left endpoint of a bin has positive cosine exactly
                    # when 2*bin_index < angular (also for odd smoke grids).
                    radial_for_max = sub_right if 2 * bin_index < angular else sub_left
                    rho_max = 2 + radial_for_max * edges[bin_index]
                    p = weight * sub_m_over_A
                    sub_arc_energy += (sub_m**2 + (rho_max * p) ** 2).sqrt()
                sub_rho_plus = 2 + sub_right
                sub_rho_minus = 2 - sub_left
                sub_p_plus = plus_weight * sub_m_over_A
                sub_p_minus = minus_weight * sub_m_over_A
                sub_plus_energy = (sub_m**2 + (sub_rho_plus * sub_p_plus) ** 2).sqrt()
                sub_minus_energy = (sub_m**2 + (sub_rho_minus * sub_p_minus) ** 2).sqrt()
                sub_numerator = (
                    sub_x * (sub_arc_energy / angular)
                    + h / pi * (sub_plus_energy + sub_minus_energy)
                )
                sub_shell_energy = (sub_numerator / sub_m).upper()
                # k*mean_energy = v times this positive numerator exactly;
                # avoid dividing and then multiplying by m again.
                energy_integral += (sub_right - sub_left) * sub_numerator.upper()
            energy += v * energy_integral

        factor = (2 * pi * delta).sqrt()
        coefficient = factor * energy / (mass * mass.sqrt())
        target = arb(1026485) / 100000
        target_met = bool(coefficient.upper() < target)
        if enforce_target and not target_met:
            raise ArithmeticError(
                f"Underfilled stadium witness missed target {target}: {coefficient}"
            )
        return {
            "schema": "stadium-underfilled-recovery-v1",
            "status": "PASS" if target_met else "FEASIBLE_ONLY",
            "comparison_target_met": target_met,
            "radial_cells": radial,
            "angular_cells": angular,
            "precision_bits": precision,
            "parameters": {
                "h": "3/10",
                "a": "849/1000",
                "ramp_start": "23/40",
                "ramp_amplitude": "3/100",
                "weight_bits": WEIGHT_BITS,
                "spacing_bits": 30,
                "feasibility_subdivisions": FEASIBILITY_SUBDIVISIONS,
                "energy_subdivisions": ENERGY_SUBDIVISIONS,
                "normalizer": "A=y*mean_arc(w)+(h/pi)*(w_plus+w_minus)",
                "proposal": "q_min plus radial outer-shell ramp; capped water-fill",
            },
            "weight_digest_sha256": digest,
            "weight_min": min_weight,
            "weight_max": max_weight,
            "spacing_units_min": min_v_units,
            "mass_K": arb_record(mass),
            "energy_E_upper": arb_record(energy),
            "coefficient_upper": arb_record(coefficient),
            "target": "10.26485",
            "claim_boundary": "Arb certifies the finite-bin step witness; smooth interpolation and all-integer links are supplied by proofs/STADIUM_RECOVERY.md.",
        }


def main() -> None:
    parser = argparse.ArgumentParser()
    # These defaults are the deterministic production grid recorded in
    # results/stadium_recovery.json.  Smaller smoke grids remain available via
    # explicit command-line arguments (and --no-target when they do not clear
    # the production comparison threshold).
    parser.add_argument("--radial", type=int, default=2048)
    parser.add_argument("--angular", type=int, default=512)
    parser.add_argument("--precision", type=int, default=128)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--no-target", action="store_true")
    args = parser.parse_args()
    result = certificate(
        args.radial,
        args.angular,
        precision=args.precision,
        enforce_target=not args.no_target,
    )
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
