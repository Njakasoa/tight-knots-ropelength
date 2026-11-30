# Counting crossings on the original graph with a translated prism

Use the hypotheses and orientations of the [localized passage count](LOCALIZED_PASSAGE_COUNT.md). The repaired boundary $K'$ has length $L'$ and bounds the graph $D$ of a globally $1/2$-Lipschitz function $h$ over a Jordan domain $U$. Its complete intrinsic cone is CAT(0) and has a length-nonincreasing realization in space. The removed arcs have lengths $\ell_i$, and their replacement chords are straight. Write $M$ for their number, $H=3/2$, and $A_F$ for the sum of the parametrized areas of the fans from the removed arcs' initial endpoints. There are $m\le n$ centers, two-separated in the original cone, with boundary distance at least two, such that

$$
 k=n-m\ \le\ \tfrac92 A_F + 158\sum_i\ell_i+2304M.                 \tag{1}
$$

If the right side is at least $n$, allow $m=0$. Whenever $m\ge1$, planar majorization gives $L'\ge2\pi+P_m$ with the full original boundary clearance.

## Count arcs using one translation

Attach the original fans to $D$ so that the chain has oriented boundary $K$, and stand a vertical prism of relative heights $[-H,H]$ over $D$. Translate both by the same vector $v$ chosen uniformly in the open ball of radius $r=1/3$. On the translated footprint the middle graph has height $h_v(p)=v_z+h(p-v_{xy})$. Globally

$$
 |h(p)-h_v(p)|\le c|v|,\qquad c=\sqrt{5/4}.
$$

For averaging we only count the translated fans and the translated walls over the chords. Their total area is at most $A_F+3\sum_i\ell_i$. A ball of radius $r$ meets other filaments in total arclength at most $2\arcsin r$. Indeed it meets at most one component. Starting from any of its points, every other lies within intrinsic distance $2\arcsin r$ by unit reach. Lift that parameter interval to the arclength line. Its length at most $4\arcsin r$ is less than half the length of the component, since a closed curve of reach one has length at least $2\pi$ by the total-curvature inequality. Thus the two extremal parameters in the closed ball realize their shorter intrinsic distance on that interval. Applying distortion again to them bounds the entire span by $2\arcsin r$. [Metric distortion, Theorem 1](https://doi.org/10.1007/s41468-019-00029-8).

For a piece of area $a$, the area formula for $(s,t)\mapsto J(s)-F(t)$, with $t$ a two-dimensional parameter, bounds the expected unsigned intersection count by $2\arcsin(r)a/(4\pi r^3/3)<(9/2)a$. For the numerical inequality $\arcsin(1/3)<0.34$ follows from $\sin(0.34)\ge0.34-0.34^3/6>1/3$, and $\pi>3.1$. Almost every translation misses seams and gives transverse intersections with the piecewise analytic faces, including caps and middle. The same area formula also gives finiteness of the counts almost everywhere. Choose one generic translation with total fan and chord-wall count at most $(9/2)(A_F+3\sum_i\ell_i)$. The homotopy translating $K$ preserves linking and $H+r<2$, so the walls above unchanged arcs miss the filaments.

On the part of one filament inside the translated prism, signed crossings of the translated middle are the change in sign of relative height divided by two on each arc. Closed parts contribute zero, and each arc incident to a side wall can contribute at most one, counted to a distinct incidence. After including the fans, this shows that the total absolute linking $n$ is at most the number of opposite-cap arcs plus the chosen fan and chord-wall count. This argument takes absolute values separately for each filament before summing.

## Discard arcs close to a repaired chord

Discard an opposite-cap arc if any of its points projects within eight of a translated projected chord. Assign it to one such chord. The point lies within spatial distance $\sqrt{8^2+(H+8/2)^2}<10$ of that translated spatial chord, as it lies in the prism and the chord is part of its middle graph. The relative height on the arc varies by $2H=3$ and is $c$-Lipschitz on arclength. Its length exceeds two. From the indicated point at least one direction along the arc therefore supplies a unit of arclength within distance eleven of the chord. The chosen unit subarcs for a fixed chord have disjoint interiors.

Normal disks of radius $t<1$ along these subarcs are disjoint up to endpoints. Their volume is $\pi t^2$ times the sum of their lengths, by integration of the normal-coordinate Jacobian over each round disk. They fit in the radius-twelve neighborhood of the chord, of volume at most $\pi(144\ell_i+2304)$ including its two hemispherical ends. Let $t\uparrow1$. At most $144\ell_i+2304$ arcs were assigned to this chord. Combining with the first count gives (1), since $144+27/2<158$.

## Select on the untranslated middle

Use the global conical height $h$ defined on the whole horizontal plane, including outside $U$. Every retained arc joins opposite signs of $z-h(p)$ because $cr<H$. Choose a zero of this continuous function on that arc. Its projection $p$ is in $U+v_{xy}$. If $p$ were outside $U$ or on its boundary, the horizontal segment from $p$ to $p-v_{xy}$ would meet $\partial U$ at distance at most $r$ from $p$. At that boundary point, the original graph is within distance $cr<2$ of the selected point on the filament. This is impossible on unchanged arcs of $K$. A point on an original chord is equally impossible because the translated projection of that chord would be within $2r<8$ of $p$. Thus the zero is in the original disk. Its spatial distance to unchanged arcs is at least two and its projected distance to every original chord exceeds $8-r>2$. Its intrinsic boundary distance is therefore at least two.

Points selected on distinct filaments are spatially two-separated. For two on the same filament $J$, suppose there were a path of length less than two between them in the full intrinsic cone. The path cannot hit the boundary, since either endpoint has boundary distance at least two. Each point of the realized path lies on the original middle and has distance $a<1$ to $J$ by measuring from the nearer endpoint. Project it continuously to its nearest point on $J$ along the normal segment of length $a$. We check that the segment remains in the translated prism.

The starting point belongs to the translated footprint: the whole path starts there, and it cannot cross a translated side wall while on the original graph. More generally, move distance $u\le a$ toward the nearest point. Absolute translated relative height is at most $c(u+r)<3/2$, excluding exit through a cap. An exit through an unchanged translated wall would put the nearest filament within

$$
                      r+c(u+r)+(a-u)\le r+c(a+r)<2
$$

of an original point of $K$. A wall over a translated chord cannot be reached because the original path point is at most one from a retained selection and the subsequent segment has length less than one. The selection projects farther than eight from every such chord. Taking $u=0$ gives the same exclusions for the initial path in the previous footprint argument. Consequently the nearest projections of the path form a connected path in $J$ inside the translated prism joining two distinct opposite-cap components, a contradiction. No transversality of the untranslated middle is needed.

Discard extra selections if necessary. The length-preserving boundary majorization in the [original cone](LOCALIZED_PASSAGE_COUNT.md) supplies a convex planar disk of perimeter $L'$ with a contracting map onto the selected points. Preimages have the same lower bounds on separation and clearance. Their hull plus the disk of radius two is contained in the planar disk. The parallel-body formula gives $L'\ge2\pi+P_m$ as claimed.
