# A focal encounter on a flat metric disk with a twice-linking filament

The focal condition of [Theorem 017](THEOREM_017.md) need not hold on
a particular spanning disk, even when the link has unit reach and the
disk is an isometric embedding of a convex planar domain. Here the
second filament goes through a focus at normal height \(1/2\).

Set \(\theta(u)=\tfrac12\arctan(4u)\). Take the plane curve \(c(u)\) in
the \(xz\)-plane with \(c(0)=0\) and
\(c'(u)=(\cos\theta(u),0,\sin\theta(u))\). The cylinder
\(F(u,v)=c(u)+(0,v,0)\) is isometric to the Euclidean plane in its
parameters. It is embedded since \(c_x'\ge 1/\sqrt2\).
Restrict it to the filled convex ellipse with boundary

\[
 p(\alpha)=R H(\cos\alpha,\sin\alpha),\qquad
 H=\begin{pmatrix}1&0\\3&1\end{pmatrix},\qquad R=1024 .
\]

Let \(K=F(p)\). At the origin the principal curvatures for the upward
normal are \(2\) and \(0\), since \(\theta'(0)=2\). Thus
\((0,0,1/2)\) is a focal value.

## Thickness of the boundary

For a parameter chord \(h=p(\beta)-p(\alpha)\) and its spatial chord
\(D=F(p(\beta))-F(p(\alpha))\), one has \(|D|\ge |h|/\sqrt2\).
Both \(H\) and \(H^{-1}\) have Frobenius norm \(\sqrt{11}<4\).
With \(\delta=\beta-\alpha\) chosen in \([-\pi,\pi]\),

\[
 h=(\sin\delta)p'(\alpha)+e,\qquad
 e=(\cos\delta-1)p(\alpha),\qquad |e|\le (32/R)|h|^2 .
\]

Indeed \(2(1-\cos\delta)\le 16|h|^2/R^2\). The differential of \(F\)
preserves norm. Relative to its linearization the spatial chord has
remainder at most \(\tfrac12\sup|\theta'|\,h_u^2\), integrating \(c''\)
on the interval between the two \(u\)-coordinates.

Only \(|D|<2\) needs an estimate. Then \(|h|<3\). If that coordinate
interval misses \([-1,1]\), \(|\theta'|/2=1/(1+16u^2)\le1/17\)
throughout it. Otherwise both endpoint coordinates have magnitude at
most four. Put \(w=\alpha+\delta/2\). Since
\(|\sin(\delta/2)|\le 2|h|/R<6/R\), its cosine exceeds \(1/2\).
Averaging the endpoint coordinates gives \(|\cos w|<8/R\) and hence
\(|\cot w|<1\). The nonzero chord has \(h_v/h_u=3-\cot w\), so
\(h_u^2\le |h|^2/5\). Here \(|\theta'|/2\le1\).
In both cases the normal part of the spatial chord satisfies

\[
 |\operatorname{proj}_{T_K^\perp}D|
 \le (1/32+1/5)|h|^2 < |D|^2/2 .
\]

For \(|D|\ge2\) the same non-strict final bound follows from
\(|\operatorname{proj}_{T_K^\perp}D|\le |D|\). Thus every open normal
ball of radius less than one misses all other points of \(K\), which
gives unit reach by the tangent-ball characterization. Equivalently,
a point at distance below one with two nearest points would lie on a
normal at the first and equidistant from the second, contradicting
this chord inequality.

## One closed filament visiting the disk twice

The horizontal projection of \(K\) is simple and stays at distance at
least \(R/(4\sqrt2)>12\) from the origin. Its interior contains both
\((0,0)\) and \((0,10)\). Indeed the projected ellipse bounds a Jordan
disk containing the origin and its boundary misses the whole radius-12
disk. Erect upward vertical stems at these two positions and two downward
stems far outside the compact projected disk. All four stems have mutual
clearance greater than two and clear \(K\) by more than two. Extend them
straight past the full height range of \(F\), including the focus.
Pair the stems above and below by the two matchings of
[Theorem 008](THEOREM_008.md), using its separated dilated joins beyond
that height range. This produces one closed unit-reach filament \(J\).
The global graph \(F\) over its horizontal image meets its two interior
stems once each, with the same orientation, and misses all the joins
and both exterior stems. Hence \(|\operatorname{lk}(K,J)|=2\).

At the displayed focus the cost in (1) of Theorem 017 is \(1/2\).
It is also the minimum since the whole cylinder has shape norm at most
two. Yet this spanning disk is embedded, so the clean-disk argument of
[Theorem 014](THEOREM_014.md) gives \(L\ge 2\pi+P_2\).
The example isolates a limitation of the normal-map test on a prescribed
disk. It leaves open what other spanning disks, including least-area
disks, can achieve for the same boundary.
