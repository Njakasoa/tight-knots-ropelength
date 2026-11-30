# Theorem 028 — the component packing law at 147 and 151 turns

Let $I_n$ be the infimum of the length $L$ of one component of a finite
link of reach at least one, at fixed total absolute linking number $n$.
Let $T_n=2\pi+P_n$, where $P_n$ is the least convex perimeter enclosing
$n$ unit disks with disjoint interiors. Then
$$
 I_{147}=T_{147},\qquad I_{151}=T_{151}.
$$
For $n\ge147$ there is also the comparison
$$
 I_n\ge\min\{T_n,\,4\pi+2\sqrt{\pi(\pi(n+1)+1.295)}\}.              \tag{1}
$$
The [planar construction](THEOREM_008.md) attains the two new equalities
even with one other filament. Combined with [Theorem 027](THEOREM_027.md),
the exact law holds for all counts through 148.

## The translated comparison circle

As in Theorems 026 and 027, it suffices to exclude analytic competitors
of length $L<T_n$ below the alternative in (1). Work at an apex of
visual angle $3\pi+\delta$, $\delta\ge0$. Write
$a=\sqrt{n+1}$, $B=(L-4\pi)^2/(4\pi)-\pi a^2$. Let $E$ be the total
area excess in the collar limit and $Q$ the deficit inside linked
tubes. Then $E-Q$ is the remaining area outside all linked open tubes.
We may assume $B\le1.33$. The [three-disk argument](THEOREM_027.md)
gives $Q\ge0.98$ with this cap as well: its only use of the former
$1.1$ cap up to the conclusion on $Q$ is $B/\pi<0.5$ in Oler's bound.

Close the developed limiting offset by its chord to give the curve
$\Gamma$. Use constant-speed phase $u$ of period $2\pi$ and rotate
coordinates/shift phase to write $\Gamma(u)=C+b e^{iu}+g(u)$, where
$g$ has only modes $k\ne0,1$. Define the signed isoperimetric deficit
$D=\ell(\Gamma)^2/(4\pi)-A_{\rm sgn}(\Gamma)$ and put $t=\sqrt D$.
The [offset identities](SHORT_GENERATOR_STABILITY.md) give
$$
 B\ge D+E,\quad D/\pi=\sum_{k\ne0,1}k(k-1)|c_k|^2,\quad
 |g|\le e=\sqrt{2D/\pi},\quad a^2-D/\pi\le b^2\le a^2+B/\pi .
$$
The cap inequality of Theorem 027 gives
$\delta\le(B-Q)/(a+1/2)$. It suffices to contradict $B-Q\le0.315$. Thus
$D\le0.315$ and $c=\cos(\delta/2)$ is close to one.

The circle of radius $b$ about $C$ and $\Gamma$ differ by at most $e$.
The latter has index one on $|z|<c$, and one of its points is $i$.
Consequently $b-e-1\le|C|\le b+e-c$, as in the offset proof. Take
$N=-C/|C|$. The ray $xN$, $x\ge0$, meets $\Gamma$ at a point
$H N=\Gamma(u_*)$ with $c\le H\le1+2e$ by the interior and exterior
indices. In these coordinates $\psi_*=e^{iu_*}$ differs in direction
from $N$ by an angle with sine of magnitude at most $e/b$ and
positive cosine: project the equation for $HN$ onto the two axes,
using $H+|C|>e$.

Translate the Fourier circle to center $C'=C+g(u_*)=HN-b\psi_*$.
Write $d=|C'|$, $h=b-d$, $N'=-C'/d$. This new circle and $\Gamma$ agree
at phase $u_*$. Their pointwise difference is the increment
$g(u)-g(u_*)$. Since $d\ge b-H$,
$$
 0\le H-h=d-(b-H)\le
 \frac{bH(1-\sqrt{1-(e/b)^2})}{b-H},\qquad
 |\sin\angle(\psi_*,N')|\le \frac{He}{b(b-H)} .
$$
The second angle has positive cosine since $b>H$. In particular
$b>12.16$, $d>10$ and $0.998<h\le1+1.60t$.
The point $HN$ belongs to the chord-closed limiting offset; the translation
is used only for the comparison, without moving the cone.

## Two increments with one Fourier deficit

For $0\le x\le\pi$, the square of the weighted Fourier evaluation norm
of $g(u_*+x)-g(u_*)$ is
$$
 S(x)=\sum_{k\ne0,1}\frac{|e^{ikx}-1|^2}{k(k-1)}
     =2(1-\cos x)+2(\pi-x)\sin x\le2\pi x-x^2 .                    \tag{2}
$$
Indeed the positive modes of $A(x)=\sum e^{ikx}/[k(k-1)]$ sum to
$z+(1-z)\log(1-z)$ for $z=e^{ix}$. The negative modes are $z$
times its conjugate. Thus $A(x)=1+z+i(x-\pi)(1-z)$ for $0<x<2\pi$;
the endpoint values follow by continuity. This gives (2), and
$|A''(x)|\le\sqrt{1+\pi^2}$ away from multiples of $2\pi$.
Cauchy–Schwarz gives $|g(u_*+x)-g(u_*)|\le t\sqrt{S(|x|)/\pi}$
for $|x|\le\pi$.

Let $M_\pm(T)$ be the supremum of the increment norm on the positive
and negative phase intervals of length $T$ from $u_*$. For
$0\le T\le1$,
$$
 M_\pm(T)\le t\sqrt{2T},\qquad
 \tfrac12(M_+(T)+M_-(T))\le t\sqrt{T+0.367T^2}.                    \tag{3}
$$
To prove the second inequality take phases $p,-q$ with $p,q\in[0,T]$.
The cross inner product of their increment evaluation vectors has
modulus at most $\sqrt{1+\pi^2}\,pq$. Indeed its expression is the
second difference of $A$ at $0,p,q,p+q$, up to conjugation and sign.
Integrate $A''$ on $[0,p]\times[0,q]$ at $x+y$; its possible jump
at zero produces no interior term. For the sum of the two absolute
evaluations choose their maximizing complex unit multipliers. The
squared dual norm of the combined evaluation is at most
$2S_{\rm up}(T)+2\sqrt{1+\pi^2}T^2$, where
$S_{\rm up}(T)=2\pi T-T^2$ increases on this interval. Divide by
four, use $D/\pi$ and $(\sqrt{1+\pi^2}-1)/(2\pi)<0.367$.
This shares the same deficit between both sides while allowing their
worst phases and complex directions to differ.

## Which Fourier phases can reach a tested ray?

Take $z=\rho\eta$, $|\eta|=1$, $1<\rho<1.55$, set $R=\rho+3/\rho$
and $\mu=\eta\cdot N'$. Use $0.35<\mu<0.875$. Distinguish the two
sides of the $N'$ axis by the sign of the lateral component of $\eta$.
The inner test concerns the homotopy from $C'+be^{iu}$ to $\Gamma(u)$
by straight segments at each phase. The outer test concerns endpoints
$X$ of original generators; the corresponding point of the limiting
offset is within one of $X$ and belongs to $\Gamma$.

Use the following bounds, according to the radius $b$. In the low-deficit
column ($D\le0.20$), the first two entries refer to $T_i$ on
$\rho\le1.25$ and $\rho>1.25$, and the third to $T_o$. In the other
column one $T_i$ applies throughout.

| Radius $b$ | Low-deficit $(T_i,T_i,T_o)$ | $D\le0.315$: $(T_i,T_o)$ | Bounds on $1/d$ |
|---|---|---|---|
| $[12.16,13]$ | $(.120,.145,.517)$ | $(.153,.554)$ | $[.083,.098]$ |
| $[13,16]$ | $(.111,.135,.481)$ | $(.141,.515)$ | $[.066,.091]$ |
| $[16,22]$ | $(.088,.107,.380)$ | $(.112,.404)$ | $[.047,.071]$ |
| $[22,32]$ | $(.062,.076,.267)$ | $(.079,.281)$ | $[.032,.050]$ |
| $[32,\infty)$ | $(.042,.051,.181)$ | $(.052,.191)$ | $[0,.034]$ |

For each side use $i=M_\pm(T_i)$ and $o=M_\pm(T_o)$ on that side.
If
$$
             |z-C'|<b-i,\qquad |R\eta-C'|>b+1+o,                  \tag{4}
$$
then $\Gamma$ has index one at $z$ and every generator over it has
length less than $R$.

Here are details of the localization. Write $\gamma=|\angle(\psi_*,N')|$.
Initially the error of either homotopy endpoint relative to the
translated circle is at most $m=2e$. If the inner homotopy hits $z$,
projection onto the lateral axis shows that the absolute phase distance
from $u_*$ is at most
$$
 T=\gamma+\arcsin((\rho\sqrt{1-0.35^2}+m)/b).
$$
The longitudinal projection relative to $C'$ is positive, since
$d+\rho\mu-m>0$. Equation (2) now allows $m$ to be replaced by
$\sqrt{2DT}$ and the bound to be iterated.

For the outer test suppose $X=r\eta$, $r\ge R$. Under (4),
$|R\eta-C'|>b+1$. The function $l(r)=|r\eta-C'|$ has increasing
derivative, at least $\lambda=0.35$ for $r\ge R$. On a band with
finite upper radius $b_{\max}$ one may take
$$
 \lambda=\frac{R_{\min}/d_{\max}+0.35}
 {\sqrt{(R_{\min}/d_{\max}+0.35)^2+1-0.35^2}},\quad
 R_{\min}=1.55+3/1.55,\quad d_{\max}=b_{\max}-0.998 .
$$
This follows by differentiating $l$ and using $R\ge R_{\min}$.
If $m$ bounds the increment at the offset phase of $X$, then
$l(r)\le b+1+m$, so $r\le4+m/\lambda$. Its absolute phase distance
from $u_*$ is at most
$$
 T=\gamma+\arcsin\big(((4+m/\lambda)\sqrt{1-0.35^2}+1+m)/b\big).
$$
Here $d+r\mu-1-m>0$. Again replace $m$ by $\sqrt{2DT}$ and iterate.

Use the lower $b$ endpoint in the denominators and in the bound on
$\sin\gamma$. Five iterations of each estimate give the bounds in the table.
They also put each phase on the asserted side of $u_*$. In the inner
test the absolute lateral coordinate of $z$ is at least
$\sqrt{1-0.875^2}>m+b\sin\gamma$ after iteration. For the outer
point it is at least $R_{\min}\sqrt{1-0.875^2}>1+m+b\sin\gamma$.
The harmonic lateral coordinate $b\sin\angle(N',e^{iu})$ therefore
lies strictly beyond that of $b\psi_*$ on the tested side; on the
positive-longitudinal half-circle the sine is increasing. Thus a
homotopy hitting $z$ would have error at most $i$; (4) rules it
out and preserves the circle index. Any $r\ge R$ would have error
at most $o$ and force $l(r)\le b+1+o$, again contradicting (4).
[Directed iteration and phase signs](../experiments/certify_fourier_phases.py).

## Area and length

A point of a generator of length $r$, at radial distance $\rho$ from the
apex, has squared distance at least $4-\rho(r-\rho)$ from every linked
core by interpolation between the endpoints. As $r<R$ this exceeds one.
For $\rho>1$ the index counts the remaining sheets in the collar limit.
Thus the area in (4) is at most $E-Q$ by the same area-formula and
Fatou argument as in the [short-generator proof](SHORT_GENERATOR_STABILITY.md).
Writing out the two squares in (4) gives the angular window
$$
 v(o)<\mu<u(i),\quad
 u(i)=\frac{h-i}{\rho}+\frac{(h-i)^2-\rho^2}{2d\rho},\qquad
 v(o)=\frac{h+1+o}{R}+\frac{(h+1+o)^2-R^2}{2dR}.
$$
The area element on each side is $\rho\,d\rho\,d\mu/\sqrt{1-\mu^2}$.
The [scalar certificate](../experiments/certify_bilateral_windows.py)
bounds the integral for every allowed $(t,h,1/d)$, including unequal
errors on the two sides. Here are its rounding and minimization rules.

* Drop $i^2$ from the numerator of $u$. For each threshold
  $\tau\in[0.35,0.875)$ the upper endpoint is clipped at $0.875$,
  and the lower endpoint is raised to at least $\tau$. The clipped
  affine lower estimate on $u$ is decreasing and concave in $i$.
  The raised upper estimate on $v$ is increasing and convex in $o$.
  These properties persist on minimizing the affine estimate in $1/d$
  or maximizing the convex one over both endpoints of its interval.
  Each interval for $1/d$ in the table follows from
  $b-(1+2e)\le d\le b-0.998$ on its radius band.
* For either pair of errors, enlarge (3) to individual bound $M$
  and sum bound $S$ rounded upwards. The worst sum of the two clipped
  endpoint bounds occurs at $(M,\min(M,\max(0,S-M)))$ in either order,
  by concavity or convexity and monotonicity (the implemented budgets
  have $S\ge M$). One can minimize the inner sum and maximize the outer
  sum independently. Subtract, then take the positive part. This is a
  lower bound for the sum of both angular widths above $\tau$ because
  $[x]_++[y]_+\ge[x+y]_+$.
* Sample $\tau$ from $0.35$ to below $0.875$ in steps of $0.015$.
  Take the positive increments of left endpoint weights
  $1/\sqrt{1-\tau^2}$ rounded down to millionths, starting from zero.
  Their cumulative sum is a pointwise minorant of the angular density.
  At fixed parameters the inner estimate decreases with $\rho$:
  $h-2i>0$ on these boxes, so both its $1/\rho$ term and its negative
  linear term decrease. The outer estimate increases since $R$ decreases
  and $v$ decreases in $R$. Use the right endpoint of each radial
  cell of width $0.005$, with exact radial weight
  $(\rho_{\rm right}^2-\rho_{\rm left}^2)/2$.
* The parameter boxes retain $h\ge0.998$ and $h\le1+1.60t$.
  On each box use its lower $t^2$, upper $t$ in the error bounds,
  lower $h$ for $u$, and upper $h$ for $v$. Both endpoints increase
  with $h$ before clipping. Bisect until every feasible box clears
  the target. The two ranges of $t$ overlap at the rounded endpoints
  of $\sqrt{0.20}$; each branch needs only its own true range.

Across the five bands the checker verifies 309 parameter boxes.
The least certified lower bound on $D+E-Q$ is $0.315001$. This includes
the final band of arbitrarily large radii. Since $B\ge D+E$, it
contradicts $B-Q\le0.315$ and proves (1).

At 147 the verified [insertion on the 146-site hull](THEOREM_027.md)
gives upper budget $p_{147,*}^2/(4\pi)-148\pi<1.252$, where
$p_{147,*}$ is its center perimeter. At 151 cut depth two at every
corner of the regular side-seven triangular-lattice hexagon of spacing
two. This removes $6\cdot3$ of its 169 sites and gives center perimeter
$84-12(4-2\sqrt3)=36+24\sqrt3$. Its upper budget lies strictly
between $1.29427$ and $1.29428$. Both are below $1.295$; the alternatives
in (1) therefore give the asserted equalities.
