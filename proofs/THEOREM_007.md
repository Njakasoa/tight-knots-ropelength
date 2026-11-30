# Theorem 007 — the optimal asymptotic coefficient on circular shells

Use unit tube radius and $D(M)=[M(M-1)]^{3/4}$. Take two circular core
tori in the Hopf placement of [Theorem 001](THEOREM_001.md). Their major
radius is $2S$. A strand at fixed minor radius $Sx$, $0<x\le1$, is an
embedded $C^{1,1}$ curve of winding $(1,1)$ in meridional and
longitudinal angles. Either angle can reverse direction locally. An
optional central core per bundle has negligible mass. Assume the union has
reach at least one. Allow independent radii, occupancies, angular offsets
and strand profiles, including profiles varying with $S$. Let $C_{\rm circ}$
be the infimum of normalized limiting inferior lengths of such sequences
with $S,M\to\infty$. Restricting to representatives of the full-twist link
gives the same constant. It also equals the infimum of the all-component-count
limsup for constructions in this class.

Write $\rho=2+x\cos t$, $\delta=\sqrt3$ and use brackets for the angular
mean. The following convex constraints on measurable fields give an exact
variational formula:

$$
 k=k(x)\ge0,\qquad \langle j(x,\cdot)\rangle=k(x),\qquad
 (k/\rho)^2+(j/x)^2\le1 .
 \tag{1}
$$

With $K=\int_0^1 k\,dx$ and
$E=\int_0^1\langle\sqrt{x^2 k^2+\rho^2j^2}\rangle\,dx$,

$$
 C_{\rm circ}=\sqrt{2\pi\delta}\min_{(1),\, K>0}\frac{E}{K^{3/2}}.
 \tag{2}
$$

The verified bounds are **$10.346<C_{\rm circ}<10.411$**. The continuum
minimum exists. Profiles with increasing longitude and
identical choices in the two bundles approach the same infimum. In
particular, microscopic oscillations of winding speed cannot defeat the
separation from the noncircular construction of [Theorem 006](THEOREM_006.md).
The value in (2) concerns the specified geometric class. The optimal
coefficient of general full-twist embeddings is open.

## Necessity, symmetry and existence

The [oblique-slice packing argument](CIRCULAR_OBLIQUE_SLICES.md) gives
(1) for each bundle and, with $K,E$ averaged across bundles, gives
$M/S^2\to(2\pi/\delta)K$ and $\liminf L/S^3\ge(4\pi^2/\delta)E$
along convergent subsequences of bounded normalized cost. When
$M=o(S^2)$ the normalized length diverges because each strand has
length at least $2\pi S$. Taking the arithmetic mean of the two flux
fields preserves feasibility and mass. Convexity of the Euclidean norm
can only decrease the energy of the mean field.

For existence set $v=k/x$, $z=j/x$. The constraints become
$0\le v=\langle z\rangle\le1$ and $(xv/\rho)^2+z^2\le1$.
These bounded fields form a weak-star compact set in $L^\infty$.
Indeed the ellipse constraint is equivalent to its countably many
linear support inequalities with rational unit directions dense in the
circle, tested against nonnegative $L^1$ functions. The mean constraint
is weak-star closed as well. The energy is weak-star lower semicontinuous
by the dual representation of the integral of a Euclidean norm.
Here $E\ge K$ since $\rho\ge1$ and $\langle j\rangle=k$.
A constant choice $v=z=1/4$ has positive mass and finite cost. Thus a
minimizing sequence stays away from $K=0$ and attains its infimum in
the weak-star limit. If $j$ changes sign, replace it at each radius by
$k|j|/\langle |j|\rangle$, taken as zero when the denominator vanishes.
This preserves mass and respects the ellipse while decreasing or
preserving energy.

## Recovering the continuum cost with disjoint tubes

First truncate a nonnegative feasible pair to
$J=[\eta,1-\eta]$. Its mass and energy converge to the original values
as $\eta\downarrow0$ by bounded convergence. On $J$, mix $(v,z)$ with
a small positive fraction of $(1/4,1/4)$. This gives strict uniform
slack in (1) and a positive uniform lower bound on both fields. Reflect
at the two radial endpoints and convolve in radius and periodic angle
with a smooth nonnegative approximate identity. The mean equality
survives convolution. Uniform continuity of $x/\rho$ and convexity of
the unit disk show that the slack absorbs the change of coefficients
inside each convolution window. In detail, the averaged first coordinate
changes by at most the modulus of continuity of $x/\rho$ on that window
(including its reflection), since $|v|\le1$. The regularized fields
converge in $L^1$ for fixed mixture and truncation. The bounded metric
coefficients imply convergence of energy as well as mass. We can thus
recover the infimum from smooth $k>0$, $p=j/k>0$ on $J$, with
$\langle p\rangle=1$ and $k^2(\rho^{-2}+p^2/x^2)\le1$.

Dilate by integer $S$ and place shells in $SJ$ with radial increments
$\delta$ inside blocks of $\lfloor\sqrt S\rfloor$ consecutive shells
and two between blocks. Use one longitude profile
$f(t)=\int_0^t p(x_0,s)\,ds$ in a whole block starting at $Sx_0$.
On each shell in this block place
$N=\lfloor\pi\lambda_S S k(x_0)\rfloor$ equally spaced phases,
staggering neighboring shells by $\pi/N$. One may take
$\lambda_S=1-(2\sqrt S+4)/(S\eta)$ for all sufficiently large $S$.
Along any physical chord shorter than two between strands of the block,
the distance to its core differs from $Sx_0$ by at most $2\sqrt S+4$.
The angular metric factors $x,\rho$ there are at least $\lambda_S$
times their reference values. On this chord the map to the two physical
coordinates

$$
 (Sx,\;\lambda_S S k(x_0)(u-f(t)))
$$

is 1-Lipschitz along a lift: the gradients of its two coordinates
are orthogonal and each has norm at most one. A same-shell phase gap
gives distance at least two; on adjacent staggered shells the two
coordinate gaps are at least $\sqrt3$ and one. Other shell pairs are
at least two apart radially. The two bundles have clearance at least
$2\eta S$ by the core-circle distance bound. Include a core and a
radius-two ordinary strand in each bundle as in Theorem 005 to fix the
tube radius at one.

For fixed regularized fields the strands have physical speed bounded
below by a positive multiple of $S$ and second derivative bounded
above by a fixed multiple of $S$. A chord shorter than two forces
longitude separation $O(1/S)$ and, by the positive lower bound on
$f'$, meridional separation $O(1/S)$ modulo $2\pi$. Taylor expansion
then excludes a perpendicular chord on a single strand, as in
[Theorem 005](THEOREM_005.md). Curvature is $O(1/S)$. These facts give
the individual reach condition. Interpolating the common longitude
lift of each shell to $t$ preserves distinct phases and nested shells.
The resulting doubled link is a full twist by Theorem 001.

Riemann sums now give $M/S^2\to(2\pi/\delta)K$ and
$L/S^3\to(4\pi^2/\delta)E$. Indeed there are $S/\delta$ shells per
unit normalized radius to leading order, $\pi S k(x_0)+o(S)$ strands
per shell and strand length $2\pi S\langle\sqrt{x^2+\rho^2p^2}\rangle+o(S)$,
uniformly on $J$. Choosing the first size with population at least the
desired count gives a population ratio tending to one. Delete excess
strands while retaining a touching core pair. Restriction of the full
twist preserves the required link type. These all-integer constructions
give the reverse inequality in (2).

## Which turns should the strands take?

For fixed $x,k>0$ let $P=x\sqrt{k^{-2}-\rho^{-2}}$. Feasibility means
$k\le\min\rho$ and $\langle P\rangle\ge1$. Minimize
$\langle\sqrt{x^2+\rho^2p^2}\rangle$ over $0\le p\le P$ of mean one.
There is a multiplier $c\ge0$ and an optimal angular speed

$$
 p(t)=
 \begin{cases}
 \dfrac{xc}{\rho\sqrt{\rho^2-c^2}},& c<\sqrt{\rho^2-k^2},\\[4pt]
 P(t),&c\ge\sqrt{\rho^2-k^2}.
 \end{cases}
 \tag{3}
$$

The derivative of the length integrand in $p$ is
$\rho^2p/\sqrt{x^2+\rho^2p^2}$, reaching $\sqrt{\rho^2-k^2}$ at $P$.
Pointwise minimization after subtracting $cp$ gives (3). Its mean
increases continuously from zero to $\langle P\rangle$, so a multiplier
achieves mean one. Strict convexity gives uniqueness of the profile
almost everywhere. At maximal occupancy all angles use the capacity
$P$. Underfilling allows the strand to spend less of its longitudinal
turn at large cylindrical radius.

## Computable bounds

The flux constraints in (1) imply all affine lower supports of the
[circular obstruction certificate](CIRCULAR_SHELL_OBSTRUCTION.md).
On radii where $k>0$, insert $p=j/k$ into its angular inequalities.
At $k=0$ the zero flux suffices for minimization. Thus its numerical
lower endpoint applies also to strands that reverse direction. Replaying
the supports on 512 radial and 256 angular cells gives a certified
lower bound above 10.346.

The [upper verifier](../experiments/certify_circular_recovery.py)
constructs a feasible angular profile on each radial cell. Its integer
weights are normalized by their exact sum and reflected evenly around
the angle circle. For that step function it rounds the worst-cell
transverse capacity down to a dyadic $v$, uses the exact radial weight
$\int_{\rm cell}x\,dx$ for mass, and bounds energy by the greatest
radius and cylindrical radius in each bin. All transcendental and
arithmetic bounds after the integer proposal use Arb. The recovery
argument above applies directly to these measurable profiles. Using 512
radial and 512 angular cells gives a constructive upper bound below
10.411. The two certified numbers differ by less than 0.63% of the
lower one. [Exact endpoints](../results/circular_007.json)
