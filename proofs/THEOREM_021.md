# Theorem 021 — a boundary collar in the developed visual cone

For a component $K$ of a finite link of reach at least one, put $L=\operatorname{length}(K)$ and $n=\sum_{J\ne K}|\operatorname{lk}(K,J)|\ge1$. Let $P_n$ denote the minimum planar perimeter enclosing $n$ unit disks with disjoint interiors, and $T_n=2\pi+P_n$. Then

$$
              L\ge\min\{T_n,\ 4\pi+2\pi\sqrt{n+1}\}.                  \tag{1}
$$

In particular, if a two-separated set of $n$ planar centers has convex-hull perimeter at most $2\pi\sqrt{n+1}$, the unrestricted component minimum is exactly $T_n$. Indeed the unit-disk hull of these centers has perimeter equal to the center perimeter plus $2\pi$. The [planar recovery](THEOREM_008.md) attains $T_n$, even with all $n$ turns on one other filament. At 92 the center hull of perimeter $32+16\sqrt3$ meets this new condition. [Explicit 92-site hull](TRIANGULAR_WITNESS_92.md) · [Finite witnesses](../experiments/certify_collar_counts.py).

## The sector seen from a boundary point

It suffices to prove the lower bound for regular real-analytic links of unit reach. Periodic analytic smoothing followed by dilation approximates a positive-reach link in $C^1$ at the same reach bound, preserving linking and converging in component length. If the total angular variation seen from every $q\in K$ is less than $3\pi$, Theorem 014 gives $L\ge T_n$. Fix a point $q$ with angular variation $V\ge3\pi$ for the remaining case. [Visibility, smoothing and the tube-flux lower bound](THEOREM_014.md) · [Analytic approximation](THEOREM_016.md).

Start a unit-speed circuit $x(s)$ at $q$. Write $x-q=r\omega$ and set $\theta(s)=\int_0^s|\omega'(u)|\,du$ for $0<s<L$. The normal-ball inequality for the unit-reach curve gives $0\le\theta'\le1/2$: equivalently $|\omega'|=|\operatorname{proj}_{T_x^\perp}(q-x)|/r^2\le1/2$. The function $\theta$ is strictly increasing. Constancy on an interval would put an analytic arc on a ray and hence the whole curve on a line. The one-sided endpoint limits of $\omega$ exist. Away from stationary directions, angular arclength parametrizes a unit-speed spherical curve, denoted by $\omega(\theta)$.

Use the **uncut angular coordinate** $\theta\in[0,V]$ in a sector with metric $d\rho^2+\rho^2d\theta^2$: the two boundary rays are *distinct*, with only their vertices identified. In it the radial subgraph $D=\{0\le\rho\le r(\theta)\}$ is a closed topological disk. Its boundary is the polar curve $X(s)=(r(s),\theta(s))$ including the vertex at $q$; the two limiting radii at the endpoint directions are zero. The physical cone map $F(\rho,\theta)=q+\rho\omega(\theta)$ preserves the lengths of smooth sector paths locally away from the vertex and stationary directions and is length nonincreasing for arbitrary paths, by the polar length formula. The spatial cone area is parametrized area, counted sheet by sheet. The linked unit tubes require at least $\pi n$ such area by their longitudinal flux with comass at most one.

For plane calculations develop by $(\rho,\theta)\mapsto \rho e^{i\theta}$. Denote the developed boundary also by $X$. Its speed is one since $r'^2+(r\theta')^2=1$. Its unit tangent $T$ is 1-Lipschitz in arclength on the open interval, including points where $\omega'=0$. In a regular sector the cone is a spatial immersion with the Euclidean polar metric, so the magnitude of the developed curvature (geodesic curvature) is at most the original space curvature, bounded by one. The tangent $e^{i\theta}(r'+i r\theta')$ is continuous across each exceptional parameter. For an analytic curve the exceptional parameters are isolated with one-sided analytic expansions at the endpoints, so integration gives the stated bound. The limiting tangents are $T(0+)=1$ and $T(L-)=-e^{iV}$. Write $N=iT$ for the inward unit normal along this open boundary.

## The inward collar is embedded to every width less than one

Fix $0<t<1$. From every regular boundary point (including the continuous tangent at stationary directions) trace the straight inward normal to length $t$, lifting from the developed plane to the sector. At $q$ also trace the radii of lengths at most $t$ at every angle in $[\pi/2,V-\pi/2]$. The two endpoint radii are the limiting regular normals. We prove that this band lies in $D$ and has disjoint normal fibers except for their prescribed identifications at $q$ and the endpoint radii.

Two estimates will be used. Physical endpoints $p,p'$ of $K$ with $|p-p'|<2$ are joined on $K$ by a shorter boundary arc of length $\ell\le2\arcsin(|p-p'|/2)<\pi$. This is the metric-distortion theorem for reach at least one. Also, on any developed boundary subarc of length $\ell<\pi$ avoiding $q$ in its interior, orient its tangent $T_*$ in the traversal direction and let $T_m$ be its midpoint tangent. The curvature bound implies

$$
   (X_2-X_1)\cdot T_m=\int_0^\ell T_*(u)\cdot T_m\,du
                       \ge 2\sin(\ell/2).                          \tag{2}
$$

Either endpoint normal has absolute projection on $T_m$ at most $\sin(\ell/2)$, since its endpoint tangent makes angle at most $\ell/2$ with $T_m$. These facts hold in the one-sided limit at an endpoint of the open boundary. [Boissonnat, Lieutier and Wintraecken, Theorem 1](https://doi.org/10.1007/s41468-019-00029-8).

First consider two regular fibers of lengths $t_1,t_2\le t$ up to a hypothetical meeting, allowing one length to be zero. As long as their segments lie in $D$, the physical separation of their feet is at most $t_1+t_2<2$, by contraction under $F$. Take the shorter physical boundary arc between their feet.

* If it avoids $q$, apply (2) using the global development $(\rho,\theta)\mapsto\rho e^{i\theta}$. A meeting in the sector has one developed image even if the development overlaps elsewhere. Thus $X_2-X_1$ is the difference of two developed endpoint normals of lengths $t_1,t_2$. Projection onto $T_m$ gives at most $(t_1+t_2)\sin(\ell/2)<2\sin(\ell/2)$, a contradiction.
* If it passes through $q$, the two feet differ in sector angle by at least $V-\ell/2>2\pi$, because $\theta'\le1/2$. A straight segment avoiding the vertex sweeps out strictly less than $\pi$ in the continuous polar coordinate. Two such segments cannot reach the same sector point from those feet.

A normal from $X(s)$ cannot hit the vertex. In that case $r(s)\le t$, so the shorter arc from $q$ to $x(s)$ has length $\ell<\pi$. Develop this arc starting from $q$, in either direction, and project its chord onto its terminal tangent. Its projection is at least $\int_0^\ell\cos(\ell-u)\,du=\sin\ell>0$. A normal segment to the vertex would give zero projection.

These comparisons already show each regular normal stays in $D$. It initially enters the local inward side of the regular $C^{1,1}$ boundary. Up to a first exit it is in $D$ and its endpoint there would be the vertex or a regular boundary point, excluded by the preceding arguments with the second fiber of length zero. The interior of $D$ meets neither extreme ray of the sector. Each apex fan radius initially enters $D$ as well. If it hits $X(s)$ at positive radius at most $t$, the shorter physical arc from $q$ has length $\ell<\pi$, so $X(s)$ has angle at distance at most $\ell/2<\pi/2$ from the initial or final ray. That is outside the fan.

It remains to separate a regular fiber from the fan. At a meeting $y$, the physical distance of its foot from $q$ is at most $2t$, giving the same shorter arc from $q$ of length $\ell<\pi$. If this arc starts along the initial boundary, the foot angle is less than $\pi/2$ and the normal can sweep less than $\pi$. Hence $\pi/2\le\theta_y<3\pi/2$: the developed radial vector $y-q$ makes nonpositive scalar product with the initial tangent. Its projection on $T_m$ is therefore at most $t\sin(\ell/2)$, by the angle bound on $T_m$ relative to the initial tangent. The regular normal term in $X(s)-q=(y-q)-(y-X(s))$ contributes at most another $t\sin(\ell/2)$. This contradicts (2). For the arc departing backwards along the final boundary, reflect the angle to $V-\theta$ and orient the tangent from $q$; the same calculation applies. Different fan directions meet only at the vertex.

The continuous strip between the open boundary and its normal offset, with the closed fan filling the corner, is consequently an embedded collar. More explicitly the rectangular strip $[0,L]\times[0,t]$ maps by the normal parametrization with its vertical ends glued to the end radii of the fan. At height zero its two extreme endpoints are identified to the fan vertex. This compact annulus maps injectively after those identifications. Its simple inner boundary encloses the remaining disk by the Jordan curve theorem in $D$. Every point of the collar is joined to $K$ by a sector path of length at most $t<1$. Its image misses every other open unit tube. Thus at least $\pi n$ of cone area lies in the remaining disk.

## Closing the developed offset

The [offset area calculation](CONE_COLLAR_AREA.md) gives, with $\beta=V-\pi\ge2\pi$,

$$
 L\ge t\big(2\pi+\beta-2|\sin(\beta/2)|\big)
       +2\sqrt{\pi\big(\pi n+t^2(\beta-\sin\beta)/2\big)} .
$$

In brief, the regular developed tangent turns through $V+\pi$. Its inward offset has length $L-t(V+\pi)$ and connects the endpoints of the clockwise fan arc of angle $\beta$ and radius $t$. Closing the regular offset by its straight planar chord adds at most $2t|\sin(\beta/2)|$ in length. Its **signed** area is that of the remaining parameter disk plus $t^2(\beta-\sin\beta)/2$, by the polar area formula. The signed isoperimetric inequality for arbitrary closed planar paths applies even if the development overlaps. Both $\beta-2|\sin(\beta/2)|$ and $\beta-\sin\beta$ are at least $2\pi$ when $\beta\ge2\pi$. Letting $t$ increase to one proves (1).

## The unrestricted law through 141

The lattice witnesses below settle every count through 141 except 140.
At 140, a [two-for-one insertion on a boundary row](EDGE_INSERTION_CENTERS.md)
gives a hull of perimeter below $74.542<2\pi\sqrt{141}$.
A [second, rational witness](FREE_CENTER_COLLAR_WITNESSES.md) certifies the
same count. Thus the equality $I_n=T_n$ holds for every $1\le n\le141$.

## Which counts can the triangular lattice certify?

The spacing-two triangular lattice has a witness satisfying $p\le2\pi\sqrt{n+1}$ exactly at

$$
                           1\le n\le139,\qquad n=141 .
$$

For the positive cases take the nearest lattice sites to four translated centers and the four additional corner-cut hulls in the [verifier](../experiments/certify_collar_counts.py). Each candidate uses actual sites and a hull with edge lengths rounded upwards. In particular, at 92 the exact perimeter $32+16\sqrt3$ is below the new budget by more than $0.88003$. No optimality of a planar witness is needed to infer $I_n=T_n$.

Here is the finite exclusion check for this particular test. In lattice coordinates let $W$ be the sum of the widths in $i,j,i+j$. A two-dimensional hull of perimeter $p$ has $p\ge\sqrt3 W$ by summing the three absolute projections along its edges. Its tight axial hexagon has perimeter $2W$ and contains at most $\lfloor W^2/12+W/2+1\rfloor$ lattice sites: its area in lattice coordinates is at most $W^2/12$ and its boundary contains $W$ lattice intervals. These follow from the two opposite cuts of the containing rectangle as in the [92-site enumeration](TRIANGULAR_WITNESS_92.md). Collinear configurations have $p\ge4(n-1)$.

For each width allowed by the perimeter budget, the six corners may therefore delete at most $\lfloor W^2/12+W/2+1\rfloor-n$ sites. The maximum of this budget for the tested counts from 140 to 325 is 64. An individual corner chain consists of positive lattice steps grouped by increasing primitive slope. Appending $k(i,j)$ to a chain with outgoing coordinate $v$ costs $kiv+(k^2ij+k(i+j-1))/2$ further sites by Pick's formula. Its saving is $2k(i+j-\sqrt{i^2+ij+j^2})$. Retain the largest saving at each pair (removed sites, outgoing coordinate) as the primitive directions are processed. Round each saving **up**, and maximize over six independent corners with the same total budget. Dropping the side compatibility conditions makes this an upper bound for every true saving. Subtracting it from $2W$ gives a rigorous lower perimeter bound. Comparing with an upper bound on $2\pi\sqrt{n+1}$ eliminates $140$ and each $142\le n\le325$ on this lattice. At 140 the lower and upper certificates bound the gap from the smallest lattice perimeter to the target between $0.00331893$ and $0.00331900$.

For arbitrary two-separated centers Oler's inequality and isoperimetry give $n\le p^2/(8\pi\sqrt3)+p/4+1$. If $p\le2\pi\sqrt{n+1}$, writing $z=\sqrt{n+1}$ requires

$$
                 (1-\pi/(2\sqrt3))z^2-(\pi/2)z-2\le0 .
$$

The left side is already strictly positive at $n=326$ and increasing afterwards. This excludes any planar witness for this sufficient criterion from 326 onward. For $140$ and $142$ through $325$ the exclusion above concerns a single triangular lattice. None of these exclusions proves a strict inequality for the spatial optimum. The [arithmetic tests](../tests/test_collar_counts.py) independently check the 92-, 140- and 141-site hulls, the off-lattice cutoff and directed rounding.
