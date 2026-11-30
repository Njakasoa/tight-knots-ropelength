"""Rational audit of the effective equal-count comparison.

This checker does not enumerate the astronomical first-crossing indices.  It
replays the rational majorants in ``proofs/EFFECTIVE_EQUAL_COUNT.md`` and
checks that the reviewed interval endpoints imply every displayed threshold
and coefficient inequality.  The finite shell/floor estimates themselves are
proved analytically in that note (the floor enters only through ``-1 <
floor(x)-x <= 0``).
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "results" / "reviewer_boundary_20260913.json"
SHELL = ROOT / "results" / "certificate_shell_N512M1024_noguard" / "certificate.json"


def endpoint(record: dict, side: str) -> Fraction:
    item = record[side]
    return Fraction(int(item["numerator"]), int(item["denominator"]))


def interval(record: dict) -> tuple[Fraction, Fraction]:
    return endpoint(record, "lower"), endpoint(record, "upper")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    reviewed = json.loads(REVIEW.read_text(encoding="utf-8"))
    shell = json.loads(SHELL.read_text(encoding="utf-8"))
    require(reviewed.get("status") == "PASS", "reviewed boundary certificate status")
    require(shell.get("result_status") == "rigorous_integral_certificate_for_shell_candidate", "shell certificate status")
    rec = reviewed["recomputed"]
    alpha_rec = shell["optional_staggered_rescaling"]["alpha2"]

    a_lo, a_hi = interval(rec["a"])
    d_lo, d_hi = interval(rec["d"])
    c_lo, c_hi = interval(rec["optimal_c"])
    alpha_lo, alpha_hi = interval(alpha_rec)
    q_lo, q_hi = interval(shell["q0"])
    l_lo, l_hi = interval(shell["l0"])

    # Basic reviewed endpoint checks, with the deliberately coarse rational
    # enclosures used in the proof.
    require(Fraction(2) < q_lo and q_hi < Fraction(3), "q0 coarse bounds")
    require(Fraction(70) < l_lo and l_hi < Fraction(73), "l0 coarse bounds")
    require(Fraction(10) < alpha_lo and alpha_hi < Fraction(11), "alpha2 coarse bounds")
    require(Fraction(7, 100) < a_lo and a_hi < Fraction(2, 25), "a coarse bounds")
    require(Fraction(2, 5) < d_lo and d_hi < Fraction(9, 20), "d coarse bounds")
    require(Fraction(2, 5) < c_lo and c_hi < Fraction(43, 100), "c* coarse bounds")

    # Elementary rational bounds for sqrt(3), g=2-sqrt(3), and n(1)=sqrt(2)pi.
    # pi>3, pi<22/7 and 7/5<sqrt(2)<3/2 suffice for 4<n(1)<5.
    require(Fraction(5, 3) ** 2 < 3 < Fraction(2) ** 2, "sqrt(3) bounds")
    require(Fraction(3) * Fraction(7, 5) > 4, "n1 lower bound")
    require(Fraction(22, 7) * Fraction(3, 2) < 5, "n1 upper bound")

    # Coefficient gap on I=[2/5,43/100].  The maximum of a/c+d*c is at an
    # endpoint because it is convex; the endpoint calculation is all rational.
    c_left = Fraction(2, 5)
    c_right = Fraction(43, 100)
    phi_left = a_hi / c_left + d_hi * c_left
    phi_right = a_hi / c_right + d_hi * c_right
    phi_I_hi = max(phi_left, phi_right)
    require(phi_I_hi < Fraction(19, 50), "optimized interval coefficient bound")
    require(a_lo + d_lo > Fraction(47, 100), "baseline coefficient bound")
    gap_inner = a_lo + d_lo - phi_I_hi
    require(gap_inner > Fraction(9, 100), "inner coefficient gap")
    require(Fraction(10) * gap_inner > Fraction(9, 10), "K gap after A^(1/4)")

    # The finite index and first-crossing ledger.
    T0 = 10**10
    M0 = 10**40
    require(M0 > 16 * T0**2, "M0 starts beyond T0")
    # c* and the baseline both obey c>=2/5.  At T0, c*sqrt(T)>=4, so
    # floor(c sqrt(T)) >= 3/4*c sqrt(T) >= 3/10*sqrt(T).
    require(c_left * c_left * T0 >= 16, "floor lemma starts")
    require(Fraction(3, 4) * c_left >= Fraction(3, 10), "floor lemma constant")
    require(Fraction(1) >= c_right, "optimized range below baseline")

    # A=delta*q0 and the B(c) coefficient bounds in (E.8).
    A_lo = Fraction(5, 3) * Fraction(2)
    A_hi = Fraction(2) * Fraction(3)
    B_abs = Fraction(1, 3) * Fraction(3) / c_left + Fraction(2) * 1 * Fraction(5, 2)
    require(B_abs < 8, "B(c) bound")
    C_B = 3000
    C_jump = 10000
    jump_ledger = 2 * 6 + Fraction(3, 2) * 8 + 2 * C_B
    require(jump_ledger < C_jump, "first-crossing jump ledger")
    require(2 * 6 + 8 + C_B < 5000, "first-crossing count ledger")

    # The lower/upper M versus T bounds in (E.12), at the declared T0.
    sqrt_T0_lower = 10**5  # exact lower bound for sqrt(10^10)
    count_error_ratio = Fraction(5000, sqrt_T0_lower)
    require(A_lo - count_error_ratio > 2, "M >= 2 T^2")
    require(A_hi + count_error_ratio < 7, "M <= 7 T^2")

    # Check the explicit fourth-root conversion (E.13).  With |z|<=1/50,
    # f(z)=(1+z)^(-1/4) has derivative <1/3; 5000/(A sqrt(T0))<1/50.
    require(count_error_ratio / A_lo < Fraction(1, 50), "fourth-root Taylor domain")
    require((Fraction(49, 50) ** 5) > (Fraction(3, 4) ** 4), "fourth-root derivative bound")
    conversion_constant = Fraction(1, 3) * Fraction(5000) / A_lo
    require(conversion_constant < 2000, "E.13 conversion constant")

    # Deletion and normalization ledger.  pi<22/7 turns 2*pi*(8T+2) into
    # <70T for T>=1.  The ratio estimate uses (1+x)^(3/2)-1<=4x for x<=1/2.
    require(2 * Fraction(22, 7) * 10 < 70, "component length bound")
    C_delete = 700000
    require(70 * C_jump <= C_delete, "deletion length bound")
    # d/M <= C_jump/(2T); (1+x)^(3/2)-1 <= 2x for x<=1/2,
    # and the (m-1) factor contributes less than 2/T^2.
    require(C_jump + 2 < 20000, "D(MT)/D(M) ledger")

    # Reproduce the four-line quotient ledger (E.10).  All quantities below
    # are endpoint majorants at T0; every term is monotone downwards in T.
    s0 = 10**5
    u0 = Fraction(5, 4 * s0)
    v0 = Fraction(600, T0)
    w0 = Fraction(400, T0)
    z0 = Fraction(30, 7 * s0)
    second_order = 20 * (u0 * u0 + v0 * v0)
    cross = T0 * (z0 + w0) * (Fraction(3, 2) * (u0 + v0) + second_order)
    bracket_ledger = (
        Fraction(3, 2) * 600 + 400 + T0 * second_order + cross
    )
    require(bracket_ledger < 2000, "quotient bracket ledger")
    prefactor_ledger = (
        Fraction(11) * Fraction(4, 9)
        + Fraction(11) * Fraction(9, 20) / 3
        + Fraction(11) * Fraction(4, 9 * s0) * Fraction(9, 20)
    )
    require(prefactor_ledger < 10, "square-root prefactor ledger")
    floor_ledger = (
        Fraction(2, 25) / (Fraction(3, 10) * Fraction(2, 5))
        + Fraction(9, 20)
    )
    require(floor_ledger < 100, "floor-to-c ledger")
    require(Fraction(2, 10**10) < 10, "M-1 denominator ledger")

    # Quotient and equal-count ledgers from (E.9)--(E.16).  These are kept as
    # exact integer comparisons so a future edit cannot silently lower the
    # claimed threshold below the displayed proof constants.
    C_full = 10**8
    require(25 * (2000 + 10 + 100 + 10) < C_full, "full quotient remainder")
    C_rescale_delete = C_delete + 20 * 20000
    C_conversion = 11 * 2000
    C_equal = 5 * 10**8
    require(7 < 3**2, "sqrt(7)<3 conversion")
    require(
        3 * (C_full + C_rescale_delete + C_conversion) < C_equal,
        "equal-count remainder ledger",
    )
    require(Fraction(2 * C_equal, 1) / Fraction(9, 10) < 10**10, "strict positivity margin")

    print("Effective equal-count threshold certificate: PASS")
    print(f"c_star_interval=({c_lo}, {c_hi})")
    print(f"inner_gap_lower={gap_inner}")
    print(f"threshold=M>={M0}")
    print(f"T_start={T0}; equal_count_error_constant={C_equal}")


if __name__ == "__main__":
    main()
