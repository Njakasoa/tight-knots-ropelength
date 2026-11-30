# Safe Gauss resolutions for repeated linking

This note isolates a finite, direction-by-direction test for the short
crossing-chord theorem.  It weakens the requirement that **every** projected
self-crossing chord clear the repeatedly linked components.

## Gauss interlacement graph

Let $K$ be an oriented simple spatial polygon with positive total absolute
linking $n$. Assume $K$ clears each nontrivially linked component by at
least two, these components clear one another by at least two, and each
repeatedly linked component admits unique continuous nearest-point
projection in its open unit tube. Choose a generic orthogonal projection
as in the [polygonal crossing theorem](SHORT_CROSSING_DIAGRAMS.md).
Write $\mathcal C$ for its finite set of projected double
points.  A double point $c$ has two preimages on the parameter circle; join
these two preimages by a chord in the circle.  The Gauss interlacement graph
$G$ has vertex set $\mathcal C$, with $c\sim d$ when the two endpoint
pairs alternate around the circle.

For a crossing $c$, let $[a_c,b_c]$ be the spatial segment joining its
two preimages.  Call $c$ safe when

\[
 \operatorname{dist}([a_c,b_c],J)\ge1
 \quad\text{for every }J\text{ with }|\operatorname{lk}(K,J)|\ge2.
 \tag{1}
\]

Components with absolute linking number one do not enter (1).

### Lemma (complete splits are maximal independent sets)

The set $S\subseteq\mathcal C$ of crossings at which a sequential splitting
procedure inserts seams is a maximal independent set of $G$.  Conversely,
every maximal independent set $S$ can be realized by a sequential complete
split, and the resulting leaf diagrams have no unresolved self-crossings.

Indeed, after splitting at $c$, a second crossing $d$ remains a
self-crossing of one child exactly when its two endpoints lie on the same
side of $c$, i.e. when $c$ and $d$ are not interlaced.  Therefore two
selected crossings cannot interlace.  Every unselected crossing must be
separated between two children at some selected crossing, so it interlaces a
selected one.  This is precisely independence plus domination, equivalently
maximal independence.  The reverse implication follows by cutting the
pairwise noninterlaced chords recursively; an unselected chord is separated
by one of its selected neighbors.

### Safe-resolution criterion

Let $Q\subseteq\mathcal C$ be the safe vertices.  If $G$ has a maximal
independent set $S\subseteq Q$, then the hypotheses of the polygonal
short-crossing theorem hold with $r=1$ and $d=2$, and

\[
                         L(K)\ge2\pi+P_n .
 \tag{2}
\]

Thus one does not need all projected chords to be safe.  It is enough that
the safe chords contain one complete split.

The criterion is a finite 0--1 feasibility problem.  With $x_c=1$ for a
selected crossing, solve

\[
\begin{array}{ll}
x_c=0 & (c\notin Q),\\
x_c+x_d\le1 & (c\sim d),\\
x_c+\displaystyle\sum_{d\sim c}x_d\ge1 & (c\in\mathcal C).
\end{array}
\tag{3}
\]

It suffices to choose mutually noninterlaced safe crossings that together
interlace every unsafe one. Extend them greedily inside the safe vertices.
All remaining safe vertices then have a selected neighbor, as do the
unsafe ones by construction. In particular, a single unsafe crossing can
be bypassed precisely when it has a neighbor. In a diagram with cyclic
word $123123$ the graph is a triangle, so any one safe chord suffices,
regardless of the clearances at the other two. Infeasibility of (3)
means that the unsafe vertices meet every maximal independent set.

For a regular $C^{1,1}$ component it suffices to supply a sequence of
generic inscribed polygons with mesh tending to zero and safe resolutions
at tube radii tending to one. Polygon-to-filament clearance then tends
to at least two, linking is preserved for fine meshes, and (2) follows
from the polygonal inequality by passage to the limit.

## Directional averaging

For a generic direction $v$, let $\psi(v)$ be the number of projected
self-crossings whose chord is unsafe, and let

\[
 \phi(v)=\min\{|S\setminus Q_v|:
       S\text{ maximal independent in }G_v\}.
\]

Then $0\le\phi\le\psi$, and $\phi(v)=0$ is exactly the safe-resolution
criterion above.  Consequently either of the following strict tests certifies
(2):

\[
 \int_{S^2}\phi(v)\,d\sigma(v)<4\pi,
 \qquad\text{or, more crudely,}\qquad
 \int_{S^2}\psi(v)\,d\sigma(v)<4\pi .
 \tag{4}
\]

The reason is only integrality: if the relevant integer-valued function were
at least one for every generic direction, its spherical integral would be at
least $4\pi$.  Nongeneric directions have measure zero.

For a unit-speed polygonal or regular $C^1$ parametrization $x(s)$, put

\[
 E_{\rm bad}=\{(s,t):s<t,
     \operatorname{dist}([x(s),x(t)],J)<1
     \text{ for some repeated }J\},
\]

and $g(s,t)=(x(t)-x(s))/|x(t)-x(s)|$.  Since an orthogonal projection uses
the unoriented direction $\{v,-v\}$, the area formula for the secant Gauss
map gives

\[
 \int_{S^2}\psi(v)\,d\sigma(v)
 =2\int_{E_{\rm bad}}
   \frac{|(T(s)\times T(t))\cdot(x(t)-x(s))|}
        {|x(t)-x(s)|^3}\,ds\,dt .
 \tag{5}
\]

For a polygon, (5) is a finite sum/integral over edge pairs and can be
outward-rounded by interval bounds on each edge pair and on the tube-distance
condition.  Equivalently, on $\mathbb{RP}^2$ (whose area is $2\pi$) there is
no factor two.  Formula (5) is a sufficient diagnostic, not a universal
bound. A failed strict bound allows the unsigned bad-secant integral to
be at least $2\pi$ (the spherical integral at least $4\pi$). The graph-aware
quantity $\phi$ can be much smaller than $\psi$, since one safe maximal
independent set may suffice even when many other crossings are unsafe.

## Scope and obstruction

The graph lemma does not show that every component has a good direction.  A
fixed direction can fail: if the unsafe vertices hit every maximal independent
set, no complete split in that diagram is all-clear.  A global counterexample
to a direction-selection proof would have to exhibit this finite obstruction
for every generic direction. In that case neither strict integral test
in (4) could hold.
