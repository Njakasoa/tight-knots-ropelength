# Theorem 005 — A smaller leading coefficient for full-twist torus links

Let $D(M)=[M(M-1)]^{3/4}$, where $M(M-1)$ is the crossing number of
$T(M,M)$. Ropelength uses total length divided by tube radius. The
construction below proves

$$
\limsup_{M\to\infty}\frac{\operatorname{Rop}(T(M,M))}{D(M)}
\le C=\frac{\sqrt{2\pi\sqrt3}}{I^{3/2}},\qquad
I=\int_0^1 k(x)\,dx .
$$

The certified enclosure is $10.44417<C<10.44483$. The lab's preceding
leading coefficient exceeds $10.61338$. The new bound applies along
**all** integer component counts.

The continuous winding law has a direct antecedent. In Atkinson, Santangelo
and Grason's equation (35) for splay-free toroids, take their core curvature
$\kappa_0=1/2$, minor radius $\rho=x$, pitch $\kappa_0P=2\pi$ and radial
function $f(\rho)=k(x)/2$. Shifting their meridional angle by $\pi$ gives the
implicit equation below. We use that shell profile in discrete blocks,
with extra radial clearance when the profile changes. The finite chord
bound and the count-to-length limit are the steps that turn it into a
ropelength estimate. The doubled toroidal bundles follow Klotz and the
earlier constructions in this lab.
[Atkinson, Santangelo and Grason, §V.B](https://arxiv.org/pdf/1902.06325#page=24) ·
[Klotz, torus-link constructions](https://arxiv.org/abs/2603.02416) ·
[Klotz, scope of the cylindrical estimate, §5.2.3](https://arxiv.org/html/2611.14234v1#S5.SS2.SSS3)

## Winding on a single shell

Normalize the major radius to 2 and let $0<x\le1$ be the minor radius.
Write $t$ for the meridional angle, $u$ for longitude, $\rho=2+x\cos t$
and $\langle h\rangle=(2\pi)^{-1}\int_0^{2\pi}h(t)\,dt$. We use curves
$u=f_x(t)+\phi$, where $\phi$ distinguishes the strands. Put

$$
q_x(t)=x/(2+x\cos t),\qquad
\left\langle\sqrt{s(x)^2-q_x^2}\right\rangle=1,\qquad
k(x)=x/s(x),\qquad f_x(t)=\int_0^t\sqrt{s(x)^2-q_x(v)^2}\,dv .
$$

There is a unique $s(x)\in[1,\sqrt2]$. The average is continuous and
strictly increasing there, is at most one at the lower endpoint and at
least one at the upper endpoint. At $x=0$ set $s=1$, $k=0$, $f_0(t)=t$.
Uniqueness and compactness give continuity in $x$. Write $p=f'_x$.
The mean-square inequality gives $s^2\ge1+\langle q_x^2\rangle$. Hence

$$
p^2\ge1-\left[\frac{x^2}{(2-x)^2}-\frac{x^2}{(2+x)^2}\right]
=1-\frac{8x^3}{(4-x^2)^2}\ge\frac19 .
$$

Thus $1/3\le p\le\sqrt2$ and $|p'|=|q_x q'_x|/p\le3$ on the full
domain. Each $f_x$ is a smooth increasing lift of a circle diffeomorphism
of degree one.

The transverse spacing per unit change of the phase is constant around
the shell. Indeed, in the metric $dx^2+x^2dt^2+\rho^2du^2$, the phase
$\Phi=u-f_x(t)$, **with the profile held fixed** as the radius varies, has
tangential gradient of norm $\sqrt{\rho^{-2}+p^2/x^2}=1/k(x)$ on that
shell. This maximizes the minimum infinitesimal transverse spacing among
all smooth increasing profiles of degree one on this shell. To obtain
spacing at least $k(x)$ everywhere, any competing derivative must satisfy
$0\le f'(t)\le\sqrt{s(x)^2-q_x(t)^2}$ everywhere. Both derivatives
have mean one, forcing equality throughout. This local optimization also
gives the exact normalized speed and component length

$$
\sqrt{x^2+\rho^2p^2}=\rho s(x),\qquad \ell_x=4\pi s(x).
$$

## Finite construction and clearance of every pair

Take $T$ shells, $b=\lfloor\sqrt T\rfloor$, $\delta=\sqrt3$, $g=2-\delta$,
$r_i=\delta i+g\lceil i/b\rceil$, $S=r_T+1$, and physical major radius
$R=2S$. Include the core circle and one ordinary strand $u=t$ at radius
2. Divide shells into consecutive blocks of size $b$, allowing a shorter
last block. Omit blocks whose first radius $a$ is below $\sqrt T$.
In each retained block set $x=a/S$, fix the **same** profile $f_x$ on
every shell, and use

$$
\lambda_T=1-\max\{2/\sqrt T,(\delta b+2)/S\},\qquad
K=\lambda_T S k(x),\qquad N=\lfloor\pi K\rfloor
$$

strands on each shell. Take $T$ sufficiently large that $\lambda_T>0$,
the extra strand is separated from the retained blocks by a radial gap
of at least two, and $N\ge2$ in each block. This last condition follows
from $S k(x)\ge a/\sqrt2$. Phases are $2\pi j/N$ on alternate shells
and $(2j+1)\pi/N$ on the others. At radius $r$ their coordinates are

$$
((R+r\cos t)\cos u,(R+r\cos t)\sin u,r\sin t),\qquad u=f_x(t)+\phi.
$$

Double by the proper rigid motion $(X,Y,Z)\mapsto(R+X,-Z,Y)$ of
[Theorem 001](THEOREM_001.md).

**Finite chord estimate.** Suppose that two points on different strands
on the same or neighboring shells in one block were joined by a straight
segment of length less than two. The toroidal radial coordinate $r$ is the
distance to the core circle and is 1-Lipschitz. Along the whole segment
$a-2\le r\le a+\delta b+2$. The segment avoids the core and the
cylindrical axis for all large $T$ since $a\ge\sqrt T$ and $r_T=S-1$.
Lift the angles continuously along it. At any point of the segment,

$$
r\ge\lambda_T a,\qquad
R+r\cos t\ge R+a\cos t-(\delta b+2)\ge\lambda_T(R+a\cos t).
$$

The physical metric is $dr^2+r^2dt^2+(R+r\cos t)^2du^2$.
The gradients of $r$ and the lifted phase $\Phi=u-f_x(t)$ are orthogonal,
$|\nabla r|=1$, and

$$
|\nabla\Phi|^2=(R+r\cos t)^{-2}+p(t)^2/r^2\le K^{-2}.
$$

The derivative of the map to $(r,K\Phi)$ therefore has operator norm at
most one. Integrating along the straight segment bounds its squared
length from below by $(\Delta r)^2+K^2\,d_{2\pi}(\Delta\phi,0)^2$,
where $d_{2\pi}$ denotes circular distance. Distinct phases on one shell
are separated by at least $2\pi/N$; on neighboring shells their separation
is at least $\pi/N$ and $\Delta r=\sqrt3$. In both cases the squared
length is at least four. This contradicts the assumed short chord.

Other shell pairs have radial gap at least two, including different
blocks. The two bundles lie within distance $r_T$ of their own cores,
whose minimum separation is $R$, so the clearance between bundles is
at least $R-2r_T=2$. The auxiliary strand has distance exactly two from
its own core.

**Self-thickness.** Let $\gamma$ be a strand. Its speed is at least
$S/3$, since $R-r\ge S$. Differentiating its cylindrical coordinates
gives $|\gamma''|\le24S$ using $r\le S$, $R+r\le3S$, $p\le\sqrt2$
and $|p'|\le3$. Its curvature is at most $216/S$. If a chord has length
less than two, its cylindrical endpoints give
$2S|\sin(\Delta u/2)|<2$, hence $d_{2\pi}(\Delta u,0)<\pi/S$.
The inverse of the longitude map has derivative at most three, so the
short meridional increment has $0<|h|<3\pi/S$ for distinct endpoints.
Taylor's formula shows that a chord perpendicular to the initial tangent
would require $|\gamma'|\,|h|\le 12S h^2$, thus $|h|\ge1/36$.
For sufficiently large $S$ this excludes every such short chord.
The ordinary strand satisfies the same estimates and the core has
radius of curvature $R$. The curvature and doubly critical chord
characterization of thickness now gives tube radius at least one.
The auxiliary core contact makes it exactly one.

**Topology.** On every shell interpolate $f_x(t)$ to $t$ by a convex
combination. On a single shell this preserves disjointness because the
meridional angle identifies $t$ and the phases differ. All other shells
remain disjoint by their radii and the two containing tori remain disjoint.
At the endpoint the ordinary bracketing of a full rotation into two Hopf
bundles, with matching framing signs, is exactly that of Theorem 001.
The full construction therefore has type $T(M_T,M_T)$ up to mirror.
Deleting strands restricts the full twist to the surviving strands.
Reflection, if needed, preserves length and thickness.

## Counting, lengths and the limit over all integers

Uniformly, $r_i=\delta i+O(\sqrt T)$ and $S=\delta T+O(\sqrt T)$.
On a retained shell $i$, the first radius in its block satisfies
$a/S=i/T+O(T^{-1/2})$. Also $\lambda_T\to1$. Uniform continuity gives
$N/S=\pi k(i/T)+o(1)$. The length of a strand on shell $i$, divided by
$S$, is $4\pi s(i/T)+o(1)$ uniformly. Indeed, replacing $r_i$ by $a$
at fixed profile changes the integrand of its length by at most
$\sqrt{1+p^2}\,|r_i-a|=O(b)$ by the norm inequality. At $r=a$ use the
exact shell length above. The omitted blocks cover $O(\sqrt T)$ indices,
and the core and auxiliary strand add $O(1)$ components and $O(S)$ length.

Riemann summation, including both bundles, gives

$$
\frac{M_T}{ST}\longrightarrow 2\pi I,\qquad
\frac{L_T}{S^2T}\longrightarrow
2\int_0^1 4\pi^2 k(x)s(x)\,dx=4\pi^2.
$$

Here $k(x)s(x)=x$. Since $S/T\to\delta$, division by $D(M_T)$ gives
$L_T/D(M_T)\to C$. The populations satisfy $M_T\sim2\pi\delta I\,T^2$.
For any sufficiently large target $M$, take the least admissible $T$ with
$M_T\ge M$. Then $M_{T-1}<M\le M_T$ and $M_T/M\to1$, irrespective
of any drops elsewhere. Keep one core and its radius-two strand, and
delete the excess components. This preserves unit thickness, gives
$T(M,M)$ up to mirror, and costs at most $L_T/D(M)$ in normalized length.
This proves the all-integer bound.

## Certificate for the implicit integral

The certificate evaluates the residual at a trial scale and bounds its
error. At fixed $x$ define $F(h)=\langle\sqrt{h^2-q_x^2}\rangle$.
A floating calculation proposes a dyadic $h\ge1$. The proof uses only
that dyadic number. The checker verifies $h^2-\max q_x^2>1/9$. On
the interval between $h$ and the true $s(x)$ the integrand is positive
and $F'(h)\ge1$. Consequently $|s(x)-h|\le |F(h)-1|$.

By symmetry it suffices to average over $[0,\pi]$. For
$y(t)=\sqrt{h^2-q_x(t)^2}$, composite Simpson quadrature with an even
number $m$ of cells has average error at most
$\max|y^{(4)}|(\pi/m)^4/180$. For clarity the derivative bounds used
in the error are

| Derivative order | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Bound for $q_x$ | 1 | 1 | 3 | 13 | 75 |
| Bound for derivatives of $y$ | — | 3 | 39 | 1119 | 54435 |

For the first row, differentiate $(2+x\cos t)q_x=x$ and use
$2+x\cos t\ge1$ and $|(x\cos t)^{(j)}|\le1$. For the second,
differentiate $y^2+q_x^2=h^2$, move the term $2y\,y^{(j)}$ to one
side, bound every other product by the preceding rows, and divide by
$2y\ge2/3$. The resulting Simpson error plus the outward-rounded
quadrature residual encloses $s(x)$ about each trial.

For fixed $t$, $q_x(t)$ increases with $x$; the root $s(x)$ is therefore
nondecreasing. On each radial cell $[l,r]$ the integral of $x/s(x)$ lies
between $(r^2-l^2)/(2s(r))$ and $(r^2-l^2)/(2s(l))$. At $x=0$ use
$s(0)=1$. The replay uses 8192 radial cells, 256 angular cells and
128-bit Arb arithmetic. It gives

$$
0.46378062<I<0.46380003,\qquad 10.44417<C<10.44483 .
$$

The published decimals are outward bounds. The JSON also records exact
rational endpoints. The earlier constant-speed certificate has a rational
lower endpoint above $10.61338$. These enclosures establish the strict
improvement between the two leading coefficients.
[Reproducible checker](../experiments/certify_equal_pitch.py) ·
[Interval endpoints](../results/equal_pitch_005.json) ·
[Earlier certificate](../results/certificate_shell_N512M1024_noguard/certificate.json).

## A finite link with normalized length below 10.5

There is also an explicit representative with exactly $313\,390\,901\,004$
components, tube radius one, and normalized length below $21/2$. The
following independent calculation avoids solving any implicit equation
numerically. Use the same exact profiles and reduce the integer
populations conservatively. Every clearance and topology argument above
continues to hold for the reduced populations.

Set $Z=q_x^2$, $m=\langle Z\rangle$, $v=\langle Z^2\rangle-m^2$ and
$u=x^2/(2-x)^2$. Since $p=\sqrt{s^2-Z}$ and $\langle p\rangle=1$,
$s^2=1+m+\operatorname{Var}(p)$. For two angular samples,
$|p_1-p_2|=|Z_1-Z_2|/(p_1+p_2)$ and $p_i^2\ge1+m-u>0$.
The identity $\operatorname{Var}(Y)=\tfrac12\mathbb E[(Y_1-Y_2)^2]$
for independent copies gives

$$
s\le\bar s=\sqrt{1+m+\frac{v}{4(1+m-u)}} ,\qquad
m=\frac{2x^2}{(4-x^2)^{3/2}},\qquad
\langle Z^2\rangle=\frac{x^4(8+3x^2)}{(4-x^2)^{7/2}}.
$$

The two moments follow by differentiating the elementary angular average
of $(A+x\cos t)^{-1}$, namely $(A^2-x^2)^{-1/2}$ for $A>x$,
and setting $A=2$. Take $T=250\,000$, $b=500$ and exactly
$\lfloor\pi\lambda_T a/\bar s\rfloor$ phases on each shell of a retained
block. The integer is at most the original population. At the block's
first radius a strand has length at most $4\pi S\bar s$. At radial
offset $h$ it has length at most $4\pi S\bar s+2\pi\sqrt3\,h$.
Summing these bounds, including both cores and both auxiliary strands,
and comparing fourth powers proves the stated strict inequality.
The replay encloses every one of the 499 retained block populations
between identical integer floors and uses outward interval arithmetic
for the lengths. The same moment bound gives an independent check of the
leading improvement. Lower rectangles for $x/\bar s(x)$ on 4096 radial
cells give $2\pi\sqrt3 < (10.47)^2 I^3$ using interval arithmetic alone.
[Finite witness and moment check](../tests/test_equal_pitch_finite.py)
