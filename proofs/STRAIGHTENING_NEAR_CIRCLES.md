# Straightening short portions of a curve near a parametrized circle

Let $x(s)$ be a unit-speed regular analytic closed curve of length $L=2\pi R$ and reach at least one. After a rigid motion set $c(s)=R(\cos(s/R),\sin(s/R),0)$, $\tau=c'$ and $T=x'$. Assume

$$
  R\ge10^{23},\qquad \|x-c\|_\infty\le R/1000,\qquad
  \int_0^L |T-\tau|^2\,ds<10^{11}.
$$

The horizontal argument of $x$ has degree one: straight interpolation with $c$ misses the axis. If its arclength derivative is positive everywhere, its horizontal projection is simple. A sufficiently fine inscribed polygon has a simple horizontal shadow as well. Indeed its successive vertex arguments increase around one turn, with gaps less than $\pi$. The projected edges lie in successive closed angular sectors and their interiors have strictly intermediate arguments. Apply the polygonal criterion of [Theorem 018](SHORT_CROSSING_DIAGRAMS.md) with no splitting chords, separation radius one, and boundary clearance tending to two. Inscription changes neither the linking numbers for sufficiently fine meshes nor the limit length. This gives $L\ge2\pi+P_n$ for any unit-reach link having $x$ as its measured component.

Suppose instead that the azimuth derivative is nonpositive somewhere. We construct a radial graph disk after $M$ chord replacements of lengths at most $2\cdot10^{15}$. If $S$ is the length saved, then

$$
                  M\le10^{20},\qquad S\ge 1/50,\qquad S\ge 2\cdot10^{-6}M.           \tag{1}
$$

## Mark the blocks and estimate the saving

Set $B=10^{15}$. Partition the parameter circle into $\lfloor L/B\rfloor$ equal blocks of length $\ell$ between $B$ and $2B$. Mark a block if it contains a point with $|T-\tau|>1/16$, using closed blocks at endpoints. Since $|T'|\le1$ and $|\tau'|=1/R$, the deviation is $2$-Lipschitz. Each marked block has a one-sided subinterval of length $1/128$ on which it exceeds $3/64$. These subintervals have disjoint interiors, so $M(3/64)^2/128<10^{11}$ whenever $M>0$. This gives the count in (1).

Replace each marked arc by its chord, parametrized with constant velocity $V=\ell^{-1}\int T$. For every $s$ in that block Cauchy--Schwarz and the variation of $\tau$ give

$$
             |V-\tau(s)|\le \sqrt{10^{11}/B}+2B/R<11/1000 .
$$

The chord is nonzero. Its unit direction $v$ satisfies $|v-V|=1-|V|\le|V-\tau(s)|$, hence $|v-\tau(s)|<22/1000$. Its length saving is exactly

$$
                 \ell-\ell|V|=\tfrac12\int_{\rm block}|T-v|^2\,ds .
$$

On the marked subinterval this is at least $(3/64-22/1000)^2/256>2\cdot10^{-6}$, giving the bound proportional to $M$.

Let $s_0$ be a point of nonpositive azimuth derivative and let $e_\phi$ be the actual horizontal azimuth unit vector there. Normalizing the horizontal displacement from the axis changes its difference from the ideal unit radial vector by at most $2/1000$, so $|e_\phi-\tau(s_0)|\le2/1000$. Since $T(s_0)\cdot e_\phi\le0$, we get $|T(s_0)-\tau(s_0)|\ge\sqrt{2-4/1000}>7/5$. The block containing $s_0$ is marked. On a one-sided subinterval of length $1/16$ inside it the deviation exceeds $7/5-1/8$. The saving there is at least $(7/5-1/8-22/1000)^2/32>1/50$. This proves (1) even if $s_0$ is a block endpoint.

## The graph after replacement

Let $x_*$ denote the piecewise smooth curve after all replacements. It has speed at most one in the original parameter. During an individual replacement both parametrizations stay within $2B$ of the initial endpoint, so $|x_*-c|\le R/1000+4B<R/500$. At every smooth point $|x_*'-\tau|\le1/16$, on retained arcs by definition and on chords by the preceding estimate. The actual azimuth vector differs from $\tau$ by at most $2/500$. Consequently the horizontal radius $r$ exceeds $0.99R$, the angular speed satisfies $r\phi'>0.9$, and $|r'|<0.1$, $|z'|\le1/16$. Interpolation with $c$ still gives degree one. Thus $x_*$ traverses a simple polar graph over all azimuths exactly once.

Choose the apex $o=(0,0,h_0)$ where the axis meets the chord between the two boundary points at azimuths $0$ and $\pi$. We have $|h_0|\le R/500$. In horizontal polar coordinates the full spatial cone over $x_*$ is the graph of the function

$$
       h(\rho,\phi)=h_0+\rho g(\phi),\qquad g(\phi)=(z(\phi)-h_0)/r(\phi).
$$

Here $|g|<1/100$ and $|g'|=|z'-g r'|/(r\phi')<1/10$ on each boundary piece (primes in the numerator and denominator on the right denote $s$ derivatives). Thus $|\nabla h|=\sqrt{g^2+(g')^2}<1/2$. The pieces match on their bounding rays. Integrating on straight segments proves the same Lipschitz bound globally, including across the apex and along rays. The spanning disk is the restriction to $0\le\rho\le r(\phi)$.

## Intrinsic cone and its realization

The spherical direction curve $\omega=(x_*-o)/|x_*-o|$ is simple by its azimuth. The directions at azimuths $0$ and $\pi$ are antipodal by construction of $o$. Hence its length $\alpha$ is at least $2\pi$, since both connecting arcs have length at least $\pi$. Use the complete Euclidean metric cone $Z$ of total angle $\alpha$, parametrized by radial distance $t$ from $o$ and by arclength $\theta$ along $\omega$. A Euclidean cone of angle at least $2\pi$ is CAT(0). The map $(t,\theta)\mapsto o+t\omega(\theta)$ realizes its sectors in space with metric $dt^2+t^2d\theta^2$ on the smooth pieces. It preserves boundary arclength and is globally length nonincreasing, including across the seam and the apex. In this cone $x_*$ is a simple polar boundary enclosing a disk. This establishes all the geometric inputs for the [localized passage count](LOCALIZED_PASSAGE_COUNT.md). [Euclidean cone criterion, Bridson and Haefliger, II.3.14](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bridsonhaefligerx.pdf).
