# Repeated linking for a component close to a plane

Let the union have reach at least one. Suppose one component $K$
projects one-to-one onto a planar Jordan curve $K_0$ and every point
of $K$ lies within height $h<2$ of the projection plane. Let
$n=\sum_{J\ne K}|\operatorname{lk}(K,J)|\ge1$. Put
$c=\sqrt{4-h^2}$ and $s=\min(1,c/\sqrt2)$. Then

$$
                 L(K)\ \ge\ sP_n+2\pi(c-s).
$$

In particular, for $h\le\sqrt2$ the lower bound is
$P_n+2\pi(\sqrt{4-h^2}-1)$. The loss against the planar bound is at
most $2\pi(2-\sqrt{4-h^2})$, independent of linking multiplicity.
There is no bound on the total curvature of $K$ in this assertion.

Flatten $K$ to $K_0$ vertically. This homotopy avoids every $J$ since
it moves points of $K$ by less than two. Therefore the phase function
of [Theorem 008](THEOREM_008.md), defined using the planar Jordan
domain of $K_0$, has the required degree on $J$. Choose the same
residues on the negative real ray of this phase. Each selected point
$P$ lies in the plane and inside the Jordan domain. For every
$X\in K_0$ the point above it on $K$ has height at most $h$ in
absolute value and distance at least two from $P$. Thus $|P-X|\ge c$.

Suppose two selected residues on one component gave points $P,Q$
at distance $d<2s$. For $Y=(1-t)P+tQ$ and every $X\in K_0$,

$$
 |Y-X|^2=(1-t)|P-X|^2+t|Q-X|^2-t(1-t)d^2
      > c^2-s^2\ \ge\ s^2 .
$$

At either endpoint the same strict lower bound follows from
$|P-X|,|Q-X|\ge c>s$. The chord stays inside the Jordan domain.
Its distance to the original link is at most $d/2<s\le1$.
The unique nearest-point projection of the chord joins $P$ to $Q$ on
$J$, since its image is connected. The homotopy to that projected path
stays within $d/2$ of the chord and hence avoids $K_0$. This contradicts
the distinct phase residues as in Theorem 008. Points on different
components are separated by at least two in space. The resulting
planar centers are $2s$-separated with boundary distance at least $c$.

If $C$ is the convex hull of these centers and $B$ the planar unit disk,
the convex hull of the Jordan domain contains $C+cB$. The smaller
body $C+sB$ contains $n$ disks of radius $s$ with disjoint interiors.
Monotonicity of convex perimeter and the parallel-body formula yield
$L(K)\ge L(K_0)\ge\operatorname{per}(C+cB)\ge sP_n+2\pi(c-s)$.
At $h=0$ this is the planar theorem. At fixed $h\le\sqrt2$ the
multiplicity packing contribution $P_n$ retains its full coefficient.
