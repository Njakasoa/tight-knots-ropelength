# Shape of an asymptotically shortest linked component

Let $L_i$ be the length of one component of a unit-thickness link and
$n_i$ its total absolute linking multiplicity. Suppose $n_i\to\infty$
and $L_i/\sqrt{n_i}\to\sqrt{8\pi\sqrt3}$. After rescaling to length
$2\pi$, centering at its arclength mean and applying rigid motions, the
component converges uniformly to a round unit circle. Its arclength
parametrization also converges strongly in $W^{1,2}$, so the tangents
converge in mean square. The other filaments may depend on $i$.

Let $s_i=L_i/(2\pi)$ and let $\gamma_i:[0,2\pi]\to\mathbb R^3$ be the
centered unit-speed loop after rescaling. Any subsequence has a uniformly
convergent further subsequence by compactness. Write $\gamma$ for its
limit, of Lipschitz constant at most one. In particular
$n_i/s_i^2\to\pi/(2\sqrt3)$.

## Applying the triangle estimate to an arbitrary filling

Let a fixed finite triangulated disk be mapped affinely on its faces
into space. Write $\eta$ for its polygonal boundary with a compatible
Lipschitz parametrization, $A$ for the sum of its spatial face areas,
$D$ for the sum of its face perimeters, and $k$ for the number of faces.
Scale it by $s_i$ and span the difference between the resulting boundary
and the actual component by a straight homotopy of the two parametrized
loops. The prism and translation argument of [Theorem 010](THEOREM_010.md)
uses only the oriented spanning-chain identity. Thus it gives
$$
 \frac{n_i}{s_i^2}\le \frac{A}{2\sqrt3}
  +\frac32(2\pi+L(\eta))\|\gamma_i-\eta\|_\infty
  +\frac{14D}{s_i}+\frac{43k}{s_i^2}.
$$
In particular the last two terms vanish at fixed filling, however the
different triangles meet in space.

Take the harmonic Poisson extension $H$ of the limiting boundary
$\gamma$ to the unit disk. For $0<r<1$ write $H_r(x)=H(rx)$.
Its boundary $\gamma_r$ converges uniformly to $\gamma$ as $r\uparrow1$.
Differentiating the circular convolution shows $|\gamma'_r|\le1$, hence
$L(\gamma_r)\le2\pi$. Approximate $H_r$ by triangular affine maps:
inscribe regular polygons in the parameter disk, triangulate them with
mesh tending to zero and uniformly bounded aspect ratios, and use the
values of $H_r$ at the vertices. Equivalently one can first fix an
inscribed polygon, uniformly subdivide any one of its triangulations,
then increase the number of polygon sides. For the latter two-step
limit the aspect-ratio bound need only hold for the fixed polygon.
Since $H_r$ is smooth on a neighborhood of the disk, on each fixed
polygon the interpolated derivatives converge uniformly facewise to
$DH_r$. The areas therefore converge to its parametrized area there.

For clarity, the length of the interpolated boundary on a fixed polygon
is bounded by that of $H_r$ along the polygon's own boundary. As the
number of polygon sides grows these latter lengths tend to
$L(\gamma_r)$ by smoothness. The boundary traces converge uniformly
using the piecewise linear interpolation of the polar parameter at the
polygon corners. Consequently one may choose finite fillings with
$\eta\to\gamma_r$ uniformly, $\limsup L(\eta)\le2\pi$, and area tending
to the parametrized area of $H_r$. First take $i\to\infty$ for each
fixed filling, then refine the filling and finally let $r\uparrow1$.
Area is at most Dirichlet energy, so the displayed estimate gives
$\pi\le E(H)$, with $E=\frac12\int|\nabla H|^2$.

## Equality in the Fourier energy estimate

Write $\gamma(t)=\sum_{j\ge1}(a_j\cos jt+b_j\sin jt)$; the centering
removes its constant term. Put $S_j=|a_j|^2+|b_j|^2$. Orthogonality of
the harmonic modes $r^j\cos jt,r^j\sin jt$ and Parseval's identity give
$$
 E(H)=\frac{\pi}{2}\sum_{j\ge1}jS_j
 \le\frac{\pi}{2}\sum_{j\ge1}j^2S_j
 =\frac12\int_0^{2\pi}|\gamma'|^2\,dt\le\pi.
$$
Equality holds throughout. All modes with $j\ge2$ vanish and
$|\gamma'|=1$ almost everywhere. Evaluating the squared speed of
$a_1\cos t+b_1\sin t$ shows $a_1,b_1$ are orthonormal. Thus the
limiting parametrized curve is a round unit circle. Weak convergence
of the derivatives follows from the uniform convergence and their
uniform $L^2$ bound. The limit has exactly the same $L^2$ norm as each
$\gamma_i'$, hence the derivative convergence is strong. Since every
subsequence has a further subsequence with this property, the distance
to the rigid-motion orbit of the standard circle tends to zero.

This describes the large-scale shape of the distinguished component.
Local curvature and the shapes of the other linked filaments are
unconstrained by this convergence statement.
