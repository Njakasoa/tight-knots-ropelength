# A unit-reach trefoil in a slab of width three

Set \(R=40,\ a=3/2,\ q(t)=2+\cos 3t\), and
\[
 K(t)=(R q(t)\cos 2t,\ R q(t)\sin 2t,\ a\sin 3t).
\]
This is the usual \((2,3)\) torus knot followed by an invertible positive
diagonal scaling. Its vertical width is three. It is an explicit knotted
component in the scope of the [short-crossing theorem](SHORT_CROSSING_DIAGRAMS.md).
Here is a direct unit-thickness check.

Let \(D=K(t)-K(s)\) with \(\delta=t-s\) chosen in \([-\pi,\pi]\) and
\(w=(s+t)/2\) using consistent representatives. The squared horizontal
chord equals \(R^2((q(t)-q(s))^2+4q(t)q(s)\sin^2\delta)\).
In particular \(|D|\ge 2R|\sin\delta|\). The radial and vertical
differences also give
\[
 |D|^2\ge4\sin^2(3\delta/2)
       (R^2\sin^2(3w)+a^2\cos^2(3w))
       \ge4a^2\sin^2(3\delta/2).
\]
Assume \(|D|<2\). If \(|\delta|\ge\pi/2\), then
\(0\le b=\pi-|\delta|\le\pi/(2R)\) by the concave sine bound on
\([0,\pi/2]\). Thus
\[
 |\sin(3\delta/2)|=\cos(3b/2)\ge 1-\tfrac12(3/R)^2>2/3 .
\]
This would give \(|D|>2\). Hence \(|\delta|<\pi/2\) and
\(|D|\ge(4R/\pi)|\delta|\ge R|\delta|\). Differentiating the horizontal
complex coordinate \(R q(t)e^{2it}\) gives
\(\|K''\|_\infty\le R(9+12+12)+9a<34R\).
Taylor's formula shows that the chord component normal to the tangent at
\(s\) has length at most \(17R\delta^2\le(17/R)|D|^2<|D|^2/2\).
For longer chords the final non-strict bound holds because \(|D|\ge2\).
The tangent-ball characterization gives reach at least one.

Distinct points in a common vertical fiber must be at parameters \(t\)
and \(t+\pi\) with \(\cos 3t=0\). Thus there are three diagram crossings,
all of height \(2a=3<2\sqrt3\). For any unit-reach link containing this
component, its linking multiplicity satisfies the theorem. This example
verifies the slab hypothesis for a nontrivial knot. Planar components
give the attaining configurations for the slab-class minimum at every \(n\).
[Exact constants](../experiments/certify_short_crossings.py).
