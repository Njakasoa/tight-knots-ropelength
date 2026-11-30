# Plateau area and quantitative circle stability for a linked component

Let a finite link in Euclidean three-space have reach at least one. Fix a
component \(K\) of length \(L\) and multiplicity
\(n=\sum_{J\ne K}|\operatorname{lk}(K,J)|\ge1\). Write \(A_{\min}(K)\)
for the least parametrized area of a disk spanning \(K\) once. This is
the Douglas–Radó disk problem, with area counted on the parameter disk
even when sheets intersect. Put

\[
 \kappa=\sqrt{8\pi\sqrt3},\qquad M=21(208^2+208)=912\,912,\qquad
 Q=2\sqrt3\,M .
\]

Then

\[
                     A_{\min}(K)\ge 2\sqrt3\,n-Q L.             \tag{1}
\]

For the shape estimate, center \(K\) at its arclength mean, scale lengths
by \(2\pi/L\) and take its unit-speed parametrization
\(\gamma:\mathbb R/(2\pi\mathbb Z)\to\mathbb R^3\). Define

\[
 \delta=\min\left\{1,\;1-\frac{\kappa^2 n}{L^2}
                              +\frac{4\pi Q}{L}\right\}.
\]

This number is nonnegative. There is an orthonormal pair \(e_1,e_2\)
such that the same unit circle \(c(t)=e_1\cos t+e_2\sin t\) satisfies

\[
 \max\left\{\|\gamma-c\|_\infty,\;
 \left(\frac1{2\pi}\int_0^{2\pi}|\gamma'(t)-c'(t)|^2\,dt\right)^{1/2}
 \right\}\le 8\delta+5\sqrt{2\delta}.                          \tag{2}
\]

In particular, if \(L\le I_n+\eta\) for fixed \(\eta\ge0\), both errors
in (2) are \(O_\eta(n^{-1/4})\) as \(n\) tends to infinity. The length
of every other filament is free.

## An intrinsic packing inequality away from the boundary

Let \(Z\) be a compact smooth Riemannian disk whose intrinsic length
metric is CAT(0) and whose Gaussian curvature is nonpositive in the
interior. Write \(d(p)\) for intrinsic distance to its boundary.
Suppose \(m\) prescribed points have pairwise intrinsic distances at
least two and satisfy \(d(p)>14\). We claim that

\[
                         |Z|\ge 2\sqrt3\,m.                     \tag{3}
\]

The assertion for \(m=0\) is immediate. Otherwise extend the prescribed
points to a maximal two-separated set \(P\) in the compact set
\(\{d\ge10\}\). Such an extension is finite by total boundedness. Every
point of \(\{d\ge10\}\) is within two of a site. Call a site deep if
\(d(p)>14\), and write \(D\) and \(S\) for the numbers of deep and
remaining sites. Thus \(D\ge m\).

### A tangent polygon inside each deep cell

Let \(V_p\) be the closed intrinsic Voronoi cell of \(p\) with respect
to \(P\), and fix a deep \(p\). The closed intrinsic ball of radius
three about \(p\) lies in \(\{d\ge10\}\). Every unit initial direction
at \(p\) extends to a radial geodesic at least that far. These polar
coordinates are nonsingular and injective there. Indeed in the smooth
interior \(K_G\le0\) rules out conjugate points, and in a CAT(0) space
a local geodesic is a geodesic and joining geodesics are unique.
Every radial segment starts in the strict cell of \(p\). A point at
radius \(r\) with \(2<r\le3\) is closer to another site by saturation.
Consequently the first tie on every ray occurs by radius two. If its
position is \(x\), any tied site \(q\) satisfies \(d_Z(p,q)\le4\).
All the joining geodesics under consideration stay in the smooth
interior.

Say that \(q\) is a neighbor of \(p\) if some point at distance at most
two from \(p\) has exactly \(p,q\) as its nearest sites. Except for
finitely many directions, the first tie has this form. To check this,
fix three sites tied for nearest at a point of \(\overline B_2(p)\),
including \(p\). The three distance functions are smooth nearby,
since their joining segments are interior, unique and without conjugate
points. Their three gradients are distinct unit vectors in the same
tangent plane. Coinciding directions would put two sites on the same
geodesic at the same distance. Three distinct points of the unit
circle are noncollinear, so the two independent distance differences
have independent gradients. Hence a triple tie is isolated. For each
triple, its set of nearest ties in the closed ball is compact, and
there are finitely many triples. This also handles ties of four or
more sites. A double nearest tie is on a smooth local bisector arc
by the same gradient argument.

For every neighbor \(q\), let \(\log_p q\) denote the initial vector of
the geodesic to \(q\), with norm \(d_Z(p,q)\). In the Euclidean tangent
plane define

\[
 H_p=\bigcap_{q\ {\rm neighbor}}
       \{v:\ |v|\le|v-\log_p q|\}.
\]

It contains the unit disk because \(d_Z(p,q)\ge2\). Its radial extent
in every nonexceptional direction is at most the radius of the first
tie. In fact, at a first tie \(x=\exp_p v\) with neighbor \(q\), the
CAT(0) angle comparison gives

\[
       |v-\log_p q|\le d_Z(x,q)=d_Z(x,p)=|v|.
\]

Thus the ray has already met the boundary line of the half-plane for
\(q\), or passed it. Everything on this ray strictly before its first
tie belongs to the strict cell. In particular the interior of \(H_p\)
is mapped into the strict cell apart from at most finitely many rays.
The polygon lies in the closed disk of radius two. Otherwise, since
it is convex and contains the unit disk, an open set of nonexceptional
rays would extend beyond two. This verifies radial support before
taking its area.

In geodesic polar coordinates the area Jacobian is \(j(r,\theta)\)
with \(j(0,\theta)=0\), \(j_r(0,\theta)=1\) and \(j_{rr}=-K_Gj\).
Hence \(j(r,\theta)\ge r\). The images just obtained occupy at least
the Euclidean area of \(H_p\) in the strict cell of \(p\).

Write \(k_p\) for the number of neighbors. A bounded polygon containing
the unit disk and formed by \(k_p\) half-planes has area at least

\[
                         f(k_p)=k_p\tan(\pi/k_p).
\]

To see this move its supporting lines inward to tangency with the unit
disk, merging repeated directions. The resulting polygon is bounded.
If its successive gaps between outward normal angles are \(\theta_i\),
its area is \(\sum_i\tan(\theta_i/2)\), and \(\sum_i\theta_i=2\pi\).
Jensen's inequality gives the bound for the number of distinct sides,
which is at most \(k_p\). The function \(f\) is decreasing and convex
on \(x>2\), by differentiating \(x\tan(\pi/x)\). Boundedness ensures
\(k_p\ge3\).

### The degrees and the boundary sites

Form the simple graph on \(P\) with the neighbor pairs just used at
deep sites as edges. For each edge choose a point with exactly its two
endpoints as nearest sites, at distance at most two from them. Draw
the edge with the two geodesic segments from its endpoints to this
point. Each segment except its tie endpoint belongs to the strict cell
of its own site. Otherwise the triangle inequality would make another
site equally near at the tie point and give a second geodesic to it
that agrees with the first along the terminal subsegment. In the smooth
interior geodesic uniqueness for the initial-value problem, applied
backwards, would identify the two sites. Edges in different strict
cells cannot cross. Segments drawn from the same site do not meet again
after they separate, by uniqueness of joining geodesics. They cannot
overlap for positive length either, since on a common ray the earlier
tie point would have to lie in the strict interior of the longer
segment. These edges therefore embed the simple graph in the disk.

The planar graph bound gives \(\sum_{p\ {\rm deep}}k_p\le2|E|
\le6(D+S)\). Each remaining site contributes its own open unit ball
in its strict cell, by the two-separation of \(P\). This ball is
interior and has area at least \(\pi\) by the same polar comparison.
All the counted regions belong to distinct strict cells. Using the
supporting line of \(f\) at six yields

\[
\begin{aligned}
 |Z|&\ge\sum_{p\ {\rm deep}} f(k_p)+\pi S\\
    &\ge 2\sqrt3\,D+
        f'(6)\left(\sum_{p\ {\rm deep}}k_p-6D\right)+\pi S\\
    &\ge 2\sqrt3\,D+\left(2\sqrt3-\frac{\pi}{3}\right)S.
\end{aligned}
\]

The last line uses \(f'(6)=1/\sqrt3-2\pi/9<0\). Its last coefficient
is positive, proving (3). This argument needs no upper bound on the
number of sites added near the boundary.

## Least spanning area

First assume regular real-analytic centerlines. Take a Douglas–Radó
least-area disk spanning \(K\), with its intrinsic metric \(Z\).
In three dimensions this is a smooth compact immersed disk through
its analytic boundary, with \(K_G\le0\) and CAT(0) intrinsic metric.
Its intrinsic area is the parametrized spanning area. The normal
neighborhood and translation argument of Theorem 016 supplies \(m\)
points on this very parameter disk, at distance greater than 208 from
the boundary, with pairwise intrinsic separation at least two and
\(m\ge n-ML\). Its common translation changes neither the metric
nor the area. Applying (3) proves (1).
[Theorem 016, regularity and passage selection](THEOREM_016.md).

For a positive-reach link use periodic heat-kernel convolution followed
by the dilations of Theorem 016, giving analytic links of reach at
least one. Their component parametrizations \(x_i\) converge in \(C^1\)
to an arclength parametrization \(x\) on a common parameter circle.
They have the same linking numbers and \(L_i\to L\). To check area
continuity, consider the displacement on \(K\) given by
\(e_i(x(t))=x_i(t)-x(t)\). Its Euclidean Lipschitz constant tends to
zero. Indeed, for short circular parameter increments the chords of
\(x\) have a uniform positive lower bound times the increment, and
the derivative of the displacement tends uniformly to zero. For larger
increments the chords are bounded away from zero by compactness and
embeddedness. Extend each scalar coordinate of \(e_i\) to all of
\(\mathbb R^3\) with its Lipschitz constant, for example by the infimum
formula for a real Lipschitz extension. The resulting vector extension
has Lipschitz constant \(\varepsilon_i\to0\).

The ambient map \(x\mapsto x+e_i(x)\) has Lipschitz constant at most
\(1+\varepsilon_i\); for \(\varepsilon_i<1\) it has a Lipschitz inverse
with constant at most \((1-\varepsilon_i)^{-1}\), by contraction for
the inverse equation. Composing spanning disks in either direction gives

\[
 (1-\varepsilon_i)^2 A_{\min}(K)\le A_{\min}(K_i)
                  \le(1+\varepsilon_i)^2 A_{\min}(K).
\]

Taking the limit proves (1) for all components in the statement.

## Finite Fourier deficit and the tangent estimate

Let \(s=L/(2\pi)\). The harmonic extension of the centered, unit-speed
boundary \(\gamma\) to the unit disk fills \(K\) at scale \(1/s\).
Its Dirichlet energy \(E\) dominates its parametrized area, so (1)
implies \(E\ge (2\sqrt3\,n-Q L)/s^2\).
Expand \(\gamma=\sum_{j\ge1}(a_j\cos jt+b_j\sin jt)\) and set
\(S_j=|a_j|^2+|b_j|^2\). With brackets denoting circular average,
the harmonic modes and unit speed give

\[
 E=\frac{\pi}{2}\sum j S_j,\qquad
 1=\langle|\gamma'|^2\rangle=\frac12\sum j^2 S_j,\qquad
 0\le \Delta:=1-E/\pi\le\delta .
\]

The last upper bound follows by substituting \(s=L/(2\pi)\) and
\(\kappa^2=8\pi\sqrt3\). This proves the asserted nonnegativity of
\(\delta\) as well.

Write \(f=a_1\cos t+b_1\sin t\) and \(g=\gamma-f\). Since
\(\sum_{j\ge2}j(j-1)S_j=2\Delta\) and
\(\sum_{j\ge2}1/[j(j-1)]=1\), Cauchy–Schwarz and Parseval give

\[
 \|g\|_\infty\le\sqrt{2\Delta},\qquad
 \langle|g'|^2\rangle\le2\Delta,\qquad
 1-2\Delta\le\langle|f'|^2\rangle\le1 .
\]

Using \(|\gamma'|=1\) in the expansion of \(|f'+g'|^2\) gives
\(\langle|1-|f'|^2|\rangle\le2\Delta+2\sqrt{2\Delta}\).
The squared speed of \(f\) is its mean plus a second harmonic, whose
amplitude is at most twice this last bound by projection against a
shifted cosine. Its maximum and minimum are the eigenvalues of the
Gram matrix of the two-column matrix \(T=[a_1\ b_1]\). Both eigenvalues
differ from one by at most \(6\Delta+4\sqrt{2\Delta}\).
By singular value decomposition there is an orthonormal two-frame
\(U=[e_1\ e_2]\) with
\(\|T-U\|_{\rm op}\le6\Delta+4\sqrt{2\Delta}\), since
\(|\sigma-1|\le|\sigma^2-1|\) for \(\sigma\ge0\). This includes
rank-deficient \(T\) by completing the singular vectors.

Both \(f-c\) and \(f'-c'\) are bounded pointwise by this operator
norm. Adding the uniform bound for \(g\) and the root-mean-square bound
for \(g'\), respectively, proves (2), in fact with \(6\delta\) in
place of \(8\delta\). This uses the finite curve itself throughout.
[Earlier limiting Fourier estimate](THEOREM_011.md).

Finally \(I_n\le\kappa\sqrt n+4\pi\) by Theorem 016. For
\(L\le I_n+\eta\),

\[
 \delta\le\frac{8\pi+2\eta+4\pi Q}{L},
\]

using \(1-\kappa^2n/L^2\le2(L-\kappa\sqrt n)_+/L\).
The lower bound of Theorem 016 gives \(L\) of order \(\sqrt n\) as
\(n\to\infty\) under this hypothesis. Equation (2) gives the stated
rate. In the original coordinates it bounds the Hausdorff distance
to a circle of radius \(L/(2\pi)\) by \(O_\eta(n^{1/4})\).
