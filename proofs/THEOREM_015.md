# Theorem 015 — tangent clearance extends the exact component packing law

For a finite link of reach at least one, let $n$ be the sum of the
absolute linking numbers of a distinguished component $K$ with the
other components. Let $I_n$ be the infimum of $L(K)$, and $P_n$
the minimum perimeter enclosing $n$ unit disks with disjoint interiors
in the plane. Then

$$
 I_n=2\pi+P_n
 \qquad(1\le n\le88,\ \text{and }n=90,96).
$$

A planar $K$ attains each minimum even when one other filament carries
every turn. The other filament's length is free. [Theorem 008, attainment](THEOREM_008.md).

[Theorem 014](THEOREM_014.md) proves the equality through 75 and also
at 79 and 85. We improve its cone estimate using the tangent at the far
endpoint of each generator. The additional certificate covers every
integer from 76 to 88 and the two counts 90 and 96.

For $n=76$ the witness supplied by the translated-lattice search has
center-hull perimeter greater than $53.85$. At the single radius $R=18$
the older criterion in Theorem 014 has a center-hull budget below
$53.82$. Thus refining its radius mesh alone cannot certify this witness.
The strict upper bound integrates the secant of the convex function
$g_{18}$ on each of 32 cells against the exact cell moments.
[Directed check and perimeter lower bound](../tests/test_tangent_packing.py).

For each $T(pQ,Q)$ with $p(Q-1)$ in the stated range, summing over
components gives total ropelength at least $Q(2\pi+P_{p(Q-1)})$.
The planar recovery construction certifies the single-component minimum.

## Tangent clearance along a generator

Use the smooth-centerline reduction of Theorem 014. For $q\in K$
and an arclength parametrization $x(s)$ write $x-q=r\omega$,
$R=\max r$ and $V_q=\int|\omega'|\,ds$. At $x\ne q$ put

$$
 t=|r'|,\qquad w=r|\omega'|,\qquad t^2+w^2=1.
$$

Suppose $y$ belongs to the generator $[x,q]$, has distance $d$
from $x$, and has distance at least one from $K$. Then

$$
 d\ge\sqrt{3+w^2}-w
   =1+k(w)(1-w^2),\qquad
 k(w)=\frac{2}{(1+w)(\sqrt{3+w^2}+w+1)}.                    \tag{1}
$$

To prove this, orient the unit tangent $T$ at $x$ toward $y$,
so that $u=(y-x)\cdot T=dt\ge0$. Continue in this direction along
the closed curve, now denoted by $\gamma$. Write
$\rho=|y-\gamma|$, $u=(y-\gamma)\cdot T$ and
$h=|\operatorname{proj}_{T^\perp}(y-\gamma)|$. From the starting
point to the first $u=0$, we have $u\ge0$. Such a zero exists by
periodicity since $(\rho^2/2)'=-u$. Where $h>0$,

$$
 h'=-u\,\frac{(y-\gamma)\cdot T'}{h}\le u.
$$

Here $T'\perp T$ and $|T'|\le1$. The locally Lipschitz function
$h$ has derivative zero almost everywhere on $\{h=0\}$, so
$h+\rho^2/2$ is nonincreasing throughout this arc. At its endpoint
$h=\rho\ge1$. Its initial value is $dw+d^2/2$, hence this is at
least $3/2$, giving (1). If $u=0$ initially the same argument
applies on an arc of length zero.

## The flux and the angular estimate

The flux of the linked tubes through the cone requires area at least
$\pi n$. Every point of those tubes has distance at least one from
$K$. Theorem 014 bounds the available area on a generator by
$r(r-2)_+|\omega'|/2$ per unit $s$, accounting for one unit
of clearance at each end. Fix $0<q_0\le1$, and put $k=k(q_0)$.
If $w\le q_0$, (1) removes an additional $\delta=k(1-w^2)$
from the far end, since $k(w)$ is decreasing. On $r\ge2+k$,
the remaining interval in the radial coordinate is contained in
$[1,r-1-\delta]$. The area element is $\rho|\omega'|\,d\rho\,ds$.
The decrease in available area per unit $s$ is at least

$$
 \big((r-1)\delta-\delta^2/2\big)|\omega'|
 \ \ge\ k(r-1-k/2)(1-w^2)\,\frac{w}{r}.                     \tag{2}
$$

For $2<r<R$ put

$$
 a=\frac{2}{r}+\frac{r-2}{R},\quad z=\sqrt{1-a^2},\qquad
 b=\frac{2k}{R}\left(1-\frac{1+k/2}{r}\right).
$$

In Theorem 014 the local contribution left after subtracting the
angular cost and $2/R$ times the flux-area bound is $1-aw$.
Equation (2) raises this to at least $1-aw+bw(1-w^2)$ when its
conditions hold. For $w<1$, division by $|r'|$ gives

$$
 f_b(w)=\frac{1-aw}{\sqrt{1-w^2}}+b w\sqrt{1-w^2}
 \ \ge\ z\left(1+\frac{b(a-b)}{\sqrt{1+2b}}\right).          \tag{3}
$$

Indeed $0<b<a<1$ here since $k<1$ and $a\ge2/R$.
The derivative of $f_b$ at zero is negative and $f_b(w)$ tends
to infinity at one. Any global minimizer $w_*$ satisfies

$$
 w_*-a=-b(1-2w_*^2)(1-w_*^2).
$$

Thus $w_*\ge a-b$, and $1-a^2\le(1+2b)(1-w_*^2)$. For the
second inequality only $w_*>a$ needs checking, in which case
$w_*-a\le b(1-w_*^2)$. The first term of $f_b(w_*)$ is at least
$z$ by Cauchy–Schwarz. Substitution in the second term proves (3).
When $|r'|=0$ the unnormalized inequality has zero right-hand
side and nonnegative left-hand side.

For $w\ge q_0>a$, the original angular cost alone gives relative
gain over $z$ at least

$$
 E(a,q_0)=\frac{1-aq_0}{\sqrt{(1-a^2)(1-q_0^2)}}-1          \tag{4}
$$

when $q_0<1$. This follows because $f_0(w)$ increases for
$w\ge a$. The expression $E(a,q_0)$ decreases in $a<q_0$.

For each $r,R$, start with gain $G=0$. For an eligible $q_0<1$
with $r\ge2+k(q_0)$ and $q_0>a$, take the minimum of (4) and
$b(a-b)/\sqrt{1+2b}$. For $q_0=1$ and $r\ge2+1/4$, take
the latter expression alone. The maximum of these candidate gains
and zero is a valid $G(r,R)$. The certificate uses the finite set
$\{.60,.70,.75,.80,.85,.90,.95,.98,1\}$.

As in Theorem 014, $R\ge4$, and integrating along the journey from
zero to $R$ and back gives

$$
 L-2V_q\ \ge\ \frac{2\pi n}{R}+
        2\int_2^R\sqrt{1-a^2}\,(1+G(r,R))\,dr.               \tag{5}
$$

The terms with $r<2$ remain nonnegative. At $r=2,R$ the original
pointwise estimate suffices. When the right-hand side plus $6\pi$
is at least $2\pi+P_n$ for every $R\ge4$, any shorter component
would have $V_q<3\pi$ for every $q\in K$. The Plateau boundary
density, branched-cover selection, intrinsic majorization, and smooth
approximation arguments of Theorem 014 then give $L\ge2\pi+P_n$.

## Verification for every real radius

The [verifier](../experiments/certify_tangent_packing.py) uses the
triangular lattice of basis $(2,0),(1,\sqrt3)$. If $p$ bounds
the perimeter of the convex hull of $n$ lattice sites, it suffices
to prove that the right-hand side of (5) is greater than $p-2\pi$.
The direct hull witnesses include an additional twelve-vertex polygon
for $n=88$. All its vertices and the lattice-site count are
checked with integers.

For a real radius $R\in[A,B]$, retain only radii $r\le A$.
The original integrand $z(r,R)$ increases with $R$ at fixed $r$,
so $z(r,A)$ is a lower bound. Subdivide $[2,A]$ into the 96
weighted cells of [Theorem 014](THEOREM_014.md). Its weighted
Jensen estimate gives a lower bound on the integral of $z(r,A)$
on each cell. For a cell $x\le r\le y$, valid angular bounds are

$$
 a_{\min}=\max\!\left\{\frac2y+\frac{x-2}{B},
                   2\sqrt{\frac2B}-\frac2B\right\},\qquad
 a_{\max}=\max\{a(x,A),a(y,A)\}.
$$

The second lower bound follows by AM–GM at $R=B$; the upper bound
uses convexity in $r$ and decrease in $R$.
For each cutoff with $x\ge2+k$, lower-bound $b$ by
$b_{\min}=2k(1-(1+k/2)/x)/B$ and upper-bound it by
$b_{\max}=2k(1-(1+k/2)/y)/A$.
Thus (3)'s relative gain is at least
$b_{\min}(a_{\min}-b_{\max})/\sqrt{1+2b_{\max}}$ whenever the
numerator is nonnegative. Negative estimates may be discarded.
For (4) substitute $a_{\max}<q_0$. Multiplying the cell's Jensen
bound by one plus the resulting nonnegative relative gain gives a
lower bound throughout $[A,B]$, including its endpoints. The flux
term is at least $2\pi n/B$.

Directed 110-bit ball arithmetic certifies all 15 counts on 951 finite
radius intervals in total. For $R\ge128$, the original increasing
integral at 128 already exceeds every required target. The
[tests](../tests/test_tangent_packing.py) check the sharp local
clearance on a bending circle, replay the entire comparison and
independently recount the lattice sites by Pick's formula.
