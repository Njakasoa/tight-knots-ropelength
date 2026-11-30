# Theorem 008 — a sharp packing law for a planar link component

Assume the union of the embedded closed filaments has reach at least one
in three dimensions.
Let $K$ be a planar component, let $J_i$ be the other components and
let $n=\sum_i|\operatorname{lk}(K,J_i)|\ge1$. Let $P_n$ be the minimum
perimeter of a planar loop containing $n$ unit disks with disjoint
interiors. Then

$$
                     L(K)\ \ge\ 2\pi+P_n .                 \tag{1}
$$

For each $n$ the right side is the attained minimum of the **length of the
planar component** even if there is just one other component, constrained
to have linking number $n$. Its length is free in this optimization.
For example the planar-component infimum for linking number two is
$4\pi+4$. For a component of unrestricted shape Cantarella, Kusner and
Sullivan proved $2\pi+2\pi\sqrt n$ and asked how to extract disjoint
unit disks from repeated punctures. Klotz repeats the open case for
$T(pQ,Q)$ with $p>1$. [CKS, Theorems 10–11 and following
remark](https://arxiv.org/pdf/math/0103224#page=12) ·
[Klotz, §5](https://arxiv.org/html/2611.14234v1#S5).

## Counting repeated passages through a planar domain

Write $D$ for the closed Jordan domain bounded by $K$ in the plane $z=0$.
Let $d$ be signed planar distance to $K$, negative inside. On the
complement of $K$ the continuous circle-valued function

$$
       \Phi(X,Y,Z)=\frac{d(X,Y)+iZ}{|d(X,Y)+iZ|}
$$

has degree on an oriented closed curve equal to its linking number
with $K$, up to an overall sign. In fact the inverse image of $-1$ is
the interior of $D$. For a curve transverse to the plane its signed
crossings there compute both degrees, with the same overall orientation
convention. An arbitrarily small perturbation in the complement establishes
the identity for all curves.

Consider one $J$ of absolute degree $m>0$ and choose the orientation so
its degree is positive. In a continuous real lift of the phase during one
circuit choose points at $m$ levels $\pi+2\pi l$ with distinct residues
$l\bmod m$. Such levels occur by the intermediate value theorem. The
selected points lie in $D$ and are pairwise at least two apart. Indeed
if $P,Q$ had distance less than two, the planar chord $PQ$ would lie
in the interior of $D$, since each endpoint is at least two from $K$.
Each point of the chord is at distance less than one from $P$ or $Q$.
Its nearest point on the link varies continuously, so the projected path
joins $P$ and $Q$ on $J$. Straight interpolation between the chord
and its nearest-point path avoids $K$: every interpolation point lies
at distance less than one from the corresponding point of $J$ and
$\operatorname{dist}(J,K)\ge2$. Therefore the real phase increments on
both paths, with common starting lift, agree. The chord has constant
phase. On $J$, the phase increment in turns between $P,Q$ is congruent
to their different level indices modulo $m$. This contradiction proves
the separation, also for tangencies or repeated crossings of the plane.

Points chosen on different components have mutual distance at least two
by unit reach. Each of the resulting $n$ points lies at least two from
the boundary of $D$, so its closed radius-two planar disk lies in $D$.
Let $C$ be the convex hull of the centers and $B$ the planar unit disk.
The convex hull of $D$ contains $C+2B$. Perimeter is monotone under
convex inclusion, convexification of a Jordan curve does not increase
perimeter, and the parallel-body formula gives
$\operatorname{per}(C+2B)=\operatorname{per}(C+B)+2\pi$.
This also holds for a point or segment by taking a parallel neighborhood.
The body $C+B$ encloses $n$ unit disks and proves (1).

## Recovering the bound with one linked filament

Take $n$ two-separated centers $c_i$ with $\operatorname{per}(C+B)=P_n$.
Such a set exists: convexification reduces the packing problem to these
parallel hulls; fixing the first center at the origin bounds the others
in any minimizing sequence by half the perimeter. Compactness and
continuity of convex perimeter yield a minimizer. Use
$K=\partial(C+2B)$. This $C^{1,1}$ convex parallel curve has reach at
least two: exterior projection is unique and inside its collar the
unique nearest point on $C$ determines the outward normal ray. Its
length is exactly $2\pi+P_n$.

Erect one upward vertical strand through each center and one
downward strand per center through auxiliary points outside $D$. Choose
the latter far enough that all $2n$ stems have planar pair distances
at least two and all exterior stems clear $K$ by that much.
Use vertical stems across $|z|\le4$. Join the tops in pairs (up $i$ to
down $i$) and the bottoms in the cyclic matching (down $i$ to up $i+1$).
This makes one closed filament which crosses $D$ exactly $n$ times,
all with the same sign.

Here are clearance details for the joins. For each of the two matchings
in the appropriate half-space, take disjoint smooth arcs joining the
prescribed planar endpoints with straight vertical collars. Such a
finite matching can be drawn with polygonal arcs in the open half-space
in general position (one-dimensional arcs in dimension three), then
rounded in disjoint small neighborhoods. Its extension by disjoint
vertical half-lines on the opposite side has positive reach: on a fixed
compact part this follows from smooth embeddedness, and beyond the
collars the ends are straight and separated. Dilate each such template
by a factor $B_0$ large enough to give reach greater than two. It now
starts at the horizontally enlarged endpoints $B_0q_i$, where $q_i$
range over all stems. Translate the two templates to sufficiently
distant top and bottom planes.

Between each original stem and its corresponding enlarged endpoint use
graphs $(\lambda(z)q_i,z)$ with $\lambda(z)=\cosh g(z)$. Change $g$
smoothly from zero to $\operatorname{arcosh} B_0$, with constant
collars of length four at both ends. Put $R=B_0\max_i |q_i|+1$.
Extending the transition in height makes $R|g'|\le1$, horizontal
speeds below $1/2$ and horizontal accelerations below $1/2$. On the
convex cylinder $|X|\le R$ the map $(X,z)\mapsto X/\lambda(z)$ is
1-Lipschitz, since its squared derivative norm is at most
$$
 \lambda^{-2}+R^2(\lambda')^2/\lambda^4
 \le\lambda^{-2}+(\lambda^2-1)/\lambda^4\le1 .
$$
This map sends each entire stem to its original center $q_i$.
Distinct stems therefore retain distance at least two even if their
starting separation equals two exactly.
On the same graph the tangent has strictly positive dot product with
any forward secant because its horizontal speed is below $1/2$.
Its curvature is below one. A chord shorter than two crossing a join
lies on the straight collars or in the extension of the same template.
These checks exclude curvature above one and doubly critical chords
shorter than two throughout. The top and bottom transitions clear $K$
by height. This gives unit-radius tubes, while all changes of length
needed for the connections occur on $J$. This attains (1) for $L(K)$.

## Exact attainment for two turns

For $n=2$ the minimum two-disk hull is a stadium of perimeter
$2\pi+4$, since the two centers have distance at least two. Equality
in (1) is attained by the following two-component link. Take $K$ to
be the boundary of the radius-two parallel body of the segment from
$(-1,0)$ to $(1,0)$ in $z=0$. At $z=0$ use two upward stems at
$(\pm1,0)$ and two downward stems at $(\pm1,8)$. Between $z=-32$
and $z=8$ the outside stems are vertical. The inner stems have horizontal
positions $\pm(\cos\theta,\sin\theta)$, where $\theta=0$ above $z=-8$,
$\theta=\pi$ below $z=-24$, and on the transition

$$
 s=(-8-z)/16,\qquad \theta=\pi(3s^2-2s^3).
$$

At both terminal planes join a stem at $(x,0)$ to $(x,8)$ by a
semicircle of radius four in the plane of constant $x$, above $z=8$
or below $z=-32$ respectively. The half-turn interchanges the inner
stems at the bottom. Following the two matchings therefore traverses
one closed component $J$. Its upward intersections with $D$ have the
same sign, and its two downward intersections are outside $D$.

The maximum angular speed $b=3\pi/32$ is below $1/3$, and
$|\theta''|\le6\pi/16^2$. For opposite inner stems at height difference
$d$ their squared distance is $d^2+4\cos^2(\Delta\theta/2)
\ge4+(1-b^2)d^2$. A single inner stem has curvature at most
$b^2+6\pi/16^2<1$ and every nontrivial forward secant has positive
dot product with the forward tangent since $b<1$. The outer stems
are two apart and stay at horizontal distance at least seven from
any inner stem. Within two of a joining plane the stems are straight.
Each cap with its two parallel rays has reach at least four: it is the
boundary of the planar radius-four parallel neighborhood of a ray.
The two such capped pairs in one end lie in parallel planes distance
two apart. The two ends and the twist transition have vertical gaps
exceeding two. These checks cover every chord shorter than two and
every curvature constraint. At $z=0$ the distance from an inner
stem to $K$ is exactly two, and on the straight portion at height $z$
the distance is $\sqrt{4+z^2}$. Outside stems clear $K$ by at least
six. Hence the union has reach exactly one and $L(K)=4\pi+4$.
[Exact dimension, matching and derivative checks](../experiments/certify_planar_double.py).

## A sufficient condition for a nonplanar spanning disk

There is a related selection argument if $K$ is an unknot and a
parametrized spanning disk $F$ for $K$ satisfies
$F(\operatorname{int}D^2)\cap K=\varnothing$. Self-intersections of
the interior with itself are allowed. Use the cyclic $m$-fold branched
cover of $S^3$ over $K$, where $m=|\operatorname{lk}(K,J)|$.
Both the covering space and the base are $S^3$ because $K$ is an
unknot. The complement of the branch circle has first homology
$\mathbb Z$ and the covering sends its generator to $m$ times the
downstairs generator. These facts follow from the model
$(z,w)\mapsto(|z|e^{im\arg z},w)$ on the unit sphere in $\mathbb C^2$
with branch set $z=0$.

The preimage of $J$ consists of $m$ components mapping homeomorphically
onto $J$. Each has linking number $\pm1$ with the branch circle.
The interior of $F$ lifts because it is simply connected; the lift
extends continuously to the boundary since each branch point has a
single preimage and the covering space is compact. The lifted disk
spans the branch circle once. Every lifted component of $J$ therefore
meets this disk. Choose one preimage in the parameter disk for each.
If a path of physical length less than two in the spanning disk joined
two selected points, it stays within distance less than one of $J$ by
using the nearer endpoint. Its nearest-point homotopy onto $J$ avoids
$K$, so its lift has endpoints on the same lifted component, a
contradiction. The selections are intrinsically two-separated.

For an intrinsically planar spanning cone of the kind used in CKS
with this additional interior condition, the selected points give
disjoint intrinsic unit disks, and the CKS comparison gives (1).
Indeed the boundary is at least two from every center. A short
developed segment from a center cannot leave the disk across its
boundary. For arbitrary nonplanar spanning disks the conclusion here
is intrinsic separation alone. The flat cone provided by CKS need
not have its interior disjoint from $K$. Another sufficient condition
uses separate pieces inside a tube around each linked strand.
[Tube-patch criterion](MULTIPLICITY_CRITERION.md).

A Plateau disk and metric majorization give the same perimeter law
whenever $K$ has total curvature at most $4\pi$, including nonplanar
components. [Total-curvature extension](LOW_CURVATURE_MULTIPLICITY.md).

A component whose height in some direction runs monotonically from its
minimum to its maximum along each of two arcs satisfies the full packing
bound. This includes one-to-one convex shadows at arbitrary total
curvature. [Bridge-position proof](BRIDGE_MULTIPLICITY.md).

For any component within height $\sqrt2$ of a plane the loss is at most
an additive constant independent of linking multiplicity. Its shadow can
cross itself. The proof splits a planarized shadow into oriented cycles.
[Near-planar bound](NEAR_PLANAR_MULTIPLICITY.md).
