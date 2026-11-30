# Chord repairs on nested arclength intervals

Let $x$ be the arclength parametrization of a regular analytic closed curve of reach at least one. Use the [comparison circle](CIRCLE_FRAME_ENERGY.md) of radius $R=L/(2\pi)$ and tangent $\tau$. Suppose $n\ge10^{25}$, $L>5\sqrt n$, $\|x-c\|_\infty<0.007R$ and $E=\int|T-\tau|^2<2.5\cdot10^8$, where $T=x'$. Then $R>2.5\cdot10^{12}$. If the azimuth increases strictly with positive derivative, degree one gives a simple shadow, as in the [original straightening lemma](STRAIGHTENING_NEAR_CIRCLES.md). Otherwise the construction below gives a shorter curve of length $L-S$, with
\[
               10^{-3}<S<3\cdot10^8 .
\]
It bounds a graph of global slope at most $1/2$ whose full intrinsic cone is CAT(0).

## Select the intervals

Divide the parameter circle into $\lfloor L/B\rfloor$ equal intervals for $B=6\cdot10^9$. Each root has length $\ell_0$ between $B$ and $B/(1-B/L)<b=6.01\cdot10^9$. In each root fix the reference tangent $e$ at its midpoint. Throughout that root $|\tau-e|\le b/(2R)$. Write $V_J=|J|^{-1}\int_J T$ for the mean on a subinterval. Cauchy–Schwarz gives $|V_{\rm root}-e|\le\sqrt{E/B}+b/(2R)<0.21$.

At depth $j$ use the mean tolerance
\[
 \delta_j=0.045\,2^{-j}+0.0018,\qquad
 a_j=0.21+\sum_{d=0}^{j-1}\delta_d
     =0.21+0.09(1-2^{-j})+0.0018j .
\]
A node is entered only if $|V_J-e|\le a_j$. Retain its original arc if $|T-e|\le0.407$ everywhere on it. Otherwise test both half-intervals. If both means satisfy the tolerance $a_{j+1}$, recurse on both. If either fails, replace the parent by its endpoint chord. At depth 37 the length is below $0.08$. Unit reach gives $|T'|\le1$ almost everywhere, so averaging $|s-u|$ over the interval gives $|T(s)-V_J|\le|J|/2$. Thus on every reached node at that depth $|T-e|\le a_{37}+|J|/2<0.407$. Recursion stops. Every replaced interval has disjoint interior from the others and has length $\ell_i$ satisfying
\[
              0.08<B\,2^{-36}\le\ell_i\le b\,2^{-j}.
\]

If one child fails, its mean differs from the parent's by more than $\delta_j$. The two child means are $V_J\pm d$ with $|d|>\delta_j$. Jensen's inequality on each half gives
\[
 1-|V_J|^2=\frac1{|J|}\int_J|T-V_J|^2\,ds\ge |d|^2 .
\]
The chord is nonzero since $|V_J-e|\le a_j<0.367$. Its saving $S_i=\ell_i(1-|V_J|)$ is at least $\ell_i\delta_j^2/2$. Summing over the $M$ replacements gives
\[
       \sum_i\ell_i\le\frac{2S}{0.0018^2},\qquad
       M\le\frac{2S}{0.08\,(0.0018)^2}.
\]
The [fan area estimate](REPAIR_AREA_SAVING.md) gives $A_i\le(\ell_i/\delta_j)S_i\le(b/0.045)S_i$.

## The resulting disk

On each chord interpolate linearly in its original arclength parameter. The new position $x_*$ differs from the original by at most $2b$ by comparing each to the common initial endpoint. Thus $\|x_*-c\|_\infty/R<0.012$. Its horizontal radius is greater than $0.988R$, and its horizontal angular unit vector $e_\phi$ differs from $\tau$ by less than $0.024$, by normalization of the horizontal position. Straight interpolation with the circle misses the axis and gives degree one.

For any nonzero vector $V$ with $|V-e|\le a<1$, its direction makes angle at most $\arcsin a$ with $e$. Its unit direction is therefore at distance at most $\sqrt{2-2\sqrt{1-a^2}}$ from $e$. This is below $0.375$ for a replaced parent. On retained arcs $|T-e|\le0.407$. Hence on every smooth piece the new **unit** tangent $w$ satisfies $|w-\tau|<0.409$. Derivatives in the rest of this paragraph use arclength of the repaired curve. Then $r\phi'=w\cdot e_\phi\ge1-|w-\tau|^2/2-0.024>0.892$, $|r'|<0.433$ and $|z'|<0.409$. For the radial-speed estimate use $|\tau\cdot e_r|\le |e_\phi-\tau|$, where $e_r$ is the actual horizontal radial direction. The projection is a simple degree-one polar graph.

Choose $(0,0,h_0)$ on the chord joining the boundary points of azimuths $0$ and $\pi$, at its intersection with the axis. Then $|h_0|\le0.012R$. Put $g(\phi)=(z-h_0)/r$ and extend the graph radially by $h(\rho,\phi)=h_0+\rho g(\phi)$ over the entire horizontal plane. We have $|g|<0.025$ and
\[
 \left|\frac{dg}{d\phi}\right|
    =\frac{|z'-gr'|}{r\phi'}
    <\frac{0.409+0.025\cdot0.433}{0.892}<0.471 .
\]
Thus $|\nabla h|=\sqrt{g^2+(dg/d\phi)^2}<1/2$. The pieces agree on their bounding rays, and integration along straight segments gives global contraction with Lipschitz constant $1/2$ for the height. The spherical direction loop at the apex has two antipodal points by choice of $h_0$. Its two arcs between them each have length at least $\pi$. As in the [intrinsic cone construction](STRAIGHTENING_NEAR_CIRCLES.md), the completed Euclidean cone over this loop has angle at least $2\pi$, hence is CAT(0). Its realization is length nonincreasing and preserves arclength on the repaired boundary.

## Upper and lower bounds for the saving

At a point $s_0$ with nonpositive original azimuth derivative, $T(s_0)\cdot e_\phi^{\rm orig}\le0$. The original angular vector differs from $\tau(s_0)$ by less than $0.014$, so $|T(s_0)-\tau(s_0)|>1.39$. Within arclength $0.01$ of this point the deviation is still greater than $1.39-0.01(1+1/R)$. Every such point, except possibly subdivision endpoints, belongs to a replacement interval, since retained tangents have deviation below $0.409$. On each replacement its unit chord direction is within $0.409$ of the local reference tangent. Using $2S_i=\int_J|T-v_i|^2$ for that chord direction $v_i$ and integrating over the full $0.02$ interval gives $S>0.001$. This estimate also applies when $s_0$ is an interval endpoint.

For the upper bound, $S_i\le\ell_i(1-V_J\cdot e)=\tfrac12\int_J |T-e|^2$. The squared triangle inequality, disjointness, and the midpoint reference give
\[
             S\le E+L(b/(2R))^2=E+(\pi b)^2/L<3\cdot10^8 .
\]
These estimates enter the [large-count theorem](THEOREM_022.md) with full boundary clearance supplied by the [original-graph passage count](ORIGINAL_GRAPH_PASSAGES.md).
