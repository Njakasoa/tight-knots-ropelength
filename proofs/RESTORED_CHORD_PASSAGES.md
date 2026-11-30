# Restoring the boundary above short chord deviations

Let a component $K$ of a unit-reach link have length $L$ and total absolute
linking number $n$. Use the setting of the [original graph passage proof](ORIGINAL_GRAPH_PASSAGES.md).
Replacing disjoint parameter arcs by their endpoint chords produces a simple
polar graph boundary in the full CAT(0) cone $Z$, whose realization contracts
distances. Its bounded disk $D$ is the graph of a globally $1/2$-Lipschitz
height $h$ restricted to a Jordan domain $U$. Chords have positive length.
Write $\ell_i$ for the original arc length and $S_i$ for the length saved.
Call a chord *costly* if $\ell_i S_i/2>1/100$ and put $S_*=\sum_{\rm costly}S_i$.
There exist $0\le m\le n$ and $k=n-m$ such that

$$
 k\le\sum_{\rm costly}\left(\tfrac92 A_i+\tfrac{99}2\ell_i+288\right),
 \qquad L-S_*\ge2\pi+P_m\quad(m\ge1).                       \tag{1}
$$

Here $A_i\le\ell_i^{3/2}\sqrt{S_i/6}$ is the parametrized area of the
straight interpolation between the arc and its chord. In particular, if
every replacement satisfies $\ell_i S_i/2\le1/100$, then $L\ge2\pi+P_n$
for every positive $n$ for which such a repair exists.

## Which intersections enter the count

Parametrize an arc $x$ by arclength and its chord $y$ on the same interval
by constant velocity $V$. Writing $u=|x-y|$ gives $u(0)=u(\ell)=0$ and
$\|u'\|_2^2\le\int|x'-V|^2=\ell(1-|V|^2)\le2S_i$.
The identity $u(s)=\int(\mathbf1_{[0,s]}-s/\ell)u'$ gives
$\|u\|_\infty\le\sqrt{\ell S_i/2}$.
In the linear interpolation the arclength-direction derivative has norm
at most one, so its area is bounded by
$\int u=\int(\ell/2-s)u'\le\ell^{3/2}\sqrt{S_i/6}$.
For every chord outside the costly set its points and the whole interpolated
surface lie within $1/10$ of the paired original arc points. Hence these
surfaces and chords have distance at least $19/10$ from each other filament.

Attach the interpolated surfaces to the graph disk as oriented chains to
obtain boundary $K$. Translate the chain and the prism over the graph by a
common vector $|v|<r=1/3$. Use the prism of vertical half-height $H=3/2$.
The noncostly surfaces miss the filaments, as do the walls over their
chords and over unchanged arcs since $r+H<19/10$. The translation average
in the [original graph proof](ORIGINAL_GRAPH_PASSAGES.md) bounds the
unsigned intersections with the remaining surfaces and walls by
$(9/2)\sum_{\rm costly}(A_i+3\ell_i)$ for a single generic translation.
It applies to parametrized surfaces, including the ruled interpolations.
Indeed the area formula gives density at most $2\arcsin r/(4\pi r^3/3)$,
which is less than $9/2$. The signed middle crossings on each filament
are bounded in absolute value by the number of opposite-cap arcs plus its
wall incidences. The linking numbers are unchanged by translating $K$.

Discard an opposite-cap arc if any of it projects within $7/3$ of the
projection of a translated costly chord and assign it to one such chord.
The indicated point of the arc is then within spatial distance
$\sqrt{(7/3)^2+(H+7/6)^2}=\sqrt{113}/3<4$ of this chord.
On the arc the relative height changes by three and has Lipschitz constant
$c=\sqrt{5/4}$, so the arc has length greater than two. A unit subarc on one
side of the indicated point is within distance five of the chord. Distinct
assigned arcs have disjoint interiors. Their open normal disks of radius
$t<1$ are disjoint and have volume $\pi t^2$ per unit length. They fit
in the radius-six neighborhood of the chord, of volume at most
$\pi(36\ell_i+288)$. Letting $t$ increase to one proves the loss estimate
in (1), since $36+27/2=99/2$. If necessary keep at most $n$ arcs.

## Crossings in the original cone

On each retained arc the original relative height $z-h(p)$ changes sign,
because the translated middle differs vertically by at most $cr<H$.
Take a zero. Its projection $p$ lies in $U+v_{xy}$. If $p$ is outside
$U$ or on its boundary, the segment to $p-v_{xy}$ reaches $\partial U$
within $r$. The corresponding original boundary point lies within $cr$
of the zero. An unchanged arc or noncostly chord would violate its spatial
clearance, and a costly chord would have translated projection within
$2r<7/3$ of the zero. Thus the zero belongs to the interior of $D$.
It is at least two from $K$, at least $19/10$ from the noncostly chords
and farther than $7/3-r=2$ from every original costly chord.

Two selections on distinct filaments are two-separated by realization.
For two selections on the same filament $J$, suppose a path of length
less than two connects them in $Z$. Both endpoints have boundary
distance at least $19/10$, so a visit to $\partial D$ is impossible.
At every realized point $y$ of the path, $a=\operatorname{dist}(y,J)<1$
by measuring from the nearer endpoint. The nearest-point projection to
$J$ is continuous. The path and the segments from $y$ to its nearest point
stay inside the translated prism. In fact at segment distance $u\le a$
the translated relative height has magnitude at most $c(u+r)<H$. At a
side wall above an unchanged arc or noncostly chord its original middle
point would be within
$r+c(u+r)+(a-u)\le r+c(1+r)<19/10$ of $J$. A costly wall cannot be
reached either, since the nearer selected endpoint projects farther than
$7/3$ from it and the path to $y$ followed by the normal segment travels
less than two. Applied first with $u=0$, the same first-exit argument
places the original path in the translated footprint. Projecting the path
therefore connects two distinct components of $J$ inside the prism.
This contradiction proves separation in the full cone.

## Restoring clearance by gluing caps

For each noncostly chord majorize the original spatial arc followed by its
reversed chord in Euclidean space. Reshetnyak's theorem supplies a convex
planar region with the arclength boundary parametrization and a contracting
map realizing the prescribed loop. The boundary portion representing the
chord is straight. Indeed the spatial distance of its endpoints equals its
length, forcing equality throughout the comparison with their planar
distance. The chord in $Z$ is geodesic for the same reason. Attach the
planar region to the **full cone** along this common closed segment,
preserving the parametrization. Iterated CAT(0) gluing gives a complete
CAT(0) space $X$. At each attachment the old space is convex and embeds
isometrically, since an excursion through the new cap cannot shorten the
seam segment. The spatial realizations agree along seams and together
are length-nonincreasing. The argument allows a degenerate majorizing
segment, with its parametrized boundary traversal, and straight arcs can
simply be kept. [Reshetnyak gluing and majorization, Theorems 7 and 8](https://ems.press/content/serial-article-files/32588?nt=1).

In $X$ follow the parametrized outer arc of each attached cap in place of
its chord. Together with the other parts of the former boundary this gives
a loop $\Gamma$ of length exactly $L-S_*$. Its physical image follows
original $K$ except on costly chords. Hence every selection has distance
at least two to $\Gamma$. Its distances from the other selections are
preserved by the isometric embedding of $Z$.

Majorize $\Gamma$ in $X$. The resulting contracting map from a convex
planar disk covers every selected point $z$. To see this, retract each
cap to its seam by orthogonal projection and keep $Z$ fixed. No point of
an attached cap retracts to $z$, which lies in the interior of $D$.
The retracted loop is homotopic to $\partial D$ away from $z$, since
each cap excursion retracts to a path on its seam with the same endpoints.
This loop has winding number one in the punctured cone, which is a
topological punctured plane. An extension missing $z$ is therefore
impossible. In particular, when $m>0$ the majorizing region cannot be
degenerate. The planar preimages are two-separated and have distance at
least two from the boundary. Their hull plus the radius-two disk lies in
the majorizing region. Their hull plus the unit disk encloses $m$ disks.
Monotonicity of convex perimeter and the parallel-body formula give the
second inequality of (1).
