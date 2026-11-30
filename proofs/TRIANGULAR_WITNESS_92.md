# The optimal triangular-lattice witness at multiplicity 92

[Theorem 021](THEOREM_021.md) subsequently proves the unrestricted equality at 92 using the hull below and a different geometric estimate. The obstruction here concerns the endpoint-tangent criterion of Theorem 019.

Among all configurations of 92 distinct sites in a single triangular lattice of spacing two, the least perimeter of their **center hull** is

$$
                        32+16\sqrt3=59.7128129211\ldots .         \tag{1}
$$

For the endpoint-tangent cone criterion of Theorem 019, even exact minimization in the local angle permits a center-hull perimeter of less than $59.66$ at the single radius $R=97/5$. The directed calculation below gives a gap greater than $0.053$. Thus changing the choice of lattice sites cannot certify the exact component law at 92 by that criterion. A packing using centers outside a single triangular lattice, or a stronger geometric lower bound, remains possible. The perimeter of the hull of the unit disks is the center perimeter plus $2\pi$. [Endpoint-tangent criterion](THEOREM_019.md) · [Executable certificate](../experiments/certify_lattice_92.py)

## A witness attaining the lattice value

Use the integer coordinates $(i,j)$ for the physical site $(2i+j,\sqrt3\,j)$. In counterclockwise order take the hull

$$
 (5,1),(7,0),(10,0),(11,1),(11,4),(10,6),
 (6,10),(4,11),(2,11),(0,9),(0,8),(2,4).
$$

The shoelace sum is 158 and the sum of the gcds of the edge coordinates is 24. By Pick's formula there are $(158+24)/2+1=92$ sites, including the boundary. Summing the edge lengths $2\sqrt{i^2+ij+j^2}$ gives (1).

## Reducing all hulls to finitely many hexagons

Suppose a competitor has perimeter at most (1), and write $P$ for its center hull. A collinear configuration has center-hull perimeter at least $4\cdot91$, so $P$ has interior. Let $a,b,c$ be the integer widths of $P$ in the lattice coordinates $i,j,i+j$. Each width is the maximum of the corresponding linear coordinate minus its minimum. Dihedral symmetries of the triangular lattice permute these three widths, so take $a\ge b\ge c$. Put $M=a+b+c$. Every edge displacement $(u,v)$ satisfies

$$
 2\sqrt{u^2+uv+v^2}\ge\frac{\sqrt3}{2}(|u|+|v|+|u+v|).
$$

For example, by lattice symmetry it suffices to take $u,v\ge0$, where the squared inequality reduces to $(u-v)^2\ge0$. Along the convex boundary the total variation of each linear coordinate is twice its width. Consequently $\operatorname{per}(P)\ge\sqrt3 M$. Since $32+16\sqrt3<35\sqrt3$, $M\le34$. Also $a\le b+c$ from $i=(i+j)-j$, hence $a\le17$.

A lattice translation makes the minima of $i$ and $j$ zero. The tight axial hexagon

$$
 H=\{0\le i\le a,\quad 0\le j\le b,\quad h\le i+j\le h+c\}
$$

contains $P$ and every defining support line meets $P$. The integer $h$ satisfies $\max(0,a-c)\le h\le\min(b,a+b-c)$. Set $k=a+b-c-h$; central reflection interchanges $h$ and $k$, so retain $h\le k$. In cyclic order the lattice lengths of its sides, in units of one axial lattice step, are

$$
                       a-h,\ h+c-a,\ k,\ h+c-b,\ b-h,\ h .       \tag{2}
$$

Its physical perimeter is $2M$. Deleting the two open corners of the rectangle $[0,a]\times[0,b]$ gives the number of sites of $H$ as

$$
          N_H=(a+1)(b+1)-\frac{h(h+1)+k(k+1)}2 .
$$

Enumerating these displayed integer bounds and retaining $N_H\ge92$ gives 127 choices. Over all of them the largest side in (2) is 12 and the largest available deletion budget $N_H-92$ is 22.

## Corner chains and site accounting

On each side of $H$, convexity makes the contact with $P$ a closed interval, possibly a single point. Its endpoints are lattice points because the contact is a face or a vertex of the lattice polygon $P$. Around each corner of $H$, the last contact on the preceding side and the first contact on the following side delimit a piece of $\partial P$. Write $u,v$ for the nonnegative lattice distances on those two sides from the corner to the contacts.

At a genuine corner, the oriented incoming and outgoing unit lattice steps make angle $60^\circ$ and form a unimodular lattice basis. In that basis the corner is $(0,0)$, and the chain runs from $(-u,0)$ to $(0,v)$. Whenever the corner is cut, $u,v>0$. Every edge direction of the chain lies strictly between the two axial directions: the pieces along the two support lines are already included in the contact intervals. Consequently its displacements $(i_t,j_t)$ have positive integer coordinates, $\sum i_t=u$, $\sum j_t=v$, and strictly increasing slopes $j_t/i_t$ after collinear neighbors are merged. Conversely, allowing all such positive-step lists includes every chain of an actual competitor. The untouched corner has the empty chain with $u=v=0$. In case a side in (2) has length zero, its supporting line touches $H$ in that single vertex, which must also belong to $P$. The repeated vertex then has empty corner chains.

For a positive-step chain let $A_2$ be twice the area of the polygon between the chain and the two cut-off axial segments, measured in lattice coordinates. Let $b_*=\sum_t\gcd(i_t,j_t)$. The closed cap has $u+v+b_*$ boundary lattice intervals, and the chain itself contains $b_*+1$ lattice points, endpoints included. Removing just the points exterior to $P$ removes

$$
                  \ell=(A_2+u+v-b_*)/2                         \tag{3}
$$

sites by Pick's formula. The perimeter saving is

$$
                  s=2(u+v)-2\sum_t\sqrt{i_t^2+i_tj_t+j_t^2}.     \tag{4}
$$

For the empty chain both values are zero. The verifier accumulates (3) by appending steps. After a chain ending at $(0,v)$, appending $(i,j)$ moves the starting point left by $i$ to keep the new endpoint on the vertical axis. The shoelace sum for twice the cap area increases by $2iv+ij$.

For a genuine $P$, the discarded site sets at different corners are disjoint, including when an axial contact interval consists of a single lattice point. To see this, project rays from an interior point of $P$ out to $\partial H$. Between the last and first contacts adjacent to one corner of $H$, the outer axial sides and the inner convex chain cut out precisely that cap. Every point of $H\setminus P$ belongs to one such radial sector. Rays to retained contact points contain no discarded points. In particular the points shared by two chains when a contact interval has zero length are retained and were excluded in (3). Thus the removal counts add for every hull the lower bound must cover.

## Exhaustive perimeter comparison

At each corner retain, for every triple $(u,v,\ell)$, the largest saving (4). The finite recursion appends **every** positive integer step fitting the two side-length bounds and satisfying $j_t i_{t-1}>j_{t-1}i_t$. The comparative order of slopes and the side bounds are the only restrictions at this enumeration stage. The best saving for a completed triple suffices because the compatibility and site-budget tests use only that triple.

For each of the 127 hexagons, choose one such cap per corner. If a side of length $e$ joins consecutive corners with cuts $(u,v)$ and $(u',v')$, impose $v+u'\le e$. Impose this also on the closing side. The sum of the six $\ell$ must not exceed $N_H-92$. A dynamic program fixes the incoming cut on the first corner and tracks the previous outgoing cut and the remaining site budget. It maximizes the sum of the six savings. Subtract this maximum from $2M$. The preceding arguments ensure that every genuine competitor is represented with its true deletion count and perimeter. Even if one allowed a set of caps that did not give a genuine polygon, it could only decrease the computed lower bound. The upper bound uses the original 92-site witness checked directly.

All length comparisons are exact. Express each sum canonically as $\sum_d c_d\sqrt d$ with distinct squarefree $d$ (including $d=1$) and signed integer $c_d$. Identical coefficient vectors compare equal. Otherwise bound each radical between integer multiples of $1/S$ using $\lfloor\sqrt{S^2d}\rfloor$ and its upward rounding. Refine $S$ if needed until the difference has a strict sign; distinct squarefree radicals are linearly independent over the rationals. The smallest computed lower bound across all 127 hexagons has coefficient vector $c_1=32,\ c_3=16$, proving (1). [Verifier and independent witness checks](../tests/test_lattice_92.py)

## A directed upper bound on the cone budget

Fix $R=97/5$. In the notation of Theorem 019 put $a=2/r+(r-2)/R$, $z=\sqrt{1-a^2}$ and $q=2a\,k(a)B_r(a)/R$. The angle $w=a$ is always eligible by the small-radius calculation there. Testing this angle, the exact pointwise minimum in $w$ is at most $z(1+q)$. Thus at this single radius any center-hull witness passing the all-radius criterion would satisfy

$$
         p\le 2\pi+2\pi\cdot92/R+2\int_2^R z(1+q)\,dr.           \tag{5}
$$

Subdivide $[0,\pi]$ into 512 equal intervals, set $u=(1-\cos\theta)/2$, $r=2+(R-2)u$, and use the exact mass and mean of $\sqrt{u(1-u)}\,du$ on each interval. On a physical cell $[x,y]$, convexity of $a(r,R)$ gives $a\le a_+=\min\{1,\max(a(x,R),a(y,R))\}$. Since $w k(w)B_r(w)$ increases in $w$ and in $r$, throughout the cell $q\le 2a_+k(a_+)B_y(a_+)/R$.

Theorem 014 writes $z=\sqrt{(r-2)(R-r)}\,g_R(r)/R$, where $g_R(r)=\sqrt{1+(R-2)/r+2R/r^2}$ is convex. Its secant on $[x,y]$ is therefore a pointwise upper bound. Its weighted integral is evaluated at the known cell mean and multiplied by the cell mass. Summing these upper bounds times one plus the respective upper gains, with 160-bit outward-rounded arithmetic, bounds the right side of (5) by $59.65960$. Since (1) exceeds $59.71281$, no triangular-lattice witness attains the required budget. [Exact cell moments](../experiments/certify_visual_packing.py) · [Directed upper calculation](../experiments/certify_lattice_92.py)
