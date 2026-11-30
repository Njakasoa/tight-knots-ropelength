"""Independent Arb checks for the multiscale row-repair constants.

The checks reconstruct the numerical margins in ``THEOREM_029.md`` from the
displayed formulas.  A final integration test also exercises the public exact
certificate interface, while the interval bounds themselves remain an
independent replay.
"""

from __future__ import annotations

from fractions import Fraction as F

from experiments.certify_multiscale_rows import certificate, loss_by_depth
from src.certification.arb_backend import arb, arb_precision


def _q(numerator: int | F, denominator: int = 1):
    """Construct an exact rational Arb value without a binary float."""

    if isinstance(numerator, F):
        return arb(numerator.numerator) / arb(numerator.denominator)
    return arb(numerator) / arb(denominator)


def _arb_max(left, right):
    return left if left > right else right


def test_multiscale_fourier_root_and_frame_margins() -> None:
    """Replay the Fourier kernel, root mean, and first-frame margins."""

    n0 = 2**36
    root_min, root_max = 7350, 7382
    with arb_precision(192):
        pi = arb.pi()
        sqrt_n = _q(n0).sqrt()
        length = _q(658, 100) * sqrt_n
        delta = _q(290) / length
        radius = length / (2 * pi)

        exact_sqrt = _q(2**18)
        assert sqrt_n.lower() <= exact_sqrt <= sqrt_n.upper()
        product = delta * length
        assert product.lower() <= _q(290) <= product.upper()
        assert _q(290) * pi < _q(290) * _q(355, 113)

        # The exact endpoint expression for the high-mode kernel and the
        # elementary upper bound used for x <= .027.
        x = _q(root_max) / radius
        x_cap = _q(27, 1000)
        assert x < x_cap
        kernel = (
            2 * (1 - x.cos()) * (1 - (2 * (x / 2).sin()).log())
            + (pi - x) * x.sin()
        )
        kernel_upper = pi * x + x**2 * (1 - (2 * x / pi).log())
        assert kernel < kernel_upper
        assert 2 * (x / 2).sin() > 2 * x / pi
        assert x_cap * (1 - (2 * x_cap / pi).log()) > 0

        multiplier_cap = 1 + x_cap * (1 - (2 * x_cap / pi).log()) / pi
        assert multiplier_cap < _q(304, 290)

        # 2*delta*K(x)/x^2 <= (delta*L)*multiplier/ell.
        # The root length is at least B, so the displayed 304/B bound follows.
        high_mean_sq = _q(290) * multiplier_cap / _q(root_min)
        assert high_mean_sq < _q(304, root_min)
        assert _q(304, root_min).sqrt() < _q(2034, 10_000)

        gram = 6 * delta + (6 * delta).sqrt()
        frame = gram / (1 + (1 - gram).sqrt())
        high_position = (2 * delta).sqrt()
        assert (1 - gram).sqrt() > _q(983, 1000)
        assert (1 + gram).sqrt() < _q(1017, 1000)
        assert frame < _q(166, 10_000)
        assert high_position < _q(1835, 100_000)

        eta = _q(root_max) / (2 * radius)
        assert eta < _q(1345, 100_000)
        repaired_error = (
            high_position
            + frame
            + _q(root_max**2) / (8 * radius**2)
        )
        assert repaired_error < _q(351, 10_000)

        # The root mean combines the high-mode mean, frame error, and the
        # circle's midpoint-tangent error.
        root_mean = _q(304, root_min).sqrt() + _q(166, 10_000) + eta**2 / 6
        assert root_mean < _q(2203, 10_000)

        g0 = 2 * _q(351, 10_000) / (1 - _q(351, 10_000))
        lam = _q(79, 100)
        normal = (
            (lam**2 - g0**2).sqrt() * (1 - _q(351, 10_000) ** 2).sqrt()
            - g0 * _q(351, 10_000)
        ) / (1 + lam**2).sqrt()
        assert normal > _q(600, 1000) + _q(1345, 100_000)


def test_multiscale_tree_and_loss_ledger() -> None:
    """Check the nonuniform 3,3,5,... tree and every depth loss ratio."""

    root_min, root_max, depth = 7350, 7382, 10
    # Two ternary levels followed by eight five-way levels, as in the proof.
    arities = [3, 3] + [5] * 8
    jumps = [F(758, 10_000), F(614, 10_000), F(810, 10_000), F(791, 10_000), F(808, 10_000)] + [F(0)] * 5

    assert len(arities) == len(jumps) == depth
    with arb_precision(192):
        allowance = _q(2203, 10_000)
        for jump in jumps:
            allowance += _q(jump)
        target_allowance = _q(5984, 10_000)
        assert allowance.lower() <= target_allowance <= allowance.upper()
        assert allowance < _q(600, 1000)

        divisor = 1
        for level, (arity, jump) in enumerate(zip(arities, jumps)):
            upper = _q(root_max) / divisor
            lower = _q(root_min) / divisor
            jump_arb = _q(jump)
            z = _arb_max(jump_arb / _q(arity - 1).sqrt(), _q(30, 100) / upper)
            loss_ratio = _q(184, 1000) * upper / z + (
                82 + _q(188) / lower
            ) / z**2
            assert loss_ratio < _q(54_000)
            divisor *= arity

        # At terminal depth the curvature estimate fits below the retained
        # tangent threshold even after all five nonzero jumps.
        terminal_upper = _q(root_max) / divisor
        assert _q(5984, 10_000) + terminal_upper / 2 < _q(600, 1000)


def test_multiscale_passage_capsule_and_reversal_margins() -> None:
    """Replay the translated-prism, capsule, and omitted-turn constants."""

    with arb_precision(192):
        pi = arb.pi()
        r = _q(1, 4)
        height = _q(160, 100)
        lam = _q(79, 100)
        c = (1 + lam**2).sqrt()
        cheap = _q(15, 100)
        cap = _q(25, 10) * c + 2

        clearance = cheap + r + height
        assert clearance.lower() <= _q(2) <= clearance.upper()
        assert height - c * r > c
        assert r + c * (1 + r) < 2 - cheap

        split = _q(1, 10)
        beta = (1 / split - split) / (2 * pi) + (
            2 * split * (r + split).asin() / (4 * pi * r**3 / 3)
        )
        wall = 2 * height * (2 * r.asin()) / (4 * pi * r**3 / 3)
        assert beta < _q(27, 10)
        assert 2 * (cap**2 / 2 + wall + beta) < _q(82)
        assert _q(4, 3) * cap**3 < _q(188)

        eta = _q(1345, 100_000)
        angle_gap = _q(35, 1000).acos() - eta - _q(599, 1000).asin()
        assert angle_gap > _q(875, 1000)
        saving = _q(875, 1000) - _q(875, 1000).sin()
        assert saving > _q(107, 1000)
        assert saving * _q(875, 1000) / 2 > cheap**2

        # Frame energy and root-endpoint correction give the global upper
        # bound on the sum of all replaced savings.
        singular_ratio = _q(2017, 1000) / _q(1983, 1000)
        energy = 2 * (1 + 2 * singular_ratio**2) * _q(290)
        length = _q(658, 100) * _q(2**36).sqrt()
        endpoint_term = (pi * _q(7382)) ** 2 / length
        assert energy + endpoint_term < _q(2500)


def test_multiscale_threshold_and_full_row_margin() -> None:
    """Check the passage-loss count, perimeter lower bound, and row margin."""

    n0 = 2**36
    with arb_precision(192):
        sqrt_n = _q(n0).sqrt()
        # k < 54000 S_* and S_* < 2500 imply m > .998 n.
        assert _q(54_000) * _q(2500) < _q(2, 1000) * _q(n0)
        m_fraction = _q(998, 1000)
        perimeter_ratio = 2 * arb.pi() * (
            m_fraction.sqrt() - 1 / sqrt_n
        )
        assert perimeter_ratio > _q(626, 100)

        p_lower = _q(626, 100) * sqrt_n
        insertion_ratio = (
            8 * arb.pi() * _q(54_000) / (p_lower - 2)
            + 8 / _q(107, 1000) * (2 * arb.pi() / p_lower).sqrt()
        )
        assert insertion_ratio < 1


def test_multiscale_public_certificate_and_independent_row_ratio() -> None:
    """Exercise the exact certificate and recheck its final ratio with Arb."""

    record = certificate()
    assert record["exact_for_all_n_from"] == 2**36
    assert F(record["insertion_fraction_upper"]) < 1
    costs = loss_by_depth()
    assert len(costs) == 10
    assert max(costs) < 54_000

    with arb_precision(192):
        root = _q(2**18)
        hull = _q(626, 100) * root
        independent = (
            8 * arb.pi() * _q(54_000) / (hull - 2)
            + 8 / _q(107, 1000) * (2 * arb.pi() / hull).sqrt()
        )
        assert independent < _q(F(record["insertion_fraction_upper"]))
