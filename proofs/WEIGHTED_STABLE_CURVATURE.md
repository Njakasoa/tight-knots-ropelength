# Curvature at a given depth in the stable disk

Let $Z$ be the smooth, immersed, intrinsically CAT(0) least-area disk
with regular analytic boundary used in [Theorem 016](THEOREM_016.md).
Write $u=|A|^2=-2K_G$, using the Hilbert–Schmidt norm of its second
fundamental form. At every interior point $p$ we have

$$
       d(p,\partial Z)|A|(p)\le20,\qquad
       d(p,\partial Z)\|S_p\|_{\rm op}\le10\sqrt2.                 \tag{1}
$$

The estimate works sheet by sheet in the intrinsic metric. The number
20 is a sufficient constant. The following argument replaces the
[earlier depth 200 estimate](STABLE_DISK_CURVATURE.md).

## A weighted curvature integral

In an interior polar ball of radius $R$, let $\ell(r)$ be the length of
its radius-$r$ circle and $E(r)=\int_{B(r)}u$. The radial Jacobi equation
gives $\ell'(r)=2\pi+E(r)/2$, so
$$
\ell(r)=2\pi r+\tfrac12\int_0^r(r-t)\,dE(t).
$$
There is no cut locus in this ball. Use $f(r)=(1-r/R)_+^2$ in the
stability inequality $\int f^2\,dE\le\int_0^R f'^2\ell\,dr$.
Here $\int_0^R rf'^2\,dr=1/3$ and
$\int_t^R(r-t)f'^2\,dr=f(t)^2/3$ by substitution.
Exchanging the integrals and subtracting the term on the right gives
$$
                         \int f^2\,dE\le4\pi/5.                    \tag{2}
$$

## The lower bound at a point of high curvature

By rescaling, a violation of (1) would give $|A|(p)=1$ and
$d(p,\partial Z)>20$. Maximize $(9-d(p,z))|A|(z)$ on $\overline B_p(9)$.
At a maximizer $z_0$, write $a=|A|(z_0)$ and $b=9-d(p,z_0)$.
Then $ab\ge9$, $a\ge1$, and the ball of radius $11/a$ about $z_0$
lies in the interior. On its concentric subball of radius $9/(5a)$,
maximality yields $|A|\le ab/(b-9/(5a))\le5a/4$.

Use $\Delta=\operatorname{div}\nabla$. Wherever $u>0$, the Gauss map
pulls the round metric back to $(-K_G)g$, since the two principal
curvatures are opposites. The pullback has curvature one. The conformal
curvature formula therefore gives $\Delta\log u=4K_G=-2u$.
This is also the Ricci identity for a Euclidean minimal immersion.
[Moroianu and Moroianu, §2](https://arxiv.org/abs/1206.1620).

For $\rho=d(z,z_0)$, polar comparison gives $\Delta\rho^2\ge4$.
It follows that $w=u\exp(25a^2\rho^2/32)$ is subharmonic on the
subball. Indeed $\Delta\log w\ge-2(25a^2/16)+4(25a^2/32)=0$
where $w>0$. At a zero the smooth nonnegative function $w$ attains
a minimum and has nonnegative Laplacian as well. For
$M(r)=\int_{\partial B(r)}w$, the polar Jacobian satisfies $j_r/j\ge1/r$.
The divergence theorem yields $M'(r)\ge M(r)/r$, and
$M(r)/r\to2\pi a^2$ at the center. Hence
$E'(r)\ge2\pi r a^2\exp(-25a^2r^2/32)$ throughout the subball.

Apply (2) at $z_0$ with $R=11/a$. Integrating even just through the
subball and writing $x=ar$ would require
$$
 \frac45\ \ge\ \int_0^{9/5}2x(1-x/11)^4e^{-25x^2/32}\,dx
 \ >\ \frac45 .
$$
For the strict inequality, replace $e^{-y}$ by its Taylor polynomial
through degree nine. The remainder is nonnegative for $y\ge0$ and the
polynomial integral is rational. This contradiction proves (1), including
the shape-operator bound since $\|S\|_{\rm op}=|A|/\sqrt2$.
[Exact integral check](../experiments/certify_weighted_repair.py).

## Consequences for the linked tubes

In the [signed collar argument](SIGNED_PLATEAU_COLLAR.md) take an
ordinary height $25<h<26$ avoiding the inradius. If the deep region
is empty, the same collar-only case applies. Otherwise the inverse
normal continuation only needs $\|S\|_{\rm op}<3/4$ at depths $>h-5$.
Equation (1) gives this at every depth $>20$. Thus the translation,
the $15L/4$ edge and wall error and the localized Voronoi estimate all
apply with the same constants. The collar area is at most $26L$ and
the overlap of the two area estimates is at most $5L$, giving
$$
 2\sqrt3\,n-A_{\min}(K)
 \le \left[26(2\sqrt3/\pi-1)+5+15\sqrt3/2\right]L<21L .
$$
The analytic approximation and area continuity in the signed collar
argument extend the inequality to unit-reach links of class $C^{1,1}$.
Moreover, an obstruction in [Theorem 017](THEOREM_017.md) requires
$\|S_z\|_{\rm op}>1$ and $d(z,\partial Z)>1$. On an analytic least
disk its depth must therefore belong to $(1,10\sqrt2)$.
