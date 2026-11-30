# Adding a disk to a minimum-perimeter planar packing

Let $P_n$ denote the least perimeter enclosing $n$ unit disks with pairwise disjoint interiors. For every $n\ge1$,

$$
                0\le P_{n+1}-P_n\le 9n^{-1/4}.                  \tag{1}
$$

In fact for $n\ge25$ the upper bound improves to $8/\sqrt{\sqrt n-1}$. In particular the upper limit of $n^{1/4}(P_{n+1}-P_n)$ is at most eight. The proof keeps the old centers fixed. A family of saturated finite packings below shows that the exponent $1/4$ is the best possible for an estimate that permits any initial configuration and requires keeping all its centers.

## Inserting one center

Let $C$ be the convex hull of $n$ two-separated centers, and let $p=\operatorname{per}(C)$. Use the convention that a segment has perimeter twice its length and a point has perimeter zero. The minimum enclosing perimeter for these fixed centers is $\operatorname{per}(C+B)=p+2\pi$, with $B$ the closed unit disk. A minimum over configurations exists by fixing one center and using compactness on a perimeter sublevel. [Parallel hulls and attainment](THEOREM_008.md)

Choose a point $q$ on $\partial C$ and an outward unit support normal $\nu$. Put $x=q+2\nu$. For any old center $b$, $(x-b)\cdot\nu\ge2$, so $x$ is an admissible center. Write $C'=\operatorname{conv}(C\cup\{x\})$. If $h_C(u)=\max_{b\in C}b\cdot u$ for a unit vector $u$, the planar Cauchy perimeter formula gives

$$
 \operatorname{per}(C')-p
      =\int_0^{2\pi} (x\cdot u_\theta-h_C(u_\theta))_+\,d\theta.
                                                                    \tag{2}
$$

For polygons the formula follows by integrating their projected width over the unoriented directions: the sum of the projected absolute edge lengths is twice the width, and the integral of an individual absolute projection over half a turn is twice the edge length. It holds also for a segment or a point. As $q\in C$, the integrand is bounded by $2(\nu\cdot u_\theta)_+$. Thus the increment is always at most four.

Suppose first $C$ is a polygon with interior and $p\ge8\pi$. Parametrize its boundary counterclockwise by arclength modulo $p$, and let $\mu$ assign each vertex its exterior turning angle. The total mass of $\mu$ is $2\pi$. Fix

$$
                         s=\sqrt{p/(2\pi)} .
$$

Then $2s<p$. Averaging $\mu([q-s,q+s])$ over arclength positions $q$ gives $4\pi s/p$: each vertex contributes for a set of positions of length $2s$. Choose $q$ so that this mass is at most the average and $q,q-s,q+s$ lie in edge interiors. This is possible since the mass is a step function with finitely many jumps. Let $\alpha_+,\alpha_-$ be the turning on the two respective subarcs from $q$ of length $s$. Then

$$
 \alpha_++\alpha_-\le4\pi s/p=\sqrt{8\pi/p}\le1<\pi/2.
$$

Let $e$ be the forward tangent and $\nu$ the outward normal at $q$. By (2) only the semicircle facing $\nu$ matters. On its forward half write $u=\cos\theta\,\nu+\sin\theta\,e$, $0\le\theta\le\pi/2$. Along the forward boundary arc the tangent has the form $\cos\gamma\,e-\sin\gamma\,\nu$, with $0\le\gamma\le\alpha_+$. For $\theta\ge\alpha_+$ its scalar product with $u$ is $\sin(\theta-\gamma)\ge\sin(\theta-\alpha_+)$. Integration to the forward endpoint gives

$$
 h_C(u)-q\cdot u\ge s\sin(\theta-\alpha_+)
                \qquad (\alpha_+\le\theta\le\pi/2).
$$

The backward half obeys the same estimate using $-e$ and $\alpha_-$. On either half, denote its angle by $\alpha$. From $0$ to $\alpha$ the integral of the elementary bound $2\cos\theta$ is $2\sin\alpha$. From $\alpha$ to $\pi/2$ the integrand is bounded by $(2\cos\theta-s\sin(\theta-\alpha))_+$. Setting $v=\theta-\alpha$ and extending the integration to $0\le v\le\pi/2$ bounds this second integral by

$$
\begin{aligned}
 \int_0^{\pi/2}
  \bigl(2\cos\alpha\cos v-(s+2\sin\alpha)\sin v\bigr)_+\,dv
 &=\sqrt{(s+2\sin\alpha)^2+4\cos^2\alpha}-(s+2\sin\alpha)\\
 &\le 2/s .
\end{aligned}
$$

The equality follows by integrating to the unique zero of the expression in parentheses, and the inequality by rationalizing the difference. Summing the two halves gives

$$
 \operatorname{per}(C')-p
 \le2(\alpha_++\alpha_-)+4/s
 \le8\pi s/p+4/s=8\sqrt{2\pi/p}.                                \tag{3}
$$

If $C$ is a segment of length $\ell=p/2>0$, place the new center two units normally above its midpoint. The increment is $2\sqrt{(\ell/2)^2+4}-\ell\le8/\ell=16/p$. This also gives (3) for $p\ge8\pi$. For a point the increment four is attained.

The original $n$ disks of area $\pi$ lie inside $C+B$, of perimeter $p+2\pi$. The planar isoperimetric inequality implies $p\ge2\pi(\sqrt n-1)$. For $n\ge25$ this gives $p\ge8\pi$, so (3) gives the bound $8/\sqrt{\sqrt n-1}\le 4\sqrt5\,n^{-1/4}<9n^{-1/4}$. For $1\le n\le25$, the bound four gives $4n^{1/4}\le4\sqrt5<9$ after multiplying by $n^{1/4}$. Start from a minimizing configuration to obtain (1) and its sharper large-$n$ version. Monotonicity follows by discarding a disk.

## Effect of a deficit in the number of centers

For integers $0\le k<n$, telescoping (1) gives

$$
       0\le P_n-P_{n-k}
         \le 9\sum_{j=n-k}^{n-1}j^{-1/4}
         \le \frac{9k}{(n-k)^{1/4}}.                            \tag{4}
$$

Thus an argument that proves $L\ge2\pi+P_{n-k}$ gives $L\ge2\pi+P_n-9k/(n-k)^{1/4}$. A uniformly bounded deficit gives additive error $O(n^{-1/4})$, and any deficit $k=o(n^{1/4})$ gives additive error tending to zero. These implications require the indicated lower bound at $n-k$.

## The limitation of inserting into an arbitrary fixed configuration

Let $R\ge2$ be an integer. Start with the $3R$ vertices of a regular polygon on the circle of radius $R$. Its adjacent vertices have distance $2R\sin(\pi/(3R))\ge2$. Indeed $\sin t/t$ decreases on this range and at $R=2$ the distance is two. Extend these vertices to a maximal two-separated set in the closed disk $B_R$ by adding centers while possible. The disjoint unit disks lie in $B_{R+1}$, so this terminates after finitely many additions. Write $n_R$ for the number of centers. Maximality covers $B_R$ by their open radius-two disks, and the area bounds give

$$
                     R^2/4\le n_R\le(R+1)^2.
$$

Any admissible additional center $x$ must satisfy $|x|>R+1$. Indeed the disk $B_R$ is already saturated. In the annulus $R\le|x|\le R+1$, the angular distance to a regular polygon vertex is at most $\pi/(3R)$, and its squared distance to that vertex is at most

$$
     1+2R(R+1)\big(1-\cos(\pi/(3R))\big)
       \le1+(1+1/R)\pi^2/9<4 .
$$

For any direction at angle $|\theta|\le 1/\sqrt R$ from the vector $x$, the increase of support over the old hull, which lies in $B_R$, is at least

$$
   (R+1)\cos\theta-R
     \ge 1-(R+1)/(2R)\ge1/4 .
$$

Equation (2) now gives an increment at least $1/(2\sqrt R)\ge n_R^{-1/4}/(2\sqrt2)$. Hence a uniformly smaller order cannot be obtained by inserting one center into every fixed configuration. The example makes no assertion that these saturated configurations minimize perimeter or that the actual sequence $P_{n+1}-P_n$ attains this order.
