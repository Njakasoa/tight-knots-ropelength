# Theorem 019 — the exact component packing law through multiplicity 91

Let a finite link have reach at least one. For a component $K$ of length $L$, let $n=\sum_{J\ne K}|\operatorname{lk}(K,J)|$. Write $I_n$ for the infimum of $L$ at fixed $n$, and $P_n$ for the minimum perimeter enclosing $n$ unit disks with pairwise disjoint interiors in the plane. Then

$$
 I_n=2\pi+P_n\qquad (n=89,91,94,95,102).
$$

A planar component attains each value, including when a single other filament carries all $n$ turns. Together with Theorem 015 this gives the exact component minimum for every $1\le n\le91$, for $94\le n\le96$, and for $n=102$. The pointwise estimate and the sufficient condition below hold for arbitrary $n$. [Planar attainment](THEOREM_008.md) · [Previous finite range](THEOREM_015.md)

## A pointwise estimate with no angular subdivisions

First take smooth centerlines. Fix $p\in K$ and, along an arclength circuit $x(s)$ starting at $p$, write $x-p=r\omega$, $R=\max r$ and $V_p=\int|\omega'|\,ds$. Use

$$
 w=r|\omega'|,\qquad t=|r'|=\sqrt{1-w^2},\qquad
 a=\frac2r+\frac{r-2}{R},\qquad z=\sqrt{1-a^2}.
$$

For $2<r<R$ one has $0<a<1$, since $1-a=(r-2)(R-r)/(rR)$. Define

$$
\begin{aligned}
 \delta(w)&=\sqrt{3+w^2}-w-1=k(w)(1-w^2),\\
 k(w)&=\frac{2}{(1+w)(\sqrt{3+w^2}+w+1)},\\
 B_r(w)&=1-\frac{1+\delta(w)/2}{r},\qquad H_r(w)=w\,k(w)B_r(w).
\end{aligned}                                                     \tag{1}
$$

The tangent-clearance lemma puts every point of a linked unit tube on a cone generator at distance at least $1+\delta(w)$ from $x$. Its distance from $p$ is also at least one. When $r\ge2+\delta(w)$ the permitted part of the radial interval has upper endpoint at most $r-1-\delta(w)$. Relative to the original endpoint $r-1$, the area available per unit $s$ drops by at least

$$
 \bigl((r-1)\delta(w)-\delta(w)^2/2\bigr)|\omega'|
 = H_r(w)(1-w^2).
$$

Thus for $t>0$ the remainder after subtracting the angular cost and the flux-area bound with multiplier $2/R$, divided by $t$, is at least

$$
 f(w)=\frac{1-aw}{t}+\frac{2}{R}H_r(w)t .                       \tag{2}
$$

Call an angle eligible when $r\ge2+\delta(w)$, so that (2) applies. The basic estimate $(1-aw)/t\ge z$ holds for every angle. Since $\delta$ decreases and $\delta(0)=\sqrt3-1$, every angle is eligible once $r\ge1+\sqrt3$. [Cone flux and tangent clearance](THEOREM_015.md)

For $r\ge2$, $H_r$ is increasing on $[0,1]$ and $H_r(w)/w$ is decreasing on the eligible interval for $w>0$. To see the first assertion put $s_0=\sqrt{3+w^2}$. The logarithmic derivative of $wk(w)$ is

$$
 \frac1{w(1+w)}-\frac{s_0+w}{s_0(s_0+w+1)}>0 .
$$

Indeed $s_0\ge1+w\ge w(1+w)$ for $0\le w\le1$. The factor $B_r$ is positive and increasing since $\delta'=w/s_0-1$. For the second assertion, use

$$
 -\frac{k'}k\ge\frac1{1+w}\ge\frac12,\qquad
 \frac{B_r'}{B_r}=\frac{1-w/s_0}{2r-2-\delta(w)}\le\frac12 ,
$$

where $r\ge2+\delta(w)$. This proves the asserted monotonicity of $H_r(w)/w=k(w)B_r(w)$.

Set $u=\operatorname{arctanh}w$, $\alpha=\operatorname{arctanh}a$, $h=u-\alpha$, and introduce

$$
 S=\frac2R k(a)B_r(a),\qquad q=aS=\frac2R H_r(a).
$$

The base angular term divided by $z$ is exactly $\cosh h$. We first dispose of any ineligible $w$, for which only this base term is available. Such an angle requires $2<r<1+\sqrt3$ and $w<w_c=[3-(r-1)^2]/[2(r-1)]$. Moreover

$$
 \frac{1-w_c}{1-a}=\frac{rR(r+2)}{2(r-1)(R-r)}
     \ge\frac{r(r+2)}{2(r-1)}\ge 2+\sqrt3 .
$$

The last inequality follows by AM–GM applied to $(r-1)+3/(r-1)$. Thus $w_c<a$, so $a$ is eligible. Using $(1+a)/(1+w)\ge1$ in the logarithm for $\alpha-u$ gives $\alpha-u\ge\log(2+\sqrt3)/2$. Consequently the base ratio alone is at least $\sqrt{3/2}$. Since $wk(w)\le k(1)=1/4$, we have $0\le q\le1/(2R)\le1/8$. The base ratio therefore exceeds $1+q$ on the entire ineligible set.

Now suppose $w$ is eligible.
If $h\ge0$, then $H_r(w)\ge H_r(a)$ and $t/z=\cosh\alpha/\cosh(\alpha+h)\ge e^{-h}$. Consequently

$$
 \frac{f(w)}z\ge\cosh h+qe^{-h}
          =\frac{e^h+(1+2q)e^{-h}}2\ge\sqrt{1+2q}.
$$

Also $q-(\sqrt{1+2q}-1)=2q^2/(1+\sqrt{1+2q})^2\le q^2/2$. Since $q=aS\le S$, this proves $f(w)/z\ge1+q-S^2/2$ on this half.

If $h\le0$, then $t/z\ge1$ and every angle between $w$ and $a$ is eligible. The monotonicity of $H_r(w)/w$ gives $H_r(w)\ge wH_r(a)/a$, also at $w=0$. The derivative of $\tanh$ is at most one, so $w\ge a-|h|$. Completing the square gives

$$
 \frac{f(w)}z\ge\cosh h+Sw
    \ge 1+q+\frac{h^2}{2}-S|h|
    \ge 1+q-\frac{S^2}{2}.
$$

For $R\ge16$ the quadratic loss can be reduced further. If $h\le-1/4$, the base ratio $\cosh h\ge\cosh(1/4)>1+1/32\ge1+q$ already suffices. For $-1/4\le h\le0$ set

$$
 w_0(a)=\max\{0,(4a-1)/(4-a)\}.
$$

The addition formula for $\tanh$, together with $\tanh(1/4)<1/4$, shows that $w\ge w_0(a)$. The derivative of $\tanh$ between $u$ and $\alpha$ is at most $1-w_0(a)^2$. Substituting $w\ge a-(1-w_0(a)^2)|h|$ in the preceding square completion gives a loss of at most $S^2(1-w_0(a)^2)^2/2$. For $h\ge0$ the earlier loss was at most $q^2/2=a^2 S^2/2$. These two half-intervals give the following uniform relative gain for every $2<r<R$:

$$
 G(r,R)=\max\{0,aS-S^2 E^2/2\},\qquad E=
 \begin{cases}
  \max\{a,1-w_0(a)^2\}, & R\ge16,\\
  1, & 4\le R<16 .
 \end{cases}                                                      \tag{3}
$$

The values at $r=R$ can be set to zero. Where $w=1$ the unnormalized right side $t z(1+G)$ vanishes and the left side is nonnegative. The original nonnegative estimate also suffices at the radial endpoints and below $r=2$.

## A sufficient condition for every multiplicity

The linked tubes require flux area at least $\pi n$ and $R\ge4$. Integrating along the trip from $r=0$ to $R$ and back, exactly as for the radial inequality of Theorem 015, gives

$$
 L-2V_p\ \ge\ \frac{2\pi n}{R}
          +2\int_2^R z(r,R)(1+G(r,R))\,dr.                      \tag{4}
$$

If $p_n$ is the perimeter of the convex hull of any $n$ two-separated planar centers, it suffices to show that the right side of (4) is at least $p_n-2\pi$ for all $R\ge4$. Indeed $P_n\le p_n+2\pi$. A failure of $L\ge2\pi+P_n$ would imply $V_p<3\pi$ at every $p\in K$. The Plateau density bound, lift to the branched cover, and planar majorization of Theorem 014 then imply $L\ge2\pi+P_n$, a contradiction. The smoothing and rescaling argument there extends the conclusion to links of unit reach with $C^{1,1}$ centerlines. [Visibility criterion and smooth approximation](THEOREM_014.md)

## Directed comparisons

Take the triangular lattice with basis $(2,0),(1,\sqrt3)$ and the convex hull with counterclockwise lattice vertices

$$
 (-5,1),(-4,-1),(-1,-4),(1,-5),(4,-5),(5,-4),
 (5,0),(3,3),(2,4),(0,5),(-4,5),(-5,4).
$$

In lattice coordinates the shoelace sum is 152 and the sum of the edge-coordinate gcds is 24. Pick's formula counts $152/2+24/2+1=89$ lattice sites including the boundary. All are mutually two-separated in the physical plane. The squared lattice norms of the edges, before multiplying by four, are $1,3,7,9,16$ with multiplicities $1,5,1,3,2$ respectively. Thus

$$
 p_{89}=36+10\sqrt3+2\sqrt7
       \le 5861201073/10^8 .                                    \tag{5}
$$

The same translated lattice search gives the remaining witnesses in the table. It picks the $n$ nearest lattice sites to each translate $(i/12,j/12)$ for $0\le i,j\le12$ in lattice coordinates and computes each actual hull. The directed verifier records all five polygons, checks their orientation and contained site counts, and rounds every physical edge length upwards in units of $10^{-8}$. [Witness search](../experiments/certify_visual_packing.py) · [Five explicit hulls and directed verifier](../experiments/certify_sharp_tangent.py)

| $n$ | Twice lattice area | Edge-coordinate gcd sum | Center-hull perimeter upper bound |
|---:|---:|---:|---:|
| 89 | 152 | 24 | $5861201073/10^8$ |
| 91 | 154 | 26 | $593205081/10^7$ |
| 94 | 161 | 25 | $3012435567/50000000$ |
| 95 | 163 | 25 | $6061201073/10^8$ |
| 102 | 175 | 27 | $1569615243/25000000$ |

The following cell bounds suffice to reproduce the strict comparisons without minimizing over $w$. Let $R$ range over $[A,B]\subset[4,128]$. Discard the positive integral from $A$ to $R$. On a cell $[x,y]\subset[2,A]$ set $r_*=\min\{y,\max\{x,\sqrt{2B}\}\}$ and use

$$
\begin{aligned}
 a_-&=a(r_*,B),\\
 a_+&=\min\{1,\max\{a(x,A),a(y,A)\}\}.
\end{aligned}
$$

These bound $a(r,R)$ by its decrease in $R$, convexity in $r$, and unconstrained minimum at $r=\sqrt{2B}$ for $R=B$. If an outward-rounded comparison cannot distinguish $\sqrt{2B}$ from a cell endpoint, the unrestricted value $2\sqrt{2/B}-2/B$ remains a lower bound. Monotonicity of $H_r$ in its angle and its radius $r$, together with the decrease of $k$ and $\delta$ in (1), gives $q\ge q_-$ and $S\le S_+$, where

$$
 q_-=\frac{2a_- k(a_-)}{B}\left(1-\frac{1+\delta(a_-)/2}{x}\right),\qquad
 S_+=\frac{2k(a_-)}{A}\left(1-\frac{1+\delta(a_+)/2}{y}\right).
$$

Take $E_+=1$ for $A<16$ and $E_+=\max\{a_+,1-w_0(a_-)^2\}$ for $A\ge16$. Then $G_{\rm cell}=\max\{0,q_--(S_+ E_+)^2/2\}$ is a valid cell gain. Since $z(r,R)\ge z(r,A)$, multiply $1+G_{\rm cell}$ by the Jensen lower bound for $2\int_x^y z(r,A)\,dr$. Explicitly, subdivide $[0,\pi]$ into equal intervals in $\theta$, set $u=(1-\cos\theta)/2$ and $r=2+(A-2)u$. For the corresponding $u$ interval let $m$ and $\bar u$ be the mass and mean for the weight $\sqrt{u(1-u)}\,du$. The Jensen bound is

$$
 \frac{2(A-2)^2}{A}\,m\,
 \sqrt{1+\frac{A-2}{\bar r}+\frac{2A}{\bar r^2}},
 \qquad \bar r=2+(A-2)\bar u .
$$

The radical as a function of $\bar r$ is convex, as proved in Theorem 014. The cell masses and first moments are integrals of elementary trigonometric polynomials. [Quadrature and Jensen implementation](../experiments/certify_tangent_packing.py)

Start with $[4,128]$. Accept $[A,B]$ when the sum of these directed lower cell bounds plus $2\pi n/B$ exceeds the corresponding center-hull perimeter upper bound minus $2\pi$. Otherwise bisect $[A,B]$ and apply the same rule to its two closed children. The directed 110-bit calculation covers the whole interval for each stated $n$.

| $n$ | Angular quadrature cells | Accepted radius intervals |
|---:|---:|---:|
| 89 | 96 | 100 |
| 91 | 384 | 296 |
| 94 | 96 | 121 |
| 95 | 384 | 566 |
| 102 | 128 | 198 |

For $R\ge128$ the basic radial integral increases with $R$, and its Jensen lower bound at 128 already exceeds every required target. This proves the stated component bounds. [Directed certificate](../experiments/certify_sharp_tangent.py)

## A ceiling for this cone criterion from multiplicity 424

Even exact minimization over the angle in the endpoint-corrected integrand (2), with the same angular cost and flux multiplier $2/R$, cannot certify the planar packing law by (4) for any $n\ge424$. This statement concerns the specific sufficient condition requiring the angle-minimized bound at **every** real $R\ge4$. It leaves the geometric length question at those multiplicities open.

Indeed the trial angle $w=a$ is always eligible. At that angle the divided remainder is $z(1+q)$ and $q\le1/(2R)$. Hence it bounds the pointwise minimum from above. To bound its integral put $x=r/R$, $x_0=2/R$, and $\phi(x)=\sqrt{1-x^2}$. We have $a=x+2(1/x-1)/R$. Applying the upper tangent line of the concave function $\phi$ at $x<1$ gives

$$
 z(r,R)\le\phi(x)-\frac{2(1-x)}{R\sqrt{1-x^2}}.
$$

Now $\int_0^1\phi(x)\,dx=\pi/4$, $\int_0^{x_0}\phi(x)\,dx\ge x_0\sqrt{1-x_0^2}$, and

$$
 \int_{x_0}^1\frac{1-x}{\sqrt{1-x^2}}\,dx
 =\frac\pi2-\arcsin x_0-\sqrt{1-x_0^2}.
$$

Integrating the tangent line and using $Rx_0=2$ therefore yields

$$
 2\int_2^R z\,dr\le \frac{\pi R}{2}-2\pi+4\arcsin(2/R).
$$

Also $z\le\phi(r/R)$, so $2\int_2^R zq\,dr\le\pi/4$. Taking the single radius $R=2\sqrt n$ in the sufficient condition, any candidate center-hull perimeter $p_n$ passing that test would have to satisfy

$$
 p_n\ \le\ U(n)=2\pi\sqrt n+\frac{\pi}{4}+4\arcsin(1/\sqrt n).  \tag{6}
$$

On the other hand, Oler's inequality for two-separated centers and the planar isoperimetric inequality give $n\le p_n^2/(8\pi\sqrt3)+p_n/4+1$. With $c=\pi\sqrt3$, this means

$$
 p_n\ \ge\ D(n)=\sqrt{3\pi^2+8c(n-1)}-c .
$$

This applies also to an optimal center hull. [Oler's inequality in this normalization](THEOREM_016.md)

At $n=424$, direct outward-rounded 160-bit ball evaluation gives the strict rational comparison

$$
 \sqrt{3\pi^2+8c\cdot423}-c-2\pi\sqrt{424}
     -\frac{\pi}{4}-4\arcsin(1/\sqrt{424})>\frac1{160}.         \tag{7}
$$

For $t=\sqrt n$, the derivative of $\sqrt{8ct^2+3\pi^2-8c}$ exceeds $\sqrt{8c}$ because $3\pi^2-8c<0$. Also $\sqrt{8c}>2\pi$, whereas the derivative of $U(t^2)$ is less than $2\pi$ for $t>1$. Thus $D(n)-U(n)$ increases throughout $n\ge424$. The strict contradiction to (6) persists for every such integer, even with an optimal planar packing witness.
