# A local criterion for counting linking multiplicity by separated disks

Let $K,J_1,\dots,J_s$ be distinct components of a link with tube radius
at least one. Orient them, put $m_i=\operatorname{Lk}(K,J_i)$, and let
$n=\sum_i |m_i|>0$. Write $P_n$ for the least perimeter of a planar
curve enclosing $n$ unit disks with disjoint interiors.

## Hypotheses on one spanning disk

Let $D$ be a compact planar Jordan disk with rectifiable boundary.
Let $F:D\longrightarrow\mathbb R^3$ be a continuous spanning map of
$K$ which takes $\partial D$ once around $K$ with its orientation.
Assume the following length comparisons:

* $\operatorname{Len}(\partial D)\le\operatorname{Len}(K)$.
* Every straight segment in $D$ has image length at most its planar
  length.

These are the comparisons furnished by a regular flat development of
a $2\pi$ cone. The criterion also applies to other disks satisfying the
same comparisons. Define
$T_{i,r}=\{z:\operatorname{dist}(z,J_i)\le r\}$ for $0<r<1$.

For a sequence $r\uparrow1$, require for every $i$ with $m_i\ne0$ that
$V_{i,r}=F^{-1}(T_{i,r})$ is a compact surface with boundary and that,
on **each connected component** $W$ of $V_{i,r}$, $F$ is a homeomorphism
onto a properly, locally flat embedded surface in $T_{i,r}$, with
$F^{-1}(\partial T_{i,r})\cap W=\partial W$. Give $W$ the orientation
from $D$. These assumptions permit intersections between images of
different components. Transverse intersections with the tube boundary
at regular radii give the surface-with-boundary condition in the
smooth case; embeddedness of each individual patch is a separate
hypothesis. The conditions concern only neighborhoods of the linked
components. In particular there is no requirement that $F$ be globally
one-to-one.

**Conclusion.** The disk $D$ contains $n$ centers over the curves $J_i$,
with distances at least two from one another and from $\partial D$.
Consequently
$$
 \operatorname{Len}(K)\ \ge\ 2\pi+P_n.
$$

## Proof

A connected oriented, properly locally flat embedded surface $A$ in a
solid torus $T$ represents either zero or a primitive class in
$H_2(T,\partial T;\mathbb Z)=\mathbb Z$. Indeed $A$ has a two-sided
collar. If it separates, its relative class is the boundary of one
side, with the rest of that side's boundary lying in $\partial T$.
Otherwise choose a tiny oriented transverse arc at an interior point
and join its endpoints by a path in the complement of $A$. The
resulting closed loop has algebraic intersection $\pm1$ with $A$,
which is impossible for a nonprimitive class. Pairing a meridional
disk with the oriented core identifies the group with $\mathbb Z$.

Fix $i$ and one admissible $r$. The sum of the relative integers
represented by $F(W)$ over the components of $V_{i,r}$ equals $m_i$
up to the common orientation convention. This follows by computing
intersection with the core: the intersection of the spanning chain
$F_*[D]$ with $J_i$ is its boundary's linking number, and excising the
part outside $T_{i,r}$ leaves exactly the relative chains $F_*[W]$.
Equivalently evaluate a Thom class of the oriented normal disk to
$J_i$ with support strictly inside $T_{i,r}$. The argument does not
require the core itself to be a regular value of the intersection.
Each nonzero summand is $\pm1$, so at least $|m_i|$ different
components carry a nonzero summand. Each meets $J_i$, since deleting
the core from $T_{i,r}$ leaves a space retracting onto $\partial T_{i,r}$.
Choose one preimage of a core point in each of $|m_i|$ such components.

Every chosen point $z$ has planar distance at least two from
$\partial D$. Otherwise the shortest segment to $\partial D$, which
lies in $D$, would map to a path of length less than two from $J_i$
to $K$. The open disk of radius two around $z$ is thus inside $D$.
If two selected points lie at distance $d<2r$, their straight segment
lies in $D$. When the points are over the same $J_i$, every point of
the image segment is within $d/2<r$ of $J_i$, by using the nearer
endpoint in the planar segment and the length comparison. The
segment would join two different components of $V_{i,r}$. When the
points are over different cores, the whole segment maps to a path
of length less than two between distinct link components, again
impossible.

We have obtained $n$ centers at mutual distances at least $2r$ for
each admissible radius. Compactness of $D^n$ supplies limiting
centers as $r\uparrow1$. They retain their distances from the boundary,
lie over the indicated cores by continuity, and are mutually at least
two apart. Write $H$ for their planar convex hull and $B$ for the
closed unit disk. The closed two-disks around the centers lie in $D$,
so $\operatorname{conv}(D)$ contains $H+2B$. The perimeter of the
convex hull of a rectifiable Jordan curve is at most its length.
The parallel-body perimeter formula now gives
$$
 \operatorname{Len}(K)\ \ge\ \operatorname{Per}(H+2B)
 =\operatorname{Per}(H+B)+2\pi\ \ge\ P_n+2\pi .
$$
It also holds for a point or segment $H$ by the circle or stadium
formula. This proves the assertion.

## A boundary test for immersed patches

There is a second way to verify the only required local homology bound.
Use the same compact oriented preimage surfaces, with
$F(\partial W)\subset\partial T_{i,r}$. Suppose a given $W$ is a disk
and its boundary maps homeomorphically to a simple closed curve on the
tube torus. Its longitude coefficient vanishes, since the boundary
bounds the chain $F_*[W]$ in the solid torus. A simple closed curve
on a torus is either contractible or has primitive slope. Its meridian
coefficient here is therefore $0$ or $\pm1$. The boundary homomorphism
identifies $H_2(T,\partial T)$ with the meridional subgroup of
$H_1(\partial T)$, so the surface has relative class $0$ or $\pm1$
even if its interior has self-intersections. Each patch may satisfy
either this boundary test or the embedded-surface criterion above.
For a patch with several boundary circles the same homomorphism
computes the class from the sum of their oriented meridian coefficients.
Simplicity of each boundary circle alone would not bound that sum.

## Consequence and scope

For $T(pQ,Q)$ every pair has linking number $p$ in consistent
orientations. A qualifying component therefore has length at least
$2\pi+P_{p(Q-1)}$. If every component of an embedding qualifies, its
total length is at least $Q(2\pi+P_{p(Q-1)})$ at unit tube radius.
A topological identification as $T(pQ,Q)$ alone does not establish
the local embeddedness hypothesis for a flat spanning disk.

Cantarella, Kusner and Sullivan prove the unrestricted area bound
using flux and explicitly identify separated disks at linking
multiplicity greater than one as the missing step. Their existence
proof for a flat cone controls the cone angle and the apex position;
it does not certify the behavior of every preimage patch in the other
tubes. The criterion here identifies one situation where the needed
punctures can be chosen. [Cantarella–Kusner–Sullivan, §§3–4](https://arxiv.org/html/math/0103224#S4)
· [Klotz, §II](https://arxiv.org/html/2603.02416v2#S2).
