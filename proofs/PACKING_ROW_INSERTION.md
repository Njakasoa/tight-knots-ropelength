# Adding a row of disks to a planar packing

Let $C$ be the convex hull of $m\ge1$ centers in the plane, with mutual distances at least two, and let $p=\operatorname{per}(C)$. A segment has perimeter twice its length and a point has perimeter zero. The least convex region enclosing these particular unit disks is $C+B$, where $B$ is the closed unit disk, and its perimeter is $p+2\pi$. The increase of either perimeter is therefore the same.

For **every** $k\ge1$, the old centers can be kept fixed while inserting $k$ further centers with separation two. If $p\ge10^{10}$, one can achieve

$$
          \operatorname{per}(C_{\rm new})-p
              \le {26 k\over p}+{34\over\sqrt p}.                 \tag{1}
$$

In particular, if $p_m=P_m-2\pi$ is the perimeter of an optimal center hull with $m$ centers, then $P_{m+k}-P_m\le26k/p_m+34/\sqrt{p_m}$ whenever $p_m\ge10^{10}$. Here $P_m$ denotes the enclosing perimeter of the unit disks. Since $p_m\ge2\pi(\sqrt m-1)$ by isoperimetry, this gives $O(k/\sqrt m+m^{-1/4})$ uniformly in $k$. The additive term is charged once even if $k$ is much greater than $\sqrt m$. For small $m,k$ one can also use the parameterized and full-layer bounds below, or the [one-center estimate](PACKING_PERIMETER_INCREMENT.md).

## One short row

Choose a positive integer $b$, a stride $a\ge2$ and a buffer length $s>2$. Suppose $p>0$ and set

$$
 A=a(b-1)+2s,\qquad \alpha={2\pi A\over p},\qquad
 \alpha<\pi,\qquad a\cos(\alpha/2)\ge2.                         \tag{2}
$$

One can insert $b$ centers at cost

$$
                      2\alpha+4\arcsin(2/s).                    \tag{3}
$$

When $b=1$ the stride condition is unnecessary.

First suppose $C$ has interior. Parametrize its polygonal boundary counterclockwise by arclength. Average the total exterior turning of closed windows of length $A$ over their starting positions. The mean is $2\pi A/p$, since each vertex contributes for a measure $A$ of starting positions. Select a window with turn at most $\alpha$. We may require both endpoints and the positions at offsets $s+ia$, $0\le i<b$, to be in open edges. Finitely many positions are excluded, and the turning is constant on the complementary intervals except at the finitely many endpoint events. The average bound is attained on at least one such interval. Denote the selected points at these offsets by $q_i$ and their outward unit normals by $\nu_i$. Use new centers $x_i=q_i+2\nu_i$. The supporting line at $q_i$ separates $x_i$ by distance at least two from every old center.

Throughout the window, the lifted tangent angles range over an interval of length at most $\alpha$. Take the unit vector $e$ at the midpoint of that interval, and write $\beta$ for the angle of the tangent relative to $e$. Every forward unit tangent has projection at least $\cos(\alpha/2)$ onto $e$. The outward unit normal has projection $\sin\beta$ onto $e$, nondecreasing as the boundary turns through angles in $[-\alpha/2,\alpha/2]\subset(-\pi/2,\pi/2)$. It follows for $i<j$ that

$$
          (x_j-x_i)\cdot e\ge (j-i)a\cos(\alpha/2)\ge2 .
$$

Let $I$ be the closed interval of outward normal angles from the initial edge of the window to its final edge, using increasing unwrapped angles. Its angular length is at most $\alpha$. Since $x_i\in C+2B$, the support function increases by at most two in any unit direction. We claim it can increase only within angular distance $\eta=\arcsin(2/s)$ of $I$.

Indeed, a direction $u$ with $\nu_i\cdot u\le0$ has $x_i\cdot u\le h_C(u)$. Otherwise lift the angle of $u$ to within $\pi/2$ of the angle of $\nu_i$. Suppose it is ahead of the last angle in $I$ by at least $\eta$. Along the forward buffer of length $s$ from $q_i$, each outward normal lags $u$ by an angle in $[\eta,\pi/2]$. The projection of the forward unit tangent onto $u$ is the sine of this lag and is at least $\sin\eta$. The endpoint of that buffer therefore has projection at least $q_i\cdot u+s\sin\eta=q_i\cdot u+2\ge x_i\cdot u$. The same argument in reverse arclength uses the backward buffer when $u$ lies behind the first angle of $I$. These arguments integrate over open edges; vertices have arclength measure zero. Thus the increase of support is at most two on a set of angles of measure at most $\alpha+2\eta$. The Cauchy support-function formula integrates this gain over a full turn to give (3).

If $C$ is a segment, (2) gives $A<p/2$, its length. Take the window on that segment in either direction and use a single common perpendicular normal. Projections onto the segment separate the centers by the stride; the support estimate uses the same two straight buffers. This also proves (3) for the segment convention.

## Arbitrarily many centers

For parameters satisfying (2), split $k$ into batches of at most $b$ centers. Apply the short-row construction to the updated hull after each batch. The hull perimeter can only increase, so (2) continues to hold with the current perimeter and the actual batch size. Summing (3), with the curvature contribution evaluated separately at each batch's true size, gives the finite estimate

$$
 \operatorname{per}(C_{\rm new})-p
 \le {4\pi a k\over p}
   +\left\lceil{k\over b}\right\rceil
          \left({8\pi s\over p}+4\arcsin(2/s)\right).           \tag{4}
$$

For (1) take $a=2.01$, $b=\lfloor p/1000\rfloor$, $s=\sqrt p$. Already for $p\ge10^6$ the total-angle bound in (2) is at most $2\pi(0.00201+2/\sqrt p)<0.026$, so the stride condition holds. At $s\ge1000$, integration of the derivative of $\arcsin$ yields $\arcsin(2/s)\le2.001/s$. Hence $4\pi a<25.3$ and $8\pi s/p+4\arcsin(2/s)<34/\sqrt p$. For $p\ge10^{10}$ we have $b\ge p/1001$, and the right side of (4) is at most

$$
 \left(25.3+{34034\over\sqrt p}\right){k\over p}
       +{34\over\sqrt p}
 < {26k\over p}+{34\over\sqrt p}.
$$

There is also an elementary all-size full-layer bound. If $d$ is the diameter of $C$, the boundary of $C+2B$ has points with any prescribed projection between its two supports parallel to a diameter's perpendicular. One may choose at least $1+\lfloor d/2\rfloor$ such points at projection levels separated by two. All have distance two from $C$. Adding any of them increases the perimeter by at most $4\pi$, by containment in $C+2B$. Repeating on the updated hull preserves the diameter lower bound and proves

$$
 \operatorname{per}(C_{\rm new})-p
 \le 4\pi\left\lceil {k\over 1+\lfloor d/2\rfloor}\right\rceil
$$

also for point and segment starting configurations. For any $p>0$, $d\ge p/\pi$ by the Cauchy width formula.

## A complete row at arclength spacing two

For any center hull of perimeter $p\ge4$ and every positive integer $k$,
one can retain all its centers and insert $k$ more at a perimeter cost
$$
       \Delta p\le \frac{8\pi k}{p-2}+8\sqrt{\frac{2\pi}{p}}.       \tag{5}
$$
In particular a full batch of $b=\lfloor p/2\rfloor$ centers costs at
most $4\pi$. Here and below arclength is measured on the original hull.

Choose points $q_i$ in edge interiors in cyclic order, with every cyclic
gap at least two, and let $x_i=q_i+2\nu_i$ for the outward unit normals.
A support line gives distance at least two from each $x_i$ to the old
centers. For two sites choose the boundary arc between them whose
total exterior turn $\theta$ is at most $\pi$. Its length $d$ is at
least two. Project its chord in the direction halfway between its
initial and final tangents, oriented along the arc. The tangent
integral has projection at least $d\cos(\theta/2)$ and twice the
difference of outward normals has projection $4\sin(\theta/2)$. Thus
$$
 |x_j-x_i|\ge 2\cos(\theta/2)+4\sin(\theta/2)\ge2 .
$$
The last expression is concave in $\theta/2$ on $[0,\pi/2]$, with
endpoint values two and four. A segment is traversed once on each side,
with a turn of $\pi$ at each end and opposite normals on its two sides.
The projection proof applies with this convention. The full batch fits
in $C+2B$, whose perimeter exceeds $p$ by $4\pi$.

For a partial batch $1\le j\le b$, use successive gaps of two, with
the remaining cyclic gap at least two. For $j=1$ no separation check is
needed. Put $s=\sqrt{p/(2\pi)}$ and $A=2(j-1)+2s$. Its cost is at most
$$
       \frac{8\pi(j-1)}p+8\sqrt{\frac{2\pi}p}.                    \tag{6}
$$
If $A\ge p$, the full parallel-body cost $4\pi$ is already bounded by
$4\pi A/p$. Otherwise choose a window of length $A$ with turn
$\alpha\le2\pi A/p$ by the averaging argument above. Put the first
and last sites at distance $s$ from the window ends. Generic choice
avoids all vertices at sample points, including on a doubled segment.

The support gain on the window's interval $I$ of normal angles is
at most two. Outside $I$ write $t$ for angular distance to $I$ on the
circle. If a site increases the support in direction $u$, lift the
angle of $u$ to within $\pi/2$ of that site's outward normal. It lies
beyond one end of the lifted interval. In the buffer of length $s$
on that side, the angles between $u$ and the normals range from at
least $t$ to at most $\pi/2$. The signed projection towards the buffer
endpoint therefore gains at least $s\sin t$, while the normal offset
gains at most $2\cos t$. No site contributes when $t\ge\pi/2$.
This argument also works when $I$ spans more than a half-circle.
Integrating in the two directions outside $I$ bounds their total
contribution by
$$
 2\int_0^{\pi/2}(2\cos t-s\sin t)_+\,dt
       =2(\sqrt{s^2+4}-s)\le4/s.
$$
The Cauchy perimeter formula gives $\Delta p\le2\alpha+4/s$.
Substitution of $A$ and $s$ gives (6).

Write $k=hb+j$ with $0\le j<b$. Insert $h$ full batches of the
initial size $b$. At each stage the current perimeter is at least
$p$, so these sites still fit and the cost per batch is at most
$4\pi$. Apply (6) once if $j>0$, with the current perimeter. Since
$b\ge(p-2)/2$, adding these costs proves (5).
