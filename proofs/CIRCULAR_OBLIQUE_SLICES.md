# Circular shells with arbitrary winding speeds

For unit-thickness links in the two circular bundles of
[Theorem 006](THEOREM_006.md), the lower bound above $10.31$ holds
without any common limiting winding speed. Each component lies on a shell
of major radius $2S$ and minor radius $Sx_j$, with $0<x_j\le1$.
It is a simple closed regular $C^1$ curve of winding $(1,1)$ in
the meridional and longitudinal angles $(t,u)$. One optional core per
bundle is allowed. Both angles may reverse direction along a strand.
Radial positions, populations and winding speeds may change arbitrarily
with $S$. Unit tube radius includes the reach condition on the individual
components. The argument also covers continuous rectifiable graph
lifts of positive reach via their regular arclength parameterization.

## Count crossings of oblique slices

Work in one bundle. Its metric in coordinates $(x,t,u)$ is
$S^2(dx^2+x^2dt^2+\rho^2du^2)$, with $\rho=2+x\cos t$.
Put $\delta=\sqrt3$ and define

$$
 \nu_S=\frac{\delta}{\pi S^2}\sum_j\delta_{x_j},
 \qquad
 \eta_S=\frac{\delta}{\pi S^2}\sum_j\delta_{x_j}\otimes(t_j)_*(du_j).
$$

Write $t_j,u_j$ for the lifted angle functions in oriented arclength on
one circuit of a strand. The pushforward $(t_j)_*(du_j)$ puts the
signed increment of longitude at its meridional angle mod $2\pi$.
Its total mass is $2\pi$. Also $(t_j)_*(dt_j)=dt$ by the degree-one
meridional winding. Integrate any periodic continuous test against
$dt_j$ using a primitive on the real line. Unit reach means a
point at distance less than one from the link has a unique nearest point.
Nearest-point projection there is continuous, since any limit of nearest
points is nearest and the link is compact.

A preliminary bound follows on a fixed meridional slice $t=t_0$.
Place one point per component in the rectangle with coordinates $(Sx,3Su)$,
$0\le u<2\pi$. Straight interpolation in rectangle coordinates has
physical length at most its planar length by the metric. Centers of
distinct components are at least two apart, so the points in the rectangle
are two-separated. There is a point to choose since the meridional
degree is one. Periodizing after padding each side length by two
gives an infinite planar disk packing. The [planar disk-packing
theorem](https://arxiv.org/abs/1009.4322) bounds the number in a
rectangle of sides $A,B$ by $(A+2)(B+2)/(2\delta)$. Hence

$$
 \nu_S(J)\le (|J|+2/S)(3+1/(\pi S))                  \tag{1}
$$

on each radial interval $J$. This bounds the total mass and gives
every weak limit the form $k(x)\,dx$ on $[0,1]$, with $0\le k\le3$
and no endpoint atoms.

Now take a compact radial interval $J\subset(0,1)$, an angle interval
$I=[t_0,t_1]$ in a real lift with $0<|I|<2\pi$, and $a\in\mathbb R$.
On $J\times I$ consider the oblique slice $u=at+v\pmod{2\pi}$ and
the comparison rectangle with coordinates $(Sx,SHt)$, where

$$
 H=\max_{J\times I}\sqrt{x^2+a^2\rho(x,t)^2}.
$$

Interpolate $x,t$ linearly on the slice. Its physical length is bounded
above by the distance between its endpoints in the rectangle.

First suppose each strand is a continuous degree-one graph
$u=f_j(t)$; its rectifiability makes $f_j$ locally of bounded variation.
The flux $(t_j)_*(du_j)$ is then its increment measure $D f_j$.
For every $j$ with $x_j\in J$ write $F_j=f_j-at$. For each integer $n$
such that $v+2\pi n$ is strictly between $F_j(t_0)$ and $F_j(t_1)$,
select one crossing $F_j(t)=v+2\pi n$ by continuity. For a given graph
its selected points belong to distinct lifted copies of the curve in
the universal $(t,u)$-plane, since on the slice their lifted coordinates
are $(t,at+v)$ and the graph copies differ by vertical translates
$(0,2\pi n)$. Only the count of eligible integers is needed; it is
measurable directly from the endpoints.

All selected points are two-separated in the comparison rectangle for
sufficiently large $S$ at fixed $J$. For different components this
follows from mutual clearance. For two points of the same component the
selected lifts must differ. Suppose their rectangle distance were
less than two. The slice interpolation then has physical length less
than two. Call its endpoints $P,Q$. Every point of the straight
physical chord $PQ$ is within distance less than one of $P$ or $Q$.
Project this chord continuously onto the link. Its projection connects
$P$ to $Q$ on their component and stays in the ball $B(P,3)$.

Both angles admit single-valued real branches throughout this ball when
$S$ is large. Indeed the cylindrical radius is at least $S$ at $P$,
and the pair of meridional coordinates $(\sqrt{X^2+Y^2}-2S,Z)$ has norm
at least $S\inf J$. Its change inside the ball is at most three, since
this pair is a 1-Lipschitz function of $(X,Y,Z)$. The same argument
applies to $(X,Y)$ for the longitude. Both planar angle maps therefore
avoid a ray and admit a branch. Set these branches at $P$ to the lift
used on the slice. The lifted projected chord is a connected path in
the inverse image of the component and therefore stays on one lifted
line. The slice interpolation also stays inside the same ball, so both
paths end at the same real branches of $t,u$ at $Q$. Along the slice
$u=at+v$ in these branches. Its selected lifts at $P,Q$ must therefore
agree, a contradiction.

Integrating the number selected for graph $j$ over $0\le v<2\pi$
gives $|F_j(t_1)-F_j(t_0)|$. Apply the planar rectangle bound, integrate
in $v$, and take the triangle inequality for the algebraic sum of these
increments. For graphs this proves the following estimate on every
interior rectangle. The final section below proves the same estimate on
rectangles with regular angular endpoints for arbitrary $(1,1)$ curves.

$$
 \left|\eta_S(J\times I)-a\,\nu_S(J)\,|I|\right|
 \le (|J|+2/S)(H|I|+2/S).                           \tag{2}
$$

## Limit flux and length

Consider a subsequence with bounded normalized length
$L/[M(M-1)]^{3/4}$, where $S,M\to\infty$. By (1), $M=O(S^2)$,
so $L/S^3$ is bounded. Further, $\rho\ge1$ implies
$\|\eta_S\|_{\rm TV}\le\delta L/(\pi S^3)$. Pass to simultaneous weak
limits of $\nu_S,\eta_S,|\eta_S|$ for each bundle. The last measure
allows passage in (2) on rectangles whose edges carry zero limiting
variation and zero limiting $\nu_S\otimes dt$ mass. The angular edges
can at the same time be chosen regular for every component in the
countable sequence by discarding a null set. Such edges are dense.

At $a=0$ the limit of (2) on these rectangles bounds the absolute
signed mass by $|J||I|$ since $x\le1$. Finite partitions with admissible
edges give the same domination for rectangle step functions by their
$L^1$ norms. Approximating compactly supported continuous tests on
the interior shows that the limiting flux has a density $j(x,t)$.
Inequality (2) after passing to the limit now extends to all interior
rectangles by approximation. For every rational $a$, differentiation
on shrinking squares gives

$$
 |j-ak|\le\sqrt{x^2+a^2\rho^2}\quad\text{almost everywhere}.
$$

Continuity extends this to every real $a$ at the same full-measure set.
By homogeneity this tests $(j/x,k/\rho)$ against every unit direction,
including the limiting vertical direction. Consequently

$$
 \left(\frac{j}{x}\right)^2+\left(\frac{k}{\rho}\right)^2\le1 .
 \tag{3}
$$

Testing $\eta_S$ with a function of $x$ alone and using the winding of
each component gives $\langle j(x,\cdot)\rangle=k(x)$ for almost every
interior $x$. Here brackets mean the angular mean. Possible flux
concentrations at $x=0,1$ do not enter this interior identity.

The physical bundle length divided by $\pi S^3/\delta$ dominates the
variation of the vector measure $(x\,\nu_S\otimes dt,\rho\,\eta_S)$.
Indeed the length of a single component is
$S\int\sqrt{x_j^2\dot t^2+\rho^2\dot u^2}\,ds$ in an arclength
parameter, and pushing its tangent components to the meridional angle
gives $x_j\,dt,\rho\,(t_j)_*(du_j)$. The triangle inequality allows
backtracking and several components at the same radius. Lower
semicontinuity of variation on compact radial interiors, followed by
exhaustion, gives

$$
 \liminf \frac{\delta L_{\rm bundle}}{\pi S^3}
 \ge \int_0^1\int_0^{2\pi}
       \sqrt{x^2 k(x)^2+\rho(x,t)^2j(x,t)^2}\,dt\,dx .
 \tag{4}
$$

For $k>0$ take $p=j/k$, which has angular mean one. On $\{k=0\}$
discard any length there and take $p=1$. Equations (3) and (4) give
precisely the density constraint and the relaxed length in the
[circular obstruction](CIRCULAR_SHELL_OBSTRUCTION.md), with measurable
$p$. Its affine bounds are pointwise or integrated inequalities and
apply unchanged. Its rational and interval certificate gives the same
lower coefficient above $10.31$. If $M=o(S^2)$ along a subsequence,
each component has length at least $2\pi S$ from its longitude winding,
so its normalized total length diverges.

Combined with the [fixed smooth stadium construction](THEOREM_006.md),
the result gives strict asymptotic separation for the full class of
these $(1,1)$ circular-shell curves. The optimum for general
embeddings remains open.

## Curves that reverse their meridional direction

The preceding measure and length arguments only require (2) on a dense
set of admissible angular cuts. To establish it without the graph
assumption, use oriented intersections of each strand with the oblique
slice segment.

Use the universal $(t,u)$-plane of each component's shell. An embedded
oriented $(1,1)$ curve lifts to disjoint proper embedded lines.
A chosen lift repeats under translation by $(2\pi,2\pi)$ and travels to
infinity in both directions. Its other copies are the distinct vertical
translates by $(0,2\pi n)$. A compact segment meets only finitely many
copies, since $u-t$ is bounded on a chosen periodic lift.

Take endpoints $t_0,t_1$ that are regular values of all meridional
angle functions in this finite configuration. Split each circuit at
its finitely many visits to either endpoint. On pieces in $I$ choose
the lift of $t$ into $I$; longitude lifts on individual pieces may be
chosen independently. For almost every $v\in[0,2\pi)$ all intersections
with the segment $(t,at+v)$ are transverse and avoid its endpoints.
Indeed the critical values of $u_j-at_j$ on each piece have measure
zero, as follows from the one-dimensional case of Sard's theorem. For these $v$ there are only finitely
many intersections. Orient each crossing by the sign of
$\dot u_j-a\dot t_j$ in oriented arclength.

Each individual lifted line contributes a net signed intersection
of $0$, $1$ or $-1$ to this segment. Its one-point compactification
is a Jordan curve in the sphere since the line is proper. The two
components of its complement occur on opposite sides of the oriented
line. Along the segment successive transverse crossings of that line
switch sides and have alternating signs. For every line contributing
a nonzero net sign, select just one of its crossings. The absolute sum
of all signed intersections is bounded by the number selected.

The same two-separation proof applies to these selected crossings.
Distinct selected points of one physical component lie on distinct
lifts, and the projected physical chord inside the angle chart would
join two such lifts if their comparison distance were less than two.

Integrate the total signed crossing count over $v\in[0,2\pi)$. On each
of the parameter pieces above the one-dimensional signed change of
variables for $u_j-at_j$ gives its integral of $du_j-a\,dt_j$.
In detail, split its noncritical set into monotone intervals, integrate
each signed level count there, and sum over the periodic translates of
the level. Absolute integrability follows from finite length. Thus the
normalized integral for strands in $J$ is precisely the flux inside the absolute
value in (2). The rectangle bound on the selected
points gives (2) at regular angular endpoints.

The compactness argument above takes these endpoints simultaneously for
the countably many configurations in the sequence. Therefore (3), (4)
and the certified coefficient bound hold for all the stated shell curves.
