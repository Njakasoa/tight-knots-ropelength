# The least single-lattice center perimeters at 149 and 150

Write $p_{\rm lat}(n)$ for the least perimeter of the convex hull of
$n$ points on the triangular lattice of spacing two. Then
$$
 p_{\rm lat}(149)=46+18\sqrt3,\qquad
 p_{\rm lat}(150)=34+22\sqrt3+2\sqrt7.
$$
They exceed $2\sqrt{\pi(\pi(n+1)+1.295)}$, the center-perimeter
threshold in [Theorem 028](THEOREM_028.md), by $0.11826096\ldots$
and $0.08223292\ldots$ respectively. Thus every single-lattice packing
misses this test at both counts. For unrestricted spatial components
the same numbers give upper bounds on $T_n-I_n$, using these feasible
planar hulls. The exact spatial minima remain open.

At 150, a rational packing with free centers has center-hull perimeter
below $77.39104$. It improves the exact lattice minimum by more than
$0.00558$. Consequently **no optimal planar 150-center packing lies on
a single triangular lattice of spacing two**. The witness sharpens the
spatial bound to $0\le T_{150}-I_{150}<0.07666$.

## Upper bounds

Use axial coordinates $(i,j)$ in the physical basis $(2,0),(1,\sqrt3)$.
At 149 start with $0\le i,j\le14$, $7\le i+j\le20$, which has 161 sites.
In cyclic order cut depth two at three corners and depth one at the
other three. A depth-$k$ cut joins the sites $k$ steps out on the two
sides, removes $k(k+1)/2$ sites, and saves $k(4-2\sqrt3)$ in perimeter.
This leaves $161-3\cdot3-3=149$ sites, with perimeter
$82-9(4-2\sqrt3)=46+18\sqrt3$.

At 150 start with the [151-site hexagon](THEOREM_028.md). Remove
its vertex $(-7,2)$. The neighboring sites $(-7,3)$ and $(-6,0)$
are now joined by a hull edge. This replaces lengths $2$ and
$2\sqrt3$ by $2\sqrt7$, giving the stated perimeter. The certificate
enumerates every lattice site inside both listed hulls.

## Lower bounds

We use the [axial hexagon and corner decomposition](TRIANGULAR_WITNESS_92.md).
The sum $W$ of the lattice widths in $i,j,i+j$ gives a containing tight
hexagon with perimeter $2W$ and at most
$N(W)=\lfloor W^2/12+W/2+1\rfloor$ sites. Projection gives $p\ge\sqrt3 W$.
Capacity rules out $W\le39$, and projection rules out any improvement
for $W\ge45$. Collinear centers already have perimeter at least $4(n-1)$
using the doubled-segment convention.

At a nonempty corner write $A=(-u,0)$ and $B=(0,v)$ in the local
incoming and outgoing step basis. Put $H=u+v$. A cut discards at least
$H-1$ sites on the original sides and saves at most $(2-\sqrt3)H$,
since its chain length is at least $|A-B|=\sqrt{3H^2+(u-v)^2}$.
The discarded corner sets are disjoint. For $40\le W\le44$ the existing
[integer corner-chain enumeration](../experiments/certify_collar_counts.py)
relaxes all compatibility conditions between the six corners. Its upper
bound on their combined saving, with at most $N(W)-n$ sites lost, gives
the following lower bounds, rounded **down**. The two symbolic entries
are established below.

| $W$ | 149 sites | 150 sites |
|---:|---:|---:|
| 40 | 77.32050 | 77.85640 |
| 41 | $46+18\sqrt3$ | 77.54021 |
| 42 | 77.22402 | $34+22\sqrt3+2\sqrt7$ |
| 43 | 77.96152 | 78.15222 |
| 44 | 78.54452 | 78.71712 |

At $(n,W)=(149,41)$ at most twelve sites can be discarded. Summing
$H-1$ over at most six nonempty corners gives $\sum H\le18$. Therefore
$p\ge82-18(2-\sqrt3)=46+18\sqrt3$.

At $(150,42)$ at most nineteen sites can be discarded and $\sum H\le25$.
If $\sum H\le24$, $p\ge84-24(2-\sqrt3)>34+22\sqrt3+2\sqrt7$.
If $\sum H=25$, there are six nonempty cuts, and all discarded sites
lie on the axial sides. Choose a corner with odd $H$. Its chain length
exceeds $\sqrt3 H$ by at least $2\sqrt7-3\sqrt3$.

Indeed, if $\min(u,v)=1$, then $H\ge3$ and the direct chord has excess
$$
 g(H)=H\left(\sqrt{3+(1-2/H)^2}-\sqrt3\right)\ge g(3)=2\sqrt7-3\sqrt3 .
$$
Both factors of $g$ are nonnegative and increasing for $H\ge2$.
Otherwise $u,v\ge2$ and one is at least three. The point $X=(-1,1)$
lies strictly inside the triangle $A,0,B$, since $1/u+1/v<1$.
It is interior to the old hexagon and hence retained. The convex cap
between the replacement chain and $AB$ contains the triangle $AXB$
(as in the [142-site proof](TRIANGULAR_WITNESS_142.md)). Monotonicity
of convex perimeter, subtracting the common chord, bounds the chain by
$|A-X|+|X-B|$. These lengths are $\sqrt3 u+g(u)$ and $\sqrt3 v+g(v)$.
The excess is again at least $g(3)$. This proves
$$
 p\ge84-25(2-\sqrt3)+2\sqrt7-3\sqrt3=34+22\sqrt3+2\sqrt7 .
$$
Both witnesses attain their respective lower bounds.
[Witnesses, width comparisons and directed spatial gaps](../experiments/certify_lattice_149_150.py).

## A shorter planar hull at 150

The [150 rational centers](../experiments/witnesses/150_center_hull.csv)
have common denominator $100000$. The least squared distance numerator
over all $\binom{150}{2}=11175$ pairs is $40000514112>4(100000)^2$.
The integer orientation test gives 25 hull vertices. For each consecutive
edge of squared integer length $m$, round $\sqrt{10^{12}m}$ up to the
next integer and sum. After division by $10^{11}$ this bounds the center
perimeter by $77.39103837682$. Comparing with the two exact radicals
above and the threshold in Theorem 028 gives the asserted strict bounds.

The numerical search started from the coordinates in Eckard Specht's
[Packomania circle-container entry](https://www.packomania.com/cci/cci150.html).
After scaling to minimum separation two, the [perimeter optimizer](../experiments/search_collar_off_lattice.py)
took successive step limits $0.25,0.16,0.10,0.06,0.035,0.02,0.01,0.005$,
with up to 500 iterations per step. The exact verifier checks the supplied
coordinates independently of this search.
