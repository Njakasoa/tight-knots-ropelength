# The exact single-lattice center perimeter at 142

Among 142 sites of one triangular lattice of spacing two, the least
perimeter of the convex hull of the centers is

$$
                         p_{\rm lat}(142)=44+18\sqrt3 .
$$

This exceeds the unrestricted collar-test budget $2\pi\sqrt{143}$ by
between $0.04094$ and $0.04095$. In particular the actual spatial optimum
and the actual planar packing value obey

$$
 0\le(2\pi+P_{142})-I_{142}
 \le 44+18\sqrt3-2\pi\sqrt{143}<0.04095.                   \tag{1}
$$

Indeed the lattice construction gives $2\pi+P_{142}\le4\pi+p_{\rm lat}$,
and [Theorem 021](THEOREM_021.md) gives the lower bound by the minimum
of $2\pi+P_{142}$ and $4\pi+2\pi\sqrt{143}$. The positive lattice gap in
the test does not determine the sign of the spatial saving in (1).

## A witness

Use axial coordinates $(i,j)$ in a basis of two length-two vectors at
$60^\circ$. Start with $0\le i,j\le13$ and $6\le i+j\le20$. The square
has 196 sites and the two omitted corner triangles contain 21 each, leaving
154. Its tight hexagon has widths $13,13,14$ and perimeter 80. At three
consecutive corners cut the diagonal joining the points two lattice steps
out on each incident side. At the other three do the same one step out.
Adjacent cuts fit since each original side has at least six steps. A cut
of depth $k$ removes $k(k+1)/2$ sites, keeping all sites on the cut line.
The remaining count is $154-3\cdot3-3=142$. Each cut replaces length $4k$
by $2\sqrt3\,k$. The depths sum to nine, giving $44+18\sqrt3$.

## The lower bound

For a competing noncollinear lattice hull write $W$ for the sum of its
widths in $i,j,i+j$. Its tight axial hexagon has perimeter $2W$ and at
most $N(W)=\lfloor W^2/12+W/2+1\rfloor$ sites. The center perimeter is
at least $\sqrt3 W$ by directional projection. The difference between
the hexagon and the center hull consists of at most six convex corner
cuts, disjoint in the discarded sites. These statements, including
degenerate axial sides and corners, follow from the
[axial hull and corner decomposition](TRIANGULAR_WITNESS_92.md).
Collinear centers already need perimeter at least $4(142-1)$.
Capacity excludes $W\le38$ and the projection lower bound excludes
$W\ge44$ from improving the witness.

At a nonempty cut use the incoming and outgoing axial directions as
coordinates (length two, mutual angle $60^\circ$). The old corner is
the origin and the new chain joins $A=(-u,0)$ to $B=(0,v)$, $u,v\ge1$.
Write $H=u+v$. The cut discards at least $H-1$ sites on the two old sides.
Its length is at least $|A-B|=\sqrt{3H^2+(u-v)^2}\ge\sqrt3 H$.
Thus the perimeter saving on this corner is at most $(2-\sqrt3)H$.
If $b=N(W)-142$, summing gives $\sum H\le b+\min(b,6)$. In particular

| $W$ | $b$ | Lower bound on the center perimeter |
|---|---:|---|
| 39 | 5 | $78-10(2-\sqrt3)$ |
| 40 | 12 | $80-18(2-\sqrt3)=44+18\sqrt3$ |
| 41 | 19 | $82-25(2-\sqrt3)$ |
| 43 | 34 | $86-40(2-\sqrt3)$ |

The other three entries strictly exceed the witness. It remains to check
$W=42$, where $b=27$. If $\sum H\le32$, the lower bound is
$84-32(2-\sqrt3)>44+18\sqrt3$. Otherwise $\sum H=33$ and every one of
the 27 available deletions is on an axial side: there are six nonempty
cuts and each discards exactly $H-1$ sites. Some corner has $H\ge6$.
We claim its chain has length greater than $\sqrt3 H+1/12$.

If $\min(u,v)=1$, the excess in the direct chord is
$(H-2)^2/(\sqrt{3H^2+(H-2)^2}+\sqrt3 H)$, at least
$(H-2)^2/((2+\sqrt3)H)>1/12$ for $H\ge6$.
Otherwise consider the lattice point $X=(-1,1)$. Since
$1/u+1/v<1$, it is strictly inside the triangle with vertices $A,0,B$.
It lies in the axial hexagon by convexity. It cannot be discarded:
it is interior to the hexagon, whereas all discarded sites are on axial
sides. It must therefore belong to the retained hull. On the corner side
of $AB$, the convex cap bounded by the new chain and $AB$ contains
the triangle $AXB$. Monotonicity of perimeter, subtracting the common
chord, bounds the chain length below by $|A-X|+|X-B|$.
For $t=u,v$ the corresponding summand is

$$
 2\sqrt{t^2-t+1}=\sqrt{3t^2+(t-2)^2}
 \ge\sqrt3 t+\frac{(t-2)^2}{(2+\sqrt3)t}.
$$

At least one $t$ is at least three. Then $(t-2)^2/t\ge1/3$ and
$3(2+\sqrt3)<12$. This proves the claim. Hence at $W=42$ the perimeter
exceeds $84-33(2-\sqrt3)+1/12>44+18\sqrt3$. This exhausts the possible
widths. [Certificate](../experiments/certify_lattice_142.py) ·
[Independent checks](../tests/test_lattice_142.py).
