# Signed intersections on the ruled surfaces of a chord repair

Use the [repaired graph and cap construction](RESTORED_CHORD_PASSAGES.md).
The middle disk is part of a complete CAT(0) cone and is the graph
of a globally $1/2$-Lipschitz conical height over a Jordan domain.
Replace disjoint original arcs of lengths $\ell_i$ by their chords.
Write $S_i$ for arc length minus chord length, $A_i$ for the area of
their linear interpolation, and call a chord costly if
$\ell_i S_i/2>1/36$. Let $S_*$ be the sum of the costly savings. One
can keep $m=n-k$ centers with
$$
 k\le\sum_{\rm costly}\left(A_i/\pi+(71/2)\ell_i+190\right),
 \qquad L-S_*\ge 2\pi+P_m\quad (m\ge1).                         \tag{1}
$$
This intermediate result is independent of the linking count.

Translate the middle graph, its prism of half-height $H=3/2$, and the
interpolating surfaces by the same vector uniform in the open ball of
radius $r=1/3$. Orient each linked core to make its linking with the
original boundary positive. Then $n$ is the sum of the **signed**
intersections of the translated middle and the oriented interpolations.
The translated outside boundary is isotopic to the original one in
the complement of the cores.

An economical interpolation stays within $1/6$ of its paired original arc
by the bridge bound $\sup|x-y|\le\sqrt{\ell_i S_i/2}$. Its translated
surface misses all the cores. The wall over such a chord also misses
them since $r+H+1/6=2$ and the translating ball is open.

## A signed estimate on each costly interpolation

On each tube apply the [normal area form and its angular primitive](SIGNED_PLATEAU_COLLAR.md).
Their transgression computes the signed core intersection by the integral
of a form of comass at most $1/(\pi q^2)$ supported in the radius-$q$
tubes, plus a boundary integral, for $q<1$. Bound the latter in absolute
value by integrating $b(t)=(1-t^2)/(2\pi t)$ for $0<t<1$ (zero outside)
at distance $t$ from the core. Along the original translated arc the
boundary term vanishes. Along the translated chord its expected absolute
bound is less than $2.1\ell_i$.

Indeed split at $t_0=1/8$. At most one tube occurs at any point.
Above $t_0$ use $b(t_0)$. Below $t_0$ the foot lies in a ball of radius
$r+t_0=11/24$. The total length of core in this ball is at most
$2\arcsin(r+t_0)$ by [reach and the shorter arc](ORIGINAL_GRAPH_PASSAGES.md).
The span argument there applies since $4\arcsin(11/24)<\pi$.
Integration of $b$ on full normal disks of radius $t_0$ gives
$t_0-t_0^3/3$ per unit core length. The linear curvature term in the
tube Jacobian cancels upon angular integration. In particular for a
uniform translation $v$ and any chord point $y$,
$$
  {\mathbb E}\sum_J b(\operatorname{dist}(y+v,J))
  \le b(t_0)+\frac{2t_0\arcsin(r+t_0)}{4\pi r^3/3}<2.1 .
$$
Use regular cutoff radii tending to one in the transgression formula.
Disjointness of the tubes bounds the bulk of all orientations together
by $A_i/\pi$. Finiteness of the expected edge integral justifies this
bound for almost every translation. The expectation of the signed
intersection on the costly surface is at most $A_i/\pi+2.1\ell_i$.
Folds of the interpolation are counted with their parametrization.

The absolute count on the wall over the costly chord still has expected
value at most $(9/2)3\ell_i$. The signed count on the middle is at most
the number of arcs between opposite caps plus that absolute wall count:
along each inverse arc the signed crossings of the middle telescope.
Consequently a single generic translation attains at most the sum of
the stated expected error bounds on the walls and interpolations.
This uses linearity of expectation for their sum.

## Cost of passages near a chord

As in the [cap construction](RESTORED_CHORD_PASSAGES.md), discard
an opposite-cap passage if some point projects within $7/3$ of a
translated costly chord. That point has spatial distance at most
$\sqrt{113}/3$ from the chord. The relative height has Lipschitz
constant $c=\sqrt5/2$ so the passage has length at least $3/c>8/3$.
Choose a subarc of length $8/3$ containing the indicated point,
allowing unequal lengths on its two sides. Assign the passage to
one such chord. All assigned subarcs have disjoint interiors along
the embedded filaments. Their open normal disks of radii tending up
to one give volume $\pi(8/3)$ per passage. They lie within distance
$\sqrt{113}/3+8/3+1<7.22$ of the chord. The capsule volume thus bounds
the number assigned to it by
$$
       \big[(7.22)^2\ell_i+(4/3)(7.22)^3\big]/(8/3).
$$
Adding the wall and signed surface errors gives (1), with both length
and endpoint coefficients rounded upwards.

For clarity, the passage separation and cap gluing proof still applies
at the increased economical deviation. Every such chord clears the
original cores by $2-1/6=11/6$, and $r+c(1+r)<11/6$ and $c(1+r)<H$.
These are precisely the bounds needed to keep the nearest-point homotopy
in the prism. A path shorter than two between middle selections cannot
visit its original footprint boundary since both selections clear it by
at least $11/6$. Retained selections clear the costly chords by two.
Reattach the economical arcs by their planar majorizing caps. The outer
boundary then has clearance two and length $L-S_*$, as in the original
gluing proof. When more than $n$ selections survive, keep just $n$.
