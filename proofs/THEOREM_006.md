# Theorem 006 — Torus-link bundles with noncircular cross-sections

Use total length divided by tube radius for ropelength. Put
$D(M)=[M(M-1)]^{3/4}$, $\delta=\sqrt3$, $h=3/10$, and $a=849/1000$.
There are full-twist links at all sufficiently large integer component
counts satisfying the asymptotic upper bound

$$
\limsup_{M\to\infty}\frac{\operatorname{Rop}(T(M,M))}{D(M)}
\le C_{\rm st}
=\sqrt{\frac{\delta}{2\pi}}\,
  \frac{2(\pi a^2+4ha)}{\left(\int_0^a k(y)\,dy\right)^{3/2}} .
$$

The meridian of a shell is a parallel curve to a short vertical segment.
At distance $y$ its two arcs have radius $y$ and its two straight sides
have length $2h$. With $\langle\cdot\rangle$ denoting angular average
on a circle, define $k(y)$ by

$$
1=y\left\langle \sqrt{k^{-2}-(2+y\cos t)^{-2}}\right\rangle
 +\frac h\pi\left(\sqrt{k^{-2}-(2-y)^{-2}}
                    +\sqrt{k^{-2}-(2+y)^{-2}}\right). \tag{1}
$$

The interval certificate gives $10.26485<C_{\rm st}<10.26817$.
One fixed smooth approximation already gives an all-integer upper bound
below $10.27$. Its physical strands are smooth at the positions of the
limiting arc-to-side junctions.

The companion obstruction proves a lower bound greater than $10.31$ for
regular circular-shell families in the geometry of Theorem 005, with
normalized major radius two and minor radii at most one. It allows
arbitrary shell populations, placements, phases and a continuous limiting
winding-speed profile in each bundle. Thus the change of meridional shape
improves on that whole class.
[Circular-shell obstruction and its hypotheses](CIRCULAR_SHELL_OBSTRUCTION.md)

## Fitting both bundles

In cylindrical coordinates $(\rho,u,z)$ take the sheet
$\rho=2,\ |z|\le h$. Its central circle is the radius-two circle in the
horizontal plane. Place the other sheet by the proper rigid motion
$(X,Y,Z)\mapsto(2+X,-Z,Y)$ of [Theorem 001](THEOREM_001.md).
Their squared separation is the minimum over $t,v\in[0,\pi]$ of

$$
(2\cos t-2-2\cos v)^2+
(2\sin t-h)_+^2+(2\sin v-h)_+^2. \tag{2}
$$

Indeed the two axial offsets can be chosen independently in $[-h,h]$.
Minimizing the corresponding two squared coordinate differences gives
the positive parts, and reflection replaces both sines by their absolute
values. The clearance certificate bounds (2) strictly above $(2a)^2$
on the entire parameter square. Thus the two closed distance-$a$ regions
have a positive gap. These are solid tori with stadium cross-sections.

## Smooth meridians and their winding

Fix a small $\epsilon>0$, then work in units in which the major radius
is 2. Replace the segment in the $(\rho-2,z)$ plane by the filled ellipse
with horizontal and vertical semiaxes $\epsilon$ and $h$. It is contained
within distance $\epsilon$ of the segment. Take $\epsilon<h$ sufficiently
small that the two distance-$(a+\epsilon)$ regions of the original sheets
are still separated. Each new shell is the outer parallel curve at
distance $y\in[0,a]$ from the ellipse, revolved about the axis.

Write $B(\theta)$ for the point on the ellipse with outward normal
$n(\theta)=(\cos\theta,\sin\theta)$ and $w(\theta)>0$ for its radius of
curvature. The meridional position is $B(\theta)+yn(\theta)$. The
cylindrical radius is $\rho_y(\theta)=2+B_1(\theta)+y\cos\theta$ and
the Euclidean metric in the exterior coordinates is

$$
dy^2+(w(\theta)+y)^2 d\theta^2+\rho_y(\theta)^2du^2 .
$$

Indeed $B'(\theta)=w(\theta)n'(\theta)$. For each reference shell choose
a degree-one longitude lift $u=f_y(\theta)+\phi$, with $f_y(0)=0$ and

$$
f'_y(\theta)=(w(\theta)+y)
 \sqrt{k_\epsilon(y)^{-2}-\rho_y(\theta)^{-2}},\qquad
\int_0^{2\pi} f'_y\,d\theta=2\pi. \tag{3}
$$

The right side of the period integral is strictly decreasing as a function
of $k_\epsilon$ and tends to infinity as $k_\epsilon\downarrow0$. At
$k_\epsilon=\min\rho_y$ its value is at most
$(P_\epsilon+2\pi y)/\min\rho_y$, where $P_\epsilon$ is the ellipse
perimeter. Since $P_\epsilon\le4h+2\pi\epsilon$ by inclusion in the
parallel body of the segment, and
$2h/\pi+\epsilon+a<2-\epsilon-a$ for all sufficiently small $\epsilon$,
this value is strictly below $2\pi$. Thus there is a unique positive
solution below $\min\rho_y$. It is bounded away from zero uniformly for
small $\epsilon$, since $P_\epsilon\ge4h$ and
$1/k_\epsilon^2\le(2\pi/(P_\epsilon+2\pi y))^2+1/(\min\rho_y)^2$.
The period equation gives smooth dependence on $y$ for fixed $\epsilon$.

On the reference shell the phase gradient has norm $1/k_\epsilon$ when
the profile is extended constantly along the meridional normals. The
component speed in the parameter $\theta$ is
$(w+y)\rho_y/k_\epsilon$. In particular its length $\ell_\epsilon(y)$
satisfies

$$
k_\epsilon(y)\ell_\epsilon(y)=\oint\rho_y\,ds
=2(P_\epsilon+2\pi y). \tag{4}
$$

The last equality uses central symmetry of the parallel curve about
$(\rho,z)=(2,0)$, which cancels the signed radial offsets in the integral.

## From smooth meridians to thick finite links

Dilate physical lengths by an integer $S\to\infty$. For
$b=\lfloor\sqrt S\rfloor$ use physical shell offsets
$r_i=\delta i+(2-\delta)\lceil i/b\rceil$ up to $aS$. Omit blocks
whose first offset is below $\sqrt S$. On a retained block with first
offset $r_j$, put $y_j=r_j/S$. Use profile $f_{y_j}$ for **every** shell
in that block. Let $m_\epsilon=\min(\min_\theta w,\,2-\epsilon-a)>0$.
Define

$$
\lambda_S=1-\frac{\delta b+2}{S m_\epsilon},\qquad
N_j=\lfloor\pi\lambda_S S k_\epsilon(y_j)\rfloor .
$$

For fixed $\epsilon$ and all sufficiently large $S$, $\lambda_S>0$ and
each $N_j\ge2$. Space the phases uniformly and offset alternate shells
by $\pi/N_j$. Include the core circle and one ordinary strand of physical
minor radius two about it. The latter is given by the standard circular
meridian with longitude equal to meridional angle.

**Separation.** Along a hypothetical straight chord of length below two
within one block the physical distance to the revolved elliptical body
is 1-Lipschitz. In the exterior it equals $S y$, as minimization over
longitude selects the same longitude. The chord stays in the exterior,
away from the cylindrical axis, and $|y-y_j|\le(\delta b+2)/S$.
Both metric factors $w+y$ and $\rho_y$ are at least $\lambda_S$ times
their reference values. For the lifted phase $\Phi=u-f_{y_j}(\theta)$
this bounds $|\nabla\Phi|$ by $1/(\lambda_S S k_\epsilon(y_j))$ in
physical units. Its gradient is orthogonal to the unit gradient of
$S y$. The map to $(S y,\lambda_S S k_\epsilon(y_j)\Phi)$ therefore
has derivative norm at most one along this chord. On the same shell the
circular phase separation is at least $2\pi/N_j$. On neighboring
shells it is at least $\pi/N_j$ and the radial separation is $\sqrt3$.
In either case the chord has length at least two. More distant shells
and distinct blocks have offset difference at least two. The central
pair lies inside the elliptical body for large $S$ and has mutual
distance two. Between bundles the positive normalized gap scales by $S$.

**Individual reach.** For fixed $\epsilon$, the compact smooth family
of retained profiles and meridians has positive lower bounds on
$f'_{y_j}$ and $\rho_y$, and finite upper bounds on the first two
derivatives of the normalized strand coordinates. Thus physical speed
is at least $c_\epsilon S$ and acceleration is at most $A_\epsilon S$.
Curvature is $O_\epsilon(S^{-1})$. A chord shorter than two forces
circular longitude difference $O_\epsilon(S^{-1})$ by the positive
cylindrical radius bound. The inverse longitude map then gives a short
parameter increment $|d|=O_\epsilon(S^{-1})$. Perpendicularity to the
initial tangent would require $|d|\ge2c_\epsilon/A_\epsilon$ by Taylor's
formula. This excludes short doubly critical chords. The ordinary
radius-two strand and core satisfy the corresponding estimates of
[Theorem 005](THEOREM_005.md). The full union has tube radius one.

**Link type.** First interpolate each longitude lift to $\theta$.
The phase differences keep strands disjoint on a given shell, and
different shells remain nested. Next take the Minkowski interpolation
of the elliptical body with its inscribed disk of radius $\epsilon$.
In normal angle coordinates the boundary point becomes
$(1-t)B(\theta)+t\epsilon n(\theta)$. Every intermediate offset shell
has positive curvature radius and lies in the original envelope. The
core and the radius-two strand remain inside the scaled inscribed disk.
This isotopy ends at the ordinary doubled full twist with concentric
circular meridians. It yields $T(M_S,M_S)$ up to mirror by the framed
configuration-space argument of Theorem 001.

## Leading coefficient and stadium limit

In normalized offset the shell density is $S/\delta$ to leading order:
$r_i=\delta i+O(\sqrt S)$ uniformly, and the first offset of a block
is within $O(\sqrt S)$ of each offset in it. The omitted indices number
$O(\sqrt S)$. For fixed $\epsilon$, uniform continuity and (3)–(4)
give the limiting populations and lengths of the doubled construction

$$
\frac{M_S}{S^2}\to\frac{2\pi}{\delta}\int_0^a k_\epsilon\,dy,\qquad
\frac{L_S}{S^3}\to\frac{2\pi}{\delta}\int_0^a
                k_\epsilon\ell_\epsilon\,dy .
$$

The length error from using the first-shell profile at another offset
is $o(S)$ per component by the smooth dependence of the metric factors.
Both limits include the two bundles. Since $M_S\sim c S^2$ with $c>0$,
choosing the first sufficiently large index with $M_S\ge M$ gives
$M_S/M\to1$. Deletion retaining a core and its adjacent strand preserves
the thickness and the full twist on the surviving $M$ strands. Thus for
every fixed sufficiently small $\epsilon$ the all-integer limsup is at
most $\sqrt{\delta/(2\pi)}\,2(P_\epsilon a+\pi a^2)/
(\int_0^a k_\epsilon\,dy)^{3/2}$.

Finally the support function of the ellipse is
$H_\epsilon=\sqrt{\epsilon^2\cos^2\theta+h^2\sin^2\theta}$. It converges
uniformly to $h|\sin\theta|$. Since $w=H_\epsilon+H_\epsilon''$,
integration by parts gives weak convergence of the positive measures
$w\,d\theta$ to $2h(\delta_0+\delta_\pi)$ on the circle. The masses
therefore converge to $4h$; convergence against continuous functions
follows by uniform approximation by smooth functions. Also
$|B_1|\le\epsilon$. The roots in (3) stay in a common compact interval
bounded away from zero. Also $k_\epsilon(y)\le y+P_\epsilon/(2\pi)$
by (3), giving a uniform positive gap below $\min\rho_y$ by the strict
perimeter inequality above. Passing to the limit in (3) at each fixed $y$ gives (1),
including both atoms. Its unique root gives $k_\epsilon(y)\to k(y)$.
Bounded convergence in the outer integral proves the stated coefficient.
The order of limits is first $S\to\infty$ at fixed smoothing, then
$\epsilon\downarrow0$.

## Certificates and a fixed smooth choice

The clearance checker subdivides the two angles in (2) into closed
dyadic boxes. On each box it evaluates the full expression with interval
sines, cosines and positive parts. Only accepted leaves enter the global
minimum. All 6205 leaves clear the threshold; the squared sheet distance
is greater than $2.883222$, while $(2a)^2=2.883204$.

For the integral let $H=2h/\pi$, $m=y+H$, $s=m/k$ and
$p(t)=\sqrt{s^2-(m/(2+y\cos t))^2}$. Equation (1) becomes
$[y\langle p\rangle+H(p(0)+p(\pi))/2]/m=1$. At a dyadic trial
the checker verifies a positive radicand on the entire radial cell.
For fixed $y$ the integrand decreases on $[0,\pi]$, so the two endpoint
sums bracket the angular mean. The normalized left side has derivative
at least one in $s$ between the trial and the true root. An interval
bound $e$ on the absolute residual therefore gives a scale interval
$[s_{\rm trial}-e,s_{\rm trial}+e]$ on the entire radial cell.
Integrating $m=y+H$ exactly on that cell encloses the integral of $k$.
With 4096 radial and 512 angular cells this gives
$0.4830833<\int_0^a k<0.4831873$ and the stated coefficient interval.
[Verifier](../experiments/certify_stadium.py) ·
[Exact rational endpoints](../results/stadium_006.json).

For an explicit smooth meridian choose $\epsilon=10^{-8}$. The
certified squared clearance exceeds $(2a+2\epsilon)^2$. Here is a
bound on the effect of smoothing at this particular $\epsilon$. Write
$\nu=1/k(y)$, $G(\rho)=\sqrt{\nu^2-\rho^{-2}}$.
The perimeter bounds and the preceding root estimates give
$0.95<\nu<6$, $\rho\ge2-a-\epsilon>1.15$, $G>1/3$, and $|G'|<3$.
Evaluate the smoothed period divided by $2\pi$ at this same $\nu$.
Dropping $B_1$ from $\rho_y$ changes the period by at most
$3\epsilon(y+P_\epsilon/(2\pi))$. On each half of the ellipse the
integral of $|\cos\theta|\,w\,d\theta$ is $2h$, the total vertical
displacement on that half. Replacing $\cos\theta$ in the $w$ term by
its sign therefore costs at most $3y(P_\epsilon-4h)/(2\pi)$.
The excess perimeter mass costs at most $6(P_\epsilon-4h)/(2\pi)$.
Since $0\le P_\epsilon-4h\le2\pi\epsilon$, the combined period error
is below $12\epsilon$.

In the variable $\nu$, the smoothed period divided by $2\pi$ has
derivative at least $y+P_\epsilon/(2\pi)\ge 2h/\pi>0.19$. Hence
$|1/k_\epsilon-1/k|<64\epsilon$. Both spacings are below $1.05$,
so $|\int k_\epsilon-\int k|<61\epsilon$. In (4) the relative
numerator increase is at most $3\epsilon$. Using $\int k>0.48$ gives

$$
C_\epsilon\le C_{\rm st}(1+3\epsilon)(1-128\epsilon)^{-3/2}
<10.26820.
$$

This fixes the meridian before the shell-count limit. The result does
not specify the first finite component count at which it improves on
the circular class.

This construction builds on the doubled toroidal arrangement of Klotz
and the one-shell winding law discussed in Theorem 005. Klotz's planar
curves for small component counts change the individual centerlines.
Here the stadium describes the cross-section of an entire bundle, in
which many strands wind on parallel surfaces. The circle-packing result
used for the obstruction is classical. Priority for the resulting pair
of bounds is unassessed.
[Klotz, §IV.1](https://arxiv.org/html/2603.02416v2#S4.SS1) ·
[Atkinson, Santangelo and Grason, §V.B](https://arxiv.org/pdf/1902.06325#page=24) ·
[Earlier winding construction](THEOREM_005.md).
