# Theorem 025 — the exact component law from a trillion turns

For a component $K$ of a finite link of reach at least one let
$n=\sum_{J\ne K}|\operatorname{lk}(K,J)|\ge1$, $L=\operatorname{Len}(K)$,
and $I_n=\inf L$ at fixed $n$. Let $P_n$ be the least perimeter enclosing
$n$ disjoint open planar unit disks in a convex region. Write
$T_n=2\pi+P_n$ and $\kappa=\sqrt{8\pi\sqrt3}$. Then
$$
 I_n=T_n\quad(n\ge10^{12}),\qquad
 I_n\ge\sqrt{\kappa^2 n+(42\pi)^2}-42\pi,\qquad
 0\le T_n-I_n<46\pi\quad(n\ge1).
$$
The [planar construction](THEOREM_008.md) attains $T_n$ even if one
other filament must supply all the linking. The area bound follows by
combining $A_{\min}\le L^2/(4\pi)$ with the
[weighted curvature and signed collar estimate](WEIGHTED_STABLE_CURVATURE.md)
$A_{\min}\ge2\sqrt3\,n-21L$. It implies $L>\kappa\sqrt n-42\pi$.
Use $T_n\le\kappa\sqrt n+4\pi$ from [Theorem 016](THEOREM_016.md)
for the additive bound.

## Tangents and chords in the circle frame

Suppose $n\ge10^{12}$ and $L<T_n$. As in [Theorem 023](THEOREM_023.md)
one may take a regular analytic competitor by approximation and dilation.
Write $R=L/(2\pi)$. The length bounds imply $L>6.58\sqrt n$. The
[Fourier deficit estimate](PLATEAU_PACKING_STABILITY.md), now with area
coefficient 21, gives $\delta L\le92\pi<290$. In the normalized
arclength phase let $f$ be the first harmonic, and let $c$ be the
physical comparison circle from the polar decomposition of its two
coefficient vectors. Denote the unit tangent to $c$ by $\tau$.
The normalized higher-mode position error is at most
$\sqrt{2\delta}<0.0094$, and $\int|T-f'|^2\,ds\le2\delta L<580$.
Here $f'$ uses normalized phase, while $T$ is the physical unit tangent.
The singular values of the first harmonic have squares within
$6\delta+4\sqrt{2\delta}$ of one, hence are in $(0.98,1.02)$ and
within $0.0192$ of one. Thus $|f'-\tau|<0.0192$ and
$|K(s)-c(s)|<0.0286R$ after centering.

Take $\lfloor L/32000\rfloor$ equal root arcs, of lengths between
$B=32000$ and $b=32160$. Use the root midpoint circle tangent $e$
through all its subdivisions. If $\eta=b/(2R)$, then $\eta<0.01536$.
The mean of $\tau$ on a root is its midpoint tangent multiplied by
$\sin x/x$ with $x\le\eta$. Cauchy–Schwarz and $1-\sin x/x\le x^2/6$
give $|V-e|<\sqrt{580/B}+0.0192+\eta^2/6<0.154$ for the mean
original tangent $V$.

At depth $j$ use tolerance $a_j=0.154+\sum_{i<j}d_i$, with
$$
 1000(d_0,\dots,d_{10})=(40,30,26,23,22,22,21,21,21,21,22),
 \qquad d_j=0\quad(j\ge11).
$$
Therefore $a_j\le0.423$. On entering a node, $|V-e|\le a_j$.
Retain its arc if $|T-e|\le0.426$ throughout. Otherwise recurse if
both half-means satisfy the next tolerance, and use the chord if either
fails. At depth 23, $|T-V|\le\ell/2\le b/2^{24}<0.003$ by unit
curvature, so the rule terminates. On a replaced parent the two
half-means differ from $V$ by opposite vectors of norm greater than
$d_j$. Variance gives $S=\ell(1-|V|)\ge\ell d_j^2/2$.
Its forward chord direction $v=V/|V|$ has angle at most
$\arcsin(0.423)$ to $e$, hence $|v-e|<0.435$.

## The cone over the repaired graph

Use the original arclength parameter for the affine chord interpolations.
Their endpoints are within $0.0286R$ of the comparison circle. The
linear interpolant of the circle differs from the circle arc by at most
$b^2/(8R)$ because $|c''|=1/R$ (integrate the Dirichlet Green kernel
on the interval). Thus the repaired position is within $0.029R$ of
the circle even on the long chords. Write $w$ for a repaired unit
tangent, $e_\phi$ for its horizontal azimuthal unit vector, and $e_r$
for the horizontal radial one at the same point. The difference of
azimuthal angles from the reference circle is less than $\pi/2$ and has
sine at most $0.029$, by tangency to a disk of radius $0.029R$ about the
reference point. The angle of $w$ to $\tau$ is acute and its sine is
less than $0.426+\eta<0.4414$ on retained arcs and chords, using the
angle sum inequality and the bound on $\angle(v,e)$. In particular
$w\cdot e_\phi>0$. Straight interpolation to the comparison circle
shows winding one, so the repaired curve is a simple polar graph.

Take the cone apex on the vertical axis on a chord between opposite
azimuths. Its height $h_0$ satisfies $|h_0|<0.029R$. With cylindrical
radius $\rho$ put $g=(z-h_0)/\rho$, so $|g|<g_0=2(0.029)/0.971$.
The conical height has radial slope $g$ and angular slope
$g'=dg/d\phi$. At a differentiability point let
$s=(g^2+g'^2)^{1/2}$. A unit normal has horizontal components
$(g,g')/\sqrt{1+s^2}$ up to sign. If $s\ge1/2$ then
$$
 |\nu\cdot\tau|
 \ge\frac{\sqrt{1/4-g_0^2}\sqrt{1-0.029^2}-g_0(0.029)}
           {\sqrt{1+1/4}}>0.4414 .
$$
Indeed $\sqrt{s^2-g_0^2}/\sqrt{1+s^2}$ increases with $s$, while
$g_0/\sqrt{1+s^2}$ decreases. But $\nu\perp w$ gives
$|\nu\cdot\tau|\le\sin\angle(w,\tau)<0.4414$. This proves the global
$1/2$-Lipschitz height bound by integration along straight segments,
including the apex by continuity. The opposite directions at the apex
give total spherical angle at least $2\pi$, so its full intrinsic cone
is CAT(0), as in the [dyadic construction](DYADIC_CIRCLE_REPAIR.md).

## Paying for the lost passages

If the original azimuth derivative is everywhere positive, its simple
projection already gives $L\ge T_n$. Otherwise at some $s_0$ the
original tangent has nonpositive scalar product with the original
$e_\phi$. Its distance from $\tau$ exceeds $1.39$, since the position
error is below $0.0286R$ (the two horizontal unit vectors differ by
less than $0.029$). A retained arc cannot contain this point.
On a replacement that contains it, $|T(s_0)-V|>1.39-\eta-0.423>0.94$,
so $\ell>1.88$. Also $|v-e|\le\sqrt{2-2\sqrt{1-0.423^2}}<0.434$,
giving $|T(s_0)-v|>1.39-\eta-0.434>0.94$.
At least one side of $s_0$ has length greater than $0.94$. Integrating
$|T-v|^2/2$ on that side gives $S>0.94^3/6>0.138$.
This chord is costly since $\ell S/2>1/36$. At a subdivision endpoint
the same argument applies by continuity from either incident interval.

The costly saving satisfies $0.138<S_*<3500$. For the upper bound,
$S\le\tfrac12\int|T-e|^2$ on a replaced interval. Summation gives
$S_*\le E+(\pi b)^2/L$, where the
[frame variance identity](CIRCLE_FRAME_ENERGY.md) with the singular
values above gives $E=\int|T-\tau|^2\le
2[1+2(2.02/1.98)^2]\,290$.

At depth $j$ put $u_j=b/2^j$, $v_j=B/2^j$ and
$z_j=\max(d_j,1/(3u_j))$. For a costly arc,
$S\ge\ell\max(d_j,1/(3\ell))^2/2$. Its ruled area is bounded by
$\ell^{3/2}\sqrt{S/6}$ by the [bridge estimate](RESTORED_CHORD_PASSAGES.md).
Divide [the signed passage loss bound](SIGNED_REPAIR_FANS.md) by $S$.
Its contribution is at most
$$
     0.184\,u_j/z_j+(71+380/v_j)/z_j^2<212000,\qquad 0\le j<23 ,
$$
using $1/(\pi\sqrt3)<0.184$. Thus $k<212000S_*$ and
$m=n-k>0.999n$. After reattaching economical caps we have
$L-S_*\ge T_m$. For the optimal hull of $m$ centers,
$p=P_m-2\pi\ge2\pi(\sqrt m-1)>6.27\sqrt n$.

For $k>0$ use the [row insertion inequality (4)](PACKING_ROW_INSERTION.md)
with stride $2.01$, batch $\lfloor p/80\rfloor\ge p/81$, and buffer
$0.6\sqrt p$. The window angle is at most
$2\pi(2.01/80+1.2/\sqrt p)<0.162$, so the stride times its half-angle
cosine exceeds two. The buffer cost per batch is less than
$28.5/\sqrt p$, by $8\pi(0.6)+4(2.001)/0.6<28.5$.
Consequently
$$
 P_n-P_m\le26.2\,k/p+28.5/\sqrt p<S_* .
$$
Here $4\pi(2.01)+81(28.5)/\sqrt p<26.2$, and the final comparison uses
$p>6.27\cdot10^6$, $k<212000S_*$ and $S_*>0.138$. For $k=0$ the
increase is zero. In both cases $L\ge T_m+S_*>T_n$, a contradiction.
[Rational certificate](../experiments/certify_weighted_repair.py) ·
[Independent interval checks](../tests/test_weighted_repair.py).
