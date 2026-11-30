# Theorem 030 — separated zeros of a tube patch in a strip

Let $U$ be a bounded planar open set contained in a strip of width
$2r$, where $r>0$. Let $f:U\to\overline B(0,r)$ be continuous and
length-nonincreasing on rectifiable paths. Assume $|f(x)|\to r$ at
$\partial U$. Write $m=\deg(f,U,0)$, defined by excision about the
compact zero set. Then **at least $|m|$ zeros are pairwise at distance
at least $2r$**. Their open radius-$r$ disks lie in $U$. The
boundary may be nonrectifiable, and the zero set may contain intervals.

## Comparing convex chains with a circular arc

Scale to $r=1$. Put $\phi(t)=2\arcsin(t/2)$ for $0\le t\le2$.
Consider the lower minor arc of a unit circle between two points on a
horizontal chord of length $d<2$. For a convex graph between those
endpoints, lying between the arc and the chord, any inscribed polygonal
chain with successive edge lengths $l_i$ satisfies
$$
                      \sum_i\phi(l_i)\le\phi(d).                    \tag{1}
$$
Indeed fix the ordered abscissas of the polygon. Its ordinates range
in the compact polytope specified by the fixed endpoints, the lower
bounds from the circle and nondecreasing consecutive slopes. Convexity
puts the graph below the horizontal chord. This entire circular segment
is in the convex hull of the minor arc, so its diameter is $d<2$.
The function to maximize in (1) is convex in the ordinates because
$\phi$ is increasing and convex and each chord length is a norm.

At an interior abscissa, contact with the lower circle and equality of
the two adjacent slopes are incompatible by strict convexity of the
circular graph. At a vertex of the polytope at least as many independent
inequalities are tight as there are free ordinates. Thus every interior
abscissa is a contact or has collinear neighbors. On a straight segment
$\phi(u)+\phi(v)\le\phi(u+v)$ by convexity and $\phi(0)=0$.
Merge the collinear edges. For the remaining vertices on the minor arc,
$\phi$ of the chord is exactly the intervening circular arclength.
This proves (1) at each vertex and hence on the entire polytope.

## The upper and lower paths between two zeros

Place the strip at $-1<y<1$. A zero $z$ has distance at least one
from $\partial U$ by following a segment to a nearest boundary point.
Thus every zero is on $y=0$ and $B(z,1)\subset U$. More generally
$|f(x,y)|\ge |y|$, by following a vertical segment to the first
boundary on the nearer strip side. Write $Z$ for the compact set of
zero abscissas.

Take $a,b\in Z$, $0<d=b-a<2$. The two unit disks contain the whole
axis segment between their centers. On $[a,b]$ let $H(x)$ be the
first upper boundary height above that segment. It is lower semicontinuous
by openness and compactness of each shorter vertical segment.
$H(a)=H(b)=1$. Write $s=\sqrt{1-d^2/4}>0$. On each half-interval
the nearest unit disk gives a concave semicircular lower bound for $H$.
Hence $H$ lies above the broken line joining $(a,1)$,
$((a+b)/2,s)$ and $(b,1)$. This line is convex. These three points
also lie on the lower minor arc of the unit circle centered at
$((a+b)/2,1+s)$.

Let $h$ be the greatest convex minorant of $H$. It lies above this
broken line, hence above the lower circular arc, and joins the same
endpoints. Its slopes are bounded by the two endpoint slopes of the
broken line, so $h$ is Lipschitz. Its contact set with $H$ is closed.
On every complementary interval $h$ is affine. For instance use the
lower boundary of the convex hull of the compact vertical segments
$\{(x,y):H(x)\le y\le 1\}$. Each extreme point of that hull is in the
original set, so any noncontact point on the lower boundary is in the
interior of a straight face.

The upper path $\gamma(x)=(x,h(x))$ has a well-defined image trace
even where it meets $\partial U$. The interior graphs with heights
$(1-\epsilon)h$ converge to it, and vertical contraction makes their
images uniformly Cauchy. Their limiting trace has length on each
subinterval at most the corresponding graph length, by contraction
and lower semicontinuity of length. Its modulus is at least $s$ and
equals one on the contact set. It therefore admits an absolutely
continuous real argument. Along the contact set the absolute argument
derivative in source arclength is at most one almost everywhere.

On a complementary interval, the straight source segment has length
$l<2$, with endpoint images on the unit circle. A path of length
less than two between points of that circle cannot reach the ray
opposite its initial value. Reaching a point of radius $t$ on that
ray and then the unit circle would cost at least $(1+t)+(1-t)=2$.
The chord of the two endpoint images is at most $l$. Thus the
absolute **net** argument change on the gap is at most $\phi(l)$.
For any finite selection of gaps, (1) bounds the sum of their
$\phi(l)$'s plus the arclength of the rest of the graph by $\phi(d)$.
To see this, keep the selected chords intact and refine partitions on
the remaining portions, using $l\le\phi(l)$. Exhausting the gaps
and integrating the argument derivative on the contact set gives
$$
                 |\Delta_{\rm upper}\arg f|\le\phi(d)<\pi .         \tag{2}
$$
Reflection gives the same bound for a lower path between $(a,-1)$
and $(b,-1)$. For $a=b$ both paths are constant and (2) has value
zero. The two contact values at a zero's upper and lower strip edges
are unique along the vertical fiber. Consecutive paths sharing a zero
therefore agree at their respective ends.

## From argument increments to a packing

Suppose $Z\ne\varnothing$. Let $M$ be the maximum size of a
two-separated subset. It is unchanged when the separation threshold is
lowered to some $\tau<2$, $\tau>0$. Otherwise $M+1$ ordered points
at separations tending to two would have a limit in $Z^{M+1}$ at
separation two. Start with $a_1=\min Z$. After $a_i$ take the least
zero $a_{i+1}\ge a_i+\tau$, if one exists. Finish the current group
at $b_i=\sup(Z\cap[a_i,a_i+\tau))$. These endpoints are zeros, the
closed intervals $[a_i,b_i]$ cover $Z$, and their widths are at
most $\tau$. There are at most $M$ groups since the $a_i$ are
$\tau$-separated. Successive groups either touch at a zero or have
a positive zero-free gap.

For a maximal run of touching groups, concatenate their upper paths
and their lower paths. Close the run at its two ends just outside the
extreme abscissas, in zero-free gaps. Here are details at a left
endpoint $a$; the right end is the reflection. At $x=a-e$ for
small $e>0$, the vertical component containing the axis has upper
and lower endpoints between heights $\sqrt{1-e^2}$ and one in
absolute value. The vertical path trace has unit endpoint moduli,
length at most two and misses zero. Its total argument increment has
absolute value at most $\pi$. In fact reaching the opposite ray
without meeting zero makes the first distance lower bound $1+t$
strict, so the same length argument as above applies even at length
two. Join each endpoint to $(a,\pm1)$ through the disk about
$(a,0)$ and the end fiber, with length tending to zero. For example
run horizontally at height $\pm(1-2e^2)$ and use short vertical joins.
These traces have modulus tending uniformly to one. Their argument
increments are $o(1)$.

The resulting closed trace has winding equal, up to the traversal
orientation, to the charge of all zeros in the run. Indeed the upper
and lower paths can be moved slightly towards the axis into $U$,
and the vertical joins trimmed inside their fibers. This gives a
Jordan loop bounding a vertically filled domain in $U$ between the
two end cuts. Every intermediate vertical segment belongs to $U$
by the first-exit construction. The domain contains exactly the
run's zeros, also when the run consists of a singleton. The boundary
images converge to the closed trace and avoid zero throughout for
small perturbations, so degree excision gives the asserted winding.

At each shared abscissa insert a target-circle arc between the two
contact values with argument increment at most $\pi$ in absolute
value. Use it in opposite directions for the neighboring groups.
This decomposes the total winding into a sum of integer windings of
closed target loops. The inserted arcs cancel exactly. Each group's
loop has absolute net angle at most
$$
                 2\pi+2\phi(\tau)+o(1)<4\pi
$$
for sufficiently small end extensions. The strict margin also holds
for the first and last group, whose outside connector is the actual
vertical trace with the short joins. Every group therefore contributes
at most one in absolute value. Summing over the runs proves $|m|\le M$.
Choose $|m|$ centers from a maximizing **two**-separated subset of
$Z$. If $Z$ is empty the degree is zero. Scaling gives the assertion
for every $r>0$.

## Consequence for spatial links

Let a convex planar disk $\Omega$ carry a contracting spanning map
$F$ whose boundary traces $K$ once preserving arclength, so
$\operatorname{per}(\Omega)=L(K)$. Assume
the linked filaments admit disjoint open radius-$r$ tubes with
unique nearest projection and clear $K$ by $d>r$. Write $q_U$
for the oriented intersection number on a connected preimage patch
of one tube. If each patch of absolute charge at least two is
contained in some strip of width $2r$ in $\Omega$, then
$$
             L(K)\ge 2\pi d+r(P_n-2\pi),\qquad
             n=\sum_{J\ne K}|\operatorname{lk}(K,J)|\ge1.          \tag{3}
$$
The direction of the strip can differ from patch to patch. For the
unit-reach problem, (3) gives $L(K)\ge2\pi+P_n$ for every such link.

To apply the argument when the parallel normal frame has holonomy,
work separately in each vertically filled run. Its open interior
domain, enlarged vertically to the first exits if needed, admits a
single arclength lift of the nearest point on the filament. More
explicitly, over the open interval between the two end cuts take
all vertical components containing the axis. This set is open and
retracts vertically to that interval. One can extend the interval
slightly at either end while the axis stays inside the two end
disks. In the resulting simply connected set the oriented parallel
normal coordinates of $F$ contract path lengths. Their modulus
is distance to the core and tends to $r$ on the original patch
boundary. They have the required traces by the same interior
approximations. The winding about zero is the local intersection
number by the oriented normal-disk chart. Changes of frame rotate
the target and preserve each run's charge. [Parallel normal
coordinates and excision](CONVEX_TUBE_PATCHES.md).

At least $|q_U|$ radius-$r$ disks are obtained in each strip
patch, with centers mapping to the core. A patch of absolute charge
one already contains such a zero-centered disk. Disjoint patches
give disjoint disk interiors. The signed sums for each filament give
at least $n$ centers in all. Their clearance from $\partial\Omega$
is at least $d$ by contraction. The convex hull of any $n$ centers
plus the radius-$d$ disk lies in $\Omega$; taking parallel-body
perimeters gives (3). One may also use the [convex patch criterion](CONVEX_TUBE_PATCHES.md)
or the [short-seam criterion](THEOREM_024.md) on other patches in the
same filling, using their respective clearance arguments. Hence any
strict improvement on the planar value requires a nonconvex
higher-charge patch of minimum width strictly greater than two in
every admissible unit-scale filling. Existence of a filling satisfying
the strip or other packing criteria for every link remains open.

## Exact minimum for a parameter disk of width four

Suppose the entire convex parameter disk $\Omega$ in (3) has width
at most $2d$ in one direction and $n>0$. A zero clears the
boundary by $d$, so the width in that direction is exactly $2d$.
Put the two supporting lines at $y=\pm d$. For $x$ in a tube
preimage, let $t=\operatorname{dist}(F(x),J)<r$. Every
$b\in\partial\Omega$ satisfies $|x-b|\ge |F(x)-F(b)|\ge d-t>d-r$.
It follows that every patch lies in the central strip $|y|<r$.
The strip theorem gives $n$ two-$r$-separated zeros, all on
$y=0$. Their span is at least $2r(n-1)$. Its parallel body of
radius $d$ lies in $\Omega$, giving
$$
                      L(K)\ge 2\pi d+4r(n-1).                      \tag{4}
$$
At equality the ordered zeros have successive gaps exactly $2r$,
and $\Omega$ is exactly that parallel body. Indeed, a proper convex
enlargement increases the support function on an open set of directions
and hence increases the perimeter.

In particular the minimum over all unit-reach links admitting a
length-preserving boundary majorization of width at most four is
$\mathbf{4\pi+4(n-1)}$ for every $n\ge1$. It is attained with
one repeatedly linked filament. Use the planar radius-two stadium
around $[0,2(n-1)]$ and its identity filling. Put the upward
stems at $0,2,\ldots,2(n-1)$; the exterior return stems, separated
transitions and single closed routing of [Theorem 008](THEOREM_008.md)
use only the separation of these prescribed sites. For $n=1$
the stadium is a disk. Width here is measured in the planar parameter
domain of the spanning map.

## An inradius test without a strip assumption

Let $R$ be the inradius of any convex planar majorizer of a unit-reach
component with $n>0$, with the same boundary and contraction conditions
as in (3). Then $R\ge2$, and
$$
                 L(K)\ge 2\pi+\pi\left(R-1+\frac{n}{R-1}\right).
$$
A nonzero linking number forces a preimage of the corresponding core.
That point clears the boundary by two. More generally, the preimage
of each open unit tube lies at distance greater than one from the
boundary, by the clearance argument in (4).

Write $\Omega_t=\{x\in\Omega:\operatorname{dist}(x,\partial\Omega)\ge t\}$.
Orient each linked filament so its linking number is positive. Fix
$0<s<q<1$. In each tube choose a radial normal area density equal to
one through radius $s$, tapering smoothly to zero before radius $q$.
Normalize by its normal-disk integral, which is at least $\pi s^2$.
These normalized Thom forms have comass at most $1/(\pi s^2)$.
Their sum has the same bound because the tubes are disjoint. Its
pullback integrates to $n$ on the spanning disk by the signed
intersection formula, also for a Lipschitz filling by the current
formulation. Contraction bounds its density in the parameter plane,
and its support lies in $\Omega_1$. Letting $s\uparrow1$ gives
$|\Omega_1|\ge\pi n$. [Normal flux and linking](SIGNED_PLATEAU_COLLAR.md).

For $1\le t<R$, the convex set $\Omega_t+t\overline B(0,1)$ lies
in $\Omega$, so $\operatorname{per}(\Omega_t)\le L(K)-2\pi t$.
Coarea for distance to the boundary and integration from 1 to $R$
give $|\Omega_1|\le (R-1)(L(K)-2\pi)-\pi(R-1)^2$.
Combining the two area estimates proves the claim.

In particular, for $n\ge149$, a majorizer with $R\le1+3\sqrt n/5$
already implies $L(K)>T_n=2\pi+P_n$. Indeed $x+n/x$ decreases
on $0<x\le\sqrt n$, so at $x=R-1$ it is at least
$(34/15)\sqrt n$. With $\kappa=\sqrt{8\pi\sqrt3}$, the triangular
lattice averaging construction gives $T_n\le4\pi+\kappa\sqrt n$.
At $n=149$ the margin $(34/15-\kappa/\pi)\sqrt{149}-2$ exceeds
$0.03259$, and it increases with $n$. [Planar construction](THEOREM_016.md).

The individual witnesses at the first two unresolved counts give
stronger cutoffs. A strict competitor must have **$R>9.0447$ at
149** and **$R>9.0877$ at 150** in every such majorizer. At each
stated endpoint the lower bound exceeds $4\pi+p$, with
$p=46+18\sqrt3$ at 149 and $p=77.39104$ an upper bound from
the rational off-lattice packing at 150. The certified margins are
greater than $0.0001136$ and $0.0001535$, respectively.
[Planar witnesses](TRIANGULAR_WITNESSES_149_150.md) ·
[Directed arithmetic](../experiments/certify_strip_patch.py).

## Packing in a full curved tube

There is a second class of admissible planar preimage patches, which
can have minimum width greater than $2r$. Suppose $U$ is the
*entire* open radius-$r$ neighborhood of a compact embedded planar
$C^{1,1}$ arc or simple closed curve $\Gamma$ of reach $>r$. Write
$\ell$ for its length. With the same contracting meridional charts
and boundary norm as above, its charge satisfies
$$
 |q_U|\le 1+\ell/(\pi r) \quad\text{for an arc},\qquad
 |q_U|\le \ell/(\pi r) \quad\text{for a closed curve}.             \tag{5}
$$
Indeed, at offset $0<t<r$, the two parallel sides have combined
length $2\ell$. Their speed factors $1\pm t\kappa$ are positive
and sum to two. An arc has two additional semicircular end caps
of total length $2\pi t$. Uniqueness of the normal projection up to
radius $r$ gives the full boundary with these parametrizations.
As $t\uparrow r$, the minimum modulus on the offset boundary tends
to $r$, and all zeros are inside. The sum of the oriented argument
increments is $2\pi q_U$, with absolute value bounded by boundary
length divided by that minimum modulus. In an annulus a parallel chart
on the arclength cover may acquire a rotation $e^{i\theta}$ after one
turn. Take $s$ to be lifted arclength of the nearest point on
the parameter centerline $\Gamma$. Multiplication by
$e^{-i\theta s/\ell}$ makes the chart single-valued
and preserves all local charges. Its two boundary angle corrections
cancel in opposite orientations. This proves (5).

Put $j=|q_U|$. For $j\ge2$, take $j$ sites on the open-arc
centerline at successive arclengths $0,\pi r,\ldots,(j-1)\pi r$,
or equally spaced sites on the closed centerline. By (5) their
pairwise intrinsic distances along $\Gamma$ are at least $\pi r$.
A Euclidean distance $d_0<2r$ would give intrinsic distance at
most $2r\arcsin(d_0/(2r))<\pi r$ by the positive-reach distortion
inequality. [Boissonnat, Lieutier and Wintraecken, Theorem 1](https://link.springer.com/article/10.1007/s41468-019-00029-8).
For $j=1$ any centerline site suffices. The open radius-$r$
disks are in $U$ and have disjoint interiors. Their centers can
be used in (3) even when their images miss the linked core: each site
is at least $r$ from the patch boundary, which in turn is at least
$d-r$ from $\partial\Omega$. Every segment from the site to
$\partial\Omega$ traverses both distances.

## A nonconvex example with a continuum of zeros

For $k\ge1$, let $D$ be the open unit neighborhood of
$[0,L]\times\{0\}$ with $L=16k/5$, and put $\omega=\pi k/L<1$.
On its central rectangle set
$$
 f(x,y)=
 \begin{cases}
 iy\,e^{-i\omega x}& y\ge0,\\
 iy\,e^{ i\omega x}& y\le0 .
 \end{cases}
$$
On its left semicircular cap use $f(z)=z$; on the right use
$f(z)=(-1)^k(z-L)$. The formulas agree at both seams.
The two derivative columns in each open half-rectangle are orthogonal
with norms $\omega |y|$ and one. Integrating across the seams gives
contraction. The cap images contribute $\pi$ each to the positive
boundary traversal. The upper and lower sides each contribute
$\omega L=k\pi$, giving degree $k+1$.

For a nonconvex source use the inverse image of $D$ under
$(x,y)\mapsto(g(x),y)$, where $g=x$ through $L+1/2$ and
$g=L+1/2+(x-L-1/2)/2$ thereafter. Compose the displayed map
with this orientation-preserving contracting homeomorphism onto $D$.
In coordinates measured from $L$, $(0.4,0.91)$ and $(0.6,0.83)$
belong to the cap while their midpoint $(0.5,0.87)$ is outside.
The source still has width two and all zeros form the entire interval
$[0,L]\times\{0\}$. For $k=1$ its largest two-separated subset
has exactly two points, equal to the degree. A flat top side also
precludes representing this open set as a finite union of disks of
radius at most one. [Finite examples](../experiments/certify_strip_patch.py)
and [independent checks](../tests/test_strip_patch.py).
