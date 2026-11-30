"""Directed certificate for the short-generator area in the sharpness model.

The two-circle model in ``proofs/SHARPNESS_DEVELOPED_COLLAR.md`` has
``a = sqrt(143)`` at the limiting unit collar.  On the large-circle side,
write ``alpha = theta-pi/2``.  The outer boundary radius and the radius of
the inward unit offset are, respectively,

    r(alpha) = -d cos(alpha) + sqrt(S**2-d**2 sin(alpha)**2),
    u(alpha) = -d cos(alpha) + sqrt(a**2-d**2 sin(alpha)**2),

where ``d=a-1`` and ``S=a+1``.  The remaining radial interval after the
unit apex fan is ``1 < rho < u(alpha)``.  The outer radius is at most
``sqrt(12)`` for ``0 <= alpha <= alpha0`` where

    cos(alpha0) = (4*a-12)/(2*d*sqrt(12)).

The short-generator lemma says that no point of such a radial generator can
belong to an *open* unit tube of a linked core: both endpoints are at least
two from that core and the midpoint estimate gives clearance at least one
when ``r <= sqrt(12)``.  Thus the area

    A_short = 2 * integral_0^alpha0 (u(alpha)^2-1)/2 d alpha

is forced unused area.  The integral below is enclosed by directed left and
right Riemann sums.  Monotonicity of ``u`` on ``[0,alpha0]`` is exact:

    u' = d sin(alpha) (1 - d cos(alpha)/sqrt(a^2-d^2 sin(alpha)^2)) >= 0,

because the square-root factor is larger than ``d cos(alpha)``.  Consequently
the Riemann sums are rigorous interval bounds, not floating-point sampling.
"""

from __future__ import annotations

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.certification.arb_backend import arb, arb_precision, arb_record


N_CELLS = 4096
LOWER_TARGET = arb("0.60")
RECTANGLE_CELLS = 128
RECTANGLE_END = (107, 100)  # alpha = 1.07, strictly before alpha0


def short_parameters():
    """Return the exact-radical parameters and the short-angle endpoint."""
    a = arb(143).sqrt()
    d = a - 1
    outer = arb(12).sqrt()
    # The outer-circle equation at radius sqrt(12) gives the cutoff cosine.
    cosine = (4 * a - 12) / (2 * d * outer)
    alpha0 = cosine.acos()
    return a, d, outer, cosine, alpha0


def inner_radius(alpha, a, d):
    """Radius of the unit-inward-offset circle along alpha."""
    return -d * alpha.cos() + (a * a - d * d * alpha.sin() ** 2).sqrt()


def outer_radius(alpha, a, d):
    """Outer large-circle radius on the same ray."""
    S = a + 1
    return -d * alpha.cos() + (S * S - d * d * alpha.sin() ** 2).sqrt()


def rectangular_sector_interval(cells: int = RECTANGLE_CELLS):
    """Certify explicit rectangular sectors strictly inside ``r<sqrt(12)``.

    Use the rational angular interval ``0 <= alpha <= 107/100`` and its
    reflected copy at the other end of the large-circle arc.  Both ``r`` and
    ``u`` increase with alpha, so each left Riemann cell contains the polar
    rectangle

        alpha_i <= alpha <= alpha_(i+1),
        1 <= rho <= u(alpha_i).

    The upper endpoint has a directed positive clearance from ``sqrt(12)``;
    hence every point in these rectangles lies on a short generator with a
    strict margin.  The two reflected sectors have twice the recorded area.
    """
    if not isinstance(cells, int) or cells <= 0:
        raise ValueError("cells must be a positive integer")
    with arb_precision(180):
        a, d, outer, cosine, alpha0 = short_parameters()
        end = arb(RECTANGLE_END[0]) / RECTANGLE_END[1]
        step = end / cells
        area_half = arb(0)
        for i in range(cells):
            left = step * i
            u_left = inner_radius(left, a, d)
            # Area of [left,left+step] x [1,u(left)] in polar coordinates.
            area_half += (u_left * u_left - 1) * step / 2
        total = 2 * area_half
        radius_end = outer_radius(end, a, d)
        margin = outer - radius_end
        if not total > LOWER_TARGET or not margin > arb(0):
            raise ArithmeticError("rectangular-sector margins failed")
        return {
            "cells": cells,
            "alpha_end_rational": {
                "numerator": RECTANGLE_END[0],
                "denominator": RECTANGLE_END[1],
            },
            "alpha_end": arb_record(end, label="rectangle.alpha_end"),
            "outer_radius_at_end": arb_record(radius_end,
                                                label="rectangle.r_end"),
            "strict_radius_margin": arb_record(margin,
                                                 label="rectangle.margin"),
            "rectangle_area_lower": arb_record(total,
                                                 label="rectangle.area.lower"),
            "rectangle_area_lower_decimal": total.str(50, radius=False,
                                                        more=True),
            "two_reflected_sectors": True,
        }


def short_area_interval(cells: int = N_CELLS):
    """Directed enclosure of the unused area on r <= sqrt(12) rays.

    ``u(alpha)^2-1`` is nonnegative and increasing on the interval.  The
    left and right sums therefore enclose its integral.  All endpoints are
    retained as Arb values; the returned records expose exact binary-rational
    lower/upper endpoints through :func:`arb_record`.
    """
    if not isinstance(cells, int) or cells <= 0:
        raise ValueError("cells must be a positive integer")
    with arb_precision(180):
        a, d, outer, cosine, alpha0 = short_parameters()
        step = alpha0 / cells
        lower = arb(0)
        upper = arb(0)
        for i in range(cells):
            left = step * i
            right = step * (i + 1)
            u_left = inner_radius(left, a, d)
            u_right = inner_radius(right, a, d)
            g_left = u_left * u_left - 1
            g_right = u_right * u_right - 1
            # The true step is positive.  Multiplication by the lower/upper
            # endpoint of the Arb step keeps the directed sums explicit.
            lower += g_left.lower() * step.lower()
            upper += g_right.upper() * step.upper()
        if not lower > LOWER_TARGET:
            raise ArithmeticError("short-ray unused area did not exceed 0.60")
        return {
            "cells": cells,
            "n": 142,
            "a": arb_record(a, label="a=sqrt(143)"),
            "d": arb_record(d, label="d=a-1"),
            "outer_radius": arb_record(outer, label="sqrt(12)"),
            "cutoff_cosine": arb_record(cosine, label="cos(alpha0)"),
            "cutoff_angle": arb_record(alpha0, label="alpha0"),
            "short_area_lower": arb_record(lower, label="A_short.lower"),
            "short_area_upper": arb_record(upper, label="A_short.upper"),
            "short_area_lower_decimal": lower.str(50, radius=False, more=True),
            "short_area_upper_decimal": upper.str(50, radius=False, more=True),
        }


def stability_margins():
    """Check the constants in the Fourier bound on B minus the tube deficit."""
    with arb_precision(180):
        pi = arb.pi()
        budget = arb(9) / 100
        angle = arb(3) / 5
        e = (2*budget / pi).sqrt()
        c = (angle / 2).cos()
        if not (arb(143).sqrt() * (angle - 2*(angle/2).sin()) > budget
                and e < arb("0.24") and c > arb("0.95")):
            raise ArithmeticError("Aperture or Fourier error bound failed")
        d = (144 + arb("0.86")/pi).sqrt() + e - c
        h = arb(3) / 20
        mid = 1 + h/2
        mean_w = mid**2 / (3+mid**2)
        if not (d < arb("11.5") and mean_w < arb("0.279")):
            raise ArithmeticError("Radial quadrature bound failed")
        mean_w = arb("0.279")
        base = arb("0.95") - arb("1.95")*mean_w
        extra = (3 - 4*mean_w) / 23
        uniform = 2*h*base - 8*h**2/pi
        finite = 2*h*(base+extra) - 8*h**2/pi
        if not (base > arb("0.405") and extra > arb("0.081")
                and 2*h*arb("0.405") - 8*h**2/pi > arb(1)/16
                and 2*h*arb("0.486") - 8*h**2/pi > arb(7)/80):
            raise ArithmeticError("Additive area gain failed")
        return {"uniform": arb_record(uniform, label="B-Q uniform lower comparison"),
                "at_143": arb_record(finite, label="B-Q finite lower comparison")}


def certificate(cells: int = N_CELLS):
    """Run the directed short-generator certificate."""
    result = short_area_interval(cells)
    result["rectangular_sectors"] = rectangular_sector_interval()
    result["stability"] = stability_margins()
    return result


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
