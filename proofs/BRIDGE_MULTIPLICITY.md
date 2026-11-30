# Bridge-height multiplicity law

This note proves the packing law for a physically checkable bridge class.

## Theorem

Let \(K,J_1,\ldots,J_s\) be regular \(C^1\) embedded closed curves whose union has
reach at least one.  Thus distinct components are at distance at least two.
Orient \(K\), put

\[
 m_i=\operatorname{lk}(K,J_i),\qquad
 n=\sum_i |m_i|,
\]

and let \(P_n\) denote the least perimeter of a planar convex body containing
\(n\) pairwise interior-disjoint unit disks.  Assume \(n\ge1\).

Assume there is a unit vector \(v\) such that the linear height
\(z(x)=v\cdot x\) has a unique minimum and maximum on \(K\), and \(K\) is the
union of two arcs \(A,B\) joining the minimum to the maximum on which \(z\) is
strictly monotone.  Parameterize both arcs by height, so

\[
 A,B:[z_-,z_+]\longrightarrow\mathbb R^3,\qquad
 v\cdot A(t)=v\cdot B(t)=t,
\]

with \(A(z_-)=B(z_-)\) and \(A(z_+)=B(z_+)\).  For a regular \(C^1\)
embedded curve, the normalized horizontal chord field used below has
nonzero one-sided limits at the tips automatically: the two outgoing
(respectively incoming) unit tangents there are opposite.

Then

\[
                     \boxed{L(K)\ge 2\pi+P_n.}\tag{1}
\]

The proof is by polygonal bridge disks, not by a total-curvature estimate.

## 1. Fine polygonal bridge disks

Write \(A_i=A(t_i)\), \(B_i=B(t_i)\) for a fine partition

\[
 z_-=t_0<t_1<\cdots<t_N=z_+,
\]

and put \(w_i=B_i-A_i\).  The normalized chord field extends continuously to
the closed interval by regularity at the two tips.  Uniform continuity therefore
gives, for all sufficiently fine partitions,

\[
 w_i\cdot w_{i+1}>0\qquad (1\le i\le N-2).\tag{2}
\]

The first and last chords vanish, and no positivity statement is needed
there.  Replace each monotone arc by its inscribed polygonal chain.  The
resulting polygon \(K_N\) is the boundary formed by the \(A_i\)-chain and the
reverse \(B_i\)-chain.  Uniform convergence of these boundary
parametrizations and convergence of inscribed lengths give

\[
 d_H(K_N,K)<\varepsilon_N,\qquad
 |L(K_N)-L(K)|\le\varepsilon_N,\qquad
 \varepsilon_N\downarrow0.\tag{3}
\]

For sufficiently fine mesh it is embedded, with the two chains meeting only
at their common endpoints.  Uniform convergence and reach of the whole link
give a homotopy in the complement of every \(J_i\), so all linking numbers
are preserved.  Consequently

\[
 d(K_N,J_i)\ge2-\varepsilon_N.\tag{4}
\]

For every strip \([t_i,t_{i+1}]\), triangulate the quadrilateral

\[
 A_i,A_{i+1},B_{i+1},B_i
\]

by the diagonal \(A_iB_{i+1}\).  Denote the two triangles by

\[
 \Delta_i^+=[A_i,A_{i+1},B_{i+1}],\qquad
 \Delta_i^-=[A_i,B_{i+1},B_i].
\]

Let \(D_N\) be the union of all these triangles.  The two tip triangles
degenerate and are omitted.  No interior strip triangle is collinear: two
distinct endpoints lie in one horizontal plane, while the third endpoint
lies in the neighboring height plane.

### Embeddedness from horizontal sections

Fix \(t=(1-\theta)t_i+\theta t_{i+1}\), \(0<\theta<1\), and intersect the
two triangles in the strip with the horizontal plane \(z=t\).  Their three
relevant points have horizontal coordinates

\[
\begin{aligned}
 a(\theta)&=(1-\theta)A_i+\theta A_{i+1},\\
 b(\theta)&=(1-\theta)B_i+\theta B_{i+1},\\
 d(\theta)&=(1-\theta)A_i+\theta B_{i+1}.
\end{aligned}
\]

The cross-section is the broken segment \(a(\theta)-d(\theta)-b(\theta)\),
and

\[
 d(\theta)-a(\theta)=\theta w_{i+1},\qquad
 b(\theta)-d(\theta)=(1-\theta)w_i.\tag{5}
\]

By (2), its two nonzero pieces cannot overlap or retrace: they meet only at
\(d(\theta)\).  At the two tip strips one piece degenerates, which is also
embedded.  Thus every horizontal section of \(D_N\) is an embedded broken
interval.  Different heights are disjoint, so \(D_N\) is an embedded
topological disk with boundary \(K_N\), and its interior misses \(K_N\).

### CAT(0) metric

Give \(D_N\) the intrinsic path metric of its Euclidean triangles.  All
vertices \(A_i,B_i\) lie on the boundary; the interior edges are the strip
diagonals and the rungs, and their dual gluing graph is a tree.  The standard
polyhedral link test now gives a CAT(0) disk:

* points in the interior of a triangle are Euclidean;
* points in the interior of an internal edge have total angle \(2\pi\);
* a boundary vertex has an interval as its link, hence no short link loop;
* there are no interior vertices, so there is no positive interior cone
  curvature.

This is the successive convex-edge gluing situation covered by Reshetnyak's
gluing theorem, and the boundary majorization used below is his companion
theorem; see Stadler, Theorems 7--8
([source](https://ems.press/content/serial-article-files/32588), pp. 3526--3527).
Equivalently, successively unfold the convex metric triangles across the
tree of interior edges.  There is no holonomy, and the simply connected
triangle disk is locally CAT(0); Cartan--Hadamard gives global CAT(0).

This is the reason for using the bridge triangulation rather than merely
asserting that the ruled surface is embedded.

## 2. Multiplicity points in the CAT(0) disk

Fix \(i\) with \(m_i\ne0\), and write \(q_i=|m_i|\).  Since \(K_N\) bounds
the embedded disk \(D_N\), it is an unknot.  Take the \(q_i\)-fold cyclic
cover branched over \(K_N\).  The preimage of \(J_i\) has \(q_i\) components,
each mapping homeomorphically to \(J_i\) and linking the branch circle once,
with the common sign determined by \(m_i\).  The interior of \(D_N\) lifts
because it is simply connected and misses \(K_N\); each lifted disk spans the
branch circle once.  Hence every lifted copy of \(J_i\) meets the lifted disk.

Fix one lifted disk and choose an intersection on it for each lifted
copy of \(J_i\). The interior of this disk maps homeomorphically onto
the interior of \(D_N\), so distinct selected points have distinct images.
Across all \(i\),
this gives \(n\) selected points \(p_1,\ldots,p_n\) on \(D_N\).

Their intrinsic distance from the boundary is at least \(2-\varepsilon_N\):
otherwise a disk path of shorter length would map to a physical path from
\(J_i\) to \(K_N\) shorter than their Euclidean separation (4).

Points selected on different link components are already at physical distance
at least two.  Consider two selected points from different lifted copies of
the same \(J_i\).  Suppose a path in \(D_N\) between them had intrinsic length
less than \(2-\varepsilon_N\).  Every point of its physical image is within
less than \(1-\varepsilon_N/2\) of \(J_i\), using the nearer endpoint.  The
nearest-point projection to \(J_i\) is therefore defined, and the resulting
homotopy stays away from \(K_N\), because

\[
 d(J_i,K_N)\ge2-\varepsilon_N,\qquad
 1-\varepsilon_N/2<2-\varepsilon_N.\tag{6}
\]

The path and its nearest-point homotopy lift to the branched cover.  It would
connect two different lifted components of \(J_i\), contradicting the choice
of the points.  Therefore

\[
 d_{D_N}(p_r,p_s)\ge2-\varepsilon_N\quad(r\ne s),
 \qquad
 d_{D_N}(p_r,\partial D_N)\ge2-\varepsilon_N. \tag{7}
\]

The strict inequalities used for the nearest-point projection can be obtained
by first using \(2-\varepsilon_N-\eta\) and then letting \(\eta\downarrow0\).

## 3. Majorization and the perimeter law

Apply Reshetnyak majorization to the rectifiable boundary curve \(K_N\) in
the CAT(0) disk \(D_N\).  It gives a convex planar domain \(\Omega_N\) and a
1-Lipschitz map

\[
 h_N:\overline{\Omega_N}\longrightarrow D_N
\]

whose boundary maps once around \(K_N\) preserving arclength.  The map is
onto: if an interior point were omitted, the boundary loop would contract in
the punctured topological disk, which is impossible.

Choose a preimage \(c_r\in\Omega_N\) of each \(p_r\).  Since \(h_N\) is
1-Lipschitz, (7) implies

\[
 |c_r-c_s|\ge2-\varepsilon_N,\qquad
 d(c_r,\partial\Omega_N)\ge2-\varepsilon_N. \tag{8}
\]

Put \(\rho_N=1-\varepsilon_N/2\).  The points \(c_r\) are pairwise at least
\(2\rho_N\) apart and at least \(2\rho_N\) from the boundary.  If \(C_N\) is
their convex hull, then \(\Omega_N\) contains \(C_N+2\rho_N B\), where \(B\)
is the planar unit disk.  Scaling the parallel-body formula gives

\[
\begin{aligned}
 L(K_N)=\operatorname{per}(\Omega_N)
 &\ge\operatorname{per}(C_N+2\rho_NB)\\
 &=\rho_N\operatorname{per}(C_N/\rho_N+2B)\\
 &\ge\rho_N(2\pi+P_n).
\end{aligned}\tag{9}
\]

The last inequality is precisely the definition of \(P_n\): the scaled
centers contain \(n\) disjoint unit disks, and
\(\operatorname{per}(C+B)\ge P_n\), while
\(\operatorname{per}(C+2B)=\operatorname{per}(C+B)+2\pi\).

Let \(N\to\infty\) in (3) and (9).  Since \(\rho_N\to1\), this proves (1).

## 4. Convex-shadow corollary

If a linear projection of \(K\) is one-to-one onto a convex Jordan curve,
choose an in-plane height direction avoiding the countable set of normals to
flat boundary segments.  Every intermediate height then cuts the convex
boundary twice, and the two resulting branches are strictly monotone after
this generic choice of direction.  Thus the bridge theorem applies to every
regular convex-shadow component.

## 5. Physical example with unbounded total curvature

For \(A>0\) and integer \(m\ge1\), consider

\[
 K_m(t)=(\cos t,\sin t,A\sin(mt)),\qquad 0\le t\le2\pi.
 \tag{10}
\]

The \(xy\)-projection is the unit circle, so \(K_m\) is a simple closed
curve.  The linear height \(x\) has exactly two strictly monotone arcs:
\(x=\cos t\) decreases on \(0<t<\pi\) and increases on
\(\pi<t<2\pi\).  Thus the bridge-height hypothesis is present even though
the vertical coordinate oscillates \(m\) times.

The total curvature is the length of the tangent indicatrix.  Sample it at
\(t_k=k\pi/m\), \(0\le k\le2m\).  Since

\[
 K_m'(t_k)=(-\sin t_k,\cos t_k,(-1)^kAm),
\]

the angle between consecutive sampled unit tangents is at least
\(2\arctan(Am)\): the dot product of the normalized tangents is at most
\((1-A^2m^2)/(1+A^2m^2)\), because the horizontal dot product is at most one
and the vertical components have opposite signs.  Each indicatrix arc
between consecutive samples has at least this spherical length.  Therefore

\[
 \operatorname{TC}(K_m)\ge 2m\cdot2\arctan(Am)
 =4m\arctan(Am)\longrightarrow\infty. \tag{11}
\]

Dilation can restore any desired positive tube radius without changing total
curvature.  Thus even a simple convex-shadow bridge can have unbounded total
curvature.

## Scope

The theorem supplies \(L(K)\ge2\pi+P_n\) for the stated physical bridge
class.  It does not assert that every unknot has a suitable linear height,
that every nonplanar spanning disk is CAT(0), or that the same multiplicity
law holds for arbitrary embeddings without an additional disk or projection
hypothesis.
