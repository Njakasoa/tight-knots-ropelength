"""Uniform fixed-point bounds for the angular windows in Theorem 028."""

from functools import lru_cache
import json
from math import isqrt


SCALE = 10**6
ANGLE_MIN = 350_000
ANGLE_MAX = 875_000


def ceil_div(a, b):
    return -((-a)//b)


def ceil_sqrt(a):
    r = isqrt(a)
    return r + (r*r != a)


def angular_weights():
    """Positive increments of a step function below 1/sqrt(1-mu^2)."""
    previous = 0
    for mu in range(ANGLE_MIN, ANGLE_MAX, 15_000):
        weight = isqrt(SCALE**4 // (SCALE**2-mu**2))
        yield mu, weight-previous
        previous = weight


WEIGHTS = tuple(angular_weights())

# All entries are in millionths. For each harmonic-radius band the columns
# give phase limits for low D (short/long inner arc, outer arc), high D
# (inner arc, outer arc), and lower/upper bounds on 1/d. The phase checker
# verifies every entry, including the final unbounded band.
RADIUS_BANDS = (
    (12_160_000, 13_000_000, (120_000, 145_000, 517_000), (153_000, 554_000), (83_000, 98_000)),
    (13_000_000, 16_000_000, (111_000, 135_000, 481_000), (141_000, 515_000), (66_000, 91_000)),
    (16_000_000, 22_000_000, (88_000, 107_000, 380_000), (112_000, 404_000), (47_000, 71_000)),
    (22_000_000, 32_000_000, (62_000, 76_000, 267_000), (79_000, 281_000), (32_000, 50_000)),
    (32_000_000, None, (42_000, 51_000, 181_000), (52_000, 191_000), (0, 34_000)),
)


@lru_cache(maxsize=256)
def extremal_errors(t_hi, phase):
    """Enlarge the individual and sum budgets, then take an extreme pair."""
    individual = ceil_sqrt(2*phase*SCALE)
    mean = ceil_sqrt(phase*SCALE + ceil_div(367*phase**2, 1000))
    maximum = ceil_div(t_hi*individual, SCALE)
    both = ceil_div(2*t_hi*mean, SCALE)
    return maximum, min(maximum, max(0, both-maximum))


def inner_upper_endpoint(h, i, r, inv_lo, inv_hi):
    # Lower bound for the upper endpoint of the angular window.
    quad = h*h - 2*h*i - r*r
    inv = inv_lo if quad >= 0 else inv_hi
    return min(ANGLE_MAX, (2*SCALE**2*(h-i) + inv*quad)//(2*SCALE*r))


def outer_lower_endpoint(h, o, R, inv_lo, inv_hi):
    # Upper bound for the lower endpoint. R is rounded down.
    z = h + SCALE + o
    quad = z*z - R*R
    inv = inv_hi if quad >= 0 else inv_lo
    return ceil_div(2*SCALE**2*z + inv*quad, 2*SCALE*R)


def box_lower(t_lo, t_hi, h_lo, h_hi, phases, inv_lo, inv_hi):
    """Lower bound D plus the area for every (sqrt(D), h, 1/d) in the box."""
    inner_short, inner_long, outer = phases
    o1, o2 = extremal_errors(t_hi, outer)
    total = 0
    step = 5_000
    for r in range(SCALE+step, 1_550_000+1, step):
        i1, i2 = extremal_errors(t_hi, inner_short if r <= 1_250_000 else inner_long)
        top = (inner_upper_endpoint(h_lo, i1, r, inv_lo, inv_hi)
               + inner_upper_endpoint(h_lo, i2, r, inv_lo, inv_hi))
        R = r + 3*SCALE*SCALE//r
        v1 = outer_lower_endpoint(h_hi, o1, R, inv_lo, inv_hi)
        v2 = outer_lower_endpoint(h_hi, o2, R, inv_lo, inv_hi)
        angle = sum(dw*max(0, top-max(mu, v1)-max(mu, v2)) for mu, dw in WEIGHTS)
        total += (r*r-(r-step)**2)*angle
    return t_lo*t_lo//SCALE + total//(2*SCALE**3)


def cover(t_lo, t_hi, phases, inv_lo, inv_hi, target):
    """Subdivide both free parameters until each nonempty box clears target."""
    h_floor = 998_000
    stack = [(t_lo, t_hi, h_floor, SCALE + ceil_div(8*t_hi, 5))]
    leaves = 0
    minimum = None
    while stack:
        a, b, c, d = stack.pop()
        d = min(d, SCALE+ceil_div(8*b, 5))
        if c > d:
            continue
        bound = box_lower(a, b, c, d, phases, inv_lo, inv_hi)
        if bound > target:
            leaves += 1
            minimum = bound if minimum is None else min(minimum, bound)
            continue
        if max(b-a, d-c) <= 1:
            raise ArithmeticError(f"Unresolved parameter box {(a,b,c,d)} with bound {bound}")
        if b-a >= d-c:
            m = (a+b)//2
            stack.extend(((a,m,c,d), (m,b,c,d)))
        else:
            m = (c+d)//2
            stack.extend(((a,b,c,m), (a,b,m,d)))
    if minimum is None:
        raise ArithmeticError("Empty parameter cover")
    return {"boxes": leaves, "lower_millionths": minimum}


def certificate():
    split_sq = 200_000*SCALE
    split_lo, split_hi = isqrt(split_sq), ceil_sqrt(split_sq)
    top = ceil_sqrt(315_000*SCALE)
    results = {}
    for start, _, low, (inner, outer), inverse in RADIUS_BANDS:
        results[str(start)] = {
            "low_D": cover(0, split_hi, low, *inverse, 315_000),
            "high_D": cover(split_lo, top, (inner, inner, outer), *inverse, 315_000),
        }
    return results


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
