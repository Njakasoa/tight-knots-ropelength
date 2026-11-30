# Theorem 013 — logarithmic error for one component with repeated linking

Let a finite link in Euclidean three-space have reach at least one. For a
distinguished component of length \(L\), let \(n\ge1\) be the sum of the
absolute values of its linking numbers with the other components. Write
\(\kappa=\sqrt{8\pi\sqrt3}\) and \(H=2+\lceil\log_2 L\rceil\). Then

$$
 n\le {L^2\over\kappa^2}
      +{L/\sqrt2+\pi/2\over2\sqrt3}
      +3360 L H+13760 L.                                      \tag{1}
$$

In particular, for an absolute constant \(C\), the component-length infimum
satisfies, for every positive integer \(n\),

$$
 \kappa\sqrt n-C\log(2+n)\ \le\ I_n\ \le\ \kappa\sqrt n+8\pi. \tag{2}
$$

Both inequalities also hold if one other filament must realize all \(n\)
turns. The lengths of the other filaments are free. The former lower
estimate from the fan in [Theorem 010](THEOREM_010.md) has an additive
error of order \(n^{1/4}\). Inequality (2) leaves open both a bounded
additive error and the conjectural exact finite law \(I_n=2\pi+P_n\).

## A short map and an adaptive square covering

Reshetnyak's majorization theorem in Euclidean space supplies a compact
convex planar domain \(D\) of perimeter \(L\) and a 1-Lipschitz map \(h\)
to space which traces the given component once in arclength order on
\(\partial D\). The boundary curve is simple. A degenerate segment
traversed twice cannot majorize it, so \(D\) has interior. Orient \(D\)
compatibly with the component. Extend \(h\) to the entire plane by
composition with the nearest-point projection onto \(D\). This preserves
the Lipschitz constant and maps the exterior of \(D\) to the component.
[Lytchak and Wenger, §3.2, majorization](https://arxiv.org/pdf/1611.05261#page=8).

Use a root square of side \(S=2^{\lceil\log_2 L\rceil}\), centered on the
axis-aligned bounding box of \(D\). Since \(\operatorname{diam}D\le L/2\),
the square contains \(D\) in its interior. Fenchel's inequality and the
unit curvature bound give \(L\ge2\pi\). Discard closed squares missing
\(D\). Divide each remaining square \(Q\) of side \(s>1/2\) into four
children if \(\operatorname{dist}(Q,\partial D)\le2s\). Keep the other
squares as leaves. Their union \(U\) contains \(D\). All leaves larger
than \(1/2\) lie entirely inside \(D\), hence

$$
 U\subseteq D+{1\over\sqrt2}B,\qquad
 |U|\le {L^2\over4\pi}+{L\over\sqrt2}+{\pi\over2}.             \tag{3}
$$

Here \(B\) is the unit disk. The bounds use the diameter of the finest
square, Steiner's parallel-area formula and the planar isoperimetric inequality.

Two leaves sharing a side segment differ in size by at most a factor
of two. Indeed, if a leaf of side \(s\) touches a leaf of side at least
\(4s\), the smaller leaf's parent met the \(4s\)-neighborhood of
\(\partial D\). The larger leaf is therefore at distance at most
\((4+2\sqrt2)s<8s\) from \(\partial D\), which would have forced it to
split. Each side thus has at most one interior vertex from its neighbors,
at the midpoint. Join the center of each leaf to the consecutive boundary
vertices. An unsplit side forms a right triangle with right angle at the
center. A bisected side forms two right triangles with right angles at
the midpoint. These subdivisions agree along every shared edge.

Let \(N_s\) be the number of leaves of side \(s\). The root splits, and
the parent of each leaf met the \(4s\)-neighborhood of \(\partial D\).
Every point of the leaf is within \((4+2\sqrt2)s<7s\) of \(\partial D\).
The inner band of width \(7s\) has area at most \(7sL\). This follows
by the coarea formula for distance to the boundary, since the convex
inner parallel sets have perimeter at most \(L\) and the distance has
gradient of norm one almost everywhere in the interior. Only at
\(s=1/2\) do leaves extend outside \(D\). Their exterior parts lie in
a band of area at most \(\sqrt2s L+2\pi s^2\) by Steiner's formula.
Dividing by \(s^2\), using \(L\ge2\pi\), yields \(N_s\le10L/s\)
at every scale. There are \(H\) scales from \(1/2\) through \(S\), and
\(\sum_s 1/s<4\).

## A polygonal chain with the required linking numbers

Map the vertices by the extended \(h\), and interpolate affinely on
each oriented triangle. Its two legs each map to segments no longer
than their respective source legs. The cross-product area bound gives
spatial area at most the source area, also when the image collapses.
There are at most eight triangles per square and each has perimeter at
most \(3s\). For their spatial area sum \(A\), perimeter sum \(P\)
and face count \(k\) we obtain

$$
 A\le |U|,\qquad P\le240LH,\qquad k\le320L.                    \tag{4}
$$

Orient the planar square chain by the plane. Its boundary cycle lies
outside \(\operatorname{int}D\). Each exposed edge comes from a leaf of
side \(1/2\), since any larger leaf lies strictly inside \(D\subset U\).
About any interior point of \(D\) this cycle has index one, as the
oriented squares cover a neighborhood of that point with multiplicity
one. Equivalently one can compute the index at a point off the grid
edges by summing the indices of the leaf boundaries. Nearest-point
projection retracts the exterior of \(\operatorname{int}D\) onto
\(\partial D\) along segments staying in that exterior. Consequently
the projected cycle represents \([\partial D]\) there. This argument
allows any number of boundary loops and vertices shared only at a point.
Mapping the cycle by \(h\) therefore gives the component's homology
class in the complement of each other filament.

On an exposed edge, the extended \(h\) takes values on the component.
At parameter \(t\) its distance from affine interpolation between its
endpoint images is at most \(2t(1-t)s\le1/4\), by nonexpansion.
The straight homotopy to the affine boundary and any subsequent
translation by a vector of norm less than one stay within \(5/4\) of
the component. Distinct components have separation at least two.
Thus for every such translation the affine boundary cycle retains
all the original linking numbers. No embedded filling is required.

## Counting signed passages and inverting the estimate

Apply the translated-triangle prism argument of [Theorem 010, sections on
averaging and signed crossings](THEOREM_010.md) simultaneously to these
faces. It requires only that the oriented boundary have the stated
linking numbers through the translations. In each prism the interior
passages cost at most its face area divided by \(2\sqrt3\). The
near-edge passages cost at most \(8d+128/3\) for face perimeter \(d\).
Lateral wall crossings cost at most \(6P\) in total for one common
generic translation, by the area estimate for the walls of height two.
Degenerate triangles are missed almost surely and contribute zero
signed intersections. Summing per filament and using the triangle
inequality gives \(n\le A/(2\sqrt3)+14P+43k\).
Substituting (3) and (4) gives (1).

For the lower bound in (2), it suffices to consider \(L<\kappa\sqrt n\).
Multiply (1) by \(\kappa^2\), subtract \(L^2\), and divide by
\(\kappa\sqrt n+L\). Since \(L\ge2\pi\), the right side is bounded
by an absolute constant times \(1+\log L\), hence by \(C\log(2+n)\).
Take the infimum. The triangular-lattice construction in Theorem 010
gives the upper bound for every \(n\) with one other filament. This
also proves the upper bound when any number of filaments is allowed.

## Effective lower bounds

| Multiplicity | Component length at unit tube radius |
| --- | --- |
| \(n\ge10^{16}\) | \(L>6.57\sqrt n\) |
| \(n\ge10^{20}\) | \(L>6.5974\sqrt n\) |
| \(n\ge10^{24}\) | \(L>6.59781\sqrt n\) |

For each row let \(x_0\) be the square root of its threshold and \(c\)
its proposed coefficient. Assume \(L\le c\sqrt n\), put
\(r=\lceil\log_2(c x_0)\rceil\), and split the range into intervals
\(2^j x_0\le\sqrt n<2^{j+1}x_0\). Then \(H\le3+r+j\). After division
by \(n\), the right hand side of (1) is at most

$$
 {c^2\over\kappa^2}
  +{c[1+3360(3+r+j)+13760]\over 2^j x_0}
  +{1\over 4^j x_0^2}.
$$

This decreases with \(j\). At \(j=0\) it is strictly less than one
for each row, using Machin's alternating series for a lower bound on
\(\pi\) and \(1.7320508<\sqrt3\). This contradicts (1). The
[rational checker](../experiments/certify_whitney_packing.py) returns
each upper bound as an exact fraction.
