"""Independent interval checks for the signed Plateau collar and its dyadic tail."""

from fractions import Fraction

from experiments.certify_signed_collar_packing import certificate, loss_by_depth
from src.certification.arb_backend import arb, arb_precision


def test_signed_flux_boundary_and_collar_loss():
    with arb_precision(160):
        pi = arb.pi()
        split = arb(1)/5
        bounded_part = (1/split-split)/(2*pi)
        near_filaments = (2+split)**3*(split-split**3/3)/pi
        primitive_mean = bounded_part+near_filaments
        wall_density = pi/(4*pi/3)
        assert primitive_mean < arb(3)/2
        assert primitive_mean+3*wall_density < arb(15)/4
        # The deep cells leave the first h-5 units of the collar free.
        loss = 206*(2*arb(3).sqrt()/pi-1) + 5 + 2*arb(3).sqrt()*arb(15)/4
        assert 39 < loss < 40


def test_dyadic_charges_from_area_wall_and_capsule():
    with arb_precision(160):
        recorded = loss_by_depth()
        jumps = [35, 20, 14, 11, 10] + [9]*5 + [0]*9
        assert len(recorded) == len(jumps) == 19
        for depth, (jump, bound) in enumerate(zip(jumps, recorded)):
            short = arb(20_000)/2**depth
            long = arb(20_010)/2**depth
            mean_jump = arb(jump)/1000
            costly_cutoff = 1/(5*long)
            z = max(mean_jump, costly_cutoff)
            # Restricted to costly intervals, the saving per unit arclength is
            # at least z²/2. The ruled filling costs length/(sqrt(3) z) per saving.
            fan = arb(9)/2*long/(arb(3).sqrt()*z)
            wall = (arb(9)/2)*3*2/z**2
            capsule = (36+288/short)*2/z**2
            rational = arb(bound.numerator)/bound.denominator
            assert fan+wall+capsule < rational < 1_600_000
            assert (mean_jump > costly_cutoff) == (depth < 10)
        record = certificate()
        assert record["threshold"] == 10**14
        assert record["terminal_depth"] == len(recorded)
        assert record["worst_loss_depth"] == recorded.index(max(recorded)) == 0
        assert record["worst_loss_upper"]-1 < max(recorded) < record["worst_loss_upper"]
        assert record["worst_loss_upper"] == 1_567_297


def test_prism_clearance_near_economical_and_costly_chords():
    with arb_precision(160):
        translation_radius = Fraction(1, 3)
        discard_radius = Fraction(7, 3)
        translate = arb(translation_radius.numerator)/translation_radius.denominator
        height = arb(3)/2
        cheap = arb(1)/10
        lip = arb(5).sqrt()/2
        discard_distance = arb(discard_radius.numerator)/discard_radius.denominator
        assert 2*translate.asin()/(4*arb.pi()*translate**3/3) < arb(9)/2
        assert translate+height+cheap < 2
        assert lip*(1+translate) < height
        assert translate+lip*(1+translate)+cheap < 2
        # Equality of the radii is safe since retained points project strictly
        # farther than 7/3 away and the translation lies in the open ball.
        assert discard_radius-translation_radius == 2
        assert 2*translate < discard_distance
        assert 2 < discard_distance
        to_chord = (discard_distance**2+(height+discard_distance/2)**2).sqrt()
        assert 2*height/lip > 2
        assert to_chord+1+1 < 6
        assert 6**2 == 36 and 4*6**3//3 == 288


def test_frame_reversal_and_row_at_the_lower_endpoint():
    with arb_precision(160):
        n = arb(10**14)
        pi = arb.pi()
        length = 5*n.sqrt()
        radius = length/(2*pi)
        deficit = 168*pi/length
        high = (2*deficit).sqrt()
        gram = 6*deficit+4*high
        frame = 1-(1-gram).sqrt()
        position = frame+high
        mean_error = (336*pi/20_000).sqrt()+frame+20_010/(2*radius)
        assert mean_error < arb("0.242")
        assert position < arb("0.0145")
        chord_error = (2-2*(1-arb("0.377")**2).sqrt()).sqrt()
        reversal = (2-4*position).sqrt()
        assert reversal-chord_error-20_010/(2*radius) > arb("0.86")
        min_saving = arb("0.86")**3/6
        assert min_saving > arb("0.1")
        assert arb("1.76")*min_saving/2 > arb("0.01")

        m = n-1_600_000*3400
        p = 2*pi*(m.sqrt()-1)
        assert p > 6*n.sqrt()
        stride = arb("2.01")
        turn = 2*pi*(stride/100+2/p.sqrt())
        assert stride*(turn/2).cos() > 2
        buffer = 8*pi/p.sqrt()+4*(2/p.sqrt()).asin()
        row_factor = 4*pi*stride+101*buffer
        assert row_factor < 26
        assert 26*1_600_000/p < arb("0.70")
        assert 34/p.sqrt() < arb("0.05")*min_saving
