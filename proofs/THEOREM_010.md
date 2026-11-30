# Theorem 010 — sharp asymptotic packing for unrestricted linking multiplicity

Let $K$ be one component of a finite link whose union has reach at least
one in $\mathbb R^3$. Write $L=L(K)$ and
$n=\sum_{J\ne K}|\operatorname{lk}(K,J)|\ge1$. The filaments may
have arbitrary shape and each linking number may have arbitrary magnitude.
For every integer $m\ge3$,

$$
 n\le \frac{L^2}{8\pi\sqrt3}
       +\frac{3L^2}{m}+14(1+4m/3)L+43m.                   \tag{1}
$$

In particular, if $I_n$ is the infimum of the component length at
multiplicity $n$, then
$$
 \boxed{\displaystyle\lim_{n\to\infty}\frac{I_n}{\sqrt n}
                 =\sqrt{8\pi\sqrt3}.}                      \tag{2}
$$
The same limit holds when all $n$ turns must link **one** other filament.
Only $K$'s length is minimized. The other filament's length is free.

For each fixed integer $p\ge1$ this gives the unrestricted torus-link bound
$$
 \liminf_{Q\to\infty}
 \frac{\operatorname{Rop}(T(pQ,Q))}{[pQ(Q-1)]^{3/4}}
 \ \ge\ \sqrt{8\pi\sqrt3}\,p^{-1/4}.                       \tag{3}
$$
Every component has $n=p(Q-1)$. Apply the uniform inequality (1) to each
component and sum. For $p=1$ the leading constant was already known.
For repeated linking, (3) replaces $2\pi$ in the classical linking-number
estimate by $\sqrt{8\pi\sqrt3}$, a factor $\sqrt{2\sqrt3/\pi}$.
The component-length sharpness in (2) allows the other lengths to grow
and does not establish sharpness for the total length in (3).
[Cantarella, Kusner and Sullivan, Theorems 10–11 and the multiplicity question](https://arxiv.org/pdf/math/0103224#page=11) ·
[Klotz, §5.4](https://arxiv.org/html/2611.14234v1#S5.SS4).

## Averaging intersections over translations

Let $\mathcal J$ be the union of the other filaments. For a measurable
portion of these curves of arclength $s$, the normal disks of radius
$r<1$ over its points occupy volume $\pi r^2s$. Indeed reach makes the
normal coordinates injective. In a local parallel normal frame the
Jacobian is $1-u\kappa_1-v\kappa_2$ almost everywhere; its integral
over a centered disk is $\pi r^2$. This applies to the $C^{1,1}$
centerlines of positive reach, using local frames and the area formula.
Consequently the arclength inside any ball of radius one is at most
$32/3$, by enclosing these disks in the concentric ball of radius $1+r$
and letting $r\uparrow1$.

Translate a finite collection of parametrized oriented surfaces by a
common vector $b$ uniformly distributed in the unit ball. For one
surface $S$ of area $A$ counted with multiplicity, the expected number
of unsigned intersections of $S+b$ with $\mathcal J$ is at most
$(8/\pi)A$. Apply the area formula to $(x,j)\mapsto j-S(x)$ on
the parameter surface times the filaments. Its Jacobian is at most the
surface area density times the arclength density. Restricting to
$|j-S(x)|<1$ and using the local arclength bound proves the estimate
after division by $4\pi/3$. Parametrizations here are piecewise $C^1$.
For almost every shift the intersections of all faces under consideration
are transverse, finite, and avoid their boundary edges. Critical
preimages have images of measure zero by the same area formula.
Summing expectations allows one generic shift with total count at most
three times the combined area. Zero-area pieces are missed almost surely.

## Packing the signed crossings of one triangle

Take a translated nondegenerate triangular face $F$ with perimeter
$d$. Consider the prism over it, with caps at signed normal heights
$-1,+1$. Intersect $\mathcal J$ with this closed prism. For generic
shift, each component of this intersection is either a closed curve
or an arc whose endpoints are transverse boundary intersections.
For any such arc, the signed count of its middle-face crossings is
half the difference of the signs of the endpoint heights, with an
overall orientation choice. This follows from the successive sign
changes at the simple zeros of height. A closed component contributes
zero. Thus an arc contributes at most one in absolute value, however
often it crosses the middle face.

Charge every contributing arc incident to a lateral wall to one of
its wall intersections. An intersection is incident to only one
inside arc. Every remaining contributing arc runs from one cap
to the other. Choose one middle-face crossing $P$ on each such arc.

* If $P$ is within distance two of $\partial F$, the arc contains one
  unit of arclength on either side of $P$, since its endpoints lie on
  opposite caps. Those two portions lie within distance three of
  $\partial F$ and different arcs give disjoint portions on the physical
  filaments. The length of $\mathcal J$ in this neighborhood is at most
  $256/3+16d$. Indeed its radius-$r$ normal disks lie within distance
  $3+r$ of the triangle boundary. The volume swept by a ball of radius
  $R$ along a polygonal path of length $d$ is at most
  $4\pi R^3/3+\pi R^2d$, by adding the straight segments in order.
  Divide by $\pi r^2$ and let $r\uparrow1$. The number of these arcs
  is at most $128/3+8d$.
* The other chosen points are pairwise at least two apart. Points on
  distinct filaments already have this separation. If two points on the
  same filament were at distance below two, their planar chord would
  lie in the triangle at boundary distance at least two by convexity.
  Each chord point is within distance less than one of a selected endpoint,
  hence within the domain of unique nearest-point projection onto the link.
  This projection joins the two points on the same filament and stays
  inside the prism: its normal height has magnitude less than one and
  its horizontal displacement is less than one. This would connect
  two different components of the intersection with the prism.

The latter points support unit disks with disjoint interiors inside
the triangle. Any triangle tiles the plane: double it to a parallelogram
by a half-turn about a side midpoint, then translate the resulting pair.
The disks replicate to a periodic packing of the same density. Thue's
density bound $\pi/(2\sqrt3)$ bounds their count by
$\operatorname{area}(F)/(2\sqrt3)$. Each triangle is treated in its
own plane and its own prism. Physical triangles and prisms may overlap,
because the algebraic and error estimates are summed per face.
[Chang and Wang, planar disk packing theorem](https://arxiv.org/abs/1009.4322).

## A spanning chain with controlled face areas and edges

Mark $m$ arclength-spaced points of $K$. Join them in order to obtain
a polygon $P$, perturbing its vertices arbitrarily little to give a
simple polygon of length at most $L+\epsilon$. Parameterize each edge
on the corresponding subarc interval. Uniformly the two paths differ
by at most $L/m+\epsilon$. The straight homotopy is a parametrized
annulus $H$ with area at most
$$
  (L/m+\epsilon)(L+L(P))/2 .
$$
The area estimate integrates the product of the displacement with the
interpolated boundary speeds. This annulus accounts for every change
of linking in the polygonal simplification.

Choose a point $p$ off $P$ from which the radial projection of $P$ onto
the unit sphere has length $2\pi$, by CKS Lemma 9. The fan from $p$
to the edges of $P$ has $m$ triangles. To develop it in the plane, use
the actual vertex distances to $p$ as radial coordinates and accumulate
the (nonnegative) successive apex angles. Their sum is $2\pi$ because
the radial projection of each straight edge traces a great-circle arc.
The developed boundary has length $L(P)$. Its signed area is the sum
of the unsigned triangle areas: each triangle turns through an angle
in $[0,\pi)$ in the same direction. The planar isoperimetric inequality
for a closed rectifiable path bounds this area by $L(P)^2/(4\pi)$.
Degenerate radial triangles contribute zero area.

The minimum distance from $p$ to $P$ is at most $L(P)/(2\pi)$, since
the speed of spherical projection is at most speed divided by distance.
The diameter of a closed polygon of length $L(P)$ is at most $L(P)/2$.
Thus all apex-to-vertex radii are below $2L(P)/3$, and the sum of all
face perimeters is at most $(1+4m/3)L(P)$.
[CKS, Lemma 9](https://arxiv.org/pdf/math/0103224#page=9).

The annulus together with the oriented fan spans $K$. Choose one generic
translation for all surfaces, applying the averaging bound only to $H$
and the lateral walls of the prisms. Their total area is at most
$\operatorname{area}(H)+2\sum_F d_F$. Include middle faces, caps and
edges in the genericity requirement. For each $J$, the signed
intersection with the translated chain equals $\operatorname{lk}(K,J)$:
the boundary is $K+b$, joined to $K$ by a translation of length less
than one while $\operatorname{dist}(K,J)\ge2$. Fan orientations and the
homotopy boundary cancel along $P+b$. Taking absolute values for each
$J$, the triangle bounds and the charged intersections give
$$
 n\le \frac{\sum_F\operatorname{area}(F)}{2\sqrt3}
         +3\operatorname{area}(H)+14\sum_F d_F+43m .
$$
Let $\epsilon\downarrow0$. This proves (1), counting crossings with the
same physical filament any number of times.

## Sharpness and finite scope

Use $m=\lceil\sqrt L\rceil$ in (1) for large $L$. It gives
$n\le L^2/(8\pi\sqrt3)+O(L^{3/2})$ with an absolute constant. In
particular $n\to\infty$ forces $L\to\infty$, and (2)'s lower limit
follows.

For the reverse inequality use the planar triangular lattice with spacing
two and cell area $2\sqrt3$. Its centered fundamental parallelograms
lie within distance two of their centers. The disk of radius
$t=\sqrt{2\sqrt3\,n/\pi}$ meets cells of at least $n$ centers,
all within distance $t+2$ of the origin. Choose $n$ of them. The
boundary of their convex hull plus the radius-two disk has length
at most $2\pi(t+4)$. The construction of [Theorem 008](THEOREM_008.md)
closes all passages with one other filament of linking number $n$
at unit tube radius. This proves (2) at every sequence of integer
multiplicities. The exact finite inequality $L\ge2\pi+P_n$ for
arbitrary nonplanar components remains open.

The [rigidity theorem](MULTIPLICITY_RIGIDITY.md) identifies the
rescaled shape of every asymptotically shortest component. Applying
it to many linked components at once gives a [strictly higher
total-length lower bound](THEOREM_011.md).
