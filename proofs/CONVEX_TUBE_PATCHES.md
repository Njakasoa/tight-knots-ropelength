# Packing the degree of a convex tube preimage

Let $B$ be the closed Euclidean unit disk and $r>0$. If $V$ is a compact convex planar region with interior, write $C=V\ominus rB=\{x:x+rB\subset V\}$. Suppose $f:V\to rB$ is 1-Lipschitz and maps its boundary to the boundary circle with degree $m\ne0$. Then

$$
 2\pi r(|m|-1)\le\operatorname{per}(C)\le\pi\operatorname{diam}(C).
 \tag{1}
$$

Consequently one diameter of $C$ contains $|m|$ centers of radius-$r$ disks with disjoint interiors in $V$. This conclusion also holds for an intrinsically contracting map on the open convex region with boundary norm tending to $r$. Its intrinsic metric is Euclidean, so it extends uniquely to the closure. The centers in (1) need not map to the origin.

Both inequalities are sharp. On $V=|m|rB$, set $f(se^{i\theta})=(s/|m|)e^{im\theta}$ and $f(0)=0$. Its radial and angular singular values are $1/|m|$ and one, so integration along segments gives contraction, including segments through the origin. The core is $(|m|-1)rB$, while the only zero is the origin.

## The planar degree bound

Scale both planes to $r=1$. A nonzero degree gives an interior zero. Its distance from every boundary point is at least one by contraction, so $C$ is nonempty. First suppose $V$ is a polygon and $C$ has interior. Intersecting its supporting side half-planes after shifting each inward by one gives exactly $C$. The boundary of $C+B$ consists of translated sides of $C$ and circular arcs at its vertices. Each translated side lies on the corresponding supporting side of $V$. This remains true if some original inequalities become redundant after the shift.

At a vertex $c$ of $C$, the intervening normal angle is $0<\delta<\pi$. The ends $a,b$ of the radius-one arc are contact points on the two supporting lines of $V$. The portion of $V$ cut off by the chord $[a,b]$, on the side opposite $c$, lies in the isosceles triangle bounded by that chord and the two tangents at $a,b$. Indeed $V$ lies in both tangent half-planes containing $c$. Each slice of this cap parallel to the chord is a segment with endpoints on $\partial V$ and length at most $|a-b|=2\sin(\delta/2)<2$, including the base. The image of each such segment misses zero. A path through zero between two points of the unit circle would have length at least two. Thus the net angle on the original cap boundary arc from $a$ to $b$ equals that on the image of the base, by homotopy through the cap in the punctured target.

Any path of length less than two between unit vectors has its net lifted angle strictly between $-\pi$ and $\pi$. Indeed, meeting the ray opposite the initial vector at distance $t$ from the origin would cost at least $(1+t)+(1-t)=2$. The chord inequality $|f(a)-f(b)|\le2\sin(\delta/2)$ therefore bounds the absolute net angle on the cap by $\delta$. The contact sides and these boundary arcs occur successively around $\partial V$, by convexity and the cyclic order of supporting lines. On a contact side the absolute net angle is bounded by the length of the side, since the image stays on the unit circle. Summing, and using total exterior angle $2\pi$, gives

$$
                  2\pi |m|\le\operatorname{per}(C)+2\pi .
$$

For general $V$, take outer convex polygons $V_j\supset V+j^{-1}B$ converging to $V$ in Hausdorff distance. Compose $f$ with nearest-point projection to $V$. The projection is 1-Lipschitz and its restriction $\partial V_j\to\partial V$ has degree one. The straight segments to the projected boundary avoid any fixed point of $\operatorname{int}V$, so preserve the encircling number. The eroded polygons $C_j=V_j\ominus B$ contain $C+j^{-1}B$ and have interior. They converge to $C$: every cluster point $x$ of a sequence $x_j\in C_j$ has $x+B\subset V$, and $C\subset C_j$. Cauchy's perimeter formula, the integral of width over an interval of length $\pi$, gives continuity here and the upper bound $\pi\operatorname{diam}(C)$. It assigns twice its length to a segment and zero to a point. Thus (1) covers a capsule with segment core, a point core, and nonsmooth boundary. Scaling back, the available diameter is at least $2r(|m|-1)$. The open radius-$r$ disks at the equally spaced centers lie in $\operatorname{int}V$.

## The meridional map on one convex patch

Let $F:\Omega\to\mathbb R^3$ be 1-Lipschitz on a compact convex planar disk, with oriented boundary tracing $K$ once. For an oriented closed embedded $C^{1,1}$ filament $J$ of reach at least $r$, let $U$ be a component of $F^{-1}(T_r(J))$, where the tube is open. Assume $F(\partial\Omega)$ stays at distance $d>r$ from $J$. Then $\overline U\subset\operatorname{int}\Omega$ and $\operatorname{dist}(F(x),J)=r$ on $\partial U$. Each such boundary point has distance at least $d-r$ from $\partial\Omega$.

If $U$ is convex, the continuous nearest-point map $\pi_J\circ F$ on $U$ lifts to the arclength line of $J$. On that line take a positively oriented parallel orthonormal normal frame $e_1,e_2$, meaning $e_i'=-(e_i\cdot T')T$ almost everywhere, with $T$ the unit tangent. Write $s$ for the lift and set

$$
  f_i(x)=(F(x)-J(s(x)))\cdot e_i(s(x)),\qquad i=1,2 .
$$

This construction uses no periodicity of the frame. The lift exists on the whole open patch by simple connectivity. Along any compact segment in $U$, $s$ is locally Lipschitz. For completeness, at points of tube radius at most $a<r$, nearest-point projection is Lipschitz with factor $1/(1-a/r)$. Each normal ball of radius $b<r$ tangent to $J$ is empty of $J$ in its interior. Expanding the squared distance to its center and letting $b\uparrow r$ gives $(q-p)\cdot\nu_p\le |p-q|^2/(2r)$ for $p,q\in J$ and a unit normal $\nu_p$. Applying this at both nearest points gives the stated factor by Cauchy-Schwarz. Local arclength coordinates on the embedded curve are locally Lipschitz as well.

Along such a segment the derivatives of the two coordinates are $f_i'=F'\cdot e_i(s)$ almost everywhere. The term containing the derivative of the frame vanishes because it is tangential to $J$. The chain rule for these Lipschitz one-variable functions applies almost everywhere, including the zero derivative contribution where $s'=0$. Hence $|f'|\le |F'|$, and segments in the convex open patch give a single Euclidean 1-Lipschitz map $f:U\to rB$. Its Lipschitz extension to $\overline U$ has norm $r$ on the boundary because $|f|=\operatorname{dist}(F,J)$. This also treats the endpoint where the reach equals $r$: the nearest point or the arclength lift itself need not extend to $\partial U$.

Let $q_U$ be the signed intersection number of the part of $F$ in $U$ with $J$. One can localize this integer on a compact polygonal neighborhood inside $U$ enclosing $F^{-1}(J)\cap U$, then use a small transverse approximation on that neighborhood. The zero set there is compact since $\partial U$ maps to tube radius $r>0$. The boundary stays away from $J$, so the number is independent of the choices. In the convex case it equals the ordinary degree of $f$ at zero, up to the single choice of orientations. Indeed the lifted tubular chart is locally an oriented product of the arclength direction and the oriented normal plane. Intersection with its zero section is the local degree of the normal coordinates, as seen by transverse approximation in these charts or by pulling back the oriented disk Thom class. Changes between positively oriented parallel frames are rotations. Local degrees add by excision, with no additional winding term from $s$. Thus (1) applies with $|m|=|q_U|$.

## The conditional component law for every multiplicity

Suppose the relevant open radius-$r$ tubes are disjoint and $F(\partial\Omega)$ clears all their cores by $d>r$. Assume each patch with $|q_U|\ge2$ is convex in the planar parameter domain. Patches of zero charge and patches of absolute charge one may have arbitrary shapes. Then, for $n=\sum_J|\operatorname{lk}(K,J)|\ge1$,

$$
             \operatorname{per}(\Omega)\ \ge\ 2\pi d+r(P_n-2\pi).
             \tag{2}
$$

For each $J$ there are finitely many patches containing a preimage of $J$: a zero $x$ has its open disk $B(x,r)$ in its patch, by contraction and boundary clearance, and these disks for different patches are disjoint in a bounded set. Oriented intersection of the spanning disk with $J$ is linking with $K$. Excision into the finitely many zero-containing patches gives $\sum_U q_U=\operatorname{lk}(K,J)$. In every patch of absolute charge one choose a zero and its radius-$r$ disk. In a patch of higher absolute charge apply (1). All disk interiors lie in their open patches. Distinct patches, including those for different filaments, are disjoint, so all the selected centers are $2r$-separated. At least $n$ are available.

Each center has boundary clearance $d$ in $\Omega$, even if it does not map to $J$. A segment from it to $\partial\Omega$ first traverses at least $r$ before leaving its patch, and then at least $d-r$ from the exit point to $\partial\Omega$. For the convex hull $A$ of any $n$ centers, $A+dB\subset\Omega$, while $r^{-1}A+B$ encloses $n$ unit disks. The convex parallel-body formula gives (2). In particular a planar majorizer with perimeter $L(K)$ satisfying the patch condition at $r=1,d=2$ gives $L(K)\ge2\pi+P_n$ at every $n$. [Planar attainment](THEOREM_008.md)

More generally, each zero-containing patch supplies at least one center, and a convex one supplies at least $\max(1,|q_U|)$. The same conclusion follows if the sum of these guaranteed counts reaches $|\operatorname{lk}(K,J)|$ for each $J$. A singly linked filament automatically meets this condition.

## What happens in the plane of a triangular face

For an entire physical plane $E$, each component of $E\cap T_r(J)$ has absolute local intersection number at most one, even when it is nonconvex. Let $h$ be signed height above $E$, let $p_E$ be orthogonal projection, and put $I=\{z\in J:|h(z)|<r\}$. Projection $p_E:I\to E\cap T_r(J)$ and nearest projection $\pi_J:E\cap T_r(J)\to I$ induce mutually inverse maps of components. For $x$ in the plane section, the segment from $x$ to $p_E(\pi_J(x))$ stays in $E\cap B(\pi_J(x),r)$. For $z\in I$, project the normal-to-plane segment from $z$ to $p_E(z)$ to $J$ by $\pi_J$. This projected path stays in $I$: at the point $y$ of the segment a fraction $t$ of the way from $z$, its nearest point has height magnitude at most $|h(y)|+\operatorname{dist}(y,J)\le(1-t)|h(z)|+t|h(z)|<r$. Both compositions therefore preserve each component.

All intersections with $E$ in a patch come from the zeros of height on one component of $I$. A proper component is an open arc with endpoint heights in $\{-r,r\}$; its signed zero count is half the difference of their signs, up to orientation. The whole circle has signed count zero. This is the one-dimensional degree formula and allows tangency or an interval of zeros. Equivalently, count crossings at a sufficiently small regular height and use homotopy invariance: the zeros on the given arc are compactly contained in it, and their projections are compactly contained in the corresponding planar component. This proves the assertion for the whole plane and for a component of a planar triangle section whose closure misses its edges. A patch cut by a triangle edge can have boundary mapping inside the tube, so the circle boundary hypothesis requires a separate check there.

For an explicit nonconvex patch of nonzero charge take $E=\{z=0\}$, $r=1$, and the round radius-20 circle

$$
       J(t)=(20\cos t,\sqrt{396}\sin t,2\sin t).
$$

The plane projections of the two points with $\cos t>0$ and $\sin t=\pm2/5$ lie in the same patch as $(20,0,0)$, by projecting the intervening arc with $|h|\le4/5$. Their midpoint $(4\sqrt{21},0,0)$ lies in the circle's own plane at distance $20-4\sqrt{21}>1$ from $J$. This patch is nonconvex and carries one transverse crossing. The other crossing belongs to the other component of $I$. A sufficiently large planar triangle contains the entire section in its interior. Thus flatness of a face alone supplies no convexity for its tube preimages. The proof of (2) leaves open the disk-placement problem for a general nonconvex planar patch of higher absolute charge.
