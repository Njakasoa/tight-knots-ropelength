# Signed flux in a Plateau boundary collar

Let a finite link in Euclidean three-space have reach at least one. For a component
$K$ of length $L$, set $n=\sum_{J\ne K}|\operatorname{lk}(K,J)|$. Its least
parametrized spanning-disk area satisfies

$$
                   A_{\min}(K)\ge 2\sqrt3\,n-40L.                 \tag{1}
$$

This replaces the coefficient $Q$ in the [area and circle-stability
inequalities](PLATEAU_PACKING_STABILITY.md) by $40$. The proof counts the
collar with signed flux and packs two-separated points in the complementary
part of the same parameter disk.

## The inner front and its area

First assume regular real-analytic centerlines. As in [Theorem 016](THEOREM_016.md),
give a Douglas–Radó least disk $F:Z\to\mathbb R^3$ its induced metric. This
is a smooth compact immersed oriented disk, intrinsically CAT(0), with Gaussian
curvature $K_G\le0$. The immersion and metric are analytic through an analytic
regular boundary, by boundary regularity and analytic continuation for the
minimal disk. Fiala's inner parallels apply on the abstract parameter surface:
the domain is a simply connected Riemannian disk with a regular analytic
Jordan boundary there. A local analytic extension across that boundary
suffices. Even if a distance to the boundary is computed on an extension,
a minimizing path up to its first boundary contact lies in the disk.
[Regularity and the intrinsic metric](THEOREM_016.md) ·
[Mese–Yamada, analytic extension, Theorem 8](https://math.jhu.edu/~cmese/spp4.pdf).

Write $d=\operatorname{dist}_Z(\cdot,\partial Z)$, $N_t=\{d\le t\}$, and
$T=\max d$. For $0<t<T$ the total length $l(t)$ of the inner front is
continuous, and outside finitely many exceptional times it is a finite union
of piecewise regular analytic Jordan curves and satisfies

$$
           l'(t)\le-2\pi+\int_{\{d>t\}}K_G\,dA\le-2\pi.
$$

Here the length includes all components after a front splits. In particular
$l(t)\le L$ at ordinary times, and coarea gives
$|N_b\setminus N_a|\le(b-a)L$ for $0\le a<b$. This includes $b\ge T$:
there is no area beyond the inradius, and the last level has zero area
($|\nabla d|=1$ almost everywhere in the interior). We use only analytic
disks in this step. [Chavel–Feldman, §1, Fiala's inequality (1.1) and
(1.3)](https://www.math.stonybrook.edu/~bishop/classes/math638.F20/Chavel-Feldman-Isoperimetric.pdf#page=5).

Choose $205<h<206$, avoiding the exceptional times and $T$. Put
$G=\{d\ge h\}$ and $C=N_h$. If $h>T$ use $G=\varnothing$ and $C=Z$.
Otherwise $\partial G$ has length $l\le L$ and finitely many corners.
The interiors of $G$ and $C$ are disjoint. All areas below count multiplicity
in the parameter space.

## From a signed disk intersection to a bounded density

Orient each $J$ so its linking number with $K$ is nonnegative. In a local
positively oriented Bishop normal frame of $J$ use arclength $s$ and normal
coordinates $(u,v)=(r\cos\theta,r\sin\theta)$. The coordinate basis is
orthogonal in $(s,u,v)$, with lengths $1-\boldsymbol\kappa\cdot(u,v),1,1$.
Frame changes on overlaps rotate the normal plane by a constant, so $du\wedge dv$
and $d\theta$ glue even in the presence of normal holonomy. For $0<q<1$ set,
on $0<r<q$,

$$
    \omega_{J,q}=\frac{du\wedge dv}{\pi q^2},\qquad
    \beta_{J,q}=\frac{1-r^2/q^2}{2\pi}\,d\theta .
$$

Extend both by zero for $r\ge q$. The comass of $\omega_{J,q}$ is at most
$1/(\pi q^2)$ and the norm of $\beta_{J,q}$ is at most
$b(r)=(1-r^2)/(2\pi r)$ in $0<r<1$, with $b=0$ outside the unit tube.
In currents the sign is

$$
                    d\beta_{J,q}=[J]-\omega_{J,q},               \tag{2}
$$

where $[J]$ is oriented intersection with $J$: the integral around a small
positive meridian tends to one, and away from $J$ differentiation gives
$-r\,dr\wedge d\theta/(\pi q^2)$. There is no surface term at $q$ since
the trace of $\beta_{J,q}$ there is zero. In particular on a transverse
parametrized surface one can excise little neighborhoods of its finitely many
crossings and apply Stokes, with each excised circle returning the orientation
sign of its crossing. One can take $q\uparrow1$ along regular radii for the
surface and its boundary arcs when applying this argument.

Translate $F$ by $v_0$ uniformly in the open unit ball. For almost every
translation the indicated surfaces below meet the other centerlines
transversely and their one-dimensional edges avoid them. The translated
outer boundary $K+v_0$ stays outside all the open unit tubes since
$\operatorname{dist}(K,J)\ge2$. Let $I_C$ be the sum of oriented intersections
of $(F+v_0)|_C$ with the oriented other components. Their open unit tubes
are disjoint. Applying (2), bounding just the integral on the inner boundary,
and letting $q\uparrow1$ gives

$$
                  I_C\le |C|/\pi+B(v_0),\qquad
 B(v_0)=\int_{\partial G}\sum_J b(\operatorname{dist}(F(z)+v_0,J))\,ds.
                                                                    \tag{3}
$$

Here are explicit integrability and expectation bounds. For fixed $x$ split
the tube radii at $a=1/5$. At most one open tube contains $x+v_0$, so
the portion for $r\ge a$ is bounded by $(1/a-a)/(2\pi)$. When $r<a$, the
foot on $J$ belongs to $B(x,1+a)$. The total length of all such centerline
portions is at most $\tfrac43(2+a)^3$: their disjoint open normal unit
disks lie in $B(x,2+a)$ and the full tube volume per unit arclength is
$\pi$. At unit reach this follows first for open disks of radius less than
one and then by monotone convergence. On all normal disks of radius $a$
over a fixed portion of centerline, the integral of $b$ per unit arclength
is $\int_0^a(1-r^2)\,dr=a-a^3/3$, because angular integration cancels the
linear curvature term in the volume Jacobian. Dividing by $|B_1|=4\pi/3$
proves

$$
 \mathbb E B(v_0)\le
 \left[\frac{1/a-a}{2\pi}+\frac{(2+a)^3(a-a^3/3)}{\pi}\right]l
 < \tfrac32 l.                                                    \tag{4}
$$

## Normal passages and the wall

By the [stable curvature bound](STABLE_DISK_CURVATURE.md), the normal map
$W(z,t)=F(z)+t\nu(z)$ for $d(z)>200$, $|t|\le1$, is a local diffeomorphism
up to the caps, with base inverse differential of norm at most four and
height inverse differential of norm one. Restrict it first to
$G\times[-1,1]$. Its side wall has area at most $3l$: along each unit
tangent of $\partial G$ the tangential factor is at most $1+(3/4)|t|$;
the height derivative is the orthogonal unit normal. For generic $v_0$
the inverse image of each $J$ under $W+v_0$ on this cylinder is a compact
oriented one-manifold transverse to the caps, middle disk and wall, avoiding
the corner lines and the edges of the faces.

Let $m$ be the number of inverse arcs joining opposite caps, and $H(v_0)$
the total number of intersections with the side wall. Each inverse arc
contributes algebraic middle crossing number $0$ or $\pm1$ by the signed
crossings of its scalar height through zero, with orientation consistent
because $I-tS$ has positive eigenvalues. A closed inverse curve contributes
zero. Every remaining arc that contributes has a wall endpoint; charge it
to one such endpoint. The signed disk intersection on $G$ is therefore at
most $m+H(v_0)$. The full translated spanning disk still has total signed
intersection $n$ since its boundary is isotopic to $K$ away from the other
centerlines. Together with (3) this gives

$$
                     n\le m+H(v_0)+B(v_0)+|C|/\pi.               \tag{5}
$$

For a parametrized wall of area $A$, the area formula on its product with
the centerlines bounds the expected number of intersections under uniform
unit-ball translation by $A\sup_x\operatorname{length}((\bigcup J)\cap
B(x,1))/|B_1|$. The product-to-space difference map has absolute Jacobian
at most the area Jacobian of the wall times unit arclength. The open ball
meets at most one component because points in the ball have pairwise
distance strictly less than two. For each $r<1$ its closed concentric
$r$-ball intersects a component in a geodesically convex connected subset,
and its intrinsic diameter is at most $2\arcsin r<\pi$. The component
has length at least $2\pi$ by Fenchel and curvature at most one. Thus the
subset is a point or a closed subarc of length at most $2\arcsin r$ (an
arc longer than half a circuit would contain antipodal arclength parameters).
The length bound $\pi$ on the open unit ball follows by exhaustion.
[Boissonnat–Lieutier–Wintraecken, metric distortion and geodesic
convexity](https://doi.org/10.1007/s41468-019-00029-8).
Consequently $\mathbb E H(v_0)\le (3/4)A\le(9/4)l$.

By linearity of expectation and (4), choose a *single generic translation*
with $H(v_0)+B(v_0)\le(15/4)L$. This requires no independence. If the
wall is empty both quantities vanish. Fix this translation from now on.

## Separation and localized packing

Select one middle crossing on each opposite-cap arc. Its base has $d\ge h$.
For different filaments physical distance is at least two. For the same
filament $J$, a hypothetical joining path of length less than two in $Z$
would have $d>h-1$ and have physical image in the open unit tube of $J$,
by comparison with the nearer endpoint. Lift the segments to the unique
nearest points of $J$ under the normal map on the **larger** set $d>200$,
starting at height zero on the joining path. Their lengths are less than
one, so height stays strictly between the caps and the base has $d>h-1-4>200$.
Compact continuation in this region and local inverse charts give a
continuous path of segment endpoints in the larger inverse image of $J$.
But each selected opposite-cap arc in the small cylinder is itself a
component in the larger inverse image. Its interior avoids the side wall,
and its endpoints avoid the edges by genericity. Compactness then puts
its minimum base depth strictly above $h$. Its two ends terminate
transversely at the same caps of the larger cylinder. Thus it is closed
there and relatively open by the one-manifold charts, including the
one-sided endpoint charts. Hence the two
selections could not be joined. [Details of inverse continuation](THEOREM_016.md).

The [intrinsic Voronoi packing proof](PLATEAU_PACKING_STABILITY.md) now gives
the localized estimate

$$
                    |Z\setminus N_{h-5}|\ge 2\sqrt3\,m.           \tag{6}
$$

For clarity, extend the $m$ selected sites to a maximal two-separated set
in $\{d\ge h-4\}$, calling sites with $d\ge h$ deep. This includes sites
exactly on the deep cutoff. The closed radius-three ball of a deep site
lies in the saturation region. Its tangent Voronoi polygon is supported
within radius two in its own strict cell up to null sets, so all its counted
area belongs to $\{d>h-5\}$. Every auxiliary nondeep site contributes its
open unit ball, also in $\{d>h-5\}$. All joining geodesics and polar
coordinates used there are interior at these depths. Writing $D,S$ for
the deep and other site counts, the planar graph and tangent polygon
inequality in the cited proof lower-bound the sum of precisely these
disjoint region areas by $2\sqrt3 D+(2\sqrt3-\pi/3)S\ge2\sqrt3 m$.
For $m=0$ the inequality is immediate.

Finally (5) and (6) give

$$
\begin{aligned}
 2\sqrt3\,n-|Z|
 &\le (2\sqrt3/\pi-1)|N_h|
       +|N_h\setminus N_{h-5}|+(15\sqrt3/2)L\\
 &\le \big[(2\sqrt3/\pi-1)206+5+15\sqrt3/2\big]L<40L.
\end{aligned}
$$

The last strict inequality follows already from $\sqrt3<1.733$ and
$\pi>3.14$. The formulas include $G=\varnothing$. For a general
$C^{1,1}$ link of reach at least one the analytic approximation followed
by a dilation tending to one preserves the linking numbers. Length and
least parametrized spanning area converge, by the short-chord estimate and
the near-identity ambient Lipschitz extensions in the [area-stability
proof](PLATEAU_PACKING_STABILITY.md). This proves (1).
