"""Check pinned certificate endpoints with standard-library rational arithmetic."""

import hashlib
import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def frac(point):
    return Fraction(int(point["numerator"]), int(point["denominator"]))


def check():
    if not __debug__:
        raise RuntimeError("Run this checker with assertions enabled.")
    pins = json.loads((ROOT / "publication/PINNED_INPUTS.json").read_text())
    for name, digest in pins.items():
        # Git checks out LF JSON as CRLF on many Windows installations.
        archived = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(archived).hexdigest() != digest:
            raise AssertionError(f"Input hash mismatch: {name}")

    def archive(name):
        return json.loads((ROOT / "results" / name).read_text())

    alpha = archive("certificate_shell_N512M1024_noguard/certificate.json")["optional_staggered_rescaling"]["alpha2"]
    assert 0 < frac(alpha["lower"]) <= frac(alpha["upper"]) < Fraction("10.614")
    boundary = archive("boundary_certificate_20260912T222341Z/certificate.json")
    c = boundary["optimal_c"]
    assert Fraction(".4205") < frac(c["lower"]) <= frac(c["upper"]) < Fraction(".4252")
    assert frac(boundary["d"]["lower"]) > 0
    assert frac(boundary["optimal_beta"]["upper"]) < frac(boundary["baseline_c1_beta"]["lower"])

    variable = archive("equal_pitch_005.json")["C"]
    assert Fraction("10.44417") < frac(variable["lower"]) <= frac(variable["upper"]) < Fraction("10.44483")
    stadium = archive("stadium_006.json")
    coefficient = stadium["coefficient"]
    assert Fraction("10.26485") < frac(coefficient["lower"]) <= frac(coefficient["upper"]) < Fraction("10.26817")
    epsilon = Fraction(1, 10**8)
    assert frac(stadium["sheet_distance_squared_lower_bound"]["lower"]) > (2 * Fraction(849, 1000) + 2 * epsilon)**2
    assert frac(stadium["integral"]["lower"]) > Fraction(".48")
    assert (frac(coefficient["upper"]) * (1 + 3 * epsilon))**2 < Fraction("10.26820")**2 * (1 - 128 * epsilon)**3
    circular = stadium["circular_obstruction"]["lower_bound_on_circular_coefficient"]
    assert frac(circular["lower"]) > Fraction("10.31")
    optimum = archive("circular_007.json")
    lower = frac(optimum["circular_lower"]["coefficient_lower"]["lower"])
    upper = frac(optimum["circular_upper"]["coefficient_upper"]["upper"])
    assert Fraction("10.346") < lower < upper < Fraction("10.411")
    nonuniform = archive("nonuniform_009.json")
    correction = nonuniform["nonuniform"]
    uniform_correction = nonuniform["best_uniform"]
    assert Fraction("0.31537") < frac(correction["lower"]) <= frac(correction["upper"]) < Fraction("0.31698")
    assert Fraction("0.36554") < frac(uniform_correction["lower"]) <= frac(uniform_correction["upper"]) < Fraction("0.36628")
    finite = nonuniform["finite"]
    assert finite["partitions"] == 2048
    assert finite["unique_minimizing_block_sizes"] == [1, 1, 1, 1, 1, 1, 1, 2, 3]
    assert finite["components"] == 794
    assert frac(finite["coefficient"]["upper"]) < Fraction("11.47385")
    assert frac(finite["other_coefficients_lower_bound"]["lower"]) > Fraction("11.48963")
    smooth = archive("smooth_endpoints.json")
    assert smooth["status"] == "PASS"
    assert smooth["construction"]["tube_radius_lower"]["fraction"] == "497/1000"
    assert [item["seed"] for item in smooth["records"]] == [1729, 2718, 3141]
    recovery = archive("stadium_recovery.json")
    assert recovery["status"] == "PASS"
    assert recovery["radial_cells"] == 2048 and recovery["angular_cells"] == 512
    assert frac(recovery["coefficient_upper"]["upper"]) < Fraction("10.26463")
    return {
        "pinned_inputs": len(pins),
        "alpha_below_10_614": True,
        "c_between_0_4205_and_0_4252": True,
        "strict_correction_improvement": True,
        "variable_pitch_endpoints": True,
        "stadium_and_fixed_ellipse_endpoints": True,
        "regular_circular_obstruction_above_10_31": True,
        "optimal_circular_coefficient_enclosed": True,
        "nonuniform_correction_and_finite_partition": True,
        "rounded_endpoint_certificate": True,
        "underfilled_stadium_recovery": True,
    }


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
