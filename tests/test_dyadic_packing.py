"""Independent arithmetic checks at the stated endpoint and on every repair scale."""

from fractions import Fraction as F

from experiments.certify_dyadic_packing import (
    BLOCK_UPPER, JUMP, LEAF_LENGTH, THRESHOLD, TURN_ALLOWANCE,
    certificate, loss_per_saving,
)
from src.certification.arb_backend import arb, arb_precision


def test_local_charges_at_every_dyadic_depth():
    record = certificate()
    assert record["maximum_dyadic_depth"] == 37
    assert THRESHOLD == 10**25
    for depth in range(record["maximum_dyadic_depth"]):
        length = F(BLOCK_UPPER, 2**depth)
        jump = TURN_ALLOWANCE / 2**depth + JUMP
        assert length > LEAF_LENGTH
        # Divide the fan, original-length and chord-count charges by S_i.
        charged = F(9, 2)*length/jump + 316/jump**2 + 4608/(length*jump**2)
        assert charged < loss_per_saving() < 620_000_000_000


def test_original_prism_and_final_row_margins():
    with arb_precision(140):
        r = arb(1)/3
        c = arb(5).sqrt()/2
        assert c*(1+r) < arb(3)/2
        assert r+c*(1+r) < 2
        density = 2*r.asin()/(4*arb.pi()*r**3/3)
        assert density < arb(9)/2
        # Allow the maximum loss even for a competitor with S = 3*10^8.
        m = arb(10**25) - arb(620_000_000_000) * (3*10**8)
        p = 2*arb.pi()*(m.sqrt()-1)
        assert 26*arb(620_000_000_000)/p < arb(86)/100
        assert 34/p.sqrt() < arb(1)/10**5
