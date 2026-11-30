# An explicit interior curvature bound for the stable Plateau disk

Let $Z$ be the smooth intrinsic disk used in [Theorem 016](THEOREM_016.md).
Write $|A|$ for the Hilbert–Schmidt norm of its second fundamental form
and $u=|A|^2$. At intrinsic distance greater than 200 from the boundary,
$|A|<1$. Since the two principal curvatures are opposite, this yields
$\|S\|_{\rm op}=|A|/\sqrt2<3/4$. Distances and curvatures in this
lemma use the same physical coordinates as the unit link tube.

## Area and energy on an interior ball

The CAT(0) disk has unique minimizing geodesics. A ball of radius
$R<d(p,\partial Z)$ has regular geodesic polar coordinates away from
its center: every interior radial geodesic extends to that radius,
is minimizing (local geodesics in a CAT(0) space are geodesics), and
there are no conjugate points for $K_G\le0$. Let $B(r)$ denote its
concentric subball, $A(r)$ its area, $\ell(r)$ its circle length,
and $k(r)=\int_{B(r)} |K_G|$. The radial Jacobi equation gives
$A'=\ell$, $\ell'=2\pi+k$. In particular $A(r)\ge\pi r^2$.

Stability says $\int u f^2\le\int|\nabla f|^2$ for compactly supported
Lipschitz $f$. For a minimal surface $u=2|K_G|$. Using
$f=(1-r/R)_+$, the left side is $2\int_0^R f^2 k'(r)\,dr$.
Integrating by parts first against $k$ and then using $k=\ell'-2\pi$
gives $4A(R)/R^2-4\pi$. The right side is $A(R)/R^2$, so
$A(R)\le4\pi R^2/3$.

Next use a cutoff equal to one on $B(s)$, decreasing linearly in
$\log r$ to zero at $R=e^5s$. Provided this ball stays in the
interior, stability and the area estimates give

$$
 \int_{B(s)}u
 \le {1\over25}\int_s^R{\ell(r)\over r^2}\,dr
 ={1\over25}\left[{A(R)\over R^2}-{A(s)\over s^2}
             +2\int_s^R {A(r)\over r^3}\,dr\right]
 \le {41\pi\over75}.                                           \tag{1}
$$

## A contradictory local energy lower bound

If $d(p,\partial Z)>200$ and $|A|(p)\ge1$, maximize
$(50-\operatorname{dist}(p,z))|A|(z)$ on the closed ball $B_p(50)$.
At a maximizer $z_0$ put $a=|A|(z_0)$ and
$\delta=50-\operatorname{dist}(p,z_0)$. Then $a\delta\ge50$,
$a\ge1$. Put $s=1/a$. On $B_{z_0}(s)$ the maximizing property
gives $|A|\le50a/49$ since $\delta-s\ge(49/50)\delta$.

Simons' identity in Euclidean three-space gives
$\Delta u=2|\nabla A|^2-2u^2$. For $\rho=\operatorname{dist}(z,z_0)$
the Jacobi equation and $K_G\le0$ give $\Delta\rho^2\ge4$. Thus

$$
 w=u+\tfrac12(50/49)^4a^4\rho^2
$$

is nonnegative and subharmonic on the ball. To see its mean lower
bound directly, let $M(t)=\int_{\partial B(t)}w$. The polar Jacobian
$j$ has $j'/j\ge 1/t$ by convexity. Differentiation and the divergence
theorem give $M'(t)\ge\int_{B(t)}\Delta w+M(t)/t\ge M(t)/t$.
Since $M(t)/t\to2\pi w(z_0)$, integration gives
$\int_{B(s)}w\ge\pi s^2 a^2$. Also

$$
 \int_{B(s)}\rho^2=s^2A(s)-2\int_0^s t A(t)\,dt
             \le (5/6)\pi s^4.
$$

Subtracting the quadratic term in $w$ yields
$\int_{B(s)}u\ge\pi[1-(5/12)(50/49)^4]>41\pi/75$.
But $50+e^5s<200$, so (1) applies at $z_0$. This contradiction proves
the asserted curvature bound.

The radius and comparison of rational coefficients are replayed by the
[constant checker](../experiments/certify_bounded_packing.py). For the
classical curvature estimate in terms of intrinsic distance, see
[Rosenberg, Souam and Toubiana, introduction](https://arxiv.org/pdf/0902.3572).
