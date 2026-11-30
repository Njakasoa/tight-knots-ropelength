# An effective stadium bound at every sufficiently large component count

For every integer $M\ge 2\cdot10^{18}$ the full-twist torus link satisfies

$$
\operatorname{Rop}(T(M,M))<10.30\,[M(M-1)]^{3/4}.
$$

For every $M\ge 2\cdot10^{20}$ the coefficient on the right can be
replaced by $10.28$. Here ropelength uses total centerline length and tube radius. The bound
holds at every such $M$, including odd counts. The threshold is sufficient
and deliberately conservative. The [circular obstruction](CIRCULAR_SHELL_OBSTRUCTION.md)
is asymptotic and supplies no uniform finite-size lower bound.

## Finite construction

Use the fixed ellipse and the two bundle placements of
[Theorem 006](THEOREM_006.md). Its normalized semiaxes are
$\epsilon=10^{-8}$ and $h=3/10$, the maximum shell offset is $a=849/1000$,
and $\delta=\sqrt3$. Let $P$ be the ellipse perimeter, $w(\theta)$ its
radius of curvature in outward-normal coordinates, and $k(y)=k_\epsilon(y)$
the unique spacing from equation (3) there. Throughout this proof $k$
refers to the smoothed profile. Put $y_0=10^{-4}$.

For integer $S\ge10^9$ dilate both bundles by $S$. Take
$b=\lfloor\sqrt S\rfloor$, $r_0=0$, and
$r_i=\delta i+(2-\delta)\lceil i/b\rceil$ for $i\ge1$, stopping at
$r_i\le aS$. A block starts at $j=1+mb$ for an integer $m\ge0$.
Keep blocks whose first offset satisfies $y_j=r_j/S\ge y_0$, including
the last partial block if eligible. For every shell in a retained block
use the first shell's profile and the same integer population

$$
N_j=\lfloor\pi S\lambda k(y_j)\rfloor,\qquad
\lambda=1-3/\sqrt S.
$$

Stagger alternate phases by half a period. Add the ordinary core and
its radius-two strand to each bundle, as in Theorem 006.

The period equation gives uniform estimates. Write $\rho=2+B_1+y\cos\theta$,
$\nu=1/k(y)$ and $G=\sqrt{\nu^2-\rho^{-2}}$. We have
$4h\le P\le4h+2\pi\epsilon$ and $1.15<\rho<3$. Equation (3) gives
$k\le y+P/(2\pi)<1.05$ and
$\nu^2\le(2\pi/P)^2+(1.15)^{-2}<36$. Thus $1/3<G<6$ and
$|\partial_\rho G|=\rho^{-3}/G<3$. In particular $N_j\ge2$.
Put $m=y+P/(2\pi)$. At fixed $\nu$ the absolute $y$ derivative of
the normalized period $\langle(w+y)G\rangle$ is at most $1/k+3m$,
with angle brackets denoting angular average. Its $\nu$ derivative is
at least $m$. Implicit differentiation therefore gives
$|k'|\le k/m+3k^2<4.31$, using $k\le m$. The quantitative smoothing
estimate and the [archived integral](../results/stadium_006.json) give

$$
I=\int_0^a k(y)\,dy>0.4830833-61\epsilon>0.48308 .
$$

## Tube radius and link type

For two points on neighboring shells or on one shell in one block,
suppose a straight chord had physical length less than two. Along the
chord the distance to the revolved elliptical body is $Sy$, and

$$
y\ge y_j-2/S,\qquad |y-y_j|\le(\delta b+2)/S<2/\sqrt S .
$$

These facts follow from the 1-Lipschitz property of distance and the
ordered shell offsets. Since $y_j\ge y_0$, the chord stays in the
exterior and avoids the cylindrical axis. The meridional metric factor
$w+y$ is at least $(1-2/(Sy_0))(w+y_j)\ge\lambda(w+y_j)$ and the
longitudinal factor $\rho_y$ is at least
$(1-2/(1.15\sqrt S))\rho_{y_j}\ge\lambda\rho_{y_j}$.
The integrated phase-gradient estimate in Theorem 006 now applies with
this $\lambda$. Same-shell distances are at least two, and neighboring
shells have squared distance at least $\delta^2+1=4$. Different blocks
and non-neighboring shells have offset gaps at least two. The central
pair fits in the inscribed disk since $S\epsilon>2$ and its distance
to every retained shell is at least $Sy_0$. The two whole bundles have
normalized gap above $10^{-6}$ because
$(2a+2\epsilon+10^{-6})^2<2.883222$, the certified squared sheet
clearance. Their physical gap exceeds two.

For individual reach parametrize the strand on shell $i$ by the
**normalized meridional arclength $s$ of the block's first shell**.
Then $\theta_s=(w+y_j)^{-1}\le10^4$, $u_s=G_j$ and
$|u_{ss}|\le3$ since $|\partial_s\rho_{y_j}|\le1$.
With $d_i=y_i-y_j$, the actual meridian has derivative $q n'(\theta)$,
where $q=1+d_i/(w+y_j)<1.64$ and $n=(\cos\theta,\sin\theta)$.
For the ellipse $w=\epsilon^2h^2/H^3$ with support function
$H=(\epsilon^2\cos^2\theta+h^2\sin^2\theta)^{1/2}$. Since $|H'|\le h$,
we have $|w'|\le3h^{1/3}\epsilon^{-2/3}w^{4/3}<5\cdot10^5 w^{4/3}$.
Use $w/(w+y)^2\le1/(4y)$ and $w^{1/3}/(w+y)\le y^{-2/3}$.
Differentiating along $s$ gives

$$
|q_s|= d_i |w'|/(w+y_j)^3
\le (2/\sqrt S)(5\cdot10^5)y_0^{-5/3}/4<3.96\cdot10^7 ,
$$

since $\sqrt S\ge31600$ and $y_0^{-5/3}<5\cdot10^6$.
The normalized three-dimensional speed is at least $\rho_{y_i}u_s>1/3$.
The acceleration norm is below $A=4\cdot10^7$, by summing the
meridional acceleration bound $|q_s|+q|\theta_s|$, the cylindrical
cross term $2q|u_s|$, and $\rho_{y_i}(u_s^2+|u_{ss}|)$. The physical
curvature is therefore at most $9A/S<1$. A chord shorter than two
has circular longitude difference below $\pi/S$ by the cylindrical
distance formula and $\rho_{y_i}>1$. As $u_s>1/3$ and $u$ winds once,
there is an arclength-parameter increment $|\Delta s|<3\pi/S$ between
these endpoints. Taylor's formula shows that a chord perpendicular at
its initial endpoint would require
$1/3\le A|\Delta s|/2$. This is impossible
since $3\pi A/(2S)<1/3$. The retained shell strands therefore have
individual reach at least one. For the central pair the round core
has radius $2S$ and the estimates $|\gamma'|\ge S/3$,
$|\gamma''|\le24S$ and $|\Delta\theta|<3\pi/S$ from
[Theorem 005](THEOREM_005.md) put the ordinary strand in the same regime.
The full union has thickness exactly one because the central pair touches.
The two disjoint envelopes and the inscribed disk also verify every
containment needed by the full-twist isotopy in Theorem 006.

## Uniform finite count and length

Write $i\in\mathcal I$ for the retained indices and $j=j(i)$ for the
first index of their block. Partition $[0,a]$ by $r_i/S$, with one last
remainder of width at most $2/S$. The intervals ending at retained
shells have width $\delta/S$, except at block starts where it is $2/S$.
There are at most $2\sqrt S$ block starts because $i\le S$ and
$b\ge\sqrt S-1$. Each point of a retained interval differs from $y_j$
by at most $2/\sqrt S$. The discarded initial intervals extend to at
most $y_0+2/\sqrt S$. Thus, using $|k'|<4.31$ and $0<k<1.05$,

$$
I-\frac\delta S\sum_{i\in\mathcal I} k(y_j)
\le 1.05(y_0+2/\sqrt S+2/S)
+8.62a/\sqrt S+1.05(2-\delta)2/\sqrt S
<0.000105+11/\sqrt S.
$$

There are at most $S$ population floors per bundle. Consequently the
doubled component count obeys

$$
M_S/S^2\ge (2\pi/\delta)(1-3/\sqrt S)
  (0.48308-0.000105-11/\sqrt S)-2/S .
$$

For length use $F(y)=k(y)\ell(y)=2(P+2\pi y)$, where $\ell$ is
normalized strand length on its reference shell. Retained cells have
width at least $\delta/S$ and $F$ is positive and $4\pi$-Lipschitz,
so $(\delta/S)\sum F(y_j)\le\int_0^a F+8\pi a/\sqrt S$.
Keeping the profile fixed and shifting a shell outwards by $d_i$
changes its length by at most
$d_i\int_0^{2\pi}(1+f'_{y_j})\,d\theta=4\pi d_i$. This follows
from the norm inequality applied to the meridional and longitudinal
speed components. Use $N_j\le\pi S k(y_j)$ and
$(\delta/S)|\mathcal I|\le a$. Both central pairs together have length
below $80S$ by the elementary speed bound on the ordinary strand.
It follows that

$$
L_S/S^3\le\frac{2\pi}{\delta}
\left[2(Pa+\pi a^2)+(1+1.05)8\pi a/\sqrt S\right]+80/S^2
.
$$

Using $3.14159<\pi<3.14160$ and $1.73205<\sqrt3<1.73206$ gives the
following rational bounds. In the first row use $\sqrt S\ge31600$,
and in the second use $\sqrt S\ge10^5$.

| Minimum scale $S_0$ | $M_S/S^2>D$ | $L_S/S^3<B$ | Target normalized upper bound $U$ |
| --- | --- | --- | --- |
| $10^9$ | $7/4$ | $23.827$ | $10.30$ |
| $10^{10}$ | $1.7515$ | $23.823$ | $10.28$ |

For any target $M\ge2 S_0^2$ choose
$S=\lceil\sqrt{M/D}\rceil$. Then $S\ge S_0$ and $M_S\ge M$.
Delete excess components while retaining one core and its radius-two
strand. Restriction of a full twist preserves the full-twist link on
the surviving strands, and the retained contact preserves thickness one.
Since $S\le\sqrt{M/D}(1+1/S_0)$ and
$1-1/M\ge1-1/S_0^2$, the resulting normalized length is at most

$$
B D^{-3/2}(1+1/S_0)^3(1-1/S_0^2)^{-3/4}<U .
$$

The last inequality can be checked with rational arithmetic by taking
fourth powers. The [rational verifier](../experiments/certify_stadium_finite.py)
checks both rows against the archived smoothing and clearance bounds.
It uses the analytic construction without listing the individual strands.
