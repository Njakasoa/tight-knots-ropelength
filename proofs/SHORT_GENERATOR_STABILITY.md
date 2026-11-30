# Flux excluded by the two ends of a cone generator

Let a finite link have reach at least one. For a measured component of
length $L$, let $n$ be the sum of its absolute linking numbers with the
other components and $I_n$ the infimum of $L$ at fixed $n$. Write
$T_n=2\pi+P_n$ for the planar minimum. For $n\ge142$ we have
$$
 I_n\ \ge\ \min\{T_n,\ 4\pi+2\sqrt{\pi(\pi(n+1)+B_n)}\}.              \tag{1}
$$
One may take $B_n=1/16$ throughout and $B_n=7/80$ at 142 and 143.
In fact the gain is additive to the deficit on the linked tube sheets.
This distinction makes the estimate useful at 143 in
[Theorem 026](THEOREM_026.md).

## Flux on a radial segment

Develop the visual cone from $q\in K$ as in [Theorem 021](THEOREM_021.md).
A generator ends at $x\in K$, with $r=|x-q|$. Its physical point $y$ at
radius $0\le\rho\le r$ equals $(1-\rho/r)q+(\rho/r)x$. For a point $p$ on any other
core, reach gives $|p-q|,|p-x|\ge2$. The squared-norm identity gives
$$
 |p-y|^2=(1-\rho/r)|p-q|^2+(\rho/r)|p-x|^2-\rho(r-\rho)
           \ge4-\rho(r-\rho).                                      \tag{2}
$$
Thus a point inside an open unit tube must have $\rho(r-\rho)>3$.
In particular every generator of length at most $\sqrt{12}$ misses all
such tubes. The threshold follows by maximizing $\rho(r-\rho)$ at $r/2$.

## A circle near the limiting offset

By analytic approximation at unit reach it suffices to establish (1) for
analytic links. If $L<T_n$, the [visibility criterion](THEOREM_014.md)
provides an apex of total visual angle $V\ge3\pi$. Use the continuous
sector angle $\theta$ from $0$ to $V$, the developed boundary
$X=r e^{i\theta}$ and its unit tangent $T$. Theorem 021 proves
$0\le\theta'\le1/2$ and $|T'|\le1$ in the original arclength.

Put $\delta=V-3\pi$, $a=\sqrt{n+1}$, and
$h=\delta-2|\sin(\delta/2)|$. At width $t<1$ close $Y_t=X+tiT$ by its
straight endpoint chord. Use the same definition at $t=1$ and call that
closed path $\Gamma$. Let $\ell$ and $A$ be its length and signed area.
The [collar identities](CONE_COLLAR_AREA.md) pass to the limit and give
$$
 \ell=L-4\pi-h,\qquad
 A=\pi a^2+E+(\delta-\sin\delta)/2,\qquad
 E=\lim_{t\uparrow1}\mathscr A_t-\pi n\ge0,
$$
where $\mathscr A_t$ is the area remaining outside the embedded collar.
Let $\mathcal T$ be the preimage of the open linked tubes and let
$Q=\int_{\mathcal T}(1-J)$ for the signed meridional Jacobian $J$.
The entire set $\mathcal T$ is in every remaining disk. Consequently
$E-Q$ is the limiting area of the remaining sheets outside the tubes.
Indeed $Y_1'=(1-k)T$ almost everywhere, with $k\le1$, so the limiting
length counts stationary portions with zero length. The signed area
converges by integration of the offset and chord parametrizations.
Set $D=\ell^2/(4\pi)-A\ge0$ and $B=(L-4\pi)^2/(4\pi)-\pi a^2$.
Since $\ell\ge2\pi a$ and $h\ge0$, expansion gives
$$
 B=D+E+(\delta-\sin\delta)/2+\ell h/(2\pi)+h^2/(4\pi)
 \ \ge\ D+E+(\delta-\sin\delta)/2+ah .                             \tag{3}
$$

Parametrize $\Gamma$ with constant speed on $[0,2\pi]$. Write $c_k$ for
its complex Fourier coefficients, $C=c_0$, $b=|c_1|$ and
$e=\sqrt{2D/\pi}$. Parseval applied to the derivative and the signed
area gives
$$
 \ell^2/(4\pi^2)=\sum k^2|c_k|^2,\qquad
 A/\pi=\sum k|c_k|^2,\qquad
 D/\pi=\sum(k^2-k)|c_k|^2 .
$$
Over $k\ne0,1$, the sum of $1/(k^2-k)$ is two by telescoping.
Cauchy–Schwarz gives uniform distance at most $e$ from
$C+c_1 e^{iu}$. Also $k^2\le2(k^2-k)$ for the omitted modes, so
$$
     a^2-D/\pi\le b^2\le a^2+B/\pi .
$$
For the lower bound use $\ell^2/(4\pi^2)\ge a^2+D/\pi$. Straight
interpolation to the comparison circle gives index one on $|z-C|<b-e$
and zero on $|z-C|>b+e$ when $b>e$. All boundary points $X$ lie in the
disk $|z-C|\le b+e+1$ since $|X-Y_1|=1$.

We prove the following joint estimate whenever $B\le0.86$: $B-Q>1/16$
for all $n\ge142$ and $B-Q>7/80$ for $n=142,143$. It suffices to treat
$B-Q\le0.09$. Since $E\ge Q$, (3) gives $e<0.24$, $b>11.9$, and
$\delta<0.6$. Indeed $h$ is nondecreasing and
$\sqrt{143}(0.6-2\sin(0.3))>0.09$ by the degree-five Taylor upper
bound for sine. Put $c=\cos(\delta/2)>0.95$. In the original
arclength parametrization
$$
 Y_1=e^{i\theta}\{r(1-\theta')+ir'\},\qquad
 |Y_1|^2=1+r^2(1-2\theta')\ge1.
$$
The bracket has positive real part at interior parameters, and its
argument goes from $\pi/2$ to $-\pi/2$. The net argument change along
$Y_1$ is $2\pi+\delta$. Its closing chord returns through angle
$-\delta$ at distance at least $c$ from zero. Thus $\Gamma$ has index
one on $|z|<c$. Comparing with the exterior index zero, and using the
point $Y_1(0)=i$ on $\Gamma$, gives
$$
 d=|C|>10,\qquad b-e-1\le d\le b+e-c,\qquad c-e\le b-d\le1+e.     \tag{4}
$$

## An area outside all the linked tubes

Take $z=\rho\eta$, $|\eta|=1$, with $\rho>1$. Suppose
$$
 |z-C|<b-e,\qquad |R\eta-C|>b+e+1,\qquad R=\rho+3/\rho.            \tag{5}
$$
The disk of radius $b+e+1$ about $C$ contains the origin and all the
endpoints $X$. Its intersection with this ray is an initial interval.
Thus **every** cone sheet above $z$ has generator length $r<R$.
Equation (2) puts each such sheet outside the open linked tubes.

The area of the set in (5) is at most $E-Q$. To see the multiplicity
explicitly, first take $t<1$. Outside the unit disk the chord and the
clockwise apex fan differ by a cycle of index zero. The index of the
chord-closed path at $z$ is therefore the sheet count on the remaining
parameter disk, away from the boundary image. The polar development
preserves orientation on each sheet. For any $z$ in (5) the limiting
path has index one and positive distance from $z$, so uniform convergence
gives the same index for all sufficiently large $t<1$. For a sequence
$t\uparrow1$, disregard the countable union of rectifiable boundary images.
The area formula and Fatou's lemma give at least the area of (5) in the
limit of the uncovered sheets. The signed flux $\pi n$ on the complementary
tube preimages has density at most one. Subtracting both $\pi n$ and
$Q$ from $\mathscr A_t$ leaves exactly the uncovered area. This proves the assertion
without imposing embeddedness on the offset at width one.

Write $s=b-d$ and $\mu=\eta\cdot(-C/d)$, viewing the plane as
$\mathbb R^2$. Condition (5) is $v<\mu<u$, where
$$
 u=(s-e)/\rho+((s-e)^2-\rho^2)/(2d\rho),\qquad
 v=(s+e+1)/R+((s+e+1)^2-R^2)/(2dR).
$$
Restrict to $1<\rho<3/2$. Here $7/2\le R\le4$, $u\le1$ since
$0<s-e\le1$, and $0<v<1$. For the last assertion use
$1.93<s+e+1<2.60$, $d>10$ and $v\ge1.93/4-4/20$.
The angular measure is at least $2[u-v]_+$, since
$1/\sqrt{1-\mu^2}\ge1$ and both angular branches count.
With $w=\rho^2/(3+\rho^2)\le3/7$, the integrand before its positive part is
$$
 \rho(u-v)=s-e-(s+e+1)w+
        \{3+(s-e)^2-(s+e+1)^2w\}/(2d).
$$
Its derivative in $s$ is at least $1-w-2.60w/10>0$ throughout
(4). Evaluate at $s=c-e$ to obtain
$$
 E-Q\ \ge\ 2\int_1^{3/2}
 \left[c-2e-(c+1)w+
 \frac{3+(c-2e)^2-(c+1)^2w}{2d}\right]_+\,d\rho .                 \tag{6}
$$
The numerator of the last term is at least $3-4(3/7)>0$. It can be
dropped uniformly or retained using $d\le\sqrt{n+1+B/\pi}+e-c$.

In (6) use only $1\le\rho\le1+H$ with $H=0.15$. The function $w$
is concave there, since $w''=18(1-\rho^2)/(3+\rho^2)^3$.
Its mean is at most $w(1+H/2)<0.279$. The mean of
$c-(c+1)w$ is at least $0.95-1.95(0.279)>0.405$.
Dropping the positive part can only decrease the integral. Completing
the square gives $D-4H\sqrt{2D/\pi}\ge-8H^2/\pi$, hence
$B-Q\ge D+E-Q\ge 2H(0.405)-8H^2/\pi>1/16$. At 142 or 143,
(4) gives $d\le\sqrt{144+0.86/\pi}+0.24-0.95<11.5$,
so the mean of the curvature term in (6) is at least
$(3-4(0.279))/23>0.081$. This gives
$B-Q\ge2H(0.405+0.081)-8H^2/\pi>7/80$. If $B>0.86$, the weaker
standalone length bound (1) follows immediately since $L-4\pi>0$.

## The sharp scalar example

The [two-circle developed model](SHARPNESS_DEVELOPED_COLLAR.md)
saturates the old scalar inequality at $n=142$. Its limiting offset
circle has radius $a=\sqrt{143}$ and center distance $d=a-1$ from the
origin. With $\alpha$ the angle away from the nearest point of this
circle, its radial boundary is
$u=-d\cos\alpha+\sqrt{a^2-d^2\sin^2\alpha}$. The outer generator uses
the same root with $a^2$ under the radical replaced by $(a+1)^2$.
It is at most $\sqrt{12}$ up to
$\alpha_0=\arccos((4a-12)/(2d\sqrt{12}))$.
Above the unit fan, the two angular intervals on either side provide
unused area $\int_0^{\alpha_0}(u^2-1)\,d\alpha$. Equivalently, outside
the fan the offset circle gives index one, and on these rays every
boundary endpoint lies within $\sqrt{12}$, including the small circular
arcs of radius at most two from the apex. The integrand increases on the
integration interval. Directed left and right Riemann sums with 4096
cells bound this contribution between $0.63732$ and $0.63799$. The
bound in (6) allows deformation of both circles and variation of the
aperture. [Interval calculation](../experiments/certify_short_generators.py).
