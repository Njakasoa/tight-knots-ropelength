"""Verify the finite stadium count, length and deletion inequalities exactly."""

import json
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def archived_lower(record):
    point = record["lower"]
    return F(int(point["numerator"]), int(point["denominator"]))


def certificate():
    data = json.loads((ROOT / "results/stadium_006.json").read_text(encoding="utf-8"))
    a, h = F(data["a"]), F(data["h"])
    epsilon, y0 = F(1, 10**8), F(1, 10**4)
    pi_lo, pi_hi = F("3.14159"), F("3.14160")
    delta_lo, delta_hi = F("1.73205"), F("1.73206")
    if archived_lower(data["integral"]) - 61*epsilon <= F("0.48308"):
        raise ArithmeticError("Smoothing loses too much mass.")
    if archived_lower(data["sheet_distance_squared_lower_bound"]) <= (2*a + 2*epsilon + F("0.000001"))**2:
        raise ArithmeticError("The two bundle envelopes lack the required clearance.")
    rows = []
    for scale, root_lo, density, length, target in (
        (10**9, 31600, F(7, 4), F("23.827"), F("10.30")),
        (10**10, 10**5, F("1.7515"), F("23.823"), F("10.28")),
    ):
        mass_lo = (2*pi_lo/delta_hi * (1 - F(3, root_lo))
                   * (F("0.48308") - F("1.05")*y0 - F(11, root_lo)) - F(2, scale))
        perim_hi = 4*h + 2*pi_hi*epsilon
        length_hi = (2*pi_hi/delta_lo * (2*(perim_hi*a + pi_hi*a*a)
                     + F("2.05")*8*pi_hi*a/root_lo) + F(80, scale**2))
        ratio4 = length**4 / density**6 * (1 + F(1, scale))**12 / (1 - F(1, scale**2))**3
        if not (root_lo**2 <= scale and mass_lo > density and length_hi < length and ratio4 < target**4):
            raise ArithmeticError("Finite scale or fourth-power comparison failed.")
        rows.append({"minimum_scale": scale, "minimum_components": 2*scale**2,
                     "mass_lower": str(mass_lo), "length_upper": str(length_hi),
                     "ratio_fourth_power_upper": str(ratio4), "target": str(target)})
    return rows


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
