# Theorem 018 — the exact component bound for short crossing chords

Let a finite link have reach at least one in three-dimensional Euclidean space. For a component $K$, let $L$ denote its length and put
$$
n=\sum_{J\ne K}|\operatorname{lk}(K,J)|\ge1 .
$$
Write $P_n$ for the minimum perimeter enclosing $n$ unit disks with pairwise disjoint interiors. If $K$ is contained between two parallel planes at distance at most $2\sqrt3$, then
$$
                         L\ \ge\ 2\pi+P_n.                       \tag{1}
$$
The other components can leave the slab and may carry any linking multiplicities. The result applies to every knot type of $K$. For each $n$ the minimum over this slab class is attained by a planar component with a single other filament carrying all $n$ turns. [Planar attainment](THEOREM_008.md)

More generally, for every total slab width $0\le W<4$,
$$
 L\ \ge\ 4\pi+\min\{1,\sqrt{4-W^2/4}\}\,(P_n-2\pi).             \tag{W}
$$
The coefficient is one through the endpoint $W=2\sqrt3$. The diagram criterion below uses only the clearance of the chosen crossing chords from components carrying repeated linking. An [explicit unit-reach trefoil](SLAB_TREFOIL.md) has width three and three crossings in this projection. Resolving radial diagrams gives the same estimate for a [spherical shell of thickness $W$](SPHERICAL_SHELL_MULTIPLICITY.md).

## The polygonal criterion

Let $K$ be an oriented simple spatial polygon. Fix a generic orthogonal projection onto a plane. Its diagram has nonzero edge projections, distinct projected vertices, and only finitely many transverse double points in edge interiors, with no triple points or vertex crossings. Identify the projection direction with the vertical. Let the other components $J$ be disjoint oriented closed embedded curves. Assume, for numbers $0<r\le d$, that

* every $J$ with $|\operatorname{lk}(K,J)|\ge2$ has unique continuous nearest-point projection in its open radius-$r$ tube,
* distinct relevant components have mutual distance at least $2r$,
* $K$ has distance at least $d$ from every relevant component,
* the splitting procedure below admits a choice for which every inserted vertical segment has distance at least $r$ from every $J$ with $|\operatorname{lk}(K,J)|\ge2$.

Here the relevant components are those with $\operatorname{lk}(K,J)\ne0$. Seams may intersect a component whose absolute linking number is one. Then
$$
                   L(K)\ \ge\ 2\pi d+r(P_n-2\pi).                \tag{2}
$$
In particular $r=1,\ d=2$ gives (1). The polygonal criterion places no lower bound on the reach of $K$ itself.

### Splitting the diagram

At any transverse self-crossing of the current projected loop, let $a,b$ be its two distinct spatial points. Cut the loop there into its two oriented arcs. Close the first arc by the vertical segment joining its endpoint to its starting point, and close the second by the opposite copy of that segment. Apply the same operation to the resulting loops as long as either has a projected self-crossing. When checking their diagrams, collapse each previously inserted vertical edge to its projected point.

Every inserted segment projects to a distinct original double point. Indeed immediately after a split each child visits the chosen projected point just once, counting its vertical edge as one visit. A descendant inherits a subset of the original nonvertical arcs from that child. It cannot acquire a second visit there, because a different crossing has a different projected point. Among all unresolved self-crossings within individual loops, the total decreases at each split. Crossings between different children need no further operation. Thus the construction ends in a finite binary tree. The nonvertical edges of each leaf, in cyclic order after the vertical edges are collapsed, trace a simple polygonal Jordan curve. In particular each child retains nonvertical arcs of positive length. The chords are abstractly duplicated edges, even when two different leaves have other points in common in physical space.

### An embedded disk for each leaf

Fix an orientation on a leaf. At a projected vertex $v$ carrying a vertical edge, distinguish its incoming and outgoing heights $v^-,v^+$. Insert an ordinary vertex $w_v$ in the interior of the edge immediately before $v$ in the projected traversal, at its actual height on that incoming spatial edge. This makes the final piece of the incoming edge disjoint in its relative interior from the piece assigned to any other such vertex.

Triangulate the simple planar polygon using only boundary vertices, including the inserted vertices. Collinear subdivision vertices can be included by splitting the triangle along the corresponding side at each subdivision point and joining that point to the opposite vertex. Lift the resulting triangles as affine height graphs. At every vertical vertex use the outgoing height $v^+$, and at all other vertices use the specified spatial height. Their union is an embedded graph disk. At each $v$ attach the vertical triangle with vertices $w_v,v^-,v^+$ along the side $[w_v,v^+]$. Its remaining sides give exactly the incoming spatial edge piece and the vertical edge of the leaf. The relative interior of this added triangle projects to the relative interior of the assigned boundary side. Over that side the graph consists of the attaching edge, and the added triangle is on one side of it in its vertical plane. The inserted predecessors separate the triangles at different jumps. The result is an embedded piecewise linear disk $D$ with the prescribed spatial boundary. All triangulation vertices belong to its boundary.

Use the intrinsic Euclidean triangle metric on $D$. A triangulation of a disk with all vertices on its boundary has a tree as its triangle adjacency graph across interior edges. One can consequently build $D$ by gluing Euclidean triangles one at a time along full common edges. At each stage the spatial realization preserves lengths on each triangle and is 1-Lipschitz for the intrinsic length metric. A straight spatial edge realizes the distance between any two of its points, since their spatial distance is a lower bound for the intrinsic distance. Once a partial disk is CAT(0), uniqueness of geodesics makes that edge convex. Induction by Reshetnyak's gluing theorem proves that $D$ is CAT(0). [Bridson and Haefliger, Theorem II.11.1](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bridsonhaefligerx.pdf)

### Gluing the spanning disk

Reverse the splits, gluing the two children of each node along the copies of their common vertical segment by matching spatial points. Each copy is a geodesic segment by the same spatial distance argument, so it is a closed convex subset in its CAT(0) child. Reshetnyak's theorem applies at every gluing. Gluing two topological disks along a proper closed interval in the boundary of each gives a topological disk. Segments added at later splits project to other double points, so they leave the entire earlier segment available when its turn to glue arrives.

This gives a compact CAT(0) disk $Z$ and a continuous 1-Lipschitz map $F:Z\to\mathbb R^3$. The last assertion follows from the piecewise Euclidean length metric and the isometry on each triangle. Its boundary traces the original polygon $K$ once, with its prescribed length. The inserted segments are seams in $Z$. The components of the complement of the seams and of $\partial Z$ are the open leaf disks. Each closed leaf maps to its embedded realization. The construction allows the images of different leaves to intersect.

## Counting and separating the points

For each $J$ with $|\operatorname{lk}(K,J)|=1$, the entire spanning disk $F:Z\to\mathbb R^3$ meets $J$. Otherwise it would contract $K$ in the complement of $J$, contrary to nonzero linking. Select one preimage of such a meeting. This point may lie on a seam and belongs to the interior of $Z$, since the exterior boundary clears $J$.

Now fix $J$ with $|\operatorname{lk}(K,J)|\ge2$. Orient the leaves by the boundary orientations in the splits. The opposite copies of every seam cancel as oriented chains in the complement of this $J$. Additivity of linking gives
$$
          \operatorname{lk}(K,J)
            =\sum_{D}\operatorname{lk}(\partial D,J).
$$
Every leaf boundary has distance at least $r$ from $J$, including its seam edges.

For a leaf with $m=|\operatorname{lk}(\partial D,J)|>0$, choose $m$ points of its interior on $J$ as follows. The embedded piecewise linear disk makes $U=\partial D$ a tame unknot. Take the cyclic $m$-fold branched cover of $S^3$ over $U$. Its total space is $S^3$, and its restriction to the unknot exterior multiplies the meridian number by $m$. The inverse image of $J$ consists of $m$ circles, each mapping once around $J$ and having linking number $+1$ or $-1$ with the lifted unknot. These facts follow by identifying the unknot exterior with a solid torus and taking the degree-$m$ cover in its longitudinal coordinate, which is the meridional coordinate of $U$. The disk interior, being simply connected and disjoint from $U$, has a lift. It extends to the closed disk because each boundary point on $U$ has a unique preimage and the branched cover is compact. Its lifted boundary traces the lifted unknot once. It therefore meets each of the $m$ lifted circles. Select a parameter point from each meeting. This includes $m=1$ and requires no transversality. [Branched-cover argument for a disk](THEOREM_014.md)

There is one selection for each singly linked component. The triangle inequality in the leaf sum supplies at least $|\operatorname{lk}(K,J)|$ selections for each repeated component, giving at least $n$ overall. Selections from distinct physical components have distance at least $2r$ in $Z$, including selections on seams. Suppose two selections from the same $J$ were joined by a path in $Z$ of length less than $2r$. This $J$ carries repeated linking. The image path stays in its open radius-$r$ tube, by measuring from the nearer endpoint along the path. It meets neither a seam nor the exterior boundary, since each of these has image at distance at least $r$ from this $J$. The path therefore lies in the interior of a single leaf.

In that leaf, homotope the image path relative to its endpoints to its nearest-point projection on $J$, by straight interpolation. The homotopy stays in the open tube, hence in the complement of the leaf boundary. Lift it in the cyclic cover for this leaf and $J$, starting from the path in the chosen lifted disk. The projected path on $J$ must then have a lift joining the same two endpoints. Those endpoints lie on distinct components of the inverse image of $J$, a contradiction. This proves the separation in $Z$, including when some clearances are equalities. Each selected point is also at intrinsic distance at least $d$ from $\partial Z$, by the spatial distance from $J$ to $K$.

Reshetnyak majorization of $\partial Z$ supplies a convex planar disk $\Omega$ of perimeter $L(K)$ and a 1-Lipschitz map $\Omega\to Z$ whose boundary parametrizes $\partial Z$ by arclength. It is onto by boundary degree. Choose one planar preimage for each of any $n$ selected points. They have pairwise distance at least $2r$ and distance at least $d$ from $\partial\Omega$. If $C$ is their convex hull and $B$ the closed planar unit disk, then $C+dB\subset\Omega$. The scaled body $r^{-1}C+B$ encloses $n$ disjoint-interior unit disks. Monotonicity of convex perimeter and the parallel-body formula now give
$$
 L(K)\ \ge\ \operatorname{per}(C+dB)
       =2\pi d+\operatorname{per}(C)
       \ \ge\ 2\pi d+r(P_n-2\pi).
$$
Here the parallel-body formula assigns perimeter twice the length to a segment and zero to a point. This proves (2). [Majorization and perimeter comparison](LOW_CURVATURE_MULTIPLICITY.md)

## Crossing height and slab width

If the endpoints $a,b$ of a crossing chord of length $h$ each have distance at least $d$ from $J$, then for $0\le s\le1$ and every $y\in J$,
$$
\begin{aligned}
 |y-((1-s)a+sb)|^2
 &= (1-s)|y-a|^2+s|y-b|^2-s(1-s)h^2\\
 &\ge d^2-h^2/4 .
\end{aligned}
$$
For $d=2,\ h\le2\sqrt3$ this yields clearance at least one along the entire chord. A diagram with this height bound at all its crossings therefore meets the seam criterion for any splitting order. Longer chords are also admissible when they clear the tubes of the repeatedly linked components.

Finally suppose a unit-reach link has $K$ in a closed slab of width $0\le W<4$. Choose the normal to its bounding planes for the projection. Approximate $K$ by fine inscribed polygons in the same slab, then perturb their vertices arbitrarily slightly parallel to the bounding planes to make the projected diagrams generic. For a regular $C^{1,1}$ parametrization the inscribed polygons are embedded for sufficiently fine uniform partitions. Indeed short subarcs and their polygonal interpolants are graphs in the tangent direction, and compact parameter pairs away from the diagonal have a positive spatial separation. Each fixed embedded polygon remains embedded under sufficiently small vertex perturbations. The perturbations can be chosen with total vertex displacement tending to zero, so the polygonal lengths tend to $L$. The parametrizations converge uniformly and the straight homotopy avoids every $J$, preserving all linking numbers.

Keep all other components fixed. Unit reach gives distance at least two between distinct components and unique nearest projection in the open unit tube of each. Choose $\delta_k\downarrow0$ bounding the uniform approximation errors and set $d_k=2-\delta_k$. Every crossing chord of the $k$-th polygon has length at most $W$. For all sufficiently large $k$, (2) applies with
$$
                r_k=\min\{1,\sqrt{d_k^2-W^2/4}\}.
$$
Indeed $W<4$ makes the radicand positive eventually, the chord estimate supplies the required clearance, and the unchanged $J$'s retain their unit tubes. As $k\to\infty$, $d_k\to2$ and $r_k\to\min\{1,\sqrt{4-W^2/4}\}$. Passing to the limit gives (W), hence (1) on the entire closed range $0\le W\le2\sqrt3$.
