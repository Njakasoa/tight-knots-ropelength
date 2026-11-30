# Theorem 024 — packing a signed degree in a nonconvex tube patch

Let $U$ be a bounded connected union of finitely many open planar disks
$B(c_i,R_i)$ of radii $0<R_i\le r$. Suppose no point belongs to three
closed disks. A continuous map on $\overline U$ into the closed radius-$r$
disk is assumed to be length-nonincreasing along paths in $U$ and to send
$\partial U$ to the target circle. Let $m$ be its degree at zero, with the
usual oriented contribution of every boundary component. Then $U$ contains
**at least $|m|$ disjoint open radius-$r$ disks**. One can choose them from
the defining family. Holes in $U$ are allowed.

The following cut estimate also applies when the exposed edges are not
circular. It will give the component-length bound without requiring a
single choice of normal frame around a hole.

## Degree across short cuts

Partition $\overline U$ into finitely many convex planar cells with interior
and rectifiable boundaries, meeting along straight seams or endpoints.
Each open seam lies in $U$, has length $0<s_e<2r$ and ends on $\partial U$.
Assume the cells carry consistently oriented contracting maps $f_i$ to
the radius-$r$ disk. On exposed boundary arcs their norm is $r$. On a
common seam the two maps agree up to a constant rotation about zero. A
global map as above restricts to such maps by following straight segments
in each cell and taking boundary limits.

Give cell boundaries their counterclockwise orientation. On a seam the
image path between two points of the target circle has length at most
$s_e<2r$. It misses zero and its net change of argument lies strictly
between $-\pi$ and $\pi$. Indeed a path meeting the ray opposite its
starting point at radius $t$ would have length at least $(r+t)+(r-t)=2r$.
The endpoint chord bound now gives

$$
 |\Delta_e\arg f_i|\le\alpha_e=2\arcsin\big(s_e/(2r)\big).
$$

There are no zeros on any cell boundary. Write $d_i$ for the integer
winding number of $f_i$ there. It is the signed local degree in the cell.
For any set $A$ of cells, let $b(A)$ be the total length of their exposed
edges and $\delta A$ the seams incident to exactly one cell in $A$. Then

$$
 2\pi\left|\sum_{i\in A} d_i\right|
 \le b(A)/r+\sum_{e\in\delta A}\alpha_e=:C(A).                 \tag{1}
$$

On an exposed edge the absolute net angle is bounded by its length
divided by $r$. Along a common seam the argument increments cancel in
opposite boundary orientations, even with the constant frame rotation.
Adding the oriented increments and taking the absolute value proves (1).
The total charge is $\sum_i d_i$ by degree excision.

In particular, if $C(\{i\})<4\pi$ for each cell, then $d_i\in\{-1,0,1\}$.
Any cell with $C(\{i\})<2\pi$ has $d_i=0$. For every remaining cell
suppose we can assign a center of an open radius-$r$ disk in $U$. If
two assigned centers are less than $2r$ apart, require
$C(\{i,j\})<4\pi$. Then two cells with the same nonzero sign have
two-separated centers in units of $r$. Choosing the sign of the total
charge gives at least $|\sum_i d_i|$ disks. When the charge is zero the
empty choice suffices. This version uses measured arc and seam lengths
and allows strict margins under perturbation.

## Disk unions

Discard duplicate disks and those contained in another. Intersect each
closed disk with the half-planes where its power $|x-c_i|^2-R_i^2$ is
at most each competing power. These convex cells partition the union.
For two remaining disks with overlapping interiors their circles cross
twice. Their common chord lies in both disks, and every other disk misses
it by the no-triple hypothesis. It is exactly the seam between the two
cells. Its endpoints are on $\partial U$. Externally tangent disks have
no seam of positive length. In a given disk, the cap cuts and the open
circular arcs they remove are disjoint, since each such cap belongs also
to its neighbor. Each remaining disk has an exposed arc and a cell with
interior. Indeed its circle cannot be covered by disjoint closed proper
arcs from its neighbors. Isolated tangencies do not affect any integral.

For a seam in cell $i$, let $\theta\in(0,2\pi)$ be the angle at $c_i$
subtended by the *removed* arc. Its chord has length
$s=2R_i\sin(\theta/2)<2r$. Equality with $2r$ would make the common
chord a diameter of both radius-$r$ disks, forcing identical centers.
The angular cost satisfies

$$
 2\arcsin(s/(2r))
 \le 2\arcsin(\sin(\theta/2))
 =\min(\theta,2\pi-\theta)\le\theta .
$$

An exposed arc of angle $\varphi$ contributes $R_i\varphi/r\le\varphi$.
These original circular arcs together partition one turn, hence
$C(\{i\})\le2\pi$. If $R_i<r$, the exposed positive-length arc makes
this strict. Only radius-$r$ disks can carry nonzero charge. For two
such disks with centers less than $2r$ apart, the shared chord has
positive cost, and

$$
 C(\{i,j\})=C(\{i\})+C(\{j\})-2\alpha_e<4\pi.
$$

Use the centers $c_i$ in (1). This proves the theorem. The argument gives
the stronger bound $|m|\le\alpha(G)$, where $\alpha(G)$ is the largest
number of mutually nonoverlapping radius-$r$ disks in this family and
$G$ joins pairs with overlapping interiors.

## Application to a component of a spatial link

Let $F:\Omega\to\mathbb R^3$ be a 1-Lipschitz spanning map from a convex
planar disk, with exterior boundary tracing $K$ once and with perimeter
$L(K)$. Assume the other relevant filaments have reach at least $r$,
their open radius-$r$ tubes are disjoint, and their distance from $K$ is
at least $d>r$. Consider a connected component $U$ of the inverse image
of an open tube about a filament $J$. Its signed intersection number with
$J$ is its charge $q_U$.

On the interior of each convex cell in the cut criterion the nearest
projection to $J$ lifts to the arclength line. The normal coordinates of
$F$ in a parallel oriented frame there are contracting: along any compact
segment the frame derivative is tangential to $J$, so its scalar product
with the normal displacement vanishes. The coordinates extend uniquely
to the closed cell by contraction. Along the relative interior of a seam
the tube projection is regular in the sense of admitting local arclength
coordinates. The two parallel frames therefore differ by a constant
rotation on this connected interval, including its endpoints by continuity
of the coordinate maps. All exposed boundary points have norm $r$.
The cell degree is precisely the local intersection with $J$ by the
oriented normal-disk chart. Thus $\sum_i d_i=q_U$, also for a patch
with holes. [Details of the normal-coordinate construction](CONVEX_TUBE_PATCHES.md).

Suppose every patch carrying $|q_U|\ge2$ admits either the preceding cut
certificate, the disk-union description, or the [convex patch proof](CONVEX_TUBE_PATCHES.md).
In each patch of absolute charge one take a preimage $x$ of $J$. A segment
from $x$ to its first exit $y$ from the patch has length at least $r$,
since $F$ contracts distances on all of $\Omega$ and
$\operatorname{dist}(F(y),J)=r$. A point on $\partial\Omega$ is at least
$d$ from $x$ for the same reason. Thus $B(x,r)\subset U$.
Excision and the triangle inequality over patches
then supply at least $n=\sum_J|\operatorname{lk}(K,J)|$ disks. Only
finitely many patches contain zeros, since a zero in each one has an
open radius-$r$ disk in its patch. Disk interiors from different patches
are disjoint. Every chosen center has clearance $d$ in $\Omega$: a
segment to its boundary travels at least $r$ before leaving the patch,
and the physical image of the exit point is at least $d-r$ from $K$.
Taking the hull of the centers and adding the radius-$d$ disk now gives

$$
  L(K)\ge 2\pi d+r(P_n-2\pi).
$$

At unit reach, $r=1$ and $d=2$, this gives $L(K)\ge2\pi+P_n$ for every
positive count under the patch hypotheses. The existence of a qualifying
filling for every spatial link remains open.

## A connected nonconvex patch with unbounded degree

Use unit disks and lattice spacing $a=9/5$. Place centers at $(ja,0)$,
$0\le j\le2k$, and at $(ja,\pm a)$ for odd $j$. The intersection graph
is a tree: only horizontal or vertical grid neighbors overlap since
$a<2<a\sqrt2$. Three disks have no common point. Give the cell at the
origin the map $x\mapsto x$ and, along each tree edge, extend to the new
cell by precomposing the previous rigid motion with reflection in the
common perpendicular bisector. The maps agree on seams and take each
cell center to zero. The resulting continuous map is length-nonincreasing
in the intrinsic path metric and sends the exposed boundary to the unit
circle. Each zero is interior with local degree equal to its orientation
sign, which alternates at every edge. There are $3k+1$ positive cells
and $k$ negative cells, giving degree $2k+1$. Removing one terminal tooth
gives degree $2k$. For $k\ge1$ these domains are nonconvex, including
the even-degree examples. This is an example of the planar degree
statement. The spatial application uses the separate spanning-map
hypotheses above.

The general cut criterion applies beyond the disk-radius hypothesis after a dilation by
$\lambda=11/10$ at **fixed** target radius one. Use the old cells and
centers dilated by $\lambda$. Each new defining disk has radius $1.1$,
and the candidate inscribed disk has radius one. Neighbor centers are
$1.98$ apart, and all others are at least $1.98\sqrt2>2$ apart. Set
$u=\sqrt{19}/10$, the original half-chord length. For a cell with
$j\le4$ neighbors its singleton cost is

$$
 \lambda(2\pi-2j\arcsin u)+2j\arcsin(\lambda u)<6.944 .
$$

Each adjacent-pair cost is less than
$2(6.944)-4\arcsin(\lambda u)<11.89<4\pi$.
Thus the full packing conclusion holds on these thicker domains for
**any** admissible map. The precomposition of the displayed folded map
with inverse dilation realizes the same degree. At degree 142 the
example has 284 cells, 213 positive and 71 negative.
[Exact example and cut checks](../experiments/certify_patch_degree.py) ·
[Independent checks](../tests/test_patch_degree.py).
