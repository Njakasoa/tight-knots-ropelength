"""Directed bounds on the Fourier phases used by the two angular windows."""

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments.certify_bilateral_windows import RADIUS_BANDS, SCALE
from experiments.certify_lattice_142 import lattice_points, polygon_length
from experiments.certify_visual_packing import hull, norm_squared
from src.certification.arb_backend import arb, arb_precision, arb_record


def phase_bounds(deficit, inner_radius, b, band_top, inverse):
    """Bootstrap norm bounds in the homotopy and at a possible far endpoint."""
    pi = arb.pi()
    error = (2*deficit/pi).sqrt()
    anchor = 1+2*error
    center_min = b-anchor
    chord_clearance = (arb("0.315")/(arb(148).sqrt()+arb(1)/2)/2).cos()
    angle_sin = error/b
    tilt = (anchor*angle_sin/center_min).asin()
    support_loss = b*anchor*(1-(1-angle_sin**2).sqrt())/center_min
    # This bounds the lateral coordinate b_actual*sin(tilt_actual).
    lateral = anchor*error/center_min
    if not (chord_clearance-support_loss > arb("0.998") and center_min > 10
            and 1/center_min < arb(inverse[1])/SCALE and 2*(2/pi).sqrt() < arb("1.60")):
        raise ArithmeticError("The translated circle support failed")
    low, high = arb("0.35"), arb("0.875")
    sin_hi, sin_lo = (1-low*low).sqrt(), (1-high*high).sqrt()
    r_max = arb("1.55")
    ray_min = r_max+3/r_max
    slope = low
    if band_top is not None:
        center_max = band_top-arb("0.998")
        if not 1/center_max > arb(inverse[0])/SCALE:
            raise ArithmeticError("Lower inverse-distance bound failed")
        x = ray_min/center_max+low
        slope = x/(x*x+1-low*low).sqrt()
    elif inverse[0] != 0:
        raise ArithmeticError("The unbounded band requires lower inverse-distance zero")

    inside_error = outside_error = 2*error
    for _ in range(5):
        inside_arc = tilt+((inner_radius*sin_hi+inside_error)/b).asin()
        far_radius = 4+outside_error/slope
        outside_arc = tilt+((far_radius*sin_hi+1+outside_error)/b).asin()
        inside_error = (2*deficit*inside_arc).sqrt()
        outside_error = (2*deficit*outside_arc).sqrt()
    if not (sin_lo > inside_error+lateral and ray_min*sin_lo > 1+outside_error+lateral):
        raise ArithmeticError("A relevant phase might cross the anchor")
    return inside_arc, outside_arc


def certificate():
    with arb_precision(180):
        rows = {}
        last = 12_160_000
        for start, end, low, high, inverse in RADIUS_BANDS:
            if start != last or (end is not None and end <= start):
                raise ArithmeticError("Gap in the harmonic-radius cover")
            last = end
            for deficit, radius, inner_limit, outer_limit in (
                ("0.20", "1.25", low[0], low[2]),
                ("0.20", "1.55", low[1], low[2]),
                ("0.315", "1.55", high[0], high[1]),
            ):
                b = arb(start)/SCALE
                band_top = None if end is None else arb(end)/SCALE
                ti, to = phase_bounds(arb(deficit), arb(radius), b, band_top, inverse)
                if not (ti < arb(inner_limit)/SCALE and to < arb(outer_limit)/SCALE):
                    raise ArithmeticError(f"Phase interval too wide at {start, deficit, radius}")
                key = f"{start} {deficit} {radius}"
                rows[key] = [arb_record(ti, label="inner phase"), arb_record(to, label="outer phase")]
        if last is not None or not (148-arb("0.315")/arb.pi()).sqrt() > arb("12.16"):
            raise ArithmeticError("The bands do not cover all admissible radii")
        pi = arb.pi()
        # A regular axial hexagon of side seven, cut at depth two at each corner.
        sites = [(i, j) for i in range(-7, 8) for j in range(-7, 8)
                 if max(abs(i+j), abs(i), abs(j)) <= 7
                 and max(abs(i-j), abs(2*i+j), abs(i+2*j)) <= 12]
        polygon = hull(sites)
        if len(sites) != 151 or set(lattice_points(polygon)) != set(sites):
            raise ArithmeticError("The regular cut hexagon does not have 151 sites")
        if polygon_length(polygon) != ((1, 36), (3, 24)):
            raise ArithmeticError("The 151-site perimeter is incorrect")
        if any(norm_squared(i-k, j-l) < 1 for m, (i,j) in enumerate(sites) for k,l in sites[:m]):
            raise ArithmeticError("Two lattice sites overlap")
        budget = (36+24*arb(3).sqrt())**2/(4*pi)-152*pi
        if not (arb("1.29427") < budget < arb("1.29428") and arb("1.33")/pi < arb("0.5")
                and ((1+pi*pi).sqrt()-1)/(2*pi) < arb("0.367")):
            raise ArithmeticError("The final numerical comparisons failed")
        return {"phase_bounds": rows, "151_budget": arb_record(budget, label="151 budget")}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
