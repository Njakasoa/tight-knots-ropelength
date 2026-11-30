# Underfilled stadium shells for full-twist torus links

Use the two stadium-shaped bundles, their Hopf placement and the parameters
$h=3/10$, $a=849/1000$ of [Theorem 006](THEOREM_006.md). This construction
allows a strand to turn faster at the inner side of its shell by leaving
some of the shell's transverse capacity unused.

At unit tube radius this gives the all-integer upper bound
$$
 \limsup_{M\to\infty}
 \frac{\operatorname{Rop}(T(M,M))}{[M(M-1)]^{3/4}} < 10.26463 .
$$
This is strictly below 10.26485, the lower endpoint for the earlier
saturated stadium construction with the same $h,a$.

## A sufficient angular constraint

At offset $0<y<a$, parameterize a stadium by meridional arclength $s$.
Its perimeter is $2\pi m$, where $m=y+2h/\pi$. Denote normalized arclength
average by $\langle\cdot\rangle_y$. For functions of the normal angle
$\theta$, this measure is

$$
 \mu_y=\frac{y}{m}\frac{d\theta}{2\pi}
       +\frac{h}{\pi m}(\delta_0+\delta_\pi).
$$

The two atoms describe the straight sides. The cylindrical radius is
$\rho=2+y\cos\theta$. A field may assign the sides different speeds from
the adjacent circular arcs. Take a nonnegative shell population parameter
$k(y)=m v(y)$ and a positive longitude derivative $du/ds=p/m$, with
$\langle p\rangle_y=1$. The conditions

$$
 v^2\big((m/\rho)^2+p^2\big)\le1,
 \qquad K=\int_0^a k\,dy>0
 \tag{1}
$$

give the following constructive bound, where $\delta=\sqrt3$:

$$
 \limsup_{M\to\infty}
 \frac{\operatorname{Rop}(T(M,M))}{[M(M-1)]^{3/4}}
 \le \sqrt{2\pi\delta}\,
 \frac{\displaystyle\int_0^a k\,
      \big\langle\sqrt{m^2+\rho^2p^2}\big\rangle_y\,dy}{K^{3/2}} .
 \tag{2}
$$

Here it suffices to prove (2) for finitely many radial and angular bins,
with a constant positive weight $w$ on each bin and on each side,
$p=w/\langle w\rangle_y$, and constant $v$ on each radial bin. Values at
bin boundaries without mass can be chosen on either side. On a smooth
meridian the phase $u-f(s)$ has squared gradient $\rho^{-2}+(df/ds)^2$
at its reference shell when extended constantly on the meridional normal
rays. Thus (1) bounds $k$ times this gradient by one. The length of
the strand is $2\pi\langle\sqrt{m^2+\rho^2p^2}\rangle_y$ in normalized
units.

## Recovery by smooth finite links

First multiply $k$ by $1-\tau$, where $0<\tau<1$, to obtain strict
slack. Omit zero-population bins, which contribute neither mass nor energy.
On every remaining bin $v>0$. Omit arbitrarily small open neighborhoods of radial bin boundaries
and the endpoints of $[0,a]$. Their contributions to both integrals
tend to zero. Within each retained radial interval, interpolate the
angular weight smoothly across angular bin boundaries in intervals of
width $\eta$. Near $0,\pi$ keep the assigned side value on a neighborhood
of the normal and interpolate to the adjacent arc values. Take even
periodic interpolations for the reflected witnesses used in the certificate.
The atomic contribution to the normalizer is unchanged and its change
on the arc is $O(\eta)$, uniformly on the retained intervals. The angular
speed stays positive. Before renormalization every interpolated value
lies between its two endpoint values. The uniform continuity of $\rho$
and the strict slack therefore preserve (1) for sufficiently small $\eta$.
The energy and mass tend to the original values, with the factor $1-\tau$
on the population.

For these smooth angular weights replace the core segment by the ellipse
of semiaxes $\epsilon,h$ as in Theorem 006. Write $b_\epsilon(\theta)$
for its radius of curvature, $ds_\epsilon=(b_\epsilon+y)d\theta$ and
$2\pi m_\epsilon=\oint ds_\epsilon$. Keep the scaled population field
$(1-\tau)k$ fixed in this step. Set the derivative on each reference
shell to

$$
 \frac{du}{ds_\epsilon}=\frac{w(\theta)}
          {(2\pi)^{-1}\oint w\,ds_\epsilon}.
$$

It integrates to one full longitude turn. The curvature measures
$b_\epsilon d\theta$ converge weakly to
$2h(\delta_0+\delta_\pi)$, and the new cylindrical radii differ
uniformly from $\rho$ by at most $\epsilon$. For fixed interpolations
the normalizer converges uniformly in $y$ on each retained interval:
its $y$-dependent term is exactly $y\int w\,d\theta/(2\pi)$.
The weights have a positive minimum. Thus the strict phase-gradient
bound persists on the smoothed ellipses for small $\epsilon$. Their
length integrals converge by weak convergence against continuous angular
functions and bounded convergence in $y$.

At fixed $\epsilon$, place shells at physical scale $S$ in blocks of
$\lfloor\sqrt S\rfloor$, using radial gaps $\sqrt3$ within a block and
two between blocks. Retain only complete blocks in the selected radial
intervals. Use the first shell's profile throughout its block and place
$\lfloor\pi\lambda_S S k\rfloor$ equally spaced phases on each shell,
staggered by half a step between neighbors. Here $\lambda_S\to1$ is
the metric comparison factor of Theorem 006. Along any chord shorter
than two, the normal-distance and scaled phase coordinates have orthogonal
gradients, each of norm at most one. This gives the required distances
on the same and neighboring shells. The positive bounds on the derivative
of the longitude and the smooth metric give curvature $O(1/S)$ and
exclude a short perpendicular self-chord by the argument of Theorem 006.
The two smoothed bundles retain the certified clearance there. The same
core pair and isotopy give unit tube radius and the full-twist link type.

The resulting counts and lengths have respective leading terms
$(2\pi/\delta)KS^2$ and $(4\pi^2/\delta)ES^3$, where $E$ is the integral
in the numerator of (2), using the smoothed fields. Deleting excess strands
at the first scale reaching $M$ retains the touching core pair. The counts
grow asymptotically quadratically, so this gives (2) through every integer
$M$. Take $S\to\infty$ first, then remove the ellipse smoothing, angular
interpolations, radial omissions and population slack. Only the existence
of a construction for each prescribed error is used in these limits.

## Interval witness

The checker divides the radial interval into 2,048 bins and the angular
half-circle into 512 bins, reflecting the weights evenly. Floating-point
proposals select positive integer weights, including the two separate
side weights. Once the weights are chosen, Arb encloses the capacity
on each entire radial and angular cell. In particular $m/\rho$ is
increasing in $y$, and
$$
 \frac{p}{w}=\frac{y+2h/\pi}{y\,\overline{w}_{\rm arc}
                   +(h/\pi)(w_++w_-)}
$$
is fractional-linear in $y$ and has a monotone or constant value on
each radial cell. A downward-rounded dyadic $v$ is used in both mass
and energy, so (1) holds. Integrating $m v$ on each radial bin gives
$K>0.48012619$. Bounding each positive energy term on subcells gives
$E<1.03515588$. The interval calculation in (2), using the unrounded
enclosures, gives the upper endpoint $10.264620545$ rounded outward.
[Verifier](../experiments/certify_stadium_recovery.py) ·
[Rational endpoints and weight digest](../results/stadium_recovery.json).
