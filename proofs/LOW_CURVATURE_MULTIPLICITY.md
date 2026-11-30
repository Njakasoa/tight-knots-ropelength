# A multiplicity packing bound for space curves of total curvature at most four pi

Let the union of the closed filaments have reach at least one. If a
component $K$ has total curvature at most $4\pi$, then

$$
 L(K)\ \ge\ 2\pi+P_n,\qquad
 n=\sum_{J\ne K}|\operatorname{lk}(K,J)|\ge1 .
$$

Here $P_n$ is the least perimeter enclosing $n$ unit disks with disjoint
interiors. This applies to nonplanar components and to repeated linking
with the same filament. The planar minimizing constructions in
[Theorem 008](THEOREM_008.md) have total curvature $2\pi$, so the bound
is sharp for the length of one component in this enlarged class.

## Passing from a minimal disk to a planar packing

Take a least-area Douglas–Radó disk spanning the rectifiable Jordan
curve $K$ in Euclidean three-space. It is a classical minimal disk.
The embeddedness theorem of Ekholm, White and Wienholtz applies at total
boundary curvature **at most** $4\pi$. In particular the disk is
embedded through its boundary and its interior misses $K$. Their
Theorem 4.1 includes finite-total-curvature boundaries. Thus $K$ is an
unknot and the clean spanning disk argument of Theorem 008 applies.
[Ekholm, White and Wienholtz, Theorems 2.1 and 4.1(iii)](https://arxiv.org/pdf/math/0405483#page=10).

With its intrinsic length distance the Plateau disk is a compact
CAT(0) metric disk $Z$. In Euclidean space the intrinsic metric of this
embedded Plateau solution is the path-length metric of the surface.
Equivalently, one can use the intrinsic factorization of the Plateau
map; it gives a disk with a 1-Lipschitz map to space that carries its
boundary once onto $K$ preserving length. The Euclidean target satisfies
the Euclidean isoperimetric inequality required by the theorem.
[Lytchak and Wenger, Theorems 1.2 and 6.2](https://arxiv.org/pdf/1611.05261#page=2).

For each $J$ of nonzero absolute linking number $m$, lift the embedded
spanning disk to the cyclic $m$-fold cover branched over $K$ as in
Theorem 008. One point on the disk is selected from each of the $m$ lifts
of $J$. The selected points have pairwise intrinsic distance at least two.
For precision, even if a competing short path is allowed to visit the
boundary of $Z$, its physical image is everywhere within distance less
than one from one of its endpoints on $J$, so cannot visit $K$.
Nearest-point projection into $J$ would connect different lifts. Points
from distinct components are separated already in Euclidean space.
The selected points are also at intrinsic distance at least two from
the boundary, by the physical distance between $J$ and $K$.

Apply Reshetnyak's majorization theorem **in $Z$** to its boundary
curve. It gives a convex planar domain $\Omega$ and a 1-Lipschitz map
$h:\overline\Omega\to Z$ which maps its boundary once around $\partial Z$
preserving arclength. The map is onto: omission of an interior point
would contract the boundary loop in the punctured topological disk.
The perimeter of $\Omega$ is $L(K)$. Choose any preimage of each selected
point. Contraction by $h$ gives planar separation at least two and
distance at least two to the boundary for every center. Hence
$\overline\Omega$ contains the convex hull of the centers plus the
radius-two disk. The parallel-body perimeter formula gives
$\operatorname{per}(\Omega)\ge P_n+2\pi$ as claimed.
[Reshetnyak majorization in Lytchak and Wenger, §3.2](https://arxiv.org/pdf/1611.05261#page=8).

## Consequence for torus links

In an embedding of $T(pQ,Q)$, $p\ge1$ and $Q\ge2$, each pair of components has
absolute linking number $p$. If every component has total curvature
at most $4\pi$, then

$$
 L\ \ge\ Q\big(2\pi+P_{p(Q-1)}\big).
$$

For fixed $p$, the leading lower coefficient in the normalization by
$[pQ(Q-1)]^{3/4}$ is at least $\sqrt{8\pi\sqrt3}\,p^{-1/4}$,
using the leading Wegner disk-area estimate and planar isoperimetry.
The unrestricted CKS linking-number inequality gives
$2\pi p^{-1/4}$ by this calculation. The curvature condition selects
representatives. [Theorem 010](THEOREM_010.md) recovers the leading
coefficient for every embedding. [CKS, Theorem 11](https://arxiv.org/pdf/math/0103224#page=12) ·
[Klotz, §5.4, leading disk-area term](https://arxiv.org/html/2611.14234v1#S5.SS4).

For every $p,Q$ the hypothesis admits actual nonplanar torus-link
representatives. On the torus of major radius $R$ take $Q$ curves
with longitude $t$, meridional angle $pt+2\pi j/Q$, and common minor
radius $r>0$. They are the parallel $(p,1)$ slopes representing
$T(pQ,Q)$. Their speed is at least $R-r$. Differentiation in the
cylindrical orthonormal frame bounds their acceleration by
$R+(1+2p+p^2)r$. Therefore their total curvatures are at most
$2\pi(R+(p+1)^2r)/(R-r)$, strictly below $4\pi$ whenever
$((p+1)^2+2)r<R$. Dilation to unit thickness preserves the curvature
integral. This gives examples at every pair of indices; optimal
representatives need not have these radius ratios.
