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
