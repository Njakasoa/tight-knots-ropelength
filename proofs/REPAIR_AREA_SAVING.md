# Charging the area of chord repairs to the length they save

Let $M$ arclength subarcs of a rectifiable spatial curve have disjoint parameter interiors. Parametrize arc $i$ by a unit-speed absolutely continuous map $x_i:[0,\ell_i]\to\mathbb R^3$, write $T_i=x_i'$ almost everywhere, and choose $b\ge\max_i\ell_i$. Its length saving on replacement by the endpoint chord is

$$
 S_i=\ell_i-|x_i(\ell_i)-x_i(0)|,\qquad S=\sum_iS_i .
$$

Let $A_{\rm fan}$ be the sum of the **parametrized** areas of the fans from each initial endpoint over its arc. Then

$$
 A_{\rm fan}\le \sum_i\ell_i^{3/2}\sqrt{S_i/2}
       \le \sqrt{\tfrac12 S\sum_i\ell_i^3}
       \le b^{3/2}\sqrt{MS/2}.                                  \tag{1}
$$

The orientation can be chosen so the fan boundary is the original arc minus the oriented replacement chord. Self-intersections or intersections between different fans are allowed in (1).

## Area of one fan

Suppress the subscript. For a nonzero chord let $v=(x(\ell)-x(0))/|x(\ell)-x(0)|$; for a zero chord take any unit vector. Integrating $T$ and using unit speed gives

$$
                \int_0^\ell |T-v|^2\,ds=2S_i.                   \tag{2}
$$

The ruled parametrization $H(t,s)=x(0)+t(x(s)-x(0))$, $0\le t\le1$, has area

$$
             A_i=\tfrac12\int_0^\ell |(x(s)-x(0))\times T(s)|\,ds .
$$

Since $x(s)-x(0)=\int_0^s T(u)\,du$ and both tangents have unit norm,

$$
 |T(u)\times T(s)|
 \le |(T(u)-v)\times T(s)|+|v\times(T(s)-v)|
 \le |T(u)-v|+|T(s)-v| .
$$

Integrate over $0\le u\le s\le\ell$. The first summand gives weight $\ell-u$ at $u$ and the second weight $s$ at $s$, so their sum is $\ell\int_0^\ell|T-v|\,ds$. Cauchy–Schwarz and (2) yield $A_i\le(\ell/2)\sqrt{2\ell S_i}$. Summation and Cauchy–Schwarz on the arcs give all of (1).

## A pointwise direction error forces positive saving

Assume in addition that the unit tangent on one arc is Lipschitz in arclength, with constant $\Lambda>0$ (one suffices at unit reach). Suppose $|T(s_0)-v|\ge a>0$ and at least one of the two parameter intervals from $s_0$ to an endpoint has length at least $a/\Lambda$. Then

$$
                     S_i\ge {a^3\over6\Lambda}.                 \tag{3}
$$

Indeed on that side, for arclength distance $t\le a/\Lambda$ from $s_0$, the triangle inequality gives $|T-v|\ge a-\Lambda t$. Apply (2) and integrate its squared lower bound. The length condition always holds if $\ell_i\ge2a/\Lambda$, including when $s_0$ is a block endpoint. When a one-sided length $h<a/\Lambda$ is available, the same argument gives $\bigl[a^3-(a-\Lambda h)^3\bigr]/(6\Lambda)$.

For example, if $\tau$ is a reference tangent and a marked block contains a point with $|T-\tau|\ge d$ there while $|v-\tau|\le d-a$ there, (3) applies. A stronger deviation on any single block gives the corresponding lower bound for $S$. If every marked block has $S_i\ge\sigma>0$, (1) also implies

$$
                    A_{\rm fan}\le {b^{3/2}\over\sqrt{2\sigma}}S .
$$

These estimates apply to the fans and chords of the [straightening construction](STRAIGHTENING_NEAR_CIRCLES.md) with any parameters meeting the stated hypotheses.
