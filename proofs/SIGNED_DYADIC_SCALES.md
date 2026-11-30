# Dyadic repair scales for the signed-collar estimate

Suppose $n\ge10^{14}$ and a regular real-analytic link of reach at least one has
a component $K$ of length $L<T_n=2\pi+P_n$. This note supplies the repair
constants and the planar insertion bound. Write $R=L/(2\pi)$ and $T=x'$ for
the unit tangent in physical arclength. For a replaced arc of arclength
$\ell_i$, let $S_i$ be the amount by which it exceeds its chord in length.
Call it costly when $\ell_i S_i/2>1/100$. Then, if $K$'s azimuth fails to
have positive derivative everywhere, the repair below gives a radial cone
graph of global slope at most $1/2$ and total costly saving

$$
                 0.1<S_*:=\sum_{i\ {\rm costly}}S_i<3400 .
$$

The calculation uses the following geometric passage bound for the costly
chords, with $A_i$ the area of the ruled filling described below:

$$
 k\le\sum_{i\ {\rm costly}}\big[(9/2)A_i+(99/2)\ell_i+288\big].    \tag{1}
$$

Under (1), $k<1\,600\,000 S_*$ and $P_n-P_{n-k}<0.75S_*$ if $k>0$.
The [passage and cap argument](RESTORED_CHORD_PASSAGES.md) gives (1),
boundary clearance two and a majorized perimeter $L-S_*$.

## First harmonic and root intervals

The [signed Plateau area estimate](SIGNED_PLATEAU_COLLAR.md) and disk
isoperimetry give $L^2+160\pi L\ge\kappa^2n$, where
$\kappa^2=8\pi\sqrt3$. Thus $L\ge\kappa\sqrt n-80\pi$ by factoring the
difference of squares when $L<\kappa\sqrt n$. The upper construction gives
$L<T_n\le\kappa\sqrt n+4\pi$. In particular $5\sqrt n<L<8\sqrt n$.
The normalized [Fourier deficit](PLATEAU_PACKING_STABILITY.md) obeys
$\delta L\le168\pi<528$. In the normalized arclength parameter write
$\gamma=f+g$ with first harmonic $f$. Then
$\|g\|_\infty\le\sqrt{2\delta}<0.0046$ and the remainder of the physical
tangent, $T(s)-f'(s/R)$, has squared integral at most $2\delta L<1060$.
Here and below $\tau(s)$ denotes the unit tangent of the comparison circle
at phase $s/R$.

The singular values $\sigma_i$ of the first harmonic satisfy
$|\sigma_i^2-1|\le6\delta+4\sqrt{2\delta}$. They lie in $(0.99,1.01)$
since $L>5\cdot10^7$. On division by $1+\sigma_i>1.99$ their errors from
one are below $0.0095$. The polar frame therefore gives
$|f'(s/R)-\tau(s)|<0.0095$ and $\|x-c\|_\infty<0.0145R$ for the
physical comparison circle $c$. The [frame energy formula, equation
(2)](CIRCLE_FRAME_ENERGY.md) yields $E=\int|T-\tau|^2<3255$.

Divide the circuit into $\lfloor L/B\rfloor$ equal roots for $B=20\,000$.
Their common length lies in $[B,b)$, $b=20\,010$, since
$B/(1-B/L)<b$. On each root use its midpoint circle tangent $e$ as reference.
There $|\tau-e|\le b/(2R)$, so the mean tangent $V$ satisfies

$$
 |V-e|\le\sqrt{1060/B}+0.0095+b/(2R)<0.242.
$$

## Fixed jumps and the cone slope

At depth zero set $a_0=0.242$ and at subsequent depths use
$a_{j+1}=a_j+d_j$ with the following full list of nonzero jumps:

| Depth $j$ | 0 | 1 | 2 | 3 | 4 | 5–9 |
|---|---:|---:|---:|---:|---:|---:|
| $1000d_j$ | 35 | 20 | 14 | 11 | 10 | 9 |

Use $d_j=0$ for $j\ge10$. Enter only nodes with $|V-e|\le a_j$,
and retain the original arc when $|T-e|\le0.405$ throughout. Otherwise
recurse if both child means meet the next tolerance and replace the
parent by its endpoint chord if either fails. The sum of the jumps is
$0.135$. At depth 19, $a_j+\ell/2\le0.377+b/2^{20}<0.405$.
The curvature bound gives $|T(s)-V|\le\ell/2$ everywhere by averaging
$|T(s)-T(u)|\le|s-u|$. All nodes that reach depth 19 are therefore retained.
For a replaced parent the mean satisfies $|V-e|\le0.377<1$, so its chord
has nonzero length. The two half-means have difference from the parent
equal in norm and greater than $d_j$. Variance on the two halves gives
$1-|V|^2\ge d_j^2$ and $S_i=\ell_i(1-|V|)\ge\ell_i d_j^2/2$.
Zero jumps in the last levels are allowed.

The normalized chord direction $v=V/|V|$ is within $0.386$ of $e$,
since it makes angle at most $\arcsin(0.377)$ with $e$. The piecewise
repaired unit tangent $w$ has $|w-\tau|<0.407$ on both retained arcs
and chords, using the original parameter on each chord by affine
interpolation. Comparing positions with the common initial endpoint bounds
the new position error by $0.0145R+2b<0.02R$. The repaired horizontal radius
is greater than $0.98R$ and its angular unit vector differs from $\tau$ by
less than $0.04$, by normalizing the horizontal position. The azimuth has
degree one by straight interpolation with $c$. In repaired arclength,
its angular velocity satisfies $r\phi'\ge1-(0.407+0.04)^2/2$ by the unit
vector scalar product identity. Also $|r'|<0.447$ and $|z'|<0.407$.

Choose the apex $(0,0,h_0)$ on the chord between opposite azimuths.
The bound on position gives $|h_0|<0.02R$. For $g_0=(z-h_0)/r$,
write $a=0.04/0.98$. Then $|g_0|<a$ and

$$
 |dg_0/d\phi|\le (0.407+0.447a)/(1-0.447^2/2).
$$

The square of this upper bound plus $a^2$ is below $1/4$. The radial
extension $h_0+\rho g_0(\phi)$ is consequently globally $1/2$-Lipschitz.
The two antipodal spherical directions at the chosen apex ensure full
intrinsic cone angle at least $2\pi$ and hence CAT(0), as in the
[original dyadic construction](DYADIC_CIRCLE_REPAIR.md).

## The costly saving and its price

At an original point $s_0$ of nonpositive azimuth derivative,
$T(s_0)\cdot e_\phi\le0$ with $|e_\phi-\tau|<2(0.0145)$, giving
$|T(s_0)-\tau(s_0)|\ge\sqrt{2-4(0.0145)}>1.38$.
It lies on a replacement, including if it is a subdivision endpoint:
the original tangents at endpoints of retained intervals obey their
retention bound by continuity. At this point
$|T-V|>1.38-b/(2R)-0.377>0.88$ and
$|T-v|>1.38-b/(2R)-0.386>0.86$. Thus $\ell_i>1.76$ from the mean
estimate. One side of the interval from $s_0$ has length at least $0.88$.
Using $\int|T-v|^2=2S_i$ and integrating $(0.86-t)^2$ on the first
$0.86$ of that side yields $S_i\ge0.86^3/6>0.1$. In particular
$\ell_iS_i/2>0.01$ and this saving enters $S_*$. For the upper bound
sum $S_i\le\tfrac12\int|T-e|^2$ on the disjoint replacements. This
gives $S_*\le E+(\pi b)^2/L<3400$.

For each arc let $y(s)=x(0)+sV$ be its affinely parametrized chord. The
linear filling between $x(s)$ and $y(s)$ has area at most
$\int_0^{\ell_i}|x(s)-y(s)|\,ds$, since all interpolated tangents in the
$s$ direction have norm at most one. For $u(s)=|x(s)-y(s)|$, the endpoint
values are zero and $\int|u'|^2\le\int|T-V|^2=\ell_i(1-|V|^2)\le2S_i$.
Integration by parts against $\ell_i/2-s$ therefore gives

$$
 A_i\le\int u=\int(\ell_i/2-s)u'\le\ell_i^{3/2}\sqrt{S_i/6}.
$$

The bridge bound $u(s)\le\sqrt{s(\ell_i-s)/\ell_i}\,\|u'\|_2$
follows by writing $u(s)$ as the integral of $u'$ against
$\mathbf1_{[0,s]}-s/\ell_i$. Thus the whole linear filling of an
economical chord stays within distance $0.1$ of the original arc.

For the costly chord at depth $j$ put $z=\max(d_j,1/(5\ell_i))$.
Both the variance and the costly condition give $S_i\ge\ell_i z^2/2$.
Put $u_j=b/2^j$, $v_j=B/2^j$, and $z_j=\max(d_j,1/(5u_j))$.
Equation (1) then charges that chord at most $C_jS_i$, where

$$
               C_j=\frac{2.6u_j}{z_j}
                    +\frac{99+576/v_j}{z_j^2},\qquad 0\le j<19.
$$

Here $2.6>(9/2)/\sqrt3$. The [rational checker](../experiments/certify_signed_collar_packing.py)
evaluates all 19 cases. The maximum is attained at the root and is less
than $1\,567\,297$. In particular $k<1\,600\,000 S_*$.

## Paying the row insertion

We have $k<1\,600\,000\cdot3400<0.01n$, so $m=n-k>0.99n$.
The perimeter $p=P_m-2\pi$ of the optimal center hull satisfies
$p\ge2\pi(\sqrt m-1)>6\sqrt n\ge6\cdot10^7$. Use the parameterized
[row-insertion inequality (4)](PACKING_ROW_INSERTION.md) with stride
$a=2.01$, batch $\lfloor p/100\rfloor$ and buffer $s=\sqrt p$. The
total angle in its short-row condition is at most
$2\pi(2.01/100+2/\sqrt p)<0.13$, so $a\cos(0.13/2)>2$.
The batch is at least $p/101$, and the buffer cost per batch is at most
$34/\sqrt p$ as $s>1000$. Thus

$$
 P_n-P_m\le\left(4\pi a+3434/\sqrt p\right)k/p+34/\sqrt p
           <26k/p+34/\sqrt p
$$

when $k>0$. At this hull lower bound,
$26(1\,600\,000)/p<0.70$ and $34/\sqrt p<0.005<0.05 S_*$.
Both coefficients decrease for larger $p$. For $k=0$ the increase is zero.
