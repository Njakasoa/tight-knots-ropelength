"""Exact coefficient checks and dyadic mesh replays for the finite packing bound."""

from collections import Counter, defaultdict
from fractions import Fraction
import json
from math import isqrt

if __package__:
    from .certify_multiplicity import atan_bounds
else:
    from certify_multiplicity import atan_bounds


# One coordinate tick is a quarter of a physical unit. The final square
# side is two ticks, so even the smallest square has an integer center.
TICKS = 4
MIN_SIDE = 2


def corners(square):
    x, y, side = square
    return ((x, y), (x + side, y), (x + side, y + side), (x, y + side))


def edges(vertices):
    return zip(vertices, vertices[1:] + vertices[:1])


def midpoint(a, b):
    return ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)


def supports(polygon):
    """Inward integer halfplanes nx*x + ny*y >= offset for a CCW polygon."""
    result = []
    for a, b in edges(polygon):
        nx, ny = a[1] - b[1], b[0] - a[0]
        offset = nx * a[0] + ny * a[1]
        if (nx, ny) == (0, 0) or any(nx*x + ny*y < offset for x, y in polygon):
            raise ValueError("Use a counterclockwise convex polygon without zero edges.")
        result.append((nx, ny, offset))
    return result


def classify(square, bounds, halfplanes):
    """Exact closed-set intersection and interior distance > twice the side."""
    x, y, side = square
    xmin, ymin, xmax, ymax = bounds
    if x > xmax or y > ymax or x + side < xmin or y + side < ymin:
        return False, False
    deep = True
    for nx, ny, offset in halfplanes:
        value = nx*x + ny*y - offset
        maximum = value + side*(max(nx, 0) + max(ny, 0))
        if maximum < 0:
            return False, False
        minimum = value + side*(min(nx, 0) + min(ny, 0))
        if minimum <= 0 or minimum**2 <= (2*side)**2 * (nx*nx + ny*ny):
            deep = False
    # Polygon edge normals together with the box axes above are all
    # separating axes for these two convex polygons.
    return True, deep


def mesh_certificate(polygon):
    """Replay the proof on a convex polygon with integer-tick edge lengths."""
    halfplanes = supports(polygon)
    perimeter = 0
    for a, b in edges(polygon):
        squared = (a[0] - b[0])**2 + (a[1] - b[1])**2
        length = isqrt(squared)
        if length**2 != squared:
            raise ValueError("The exact perimeter fixture requires integer-tick edge lengths.")
        perimeter += length
    xs, ys = zip(*polygon)
    bounds = min(xs), min(ys), max(xs), max(ys)
    if (bounds[0] + bounds[2]) % 2 or (bounds[1] + bounds[3]) % 2:
        raise ValueError("The fixture bounding-box center must have integer coordinates.")
    root_side = TICKS
    while root_side < perimeter:
        root_side *= 2
    root = ((bounds[0] + bounds[2] - root_side)//2,
            (bounds[1] + bounds[3] - root_side)//2, root_side)
    pending = [root]
    kept = []
    while pending:
        square = pending.pop()
        x, y, side = square
        touches, deep = classify(square, bounds, halfplanes)
        if not touches:
            continue
        if deep or side == MIN_SIDE:
            kept.append(square)
            continue
        half = side // 2
        pending.extend((x + dx, y + dy, half) for dx, dy in corners((0, 0, half)))

    vertices = {p for square in kept for p in corners(square)}
    incident = defaultdict(list)
    triangle_edges = Counter()
    area_twice = triangles = hanging = perimeter_upper = 0
    for square in kept:
        side = square[2]
        points = corners(square)
        center = midpoint(points[0], points[2])
        for a, b in edges(points):
            # Compare the triangles' actual uncancelled edges against an
            # independent enumeration of both owners of each elementary edge.
            step = ((b[0] - a[0])*MIN_SIDE//side, (b[1] - a[1])*MIN_SIDE//side)
            start = a
            for _ in range(side // MIN_SIDE):
                end = start[0] + step[0], start[1] + step[1]
                incident[min(start, end), max(start, end)].append((start, end, side))
                start = end
            middle = midpoint(a, b)
            if middle in vertices:
                hanging += 1
                sections = [(a, middle), (middle, b)]
            else:
                sections = [(a, b)]
            for start, end in sections:
                face = (center, start, end)
                perpendicular = []
                for i, v in enumerate(face):
                    u, w = face[(i + 1) % 3], face[(i + 2) % 3]
                    perpendicular.append((u[0]-v[0])*(w[0]-v[0]) + (u[1]-v[1])*(w[1]-v[1]))
                cross = ((start[0]-center[0])*(end[1]-center[1])
                         - (start[1]-center[1])*(end[0]-center[0]))
                if min(perpendicular) != 0 or cross <= 0:
                    raise ArithmeticError("Face is not a positively oriented right triangle.")
                area_twice += cross
                triangles += 1
                for u, v in edges(face):
                    if (u[0]-v[0])**2 + (u[1]-v[1])**2 > side*side:
                        raise ArithmeticError("An edge exceeds the bound for its square.")
                    key = min(u, v), max(u, v)
                    triangle_edges[key] += 1 if u < v else -1
                    perimeter_upper += side

    exterior = {}
    for key, owners in incident.items():
        if len(owners) == 1:
            a, b, side = owners[0]
            if side != MIN_SIDE:
                raise ArithmeticError("Exposed edge belongs to a coarse square.")
            exterior[key] = 1 if a < b else -1
        elif len(owners) == 2:
            a, b, first = owners[0]
            c, d, second = owners[1]
            if (a, b) != (d, c) or max(first, second) > 2*min(first, second):
                raise ArithmeticError("Adjacent leaves violate orientation or balance.")
        else:
            raise ArithmeticError("An elementary edge has more than two owners.")
    if exterior != {k: v for k, v in triangle_edges.items() if v}:
        raise ArithmeticError("Actual face boundaries leave a crack or an overlap.")
    counts = Counter(s for x, y, s in kept)
    levels = (root_side // MIN_SIDE).bit_length()
    if area_twice != 2*sum(s*s*count for s, count in counts.items()):
        raise ArithmeticError("The triangle areas do not sum to the square areas.")
    if any(s*count > 10*perimeter for s, count in counts.items()):
        raise ArithmeticError("Per-scale square count exceeds the proof bound.")
    if triangles*TICKS > 320*perimeter or perimeter_upper > 240*perimeter*levels:
        raise ArithmeticError("The replay exceeds a global complexity bound.")
    area_polygon_twice = sum(a[0]*b[1] - a[1]*b[0] for a, b in edges(polygon))
    excess = Fraction(area_twice - area_polygon_twice, 2*TICKS*TICKS)
    physical_length = Fraction(perimeter, TICKS)
    # Both 7/10 and 3/2 are lower bounds for the positive irrational
    # constants 1/sqrt(2) and pi/2. This stricter check is fixture-specific.
    if not 0 <= excess <= Fraction(7, 10)*physical_length + Fraction(3, 2):
        raise ArithmeticError("Fixture exceeds the parallel-body area budget.")
    return {"perimeter": str(physical_length), "triangles": triangles,
            "hanging_sides": hanging, "exposed_edges": len(exterior),
            "area_excess": str(excess), "dyadic_levels": levels,
            "squares_by_side_in_ticks": dict(sorted(counts.items()))}


def coefficient_certificate():
    # Every retained square has at most eight right triangles with three
    # edges of length <=s. Summing 1/s from s=1/2 upwards costs at most 4.
    scale_count, faces_per_square = 10, 8
    face_factor = scale_count*faces_per_square*4
    perimeter_factor = scale_count*faces_per_square*3
    edge_error = 14*perimeter_factor
    face_error = 43*face_factor
    if (face_factor, perimeter_factor, edge_error, face_error) != (320, 240, 3360, 13760):
        raise ArithmeticError("Finite packing coefficients do not agree.")
    return {"face_factor": face_factor, "perimeter_factor_per_level": perimeter_factor,
            "edge_error_per_level": edge_error, "face_error": face_error}


def finite_length_bounds(coefficients):
    """Exclude L <= c sqrt(n) throughout each infinite range by rational bounds."""
    a_lo, _ = atan_bounds(5, 8)
    _, b_hi = atan_bounds(239, 4)
    pi_lo = 16*a_lo - 4*b_hi
    sqrt3_lo = Fraction(17320508, 10**7)
    if sqrt3_lo**2 >= 3:
        raise ArithmeticError("Invalid rational lower bound for the square root.")
    rows = []
    for x0, c in [(10**8, "6.57"), (10**10, "6.5974"), (10**12, "6.59781")]:
        c = Fraction(c)
        cutoff = 1
        exponent = 0
        while cutoff < c*x0:
            cutoff *= 2
            exponent += 1
        # For 2^j x0 <= sqrt(n) < 2^(j+1) x0, H <= 3 + exponent + j.
        # The resulting (constant + linear*j)/2^j is greatest at j=0.
        levels = 3 + exponent
        perimeter_error = coefficients["edge_error_per_level"] * levels
        envelope = (c*c/(8*pi_lo*sqrt3_lo)
                    + c*(1 + perimeter_error + coefficients["face_error"])/x0
                    + Fraction(1, x0*x0))
        if envelope >= 1:
            raise ArithmeticError("The proposed finite length bound fails certification.")
        rows.append({"multiplicity_at_least": x0*x0,
                     "length_over_sqrt_n_exceeds": str(c),
                     "normalized_upper": str(envelope)})
    return rows


def certificate():
    coefficients = coefficient_certificate()
    return {"coefficients": coefficients, "finite_bounds": finite_length_bounds(coefficients),
            "rectangle": mesh_certificate(((-96, -80), (96, -80), (96, 80), (-96, 80))),
            "diamond": mesh_certificate(((60, 0), (0, 80), (-60, 0), (0, -80)))}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
