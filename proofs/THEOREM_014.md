# Theorem 014 — an exact finite packing law from the boundary of a Plateau disk

Normalize the reach of a finite link to at least one. For one component
$K$ of length $L$ put $n=\sum_{J\ne K}|\operatorname{lk}(K,J)|>0$.
Let $P_n$ be the least perimeter enclosing $n$ unit disks with
disjoint interiors in the plane. Write $T_n=2\pi+P_n$. Define

$$
 B_n=6\pi+\inf_{R\ge4}\left\{
 {2\pi n\over R}
 +2\int_2^R \sqrt{1-\left({2\over r}+{r-2\over R}\right)^2}\,dr
 \right\}.                                                     \tag{1}
$$

Every such component satisfies $L\ge\min(T_n,B_n)$, without a
restriction on its knot type, total curvature or shape. Consequently,
whenever $T_n\le B_n$, the unrestricted minimum is exactly $T_n$.
It is attained even if one other filament carries all $n$ turns and
its length is free. Attainment uses the planar construction of
[Theorem 008](THEOREM_008.md). In particular the exact lengths for
$n=2,3,4,5$ are $4\pi+4,\ 4\pi+6,\ 4\pi+8,\ 4\pi+10$.
For $n=6$ the known planar value gives $I_6=4\pi+8+2\sqrt3$.
[Small planar packing perimeters, CKS, Figure 5 and accompanying text](https://arxiv.org/pdf/math/0103224#page=9).

The finite certificate below proves $I_n=2\pi+P_n$ for **every
$1\le n\le75$** and also for **$n=79,85$**. It suffices to bound
the planar packing perimeter from above to prove this equality. Numerical
values of the optimal planar perimeters are a separate optimization problem.

For a torus link $T(pQ,Q)$ each of its $Q$ components has multiplicity
$p(Q-1)$. If that integer is one of the 77 certified counts, summation
gives the unrestricted total lower bound
$\operatorname{Rop}(T(pQ,Q))\ge Q(2\pi+P_{p(Q-1)})$. In particular
$T(4,2)$ has total length at least $8\pi+8$ at unit reach, and $T(6,3)$
has total length at least $12\pi+24$. Simultaneous attainment of the
individual minima is a separate question.

## How much of the boundary can one see from a boundary point?

First suppose the centerlines are smooth. Fix $q\in K$ and, along one
arclength circuit starting at $q$, write $x-q=r\omega$, with
$|\omega|=1$, away from the two endpoints. Set $v=|\omega'|$,
$V_q=\int v\,ds$ and $R=\max r$. The two open normal balls of
radius $t<1$ at $x$ in any opposite normal directions miss $K$.
Expanding the squared distance to $q$ and letting $t\uparrow1$ gives

$$
 v={|\operatorname{proj}_{T_xK^\perp}(q-x)|\over r^2}\le\tfrac12,
 \qquad (r')^2+r^2v^2=1.                                      \tag{2}
$$

The cone joining $q$ to $K$ spans $K$ as an oriented parametrized
chain. Nonzero linking forces it to meet a linked centerline. On the
generator through such an intersection both endpoints belong to $K$
and are at least two from that intersection. Hence $R\ge4$.

The cone also carries at least $\pi n$ area on portions inside the
open unit tubes of the linked filaments, counted with multiplicity.
Orient those filaments so the linking numbers have the same sign.
In local parallel normal coordinates $(s,u,w)$ in each tube, the
two-form $f(\sqrt{u^2+w^2})\,du\wedge dw$ is closed and has comass
at most one for a smooth radial cutoff $0\le f\le1$ supported inside
the unit disk and constant near zero. The local frames differ by constant
rotations, so the forms agree and extend by zero. Their flux through a
meridian disk is $\int f\,du\,dw$, which increases to $\pi$ along a
sequence of cutoffs. Integration over any oriented spanning chain equals
this flux times its algebraic intersection with the core, by the relative
meridional class of the form. The disjoint tubes allow summation. This
is the flux calculation of [Cantarella, Kusner and Sullivan, Theorem 11](https://arxiv.org/pdf/math/0103224#page=12).

A cone point in these tubes is at distance at least one from $q$
and from $x$. In coordinates $(s,\rho)\mapsto q+\rho\omega(s)$
the area element is $\rho v\,d\rho\,ds$. Integrating just between
$\rho=1$ and $r-1$ when $r\ge2$ gives

$$
 \pi n\ \le\ \int {r(r-2)_+\over2}v\,ds.                      \tag{3}
$$

For $2\le r\le R$ put $a=2/r+(r-2)/R$. Here $0\le a\le1$,
since $1-a=(r-2)(R-r)/(rR)$. Cauchy–Schwarz and (2) give

$$
 1-2v-{r(r-2)\over R}v
 \ \ge\ \sqrt{1-a^2}\,|r'|.
$$

For $r<2$ the corresponding remainder $1-2v$ is nonnegative.
The radius runs from zero up to $R$ and back to zero. Applying the
fundamental theorem of calculus on the two subarcs, then using (3), gives

$$
 L-2V_q\ \ge\ {2\pi n\over R}
       +2\int_2^R \sqrt{1-\left({2\over r}+{r-2\over R}\right)^2}\,dr.
                                                                    \tag{4}
$$

## From the visual angle to separated disks

If $L<B_n$, (4) shows $V_q<3\pi$ at **every** boundary point.
Let $u$ be a Douglas–Radó area-minimizing disk spanning $K$.
Extended monotonicity gives the pointwise density bound
$\Theta(u,q)\le V_q/(2\pi)<3/2$, with multiplicity counted in the
parameter disk. The boundary sheet contributes at least $1/2$ at a
smooth boundary point. Any additional interior preimage contributes at
least one, including at branch points. Equivalently the local argument in
the proof of EWW Theorem 3.2 excludes a boundary branch point or an
additional sheet at $q$ below density $3/2$. We use their pointwise
comparison, which holds without their global total-curvature assumption.
Thus $u$ maps its interior into the complement of $K$.
[Ekholm, White and Wienholtz, Theorem 1.3 and proof of Theorem 3.2](https://arxiv.org/pdf/math/0405483#page=7).

Such a disk implies that $K$ is unknotted. Indeed a parameter circle
sufficiently close to the boundary maps into a punctured tubular
neighborhood of $K$. Its degree along the core is one by continuity and
the boundary parametrization. It bounds the restricted disk in the knot
complement. On the peripheral torus its meridional coefficient is therefore
zero, so the preferred longitude is nullhomotopic in the exterior. By
Dehn's lemma the longitude bounds an embedded disk there. Joining it to
the core by an annulus shows that $K$ is the unknot.
[Longitude criterion, Eisermann](https://pnp.mathematik.uni-stuttgart.de/igt/eiserm/publications/chartriv.pdf).

The intrinsic Plateau factorization gives a compact CAT(0) metric disk
$Z$ and a 1-Lipschitz map $F:Z\to\mathbb R^3$ with boundary
mapping once around $K$ preserving arclength. The original boundary
projects onto $\partial Z$; every point of the interior of $Z$ has
an interior preimage under the canonical surjection. Hence
$F(\operatorname{int}Z)\cap K=\varnothing$.
[Lytchak and Wenger, Theorems 1.2 and 6.2](https://arxiv.org/pdf/1611.05261#page=2).

For each filament $J$ of absolute linking number $m>0$ take the
cyclic $m$-fold cover of $S^3$ branched over $K$. Since $K$
is unknotted, the upstairs space is $S^3$, the branch circle has
one preimage over each point, and the covering on knot complements
multiplies meridional homology by $m$. The preimage of $J$
consists of $m$ circles each of linking number $+1$ or $-1$
with the branch circle. The restriction of $F$ to the simply
connected interior lifts, and the lift extends continuously to the
boundary by compactness and uniqueness over the branch locus. This
lifted disk spans the branch circle once. It meets each lifted $J$.

Select one point of $Z$ over each of these meetings. Two selected
points over the same $J$ cannot be joined in $Z$ by a path of
length less than two. Its image under $F$ would stay within distance
less than one of $J$, using the nearer endpoint. Nearest projection
onto $J$ and straight interpolation would homotope this path, relative
endpoints, onto $J$ in the complement of $K$. The lifted endpoints
would belong to the same lifted $J$. The path in $Z$ also avoids
$\partial Z$ since $K$ has distance at least two from $J$.
Points over distinct filaments are already separated by physical
distance two. All selected points have intrinsic boundary distance
at least two. [Cover argument and explicit model](THEOREM_008.md).

Majorize $\partial Z$ in $Z$ by a contracting map from a planar
convex disk of perimeter $L$. Its image contains every interior
point since the degree-one boundary cannot contract in a punctured
disk. The planar preimages of the $n$ selected points are separated
by at least two from each other and from the boundary. Their convex
hull $C$ plus the radius-two disk lies in the planar domain, and
$\operatorname{per}(C+2B)=2\pi+\operatorname{per}(C+B)\ge T_n$.
This proves $L\ge T_n$ whenever $L<B_n$.
[Intrinsic majorization and perimeter comparison](LOW_CURVATURE_MULTIPLICITY.md).

## Positive reach and smooth approximation

For a $C^{1,1}$ link convolve each periodic arclength parametrization
$\gamma$ with a smooth nonnegative approximate identity. Speeds tend
uniformly to one, the curves converge in $C^1$, and
$\|\gamma_\epsilon''\|_\infty\le1$. For circular parameter increments
$|h|\le\delta$, the component of the chord normal to the smoothed
tangent at its first endpoint has norm at most $h^2/2$, by integrating
the second derivative. The chord length is at least
$|h|(\inf|\gamma_\epsilon'|-\delta/2)$. Thus the reciprocal
tangent-circle radius (twice the normal component divided by squared
chord length) is at most $(\inf|\gamma_\epsilon'|-\delta/2)^{-2}$.
On the remaining compact set of parameter pairs the chords are bounded
away from zero, so these ratios converge uniformly and their limit is
at most one. The same holds on pairs from different components.
Taking first the limit in $\epsilon$, then $\delta\downarrow0$,
shows that the smoothed links have reach at least $1-o(1)$, by the
tangent-circle formula. Small smoothings are embedded and preserve
linking numbers by the disjoint homotopies. Dilate to reach at least
one with factors tending to one, then pass to the limit in the length
bound for fixed $n$. [Reach and tangent circles, CKS, Lemmas 1–2](https://arxiv.org/pdf/math/0103224#page=3).

## Evaluating the sufficient condition

The integral in (1) has a simple algebraic lower bound. For $R\ge4$,

$$
 \sqrt{1-a^2}={\sqrt{(r-2)(R-r)}\over R}\,
 g_R(r),\qquad
 g_R(r)=\sqrt{1+(R-2)/r+2R/r^2}.
$$

The function $g_R$ is convex on $r>0$. It is the Euclidean norm
of the nonnegative convex coordinates $1,\sqrt{R-2}/\sqrt r,\sqrt{2R}/r$;
the norm is increasing in each coordinate on this orthant. The symmetric
weight $\sqrt{(r-2)(R-r)}$ has mean position $(R+2)/2$ and mass
$\pi(R-2)^2/8$. Jensen's inequality gives

$$
 2\int_2^R\sqrt{1-a^2}\,dr\ \ge\
 {\pi(R-2)^2\over4R}\sqrt{3-{16\over(R+2)^2}}.
$$

In particular put $c=\sqrt{23}/3$, a lower bound on the last radical
for $R\ge4$. Minimizing $cR/4+(2n+c)/R$ by AM–GM gives

$$
 B_n\ \ge\ \pi\left(6-c+\sqrt{c^2+2cn}\right).                 \tag{5}
$$

Already (5) proves the stated two-through-five cases by substituting
$T_n=4\pi+2n$. For $n=1$ the attained minimum is $4\pi$.
The sufficient condition can be checked using any explicit packing:
if a witness with center-hull perimeter $p$ has $4\pi+p\le B_n$,
then $T_n\le B_n$, even if the planar minimizer is unknown.

### Certified finite range

Use lattice centers $i(2,0)+j(1,\sqrt3)$ for integers $i,j$.
Every pair of distinct centers has distance at least two. The
[certificate](../experiments/certify_visual_packing.py) chooses concrete
sets, computes their convex hulls and rounds each hull-edge length
upward using integer square roots. Two additional polygons are given by
their vertices and the checker counts their lattice sites. The
[independent count test](../tests/test_visual_packing.py) uses Pick's
theorem on the hulls. For a single center the hull perimeter is zero;
for collinear centers it is twice the segment length.

Denote the integral term in (1), including its factor two, by $I(R)$.
For fixed $r\ge2$ its integrand increases with $R\ge r$, so $I$
is nondecreasing. To bound $I(A)$ from below put $r=2+(A-2)u$.
The measure is proportional to $\sqrt{u(1-u)}\,du$. Set
$u=(1-\cos t)/2$ and partition $[0,\pi]$ into 32 equal intervals.
For a cell $[a,b]$, its mass $m$ and conditional mean $\bar u$ are

$$
 m={b-a\over8}-{\sin(2b)-\sin(2a)\over16},\qquad
 \bar u=\tfrac12-{\sin^3 b-\sin^3 a\over24m}.
$$

Cellwise Jensen gives $I(A)\ge 2(A-2)^2\sum m\,g_A(2+(A-2)\bar u)/A$.
On a radius interval $[A,D]$ use $2\pi n/D+I(A)$. For $R\ge128$
use $I(128)$ alone. At 100-bit Arb ball precision, all lower bounds
strictly exceed the witness center-hull perimeter minus $2\pi$, with
1,718 finite radius intervals over the 77 certified counts. Bisection
partitions the whole of $[4,128]$ for each count. This proves the
comparison for **every real radius** and every indicated multiplicity.

### An elementary bound at all multiplicities

In fact $B_n\ge 2\pi+4+2\pi\sqrt n$. To see this put $x=2/r$,
$y=r/R$, $z=xy=2/R$, $d=z/(1+y)$. The squared ratio of the
factor $\sqrt{1-(x+y-z)^2}$ to
$\sqrt{(1-x^2)(1-y^2)}$ is $1-2d/(1+x)$ in the open interval.
Its square root is at least $1-d$, since $d\le x\le1$ gives
$(2-d)(1+x)\ge2$. Therefore the original factor is at least

$$
 \sqrt{1-y^2}
 -(1-\sqrt{1-x^2})-z\,{\sqrt{1-y^2}\over1+y}.
$$

On $[2,R]$ the first term integrates to at least $\pi R/4-2$.
The integral of the second loss is at most
$\int_2^\infty (1-\sqrt{1-4/r^2})\,dr=\pi-2$. For the third loss,
changing variables to $y$ gives at most
$2\int_0^1\sqrt{1-y^2}/(1+y)\,dy=\pi-2$.
It follows that $I(R)\ge \pi R/2+4-4\pi$. AM–GM in (1) yields

$$
 L\ge\min\{2\pi+P_n,\ 2\pi(1+\sqrt n)+4\}.                     \tag{6}
$$

The integral criterion itself cannot settle every multiplicity.
Here $a\ge r/R$, hence $I(R)\le\pi R/2$. Choosing $R=2\sqrt n$
for $n\ge4$ gives $B_n\le6\pi+2\pi\sqrt n$, whereas
$T_n/\sqrt n\to\sqrt{8\pi\sqrt3}>2\pi$ by the planar packing results
of [Theorem 010](THEOREM_010.md). At sufficiently large $n$, the
logarithmic-error estimate of [Theorem 013](THEOREM_013.md) supplies
the stronger lower bound.
