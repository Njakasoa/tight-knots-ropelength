# Theorem 023 — the exact component law from \(10^{14}\) turns

For a component $K$ of a finite Euclidean link of reach at least one, write
$n=\sum_{J\ne K}|\operatorname{lk}(K,J)|\ge1$ and let $I_n$ be the infimum
of its length. Let $P_n$ be the least perimeter of a convex region
enclosing $n$ planar unit disks with disjoint interiors and set
$T_n=2\pi+P_n$, $\kappa=\sqrt{8\pi\sqrt3}$. Then

$$
\begin{aligned}
 I_n &= T_n &&(n\ge10^{14}),\\
 I_n &\ge \sqrt{\kappa^2 n+(80\pi)^2}-80\pi,\qquad
 0\le T_n-I_n<84\pi &&(n\ge1).
\end{aligned}
$$

The [planar construction](THEOREM_008.md) attains $T_n$ even if all turns
must come from the same other filament. The two conclusions therefore hold
also under that requirement. The first unresolved unrestricted count is
142. [Finite counts through 141](THEOREM_021.md) · [Previous threshold](THEOREM_022.md).

## Area at every count

In the parameter disk of a least-area spanning map, the inner collar of
width $h$ has area at most $hL$ for a component of length $L$. A signed
intersection form counts crossings in that collar with bulk density at
most $1/\pi$ and an error bounded in expectation by $3L/2$ on its inner
edge. A single translation also controls the side wall used to count
passages on the rest of the disk. The deep selected passages give intrinsic
Voronoi regions of mean area at least $2\sqrt3$ after auxiliary sites are
included. Accounting for the actual area already used by the collar gives
$A_{\min}(K)\ge2\sqrt3\,n-40L$. The proof treats immersed sheets with
multiplicity and includes the case of an empty deep region.
[Signed collar proof](SIGNED_PLATEAU_COLLAR.md).

By disk isoperimetry $A_{\min}(K)\le L^2/(4\pi)$, so completing the square
gives the stated lower bound. In particular $L>\kappa\sqrt n-80\pi$,
uniformly with the stronger square-root bound for each fixed $n$.
The planar upper bound $T_n\le\kappa\sqrt n+4\pi$ follows from the
[translated triangular-lattice construction](THEOREM_016.md). This proves the
additive estimate at every count.

## Exactness in the tail

Fix $n\ge10^{14}$. If $I_n<T_n$, approximate a strict competitor by a
regular analytic link, restoring unit reach by a dilation tending to one
and retaining $L<T_n$ as in [Theorem 020](THEOREM_020.md). The signed
collar bound places the curve within $0.0145R$ of its first-harmonic
comparison circle of radius $R=L/(2\pi)$ and bounds its integrated
higher-mode tangent energy by 1060. If azimuth already has positive
derivative everywhere, its projection is a degree-one polar graph and
the [simple-shadow theorem](SHORT_CROSSING_DIAGRAMS.md) gives $L\ge T_n$.

Otherwise replace arcs by chords using successive bisections of arclength.
At depth 19 all remaining arcs are retained. For the replacements with
$\ell_i S_i/2>1/100$, let $S_*$ be their total length saving. Here
$\ell_i$ is the arc length and $S_i$ its excess over the chord. At a
reversal of azimuth, curvature at most one forces a replacement in this
class with $S_i>0.1$. In total $0.1<S_*<3400$. The repaired boundary
encloses a graph in a CAT(0) cone. [Scales, frame and reversal](SIGNED_DYADIC_SCALES.md).

Select separated crossings in this cone by translating a prism. For an
arc with $\ell_i S_i/2\le1/100$ the full linear interpolation to its chord
lies within $0.1$ of the arc. Its wall and interpolation consequently
introduce no passage loss. Reattach a planar majorizing cap along each
such chord. This restores the arc to the boundary while preserving the
distances already established in the cone. The resulting boundary has
length $L-S_*$, and its planar majorization has room for $m=n-k$ centers
at separation and boundary clearance two. [Counting and cap gluing](RESTORED_CHORD_PASSAGES.md).

The sum of the loss estimates over the costly chords satisfies
$k<1\,600\,000 S_*$, whence $m>0.99n$. For an optimal $m$-center hull,
its perimeter is $p=P_m-2\pi\ge2\pi(\sqrt m-1)>6\sqrt n$.
For $k>0$, row insertion with stride $2.01$, batch $\lfloor p/100\rfloor$
and buffer $\sqrt p$ gives

$$
 P_n-P_m\le 26k/p+34/\sqrt p < 0.70 S_*+0.005 < 0.75 S_*.
$$

For $k=0$ the perimeter increase is zero. In both cases
$L\ge T_m+S_*>T_n$, contradicting the strict competitor.
[Row construction](PACKING_ROW_INSERTION.md) ·
[Bounds on every repair scale and row parameters](SIGNED_DYADIC_SCALES.md) ·
[Rational certificate](../experiments/certify_signed_collar_packing.py) ·
[Independent interval checks](../tests/test_signed_collar_packing.py).
