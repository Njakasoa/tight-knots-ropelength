# Theorem 016 — a bounded additive error for unrestricted multiplicity

Let a finite link have reach at least one. Let $L$ be the length of a
component $K$ and $n=\sum_{J\ne K}|\operatorname{lk}(K,J)|\ge1$. There
is an absolute constant $C=912914$ such that

$$
 n\le {L^2\over 8\pi\sqrt3}+CL.                                \tag{1}
$$

Consequently, with $\kappa=\sqrt{8\pi\sqrt3}$, the infimum of the
component length satisfies

$$
 \kappa\sqrt n-\kappa^2 C/2\ \le\ I_n\ \le\ \kappa\sqrt n+4\pi .
                                                                    \tag{2}
$$

The same estimates hold when all $n$ turns must come from one other
filament. Only the length of $K$ is minimized. In particular the
possible saving in length over the optimal planar value $2\pi+P_n$
is bounded by $4\pi+\kappa^2 C/2<20\,000\,000$ at *every* multiplicity
(use $\pi<22/7$ and $\sqrt3<26/15$). The constants
are conservative. [Theorem 013](THEOREM_013.md) gives useful numerical
finite thresholds using a different estimate.

## A boundary collar of controlled area

First take regular real-analytic centerlines. Choose a classical
Douglas–Radó least-area disk $F:Z\to\mathbb R^3$ spanning $K$, and
give the parameter disk $Z$ the induced metric. In dimension three its
interior is free of branch points, and for a real-analytic Jordan
boundary it is an immersion up to the boundary. In particular the induced
metric is smooth on a compact disk, even if several sheets meet in
space. Its intrinsic distance is the Plateau length distance; $Z$ is
CAT(0). It is two-sided and stable for compactly supported variations.
[Osserman, interior regularity](https://annals.math.princeton.edu/1970/91-3/p06) ·
[Gulliver–Lesley, boundary regularity](https://doi.org/10.1007/BF00249089) ·
[White, regularity and the three-dimensional case](https://doi.org/10.1007/BF02392746) ·
[Lytchak–Wenger, Theorems 1.2 and 6.2](https://arxiv.org/pdf/1611.05261).

Write $d(z)=\operatorname{dist}_Z(z,\partial Z)$, $N_h=\{d\le h\}$,
$K_G$ for Gaussian curvature and $k_g$ for signed geodesic curvature
of the boundary. Minimality gives $K_G\le0$. The ambient boundary has
curvature at most one by reach. Gauss–Bonnet therefore yields

$$
 \int_{\partial Z}|k_g|\le L,\qquad
 \int_Z |K_G|=\int_{\partial Z}k_g-2\pi\le L.                 \tag{3}
$$

For every $h>0$ the **intrinsic** collar has area at most
$(h+h^2)L$. In inward geodesic normal coordinates $(s,t)$ from the
boundary, stop each ray at its first cut time. Up to that time its
area Jacobian $j$ has $j(s,0)=1$, $|j_t(s,0)|=|k_g(s)|$ and
$j_{tt}=|K_G|j$. Integrate this equation twice, and then integrate
$j$ from zero to the smaller of $h$ and the cut time. The linear
term contributes at most $h^2|k_g(s)|/2$; the curvature integral
has kernel at most $h^2/2$. Minimizing normals cover the collar and
are one-to-one off its cut locus, which has area zero (multiple
minimizers are nondifferentiability points of distance, and focal
values have measure zero by Sard). Integration in $s$ and (3)
give the estimate.

Set $D=200$ and $H=D+8$. On $\{d>D\}$ the shape operator satisfies
$\|S\|_{\rm op}<3/4$. The [explicit curvature estimate](STABLE_DISK_CURVATURE.md)
derives this from the stability inequality. The qualitative existence
of such a depth also follows from the classical intrinsic curvature
estimate for immersed orientable stable minimal surfaces.
[Rosenberg, Souam and Toubiana, equation (1)](https://arxiv.org/pdf/0902.3572#page=2).

Choose a smooth approximation $\tilde d$ to $d$ with uniform error
below $1/4$ and $|\nabla\tilde d|\le2$ on the band of interest.
For example, mollify in sufficiently small almost-isometric charts
and use a finite partition of unity. The partition-gradient errors
tend to zero with the uniform approximation error. Coarea over
$D+1<\tilde d<D+2$ gives a regular level $\lambda$ whose total
length is at most $2|N_H|$. Set $G=\{\tilde d\ge\lambda\}$. Its
boundary lies in the interior of $Z$, and $G\subset\{d>D\}$.
The complement of $G$ is contained in $N_H$. If $G$ is empty the
collar estimate alone applies below.

## Counting passages on the immersed surface

Choose the smooth unit normal $\nu$ of $F$ and consider the map

$$
 W:G\times[-1,1]\longrightarrow\mathbb R^3,\qquad
     W(z,t)=F(z)+t\nu(z).
$$

It is a local diffeomorphism up to the faces, using local extensions.
In tangential and normal directions its derivative has blocks
$I-tS$ and $1$, in orthogonal summands. Thus along a locally lifted
path in space the variation of $t$ is at most the path length and
the variation of $z$ is at most four times that length. Different
sheets may overlap in space. The parameter cylinder distinguishes them.
The area of the side wall $W(\partial G\times[-1,1])$, counted with
multiplicity, is at most $3\operatorname{length}(\partial G)$.

Translate both $F$ and $W$ by the same vector $b$ in the open unit
ball. Average over this ball using the intersection estimate from
[Theorem 010](THEOREM_010.md). For a parametrized surface portion of
area $A$ the expected unsigned intersection count with the union of
the other filaments is at most $(8/\pi)A$. This estimate follows from
the area formula and disjoint normal disks along the filaments, and
holds for measurable portions. Choose a common generic $b$ for which
the number of intersections with the side wall plus the number with
$F(N_H)$ is at most

$$
 3\bigl(|N_H|+3\operatorname{length}(\partial G)\bigr)
 \ \le\ 21(H+H^2)L.                                           \tag{4}
$$

Counts here are on the parameter domains. Generic translations give
transversality on the caps, middle surface, wall and disk, and avoid
their boundary edges and corners. Translation preserves the linking
numbers since $\operatorname{dist}(K,J)\ge2$.

For each other filament $J$, the inverse image of $J$ under $W+b$
is a compact oriented one-manifold with boundary on the caps and wall.
The orientation of the local diffeomorphism is consistent, by the
two positive tangential eigenvalues and the chosen normal. On each
arc the signed count through $t=0$ equals, up to the common sign
convention, half the difference of the signs of its endpoint heights.
Closed curves contribute zero. Charge a contributing arc incident to
a wall to one of its wall endpoints. Of the remaining arcs, each
contributing arc joins opposite caps. Select one middle crossing
with $d(z)>H$ if available; otherwise charge one of its middle
crossings to $F(N_H)+b$. Crossings of the spanning disk outside $G$
are also in the collar and are distinct from the charged crossings
in $G$. Signed intersection of the full disk with $J$ is its linking
number. Taking the absolute value per filament shows that the total
number $m$ of selected points satisfies

$$
 m\ \ge\ n-21(H+H^2)L .                                       \tag{5}
$$

## Why the selected points are two-separated

Suppose two selections over the same $J$ could be joined in $Z$ by
a path $\gamma$ of length less than two. At every point on it $d>H-1$
by using the nearer endpoint. The physical path $y=F(\gamma)+b$ is
inside the open unit tube of $J$, since its two endpoints lie on $J$.
At each parameter take the straight segment from $y$ to its nearest
point on $J$. These segments vary continuously, have length strictly
less than one, and have length zero at the endpoints of $\gamma$.

Lift each segment by the local inverse of $W+b$ starting at
$(\gamma,0)$. It lifts for its entire length. The height stays
strictly between the caps, and its base moves less than four in
$Z$, so $d>H-1-4>D+2+1/4$ and it cannot reach the side wall.
Local inverse continuation on the compact cylinder now gives the lift
up to the endpoint. These lifts depend continuously on the starting
point and segment: use finitely many inverse charts along each lifted
segment and the same charts on a neighborhood of that parameter.
The terminal points form a path in $(W+b)^{-1}(J)$ between the two
selections. They belonged to different arcs, a contradiction. For
distinct filaments physical distance is already at least two. Thus
all $m$ selections are separated by two in the intrinsic metric.

Majorize $\partial Z$ in $Z$ by a contracting map from a convex planar
domain $\Omega$ of perimeter $L$. The map is onto by boundary degree,
so the planar preimages give $m$ points at pairwise distance at least
two. Oler's inequality for a convex planar set, applied after scaling
by $1/2$, gives

$$
 m\le {|\Omega|\over 2\sqrt3}+{\operatorname{per}(\Omega)\over4}+1
 \le {L^2\over8\pi\sqrt3}+L/4+1 .
$$

Here the second inequality is planar isoperimetry. Combining this with
(5) gives (1), for instance with $C=21(H+H^2)+2$ since $L\ge2\pi$.
[Majorization, §3.2](https://arxiv.org/pdf/1611.05261#page=8) ·
[Folkman and Graham, planar packing inequality](https://doi.org/10.4153/CMB-1969-096-7).

For $C^{1,1}$ links, use periodic heat-kernel convolution in arclength.
It produces real-analytic curves, tends to the original curves in $C^1$
and preserves the bound $\|\gamma''\|_\infty\le1$ on the
parameter second derivative. The near-diagonal chord estimate and
the compact off-diagonal estimate in [Theorem 014](THEOREM_014.md)
then give reach at least $1-o(1)$. Linking numbers persist. Restore
unit reach by dilations tending to one and pass to the limit in (1).
If $L<\kappa\sqrt n$, factor $\kappa^2 n-L^2$ in (1) and divide by
$\kappa\sqrt n+L\ge2L$. This proves the lower half of (2).
For the upper bound translate a triangular lattice of spacing two
uniformly over a fundamental cell. The expected number of centers in
a disk of radius $r=\sqrt{2\sqrt3\,n/\pi}$ is its area divided by the
cell area $2\sqrt3$, hence equals $n$. Some translate contains at
least $n$ centers. The convex hull of any $n$ of them plus $2B$ lies
in a disk of radius $r+2$. The planar construction of
[Theorem 008](THEOREM_008.md) attains its boundary length with one
other filament. The perimeter is at most $2\pi(r+2)=\kappa\sqrt n+4\pi$.

## A sufficient condition for the exact finite law

Suppose a component spans a compact smooth oriented immersed metric disk
with CAT(0) intrinsic metric, its boundary tracing $K$ once, and
$\|S\|_{\rm op}\le1$ everywhere. Then $L\ge2\pi+P_n$ at unit link
reach. This hypothesis permits interior sheets to intersect one another
or the boundary in space.

Dilate by $1+\epsilon$ to make the shape bound strictly less than one.
Use the normal map on the entire parameter disk, and choose a generic
translation $|b|<\min(\epsilon,1)$. The side wall is within $1+|b|$
of the dilated $K$, so every point on it has distance greater than one
from any dilated $J$. All contributing arcs therefore cross from cap to
cap. Select a middle point from each. In the short-path argument above
the entire nearest-point homotopy is within distance less than one of
$J$. Its lifts cannot reach the side wall; height still varies by
strictly less than one. The fixed strict curvature bound and compactness
ensure continuation. We obtain at least $n$ two-separated points, each
at intrinsic distance at least $2(1+\epsilon)-|b|>2$ from the boundary.
Planar majorization now encloses their convex hull plus $2B$, giving
$(1+\epsilon)L\ge2\pi+P_n$. Let $\epsilon\downarrow0$.
