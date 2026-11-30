# Theorem 026 — the exact component packing law through 144 turns and at 146

For a component $K$ of a finite link of reach at least one, put
$L=\operatorname{Len}(K)$ and $n=\sum_{J\ne K}|\operatorname{lk}(K,J)|$.
Let $I_n$ be the infimum of $L$ at fixed $n$, $P_n$ the least convex
perimeter enclosing $n$ disjoint open planar unit disks, and
$T_n=2\pi+P_n$. Then
$$
 I_n=T_n\quad(n=142,143,144,146),\qquad
 I_n\ge\min\{T_n,\;4\pi+2\sqrt{\pi(\pi(n+5/4)+1/16)}\}\quad(n\ge142).
                                                                        \tag{1}
$$
The [planar construction](THEOREM_008.md) attains each equality even
when a single other filament must supply all the turns. Combined with
[Theorem 021](THEOREM_021.md) this gives every count from 1 through 144.

## Disks about intersections on the visual cone

As in [Theorem 021](THEOREM_021.md), analytic smoothing and dilation
reduce the lower bound to regular analytic links. Suppose $L<T_n$.
Choose $q\in K$ with total visual angle $V\ge3\pi$ by
[Theorem 014](THEOREM_014.md). Work on the radial parameter disk in the
**uncut** sector at $q$ with its intrinsic length metric. The map to the
physical cone contracts lengths. Call a preimage of a point on a linked
core a zero. Each zero is at least two from the boundary in the
intrinsic metric because its image is at least two from $K$ in space.

Write $\mathscr A_t$ for the remaining area after removal of the
embedded collar of width $0<t<1$. Orient each linked core to give
positive linking. On its open unit tube use the parallel meridional
coordinates $f=(u,v)$ and the signed area form $du\wedge dv$.
Its pullback density $J$ on a sheet satisfies $|J|\le1$. Set $J=0$
off the open tubes. Its integral on the remaining disk is $\pi n$.
Let $\mathcal T$ be the preimage of the linked open tubes. Define
$Q=\int_{\mathcal T}(1-J)$, the deficit on those sheets, and
$E=\lim_{t\uparrow1}\mathscr A_t-\pi n$, the total excess.
Every physical point of a linked open tube has distance greater than
one from $K$, hence all of $\mathcal T$ remains outside every collar.
Thus $E=Q+\lim_{t\uparrow1}\operatorname{area}(D_t\setminus\mathcal T)$,
where $D_t$ is the remaining disk. The open unit disk about a zero is
in $\mathcal T$. Every
point on it has physical distance less than one from the core
and greater than one from $K$. [Tube flux and the limiting area](EQUALITY_IN_CONE_FLUX.md).

These zero-centered unit disks are Euclidean in the intrinsic sector.
The only nonflat point is the vertex on its boundary, and a radius-one
disk cannot meet any part of the parameter boundary. More explicitly,
a zero has polar radius at least two. Its developed Euclidean disk
of radius one therefore lifts without winding and cannot leave the
parameter domain, by the preceding clearance bound. If two zeros are
at intrinsic distance $d<2$, their joining geodesic is the lifted
straight chord. A geodesic of length less than two starting at a zero
cannot hit the boundary; in a flat chart it must be straight. The two
unit disks develop together as an ordinary planar union. Indeed the
angle between the two radial directions is less than $\pi/3$ by the
cosine rule, and each disk subtends at most $\pi/3$ in total. These
angle intervals lie on the same lift along the joining chord.

The two zeros belong to the same core since distinct cores are at
least two apart. For $d/2<s<1$, their two radius-$s$ disks and their
closures lie in a common open tube preimage. On this contractible
union one can use a single parallel meridional frame: lift the nearest
core parameter to its line cover and parallel-transport the normal
frame there. The coordinate map has operator norm at most one and
$|f|\le s$ throughout. Its boundary primitive $(u\,dv-v\,du)/2$ has
norm at most $s/2$. Stokes' formula for a Lipschitz map on this
piecewise smooth domain $U_s$ gives
$$
 Q\ge |U_s|-\int_{U_s}J
   \ge |U_s|-\tfrac{s}{2}\operatorname{per}(U_s)
   =d\sqrt{s^2-d^2/4}.
$$
The last identity follows by splitting the lens at its common chord.
Letting $s\uparrow1$ gives the pair inequality
$$
                Q\ge d\sqrt{1-d^2/4}\quad(0<d<2).                    \tag{2}
$$

Suppose $Q<\eta$. We will use the following choices.

| Maximum deficit $\eta$ | Within-class distance bound $\alpha$ | Between-class separation $\sigma$ |
|---|---|---|
| $0.49$ | $0.51$ | $1.93$ |
| $0.642$ | $0.69$ | $1.87$ |
| $0.729$ | $0.80$ | $1.835$ |
| $\pi/4$ | $0.88$ | $1.795$ |

Inequality (2) excludes the whole closed interval $[\alpha,\sigma]$:
its squared right side is a concave quadratic in $d^2$, and both
endpoints give more than $\eta^2$. Distance less than $\alpha$ is
then an equivalence relation on the zeros. A chain of two such steps
has length less than $2\alpha<\sigma$ and must again have endpoint
distance less than $\alpha$. Each class has diameter at most $\alpha$
and distinct classes are more than $\sigma$
apart. There are finitely many classes by compactness.

## One unit of signed degree per class

Choose a zero in a class and a radius $s<1$ sufficiently close to one
that $s>\alpha$ and $\varepsilon=Q/s^2<\pi/4$. Its radius-$s$ disk
contains exactly that class of zeros. In a parallel meridional frame
rescale the domain and target by $1/s$. The resulting map $f$ of the
unit disk contracts lengths and takes its center to zero. Its boundary
curve $g$ misses zero, has $|g|\le1$ and has speed at most one in the
domain's angular parameter. By Stokes its signed area $A$ satisfies
$A\ge\pi-\varepsilon$. We prove its winding $k$ about zero is at most one.

Let $m=\min|g|>0$, $M=\max|g|$ and write $g=r e^{i\theta}$ with
continuous lifted angle. Use $d\lambda$ for target arclength.
In the domain angular parameter $u$, Cauchy–Schwarz on the radial and
azimuthal components of velocity gives
$$
 (M+m)|g'|\ge (r^2+Mm)\theta'
    +\sqrt{(M^2-r^2)(1-m^2/r^2)}\,|r'|.
$$
Indeed the two dual coefficients have squared norm
$(r+Mm/r)^2+(M^2-r^2)(1-m^2/r^2)=(M+m)^2$.
The closed curve traverses the interval $[m,M]$ in each direction.
The integral of the square root from $m$ to $M$ is
$\pi(M-m)^2/4$. To evaluate it put $x=r^2=m^2+(M^2-m^2)\sin^2 t$.
It becomes the integral of $M^2+m^2-x-M^2m^2/x$ from zero to
$\pi/2$, where $\int dt/x=\pi/(2mM)$ by $v=\tan t$.
The constant-radius case has zero radial integral. Integration gives
$$
             A/\pi\le M+m-kMm-(M-m)^2/4 .
$$
If $k\ge2$ and $M\ge2/3$, the right side is at most
$M-M^2/4 +m(1-3M/2)-m^2/4\le3/4$. If $M<2/3$, the simpler
estimate $2A\le M\int d\lambda\le2\pi M$ suffices. In either case
$A\le3\pi/4$, contrary to $\varepsilon<\pi/4$. This proves the
winding bound.

The boundary winding is the local signed intersection number of the
class with its core. Excision gives the total as the sum of these
integers even when an intersection is tangential or a class contains
multiple zeros. In detail the classes are disjoint compact zero sets
isolated inside the chosen disks. One can excise disjoint smaller
neighborhoods of the classes within the disks, with the same local
degrees. The sum over all linked cores is $n$. Thus we may choose at
least $n$ different class representatives, pairwise more than $\sigma$
apart. [Meridional degree and frame compatibility](CALIBRATED_TUBE_PATCHES.md).

## A cap on the remaining disk

Fix $0<t<1$. The inner boundary of the collar consists of the open
regular offset $Y_t$ and the radius-$t$ circular fan arc of angular
length $\beta=V-\pi$. Attach an abstract Euclidean sector of angle
$\beta$ and radius $t$ along that entire fan arc, replacing the area
on its missing, radially inward side. Identify the two straight radii
of the new sector by equal radius. The resulting length space $S_t$ is
a topological disk with boundary $Y_t$ closed by identifying its two
endpoints. Before the radial identification we have two disks glued
along boundary intervals. The identification of adjacent boundary
radii folds that pair of edges together, leaving one boundary circle.

The metric is flat across the circular seam by the polar charts on its
two sides and across the identified open radii by Euclidean unfolding.
The new interior vertex has cone angle $\beta\ge2\pi$. The disk is
intrinsically CAT(0). Here are local details at its boundary. Away
from the joined endpoint a neighborhood is intrinsically a rectifiable
planar Jordan region, since $Y_t$ is simple in the parameter disk and
regular up to a one-sided endpoint ($1-tk>0$ for signed curvature
$k\le1$). Such a region with its length metric is CAT(0). At the
joined endpoint cut a small neighborhood along straight rays on the
interior side into planar sectors and two planar end regions with
one curved boundary edge each. This is a finite chain with successive
regions glued along straight segments, which realize distance in both.
One obtains such cuts by using the flat charts up to the seam on its
two sides, with interior directions strictly between the one-sided
boundary tangents. Equivalently its total boundary angle is $3\pi$:
the original disk contributes two smooth angles $\pi$ and the two
sector corners contribute $\pi/2$ each. Gluing these planar regions
along convex segments gives a locally CAT(0) length metric there as
well. Compactness, simple connectivity and Cartan–Hadamard now give the
global assertion. [Bishop, The intrinsic geometry of a Jordan domain](https://arxiv.org/abs/math/0512622).

This new cap need not have a physical realization. A path from a zero
to its first point of contact with the cap has length at least $2-t$:
before contact the original cone map contracts lengths, and the contact
point has physical distance $t$ from $q$. This also holds for a path
ending at the identified boundary point, using its first approach
from the original disk. A path between zeros that uses the cap
therefore costs at least $2(2-t)>2$. Paths avoiding it are paths in
the original parameter disk. The representatives stay at least $\sigma$
apart in $S_t$. Every path from a representative to $Y_t$ costs at least
$2-t$, either by first contact with the cap or because a point of the
original offset is within $t$ of $K$ in space.

By Reshetnyak majorization there is a convex planar disk and a
length-contracting map to $S_t$ tracing $Y_t$ once on the boundary
with its intrinsic arclength. It covers $S_t$ by boundary degree one.
Choose one preimage for each of $n$ representatives. They retain
separation at least $\sigma$ and boundary clearance at least
$2-t$. Their convex hull plus the radius-$(2-t)$ disk is contained
in the majorizer. By the parallel perimeter formula their hull has
perimeter at most
$$
    \ell(Y_t)-2\pi(2-t)
       =L-t(V+\pi)-2\pi(2-t).
$$
Use $V\ge3\pi$ and let $t\uparrow1$. After rescaling the centers by
$2/\sigma$ they are feasible for the planar problem, so
$$
        \tfrac{\sigma}{2}(P_n-2\pi)\le L-6\pi
            \qquad (Q<\eta,\ V\ge3\pi).                            \tag{3}
$$
[Majorization and surjectivity for a metric disk](BRIDGE_MULTIPLICITY.md).

## The length comparisons

At 142 the [explicit center hull](TRIANGULAR_WITNESS_142.md) gives
$p=P_{142}-2\pi\le p_* =44+18\sqrt3$. A strict competitor has
$L<T_{142}=4\pi+p$. The [signed area estimate](EQUALITY_IN_CONE_FLUX.md)
gives $E<p_*^2/(4\pi)-143\pi<0.48979$. Consequently (3) applies and
$$
        L-T_{142}\ge2\pi-(1-\sigma/2)p
             \ge2\pi-0.035p_*>0 .
$$
This excludes the strict competitor and proves equality. The argument
uses a feasible hull; it does not require knowing the optimal planar
perimeter at 142.

At 144 start with the same 154-site hexagon as at 142. Cut two of its
corners at depth two and the other four at depth one. The deletions
are disjoint and remove $2\cdot3+4=10$ sites. The depths sum to
eight, so the center perimeter is $p_*=80-8(4-2\sqrt3)=48+16\sqrt3$.
Here $E<p_*^2/(4\pi)-145\pi<0.642$. The second row of the table
applies, and $2\pi-0.065p_*>1.36$. The same comparison proves
$I_{144}=T_{144}$. [144-site witness and directed bounds](../experiments/certify_144_clusters.py).

At 143 one of the depth-two cuts of the 142-site hull has three
consecutive sites in an oblique direction of primitive length $2\sqrt3$.
Use the [two-for-one boundary insertion](EDGE_INSERTION_CENTERS.md).
Writing $z=\sqrt{2\sqrt3}-1$, it gives the center-perimeter upper bound
$$
 p_{143,*}=44+18\sqrt3+2+2\sqrt{(2\sqrt3-1)^2+z^2}-4\sqrt3 .
$$
Here $2\pi-(1-1.835/2)p_{143,*}>0$, so the third row and (3) exclude
a strict competitor with $E<0.729$. With $E\ge0.729$ the signed area
estimate gives the other branch of the lower bound. Consequently
$$
 0\le T_{143}-I_{143}
 \le p_{143,*}-2\sqrt{\pi(144\pi+0.729)}<0.01030 .
$$
We improve this bound below.

## Concentrating the deficit in one pair

Set $B=(L-4\pi)^2/(4\pi)-\pi(n+1)$. We first show that at any
apex with $V\ge3\pi$, $n\ge142$ and $B\le0.86$, one must have
$Q\ge\pi/4$. Suppose instead $Q<\pi/4$. Set
$x=\sqrt{n+1.28}$ and take $n$ class representatives as above, now
with separation $s_0=1.795$. Any subset
with intrinsic separation at least $s\le2$ transfers to the convex
majorizer with that separation and limiting upper center-hull perimeter
$p_0=L-6\pi<2\pi(x-1)$, since $0.86/\pi<0.28$. For each $t<1$ apply Oler's inequality to the
actual hull and bound its area by the isoperimetric inequality. Passing
to the limit in the perimeter bound, the subset size is at most
$$
        H_s(x)=\frac{2\pi}{\sqrt3\,s^2}(x-1)^2+\frac{\pi}{s}(x-1)+1 .
$$
A segment hull uses twice its length as perimeter, or follows directly
by counting points on a line.

Put $s_1=1.905$ and $s_2=1.985$. If all representatives are at least
$s_1$ apart, then $n\le H_{s_1}(x)<(x-1)^2+1.65(x-1)+1<n$ for
$x\ge11.96$. Otherwise choose a pair at distance $d<s_1$. It costs
more than $0.58$ in (2), since $s_0\le d<s_1$ and the defect decreases
above $\sqrt2$. Remove all representatives at intrinsic distance at
most two from either member of this pair.

At most twelve are removed. To see this, develop them in the uncut
sector. A path of length two or less between zeros cannot touch the
boundary, since each end has boundary clearance two. Its intrinsic
geodesic thus develops as a straight segment, and the angular difference
of its endpoints is at most $\pi/3$ because both polar radii are at
least two. For the chosen pair this angle is strictly less than $\pi/3$.
All removed points therefore lie in a single angular interval of width
strictly less than $\pi$. Their Euclidean separations are at least $s_0$:
a shorter planar chord would lift from its initial zero without reaching
the parameter boundary, and the common angular interval selects its
correct terminal lift. The points belong to the planar stadium obtained
by adding a radius-two disk to the chosen segment. Oler in that stadium
gives the upper count
$$
       \frac{2(4\pi+4s_1)}{\sqrt3\,s_0^2}
             +\frac{4\pi+2s_1}{2s_0}+1<13 .
$$

All radius-one disks of the surviving representatives miss the two
chosen disks in the parameter domain. If a surviving pair had distance
less than $s_2$, its two-disk union would itself cost at least
$s_2\sqrt{1-s_2^2/4}>0.24$. The two unions have disjoint interiors,
so their lower bounds on the integral of $1-J$ add (first at radii
below one, then by a limit). This would give $Q>0.82>\pi/4$.
Hence at least $n-12$ representatives have separation $s_2$. But
$$
 n\le12+H_{s_2}(x)<13+0.921(x-1)^2+1.583(x-1)<x^2-1.28=n.
$$
For the last inequality the difference is positive at $x=11.96$
and has positive increasing derivative thereafter. Since $n\ge142$
gives $x>11.96$, this contradiction proves $Q\ge\pi/4$.
[Oler's inequality, Folkman and Graham](https://doi.org/10.4153/CMB-1969-096-7)
· [142-site arithmetic](../experiments/certify_passage_clusters.py)
· [Localized packing certificate](../experiments/certify_cluster_localization.py).

## Combining the two independent area losses

At 143 the insertion gives $B<p_{143,*}^2/(4\pi)-144\pi<0.853$ for
any strict competitor. We have just proved $Q\ge\pi/4$. The remaining
budget $B-Q$ is therefore below $0.068$. On the other hand, points
on a generator from $q$ to $x$, of length $r$, stay outside every
other open tube whenever their radius satisfies $\rho(r-\rho)\le3$.
Fourier comparison of the developed offset with a circle bounds the
area on these unavailable parts of the generators. Together with the
signed isoperimetric deficit it gives $B-Q>7/80$ at 143.
These contributions lie outside the integral defining $Q$, so both
charges apply to the same cone. The bounds contradict one another.
This excludes $L<T_{143}$. [Short generators, degree of the development
and the explicit $7/80$ bound](SHORT_GENERATOR_STABILITY.md).

For every $n\ge142$ the same estimate gives $B-Q>1/16$ when $B\le0.86$.
Thus $B>\pi/4+1/16$ in that range, and $B>0.86$ already exceeds the
same threshold. Since $L-4\pi>0$ at a large-aperture apex, solving for
$L$ proves the uniform part of (1). At 145, insert once on a depth-two
edge of the 144-site packing. The resulting upper center perimeter
is $48+16\sqrt3+(p_{143,*}-44-18\sqrt3)$. With (1) this gives
$0\le T_{145}-I_{145}<0.0150$.

At 146, take one depth-two cut and five depth-one cuts of the 154-site
hexagon. This removes eight sites and gives center perimeter
$80-7(4-2\sqrt3)=52+14\sqrt3$. Its area comparison
$(52+14\sqrt3)^2/(4\pi)-147\pi<0.839<\pi/4+1/16$
puts its length strictly below the nonplanar alternative in (1).
Thus $I_{146}=T_{146}$.
