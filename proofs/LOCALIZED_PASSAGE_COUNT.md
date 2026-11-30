# Counting the passages retained by a repaired radial graph

Let $K$ be the measured component of an analytic link of reach at least one. Replace $M$ subarcs, disjoint in their interiors and of length at most $b_0$, by their oriented endpoint chords to obtain $K'$. We use the radial graph supplied by the [straightening lemma](STRAIGHTENING_NEAR_CIRCLES.md). More precisely, $K'$ bounds a disk $D$ that is the graph of a globally $1/2$-Lipschitz function $h$ over a closed planar Jordan domain $U$. The graph is piecewise smooth away from its apex and finitely many radial seams. In the full metric cone $Z$, the boundary of $D$ has length $L'$ and encloses a topological disk. The spatial realization of $Z$ is length nonincreasing and $Z$ is CAT(0). The chords can meet other filaments.

Let $\mathcal J$ be the union of the other filaments. Fix $0<\epsilon\le10^{-3}$ and let $H=3/2$. We show that for one translation by a vector of length $<\epsilon$, the disk contains at least $n-k$ points, two-separated in $Z$ and at distance at least $2-\epsilon$ from its boundary, with

$$
             k\ \le\ \left\lceil400\,\epsilon^{-3} M(b_0+10)^2\right\rceil .
$$

## A chain with the original boundary

For each removed arc attach to $D$ the fan over that arc with its initial endpoint as apex. Orient it so its boundary is the arc minus its chord. Thus the total oriented chain has boundary $K$, even when some fans intersect each other or $\mathcal J$. The vertical prism of $D$ is

$$
     \{(p,z):p\in U,\ |z-h(p)|\le H\}.
$$

Its middle is $D$ and its walls stand over $K'$. Designate three exceptional surfaces per repair, counted with multiplicity: the attached fan, the vertical wall over the chord, and the part of $D$ whose horizontal projection is at distance at most eight from the projected chord. The area of the fan is at most $b_0^2/2$ by integrating the ruling length times the boundary speed times the radial parameter. The wall area is at most $3b_0$. The exceptional graph projects inside a disk of radius $b_0+8$ about a projected endpoint. Its area is at most $\sqrt{5/4}\,\pi(b_0+8)^2$. Hence the combined parametrized area obeys

$$
                         A\le 100M(b_0+10)^2.                 \tag{1}
$$

Translate the chain and the entire prism by the same $v$, uniform in the ball of radius $\epsilon$. For a surface of parametrized area $a$, the expected unsigned intersection count with $\mathcal J$ is at most $8a/(\pi\epsilon^3)$. Indeed, the area formula for $(p,s)\mapsto J(s)-F(p)$ bounds the numerator by $a$ times the maximum total filament length in a unit ball. This length is at most $32/3$: the disjoint normal disks of radius $r<1$ along those centerlines fit in the concentric ball of radius $1+r$, and integrating their normal Jacobian gives $\pi r^2$ times total arclength. Let $r$ increase to one. Divide by the translation-ball volume. [Translation averaging in Theorem 010](THEOREM_010.md).

Choose a generic $|v|<\epsilon$ with at most $\lceil4A/\epsilon^3\rceil$ exceptional intersections in total. The area formula excludes critical incidences, and the translated edges, seams and apex miss $\mathcal J$ almost surely by dimension. Include uncharged middle, caps and walls in this genericity requirement. Compactness and local transversality give finite ordinary crossings on each piece. The signed intersection of the whole translated chain with $J$ equals $\operatorname{lk}(K,J)$ since the translation homotopy of $K$ has length less than $\epsilon$ and $\operatorname{dist}(K,J)\ge2$.

## One selection per retained arc

Intersect each oriented filament with the entire translated prism. Each component of the intersection is a closed loop or an arc with endpoints on its boundary. The walls over the unchanged parts of $K$ miss every filament, since $H+\epsilon<2$. Along a filament in the prism, the signed middle crossings telescope to half the difference of the signs of the relative heights at its endpoints (up to one common orientation). A loop and a same-cap arc contribute zero. Each arc ending at a wall contributes at most one in absolute value, chargeable to a distinct wall incidence. Each opposite-cap arc has a middle crossing. If all its middle crossings project within eight of a translated chord projection, charge one such intersection to the exceptional graph. From every other opposite-cap arc select one crossing projecting farther than eight from every such chord.

For each $J$, the absolute linking number is bounded by the number selected plus the unsigned fan, wall and exceptional-graph intersections charged for $J$. Distinct discarded arcs use distinct incidences, and the fans are accounted for separately in the original chain. Summing shows that the number selected is at least $n-\lceil4A/\epsilon^3\rceil$.

## The selections cannot be close in the full cone

Each selected point lies on a physical filament. Its distance from every unchanged translated boundary arc is at least $2-\epsilon$, and its horizontal distance from every replacement chord exceeds eight. Its distance in $Z$ to the whole translated boundary is thus at least $2-\epsilon$. Selections on distinct filaments have physical distance at least two.

Suppose two selections on one $J$ were joined in $Z$ by a path of length less than two. The path stays in the enclosed disk: a visit to the boundary would already cost at least $2(2-\epsilon)$ between its two endpoints. Write $y$ for a point of its spatial image. Measuring from the nearer path endpoint gives $a=\operatorname{dist}(y,J)<1$. The nearest point on $J$ is unique and varies continuously with $y$. Join $y$ by its straight segment to that point. At distance $u\le a$ along this segment, the remaining distance to $J$ is at most $a-u$. Write $h_v(p)=h(p-v_{xy})+v_z$. Since $y$ lies on the middle graph, the relative height along the segment satisfies

$$
          |z-h_v(p)|\le\sqrt{1+(1/2)^2}\,u=\sqrt{5/4}\,u .
$$

This follows by Cauchy–Schwarz for the horizontal and vertical displacements, using the global Lipschitz extension. It precludes a cap exit. A first exit through a wall over an unchanged arc would put some point of $K$ at distance from $J$ at most

$$
         \epsilon+\sqrt{5/4}\,u+(a-u)
         \ \le\ \epsilon+\sqrt{5/4}\,a<2,
$$

contrary to clearance. A wall above a bad chord cannot be reached either: $y$ is within path length one of a selected endpoint, the segment travels less than one further, and that endpoint projects farther than eight from this chord. Thus the nearest-point projection of the entire path lies in $J$ intersected with the prism. It connects points on distinct cap-to-cap arcs there, a contradiction. This proves separation two, including for repeated passages of one filament.

## Planar perimeter

When $m$ points are retained, majorize the boundary curve in the **full** CAT(0) cone by a length-preserving boundary parametrization of a convex planar region and a contracting extension. Its image covers each selected point, since omission would contract the boundary in the punctured cone although it winds once around that point. Planar preimages are two-separated and have clearance at least $2-\epsilon$ from the planar boundary. Their convex hull $C$ plus the disk of radius $2-\epsilon$ belongs to the region. As $C$ plus the unit disk encloses $m$ disjoint-interior unit disks, the planar parallel-body formula gives

$$
                         L'\ge P_m+2\pi-2\pi\epsilon .
$$

For $b_0\le2\cdot10^{15}$ and $\epsilon=10^{-3}$, (1) gives $\lceil4A/\epsilon^3\rceil\le2\cdot10^{42}M$, independently of $n$ and of the lengths and number of the other filaments. [Combination with the length saving](THEOREM_020.md).
