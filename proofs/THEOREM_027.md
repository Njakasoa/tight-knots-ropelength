# Theorem 027 — the component packing law at 145 and 148 turns

Let $I_n$ be the infimum of the length $L$ of a component $K$ in a finite
link of reach at least one, at fixed $n=\sum_{J\ne K}|\operatorname{lk}(K,J)|$.
Let $P_n$ be the least convex perimeter enclosing $n$ unit disks with
disjoint interiors, and $T_n=2\pi+P_n$. Then
$$
 I_{145}=T_{145},\qquad I_{148}=T_{148},\qquad
 I_n\ge\min\{T_n,\,4\pi+2\sqrt{\pi(\pi(n+1)+b_n)}\}\quad(n\ge142),
$$
where $b_n=1.05$ throughout and $b_n=1.084$ for $142\le n\le148$.
The planar construction attains the equalities, including with a single
other filament. The first remaining count is 147.

We use the analytic reduction, visual cone and capped-disk majorization
of [Theorem 026](THEOREM_026.md). In a strict competitor $L<T_n$ there
is an apex of aperture $V=3\pi+\delta$, $\delta\ge0$. Let $Q$ be the
integral of $1-J$ on the preimages of linked open unit tubes, for the
oriented meridional area density $J$. Write
$B=(L-4\pi)^2/(4\pi)-\pi(n+1)$. We first prove that
$$
                  B\le1.1,\quad n\ge142\quad\Longrightarrow\quad Q\ge0.98.
                                                                   \tag{1}
$$

## Overlaps of disks about passages

Work in the original uncut parameter disk. A zero is a preimage of a
linked core. Its distance to the boundary is at least two. Its open
radius-one disk lies in that core's tube and is Euclidean.
For the union $U_s$ of any finite family of radius-$s$ disks about
zeros, $s<1$, Stokes gives
$$
 Q\ge |U_s|-\tfrac{s}{2}\operatorname{per}(U_s).
                                                                   \tag{2}
$$
Indeed the meridional primitive $(u\,dv-v\,du)/2$ has norm at most $s/2$
on these disks. Parallel normal frames on overlapping charts differ
by constant rotations, so the primitives agree around holes as well.
Different linked tubes have disjoint preimages. Take generic $s$ and
then pass to $s\uparrow1$. For two centers at distance $d<2$, the right
side tends to $F(d)=d\sqrt{1-d^2/4}$.

For a planar union of unit disks, partition by nearest center, with
ties along bisectors. In each cell integrate the divergence of
$(x-c_i)/2$, which is one. The exterior circle arcs contribute half
the perimeter. The two sides of an interior seam between centers
$i,j$ contribute $|c_i-c_j|/2$ times its length. Thus area minus half
the perimeter is the sum of these nonnegative seam contributions.
The identity holds for truncated cells at any radius $s$, with
$s/2$ on the exterior arcs. In particular it passes to radius one.

The triples used below have a middle center at distance less than two
from both others. Each successive angle difference in the original
polar sector is less than $\pi/3$, by the cosine rule and polar radii
at least two. Each unit disk subtends at most $\pi/3$. All three lift
to a common angular interval of width less than $\pi$ and develop
there as their ordinary Euclidean disks. A developed chord of length
less than two between such centers lifts inside the parameter disk
by boundary clearance, with the correct endpoint on this angular
interval. Thus developed and intrinsic distances agree below two.

Assume $Q<0.98$. Put $\alpha=1.27$, $\sigma=1.54$. The two-center
bound excludes every distance in $[\alpha,\sigma]$ since $F^2$ is
concave in $d^2$ and both endpoints exceed the budget. Distance less
than $\alpha$ is transitive. Otherwise take successive distances
$p,q<\alpha$ with terminal distance at least $\sigma$. The developed
terminal side $l$ is also at least $\sigma$, and is the longest.
The angles opposite $p,q$ are acute. For the seam at side $p$, the
half directed away from the third center has full length
$\sqrt{1-p^2/4}$. On the other half the circumcenter limits the seam
at distance $\sqrt{R^2-p^2/4}$ from the midpoint, where $R\ge l/2$ is
the circumradius. The disk edge can also limit this half, at
$\sqrt{1-p^2/4}$. Both distances are at least
$\sqrt{\sigma^2-p^2}/2$. The collinear triple has full seams on
both sides of each short-edge midpoint. Applying (2) gives
$$
 Q\ge G(p)+G(q),\qquad
 G(t)=\tfrac t2\big(\sqrt{1-t^2/4}+\tfrac12\sqrt{\sigma^2-t^2}\big).
$$
Each summand of $G$ is concave on $[0,\alpha]$ by differentiation.
The polygon $p,q\le\alpha$, $p+q\ge\sigma$, $p,q\ge0$ has three vertices.
Both $2G(\alpha)$ and $G(\alpha)+G(\sigma-\alpha)$ exceed one.
This contradiction yields compact classes of diameter less than
$\alpha$ separated by more than $\sigma$. Compactness follows from
compactness of the zero set and the separating gap. There are finitely
many classes. Zeros in one class belong to the same core.

## Bounding the degree of a class

We need a boundary estimate on a unit-scale Jordan domain $U$.
Suppose a contracting meridional map has norm at most one on it,
its boundary avoids zero and the boundary has length $2\pi v$ with
$1\le v\le3/2$. If its winding $k$ is at least two, its signed image
area $A$ satisfies $A\le\operatorname{per}(U)/2-\pi/4$.
In fact, writing $m,M$ for minimum and maximum target radius on the
boundary, integration of the [radial inequality](THEOREM_026.md)
gives
$$
 A/\pi\le vM-M^2/4 +m(v-3M/2)-m^2/4,\qquad A/\pi\le vM .
$$
For $M\ge2v/3$ the first bound is at most $v-1/4$ by monotonicity
of $vM-M^2/4$ up to one. For $M\le v/2$ use $vM\le v^2/2$.
In between, completing the square in $m$ bounds the first expression
by $v^2-2vM+2M^2$. This convex quadratic is at most $5v^2/9$ at its
maximum on that interval. Finally $5v^2/9\le v-1/4$ for
$1\le v\le3/2$.

Suppose a class has signed degree at least two. Let $p,z$ attain its
diameter $d$. If $0.2\le d<\alpha$, the union of their open unit disks
contains the whole class. This is immediate for $d<1$. Otherwise, a
third class member outside both would form a triangle with all sides
in $[1,1.27]$. Such a triangle is acute. All three outward half-seams
therefore have full lengths, giving by (2) at least
$3\sqrt{1-1.27^2/4}/2>0.98$. This excludes the third member.
By compactness, the two radius-$s$ disks still contain the class
when $s$ is sufficiently close to one. They meet no other class.
After rescaling lengths by $1/s$ the boundary length tends to
$2\pi+4\arcsin(d/2)<3\pi$, and exceeds $2\pi$. The normalized map
takes values in the unit disk and its boundary winding is the class
degree by excision. Apply the preceding boundary estimate. Letting
$s\uparrow1$ gives $Q\ge F(d)+\pi/4>0.98$ by the endpoint bounds
on $[0.2,1.27]$.

It remains to treat $d<0.2$, including a single multiple zero. Fix a
class center $p$. In the normalized radius-$s$ disk about $p$,
$A/\pi\ge1-Q/(\pi s^2)>0.68$ for $s$ sufficiently close to one.
The minimum boundary target radius is less than $1/4$. Indeed $M>0.68$
by $A/\pi\le M$. If $m\ge1/4$, the coefficient $1-3M/2$ is negative.
In the preceding bound at $v=1$ substitute $m=1/4$, then maximize
in $M\le1$; the resulting increasing polynomial takes value $39/64$
at one. This contradicts $A/\pi>0.68$.

Rotate coordinates about $p$ so a minimizing boundary point has
normalized coordinate $e=(1,0)$. Enlarge the unit disk to
$$
 U=D(0,1)\ \cup\ \big(D(e,3/4)\cap D(0,3/2)\big).
$$
Here $D$ denotes an open Euclidean disk. Before rescaling, the new
points have physical distance less than $s(1/4+3/4)=s$ from the core
by the contraction of the cone map and the distance-to-core bound at $e$.
The whole chart is inside the intrinsic radius-two disk about $p$.
Its Jordan boundary encloses the given class and misses every other
class because $3s/2<\sigma$. Thus its winding remains at least two.
For this fixed shape the circle sector calculation gives
$$
      2\pi<\operatorname{per}(U)<3\pi,\qquad
      |U|-\operatorname{per}(U)/2+\pi/4>0.998 .
$$
For explicit formulas let $h=3/4$, $a_t=\arccos((1+t^2-h^2)/(2t))$
and $b_t=\arccos((1+h^2-t^2)/(2h))$. The lens of the disks of radii
$t,h$ at center distance one has area
$S_t=t^2 a_t+h^2 b_t-t\sin a_t$. The required area is
$\pi+S_{3/2}-S_1$, and the perimeter is
$2(\pi-a_1)+2h(b_{3/2}-b_1)+3a_{3/2}$.
Applying the boundary degree estimate on $sU$ and letting $s\uparrow1$
contradicts $Q<0.98$. Consequently every class contributes at most one.
Excision and the linking numbers give at least $n$ distinct representatives.

## Adding the losses of different pairs

The unit disks about the representatives have no common point in
any triple. Otherwise three pairwise distances are in $(1.54,2)$
and form an acute triangle since $2(1.54)^2>4$. Its circumradius
is at most one: the smallest enclosing disk of an acute triangle is
its circumdisk. On each side of length $d$ the seam contains twice the
distance from the circumcenter to that side's midpoint. Summing the
seam contributions yields at least twice the area of the triangle.
By the sine rule each angle has sine at least $\sigma/2$, so twice
the area is at least $\sigma^3/2>0.98$. This contradicts (2).

For any finite family of representatives all overlaps are thus simple
two-disk lenses. In (2), subtract the area of each lens once and remove
its two hidden arcs from the sum of the perimeters. Since a single disk
contributes zero, the two-disk calculation yields
$$
                     Q\ge\sum_{i<j:\ d_{ij}<2} F(d_{ij}).
$$
This count takes place in the parameter disk, so coincident images of
unrelated sheets in space do not merge any lenses.

Put $x=\sqrt{n+1.5}$. If $B\le1.1$, the capped majorizer of Theorem
026 transfers any $s_0$-separated subset ($s_0\le2$) to the plane with
limiting center-hull perimeter at most $L-6\pi<2\pi(x-1)$.
Oler and the isoperimetric inequality give cardinality at most
$2\pi(x-1)^2/(\sqrt3\,s_0^2)+\pi(x-1)/s_0+1$. For $s_0=1.91$ this
is less than $(x-1)^2+1.65(x-1)+1<n-1$ for $n\ge142$. There is a pair
closer than $1.91$, and deleting one of its endpoints leaves another
such pair. Both have distances above $\sigma>\sqrt2$, hence together
cost at least $2F(1.91)>0.98$. This proves (1).

## Angular excess and the length comparison

Let $E$ be the total remaining area minus $\pi n$ in the collar limit,
$a=\sqrt{n+1}$ and $D$ the signed isoperimetric deficit of the
chord-closed limiting offset. The capped disk at width $t$ has area
$\mathscr A_t+(2\pi+\delta)t^2/2$ and perimeter $L-t(4\pi+\delta)$.
Its convex planar majorizer covers it by a contraction. The planar
isoperimetric inequality followed by $t\uparrow1$ gives
$$
 \pi(n+1)+E+\delta/2\le (L-4\pi-\delta)^2/(4\pi),\qquad
 B\ge E+(a+1/2)\delta.
$$
The last inequality uses $L-4\pi-\delta\ge2\pi a$ and expands the square.
Also $E\ge Q$ and $B\ge D+E$ by the
[short-generator argument](SHORT_GENERATOR_STABILITY.md).

Assume $B\le1.1$ and $B-Q\le0.104$. Then $\delta<0.009$,
$c=\cos(\delta/2)>0.9999$, and $e=\sqrt{2D/\pi}<0.26$.
In the notation of the short-generator estimate the Fourier circle
radius satisfies $b>11.9$, and its center distance satisfies
$b-e-1\le d\le b+e-c$. Hence $d>10$; for $n\le148$ also $d<11.9$.
Inequality (6) of that argument still applies: on $1<\rho<1.5$,
$s=b-d$ obeys $0<s-e\le1$, $1.93<s+e+1<2.6$ and the derivative
in $s$ is positive. These are the bounds used there on the angular interval.

Use $H=0.18$ and average on $1<\rho<1+H$.
By concavity, the mean of $\rho^2/(3+\rho^2)$ is at most
$w=(1+H/2)^2/(3+(1+H/2)^2)$. Put $c_0=0.9999$. Dropping the
nonnegative curvature term and completing the square in $\sqrt D$ gives
$$
 B-Q\ge 2H[c_0-(1+c_0)w]-8H^2/\pi>0.07.
$$
For $n\le148$ retain the curvature term. It adds at least
$2H(3+0.47^2-4w)/(2\cdot11.9)$, since $c-2e>0.47$ and the
numerator is positive throughout. The resulting lower bound exceeds
$0.104$. If $B-Q>0.104$ both desired residual bounds already hold.
If $B>1.1$ the stated length comparison follows directly. Together
with (1) this proves the two values of $b_n$.

For 145 the [verified insertion](../experiments/certify_144_clusters.py)
has center perimeter $p_{145,*}=48+16\sqrt3+\Delta$, where
$\Delta=2+2\sqrt{(2\sqrt3-1)^2+(\sqrt{2\sqrt3}-1)^2}-4\sqrt3$.
For 148 take six depth-one cuts on the same 154-site hexagon. Its
center perimeter is $p_{148,*}=56+12\sqrt3$. The two upper budgets
$p_{n,*}^2/(4\pi)-\pi(n+1)$ are below $1.030$ and $1.082$ respectively.
Both contradict the strict-competitor lower budget $1.084$. At 147 use
the same insertion on the one depth-two cut of the 146-site hull;
$p_{147,*}=52+14\sqrt3+\Delta$. This gives
$0\le T_{147}-I_{147}<0.01374$.
[Directed arithmetic and the packing witnesses](../experiments/certify_three_passages.py).
