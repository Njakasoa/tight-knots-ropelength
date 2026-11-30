"""Enclose the sharp first correction and its uniform-block counterpart."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from experiments.certify_block_boundary import enclosure
from src.certification.arb_backend import arb, arb_precision, arb_record


def certificate(radial=2048, angular=512):
    if min(radial, angular) <= 0:
        raise ValueError("The mesh must have positive dimensions.")
    path = ROOT / "results/certificate_shell_N512M1024_noguard/certificate.json"
    base = json.loads(path.read_text(encoding="utf-8"))
    with arb_precision(128):
        pi, delta = arb.pi(), arb(3).sqrt()
        q0, l0 = enclosure(base["q0"]), enclosure(base["l0"])
        cosines = [(pi*t/angular).cos() for t in range(angular + 1)]
        optimal, lag = arb(0), arb(0)
        for i in range(radial):
            left, right = arb(i)/radial, arb(i+1)/radial
            x = left.union(right)
            speeds = [((4+2*x*c)**2 + 4*x**2).sqrt() for c in cosines]
            # The exact angular speed decreases on [0,pi].
            e = 2*pi*(sum(speeds[1:-1], arb(0)) + speeds[0].union(speeds[-1]))/angular
            denominator = x**2 + (2-x)**2
            h = 3/(2*q0) - e/l0
            if not h > 0:
                raise ArithmeticError("Expected a strictly positive deficit weight.")
            root = (left*(1-right)).sqrt().union((right*(1-left)).sqrt())
            root_nnprime = pi*root*(8*(2-x)*((1-x)**2+3)).sqrt()/denominator
            nprime = 4*pi*(1-x)*((1-x)**2+3)/(denominator*denominator.sqrt())
            optimal += h*root_nnprime/radial
            lag += h*nprime/(2*radial)
        optimal *= (2*(2-delta)/delta).sqrt()
        uniform = 2*((1/delta-arb(1)/2)*lag).sqrt()
        if not optimal < uniform:
            raise ArithmeticError("The correction intervals overlap.")
        return {"radial_cells": radial, "angular_cells": angular,
                "nonuniform": arb_record(optimal), "best_uniform": arb_record(uniform),
                "relative_gain": arb_record(1-optimal/uniform)}


if __name__ == "__main__":
    from experiments.certify_block_partitions import certificate as finite_certificate

    print(json.dumps({**certificate(), "finite": finite_certificate()}, indent=2))
