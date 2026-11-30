# Exact component packing in a spherical shell

Let $K$ be one component of a finite link of unit reach. For a point $o$
write $W=\max_{x\in K}|x-o|-\min_{x\in K}|x-o|$. As in
[Theorem 018](SHORT_CROSSING_DIAGRAMS.md), let $P_n$ be the least packing
perimeter for $n=\sum_{J\ne K}|\operatorname{lk}(K,J)|$ unit disks.
If $0\le W<4$ and $n>0$, then

$$
 L(K)\ \ge\ 4\pi+\min\{1,\sqrt{4-W^2/4}\}\,(P_n-2\pi).
$$

In particular $L(K)\ge 2\pi+P_n$ if $W\le2\sqrt3$. There is no condition
on the distance of the other filaments from $o$. For each positive width
allowance and a freely chosen shell, the class contains every planar
attaining configuration of Theorem 008. In fact place $o$ far along a
normal to the plane of the attaining component. Its radial spread then
tends to zero. For a prescribed shell the conclusion is a lower bound.

## A radial diagram and its disk pieces

First take a spatial polygon and a generic center away from it. Its
directions from $o$ trace a finite spherical diagram with minor
great-circle arcs as edges, transverse double points and no triple point.
Resolve projected self-crossings exactly as in Theorem 018, now joining
the two points of the polygon on the same ray by the radial segment
between them. Its length is at most the radial spread. The cycle
splitting terminates for the same reason as on the plane. After radial
edges have been collapsed, each terminal cycle projects onto a simple
spherical polygon.

We need an embedded triangular disk for each terminal cycle for which
each radial cut is still a straight boundary edge. Choose the smaller
radius at each vertex with a radial jump. On the incident edge that
requires the larger radius insert a nearby ordinary boundary vertex.
Use distinct inserted vertices when both ends of an edge require one.
The spherical polygon triangulation theorem gives a triangulation on at
least one side of a simple spherical polygon of minor arcs, using
spherical triangles and boundary vertices. This is its one-sided form
used in the proof for simple radial projections. Redundant
collinear subdivisions may be restored by dividing the incident triangle.
[Spherical triangulation theorem and radial lifting, §3](https://www.science.smith.edu/~jorourke/Papers/51.pdf) ·
[Barequet, Dickerson and Eppstein, Theorem 9](https://doi.org/10.1016/S0925-7721(98)00005-4).

Lift each spherical triangle to the flat triangle with the prescribed
positive radii on its three vertex rays. Every interior ray of its
spherical triangle meets this flat triangle exactly once. To see this,
use positive combinations of its three independent vertex directions
and normalize the coefficients of the lifted vertices to sum to one.
The lifts agree on shared edges, giving an embedded radial graph.
At a jump attach the triangle over the short incoming or outgoing
boundary arc between the inserted vertex and the two points on the
jump ray. It lies in their radial plane, with the side to the smaller
radius on the radial graph. Its interior lies strictly outside the graph
along these rays. The chosen boundary pieces have disjoint interiors.
The lifted graph and these triangles thus form an embedded disk with
all vertices on its boundary.

The intrinsic gluing proof of Theorem 018 now applies verbatim. A radial
seam is a straight geodesic on each disk. The endpoint variance identity
gives clearance $\sqrt{d^2-W^2/4}$ from every repeatedly linking
filament at endpoint clearance $d$ when the radicand is positive.
Therefore the lifted passages on different disk pieces cannot be joined
by a sufficiently short path across a seam. Majorization of the full
disk retains the clearance of the original boundary.

For a general unit-reach $K$ take inscribed polygonal approximations at
uniform error $\epsilon\to0$ and arbitrarily small generic perturbations
of the vertices and center. All seam endpoints lie on the polygon, so
their radial spread is at most $W+o(1)$ even if individual chords dip
inside the shell. The distance to each original linked filament is at
least $2-o(1)$, lengths converge and linking is preserved. One may vary
the center slightly even when $o\in K$, since a displacement of length
$b$ changes the spread by at most $2b$. Passing to the limit in the
polygonal inequality proves the claim, including the width endpoint.
