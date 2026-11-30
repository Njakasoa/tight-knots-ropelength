# Repeated linking in a slab, including self-crossing projections

The later [Theorem 018](SHORT_CROSSING_DIAGRAMS.md) proves the exact law
up to total width $2\sqrt3$ and gives a stronger bound up to width four.
The projection argument below is retained as the earlier estimate.

Let the union of the filaments have reach at least one. Suppose one
component $K$ stays within distance $h<2$ of a plane. Its projection
may cross itself. Let $n=\sum_{J\ne K}|\operatorname{lk}(K,J)|\ge1$ and
write $P_n$ for the least perimeter enclosing $n$ unit disks with
disjoint interiors. For $c=\sqrt{4-h^2}$ and $s=\min(1,c/\sqrt2)$,
the component satisfies

$$
                 L(K)\ \ge\ sP_n+2\pi(c-s).
$$

For $h\le\sqrt2$ this is $P_n+2\pi(\sqrt{4-h^2}-1)$. The additive
loss against the planar bound is at most $2\pi(2-\sqrt{4-h^2})$,
independent of the number of times any other strand links $K$.

## Decomposing the shadow

Flatten $K$ vertically, keeping the other filaments fixed. Points of $K$
move by at most $h<2$, so the flattened closed path has the same linking
numbers with every $J$. Its length is at most $L(K)$. Given small
$\epsilon>0$, approximate this parametrized path uniformly within
$\epsilon$ by a polygonal loop in general position, of length at most
$L(K)+\epsilon$. Take chords along a sufficiently fine partition and then
perturb the finitely many planar vertices by arbitrarily small amounts.
The straight homotopy from the shadow to the polygon avoids the other
filaments since $\epsilon<2-h$.

Subdivide the oriented polygon edges at crossings. In the resulting
finite planar graph each vertex has as many edges entering as leaving.
Following directed edges until a vertex repeats extracts a simple cycle.
Removing its edges preserves the balance, so iteration decomposes the
whole polygon into simple oriented Jordan polygons $B_\ell$. Lengths
add and the oriented one-chains add, including at common vertices.
Consequently, with $n_\ell=\sum_J|\operatorname{lk}(B_\ell,J)|$,
one has $\sum_\ell n_\ell\ge n$ by the triangle inequality for linking
numbers. At least one summand is positive.

## Packing within each simple cycle

Fix a cycle $B_\ell$ with $n_\ell>0$. Every point of the original shadow
is horizontally at least $c$ from every planar point $P$ on another
filament: the point of $K$ above that shadow point is at spatial distance
at least two from $P$ and has height at most $h$. Thus $P$ is at least
$d=c-\epsilon$ from $B_\ell$. Set $r=\min(1,d/\sqrt2)$, taking
$\epsilon<c$. Use the phase of the oriented Jordan polygon from
[Theorem 008](THEOREM_008.md). For a filament $J$ with nonzero degree
$m=|\operatorname{lk}(B_\ell,J)|$, choose one point at each of the $m$
distinct phase levels modulo $m$ on the negative real ray. They all lie
in the plane, inside $B_\ell$.

If two of these points $P,Q$ were less than $2r$ apart, then for every
$X\in B_\ell$ and $Y=(1-t)P+tQ$ on the open chord,
$$
 |Y-X|^2=(1-t)|P-X|^2+t|Q-X|^2-t(1-t)|P-Q|^2
          >d^2-r^2\ge r^2.
$$
The endpoints also have boundary distance greater than $r$. The chord
stays inside the Jordan domain. Each point of the chord is within
$|P-Q|/2<r\le1$ of $J$. Its nearest-point projection joins the endpoints
on $J$. The homotopy to that path moves every chord point by less than
$r$, and therefore avoids $B_\ell$. This contradicts the distinct
phase residues, since the chord has constant phase. Points selected
on distinct filaments are already at distance at least two.

The $n_\ell$ centers are thus $2r$-separated with boundary clearance $d$.
If $C$ is their convex hull and $D$ the closed unit disk, the convex
hull of the Jordan domain contains $C+dD$. The body $C+rD$ contains
$n_\ell$ disks of radius $r$ with disjoint interiors. The parallel-body
formula yields $L(B_\ell)\ge rP_{n_\ell}+2\pi(d-r)$.

## Adding the cycle bounds

The packing perimeters are nondecreasing and subadditive. For the
second assertion translate two minimizing convex packing hulls until
they touch, with their interiors in opposite open half-planes. Their
disk interiors are still disjoint. Tracing both boundaries from the
contact point gives a closed walk of length $P_i+P_j$ whose convex
hull encloses all $i+j$ disks. The perimeter of the convex hull of
a rectifiable closed walk is at most its length, by the projection
formula for convex perimeter. Hence $P_{i+j}\le P_i+P_j$.

Sum over all positive $n_\ell$. Since $d-r>0$, the polygon has length
at least $rP_n+2\pi(d-r)$. Let $\epsilon$ decrease to zero to obtain
the asserted inequality. At $h=0$ it recovers the sharp planar law.
