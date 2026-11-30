# Optimal staggered blocks at the same component count

Let $G_M$ be the infimum of $L/[M(M-1)]^{3/4}$ over the following
representatives of $T(M,M)$. Start with any integer number $T$ of
constant-speed shells and any ordered block partition from
[Theorem 009](NONUNIFORM_BLOCKS.md). Retain any $M$ of the strands,
including a core and a touching first-shell strand. Retaining this
pair makes the tube radius exactly one after deletion. Put
$A=\sqrt3\,q_0$, with $q_0,\alpha_2,\mathcal C_*$ as in that theorem. Then

$$
 \lim_{M\to\infty} M^{1/4}\left(\frac{G_M}{\alpha_2}-1\right)
       =A^{1/4}\mathcal C_* .
$$

The integer $M$ is unrestricted. Optimizing how many excess components
to create and which strands to delete gives the same first correction
as the continuous block profile, after changing the scale from $T$ to
$M$. This also puts the 13.288% to 13.897% reduction against the best
uniform-block correction on an equal-component-count basis.

## Upper bound at every count

Fix a bounded positive continuous profile $\beta$, and greedily round
the prescribed block sizes as in Theorem 009. Equation (10) there and
ordinary Riemann sums give a constant $B_\beta$ such that the full count is
$$
 M_T=A T^2+B_\beta T^{3/2}+o(T^{3/2}).
$$
Indeed $S_T(f)\to\int\beta f$ and $R_T(f)\to\int f/\beta$ for each
continuous $f$, with a vanishing contribution from the truncated last
block. In particular $M_T-M_{T-1}=o(T^{3/2})$. At the first index with
$M_T\ge M$, the excess is bounded by this jump even when counts can
decrease at other indices. Thus $M/T^2\to A$ at the crossings.

All component lengths are $O(T)$ here. Deleting the excess changes
the length by $o(T^{5/2})$ and changes the denominator by a relative
$o(T^{-1/2})$. Equation (5) of Theorem 009 now bounds the upper limit
by $A^{1/4}\mathcal C[\beta]$. Taking the clipped optimal profiles yields
$A^{1/4}\mathcal C_*$.

## Lower bound for arbitrary deletions

In any one of the full constructions all strand lengths lie in
$[l,bl]$, where $l=2\pi R$ is the core length and $b=\sqrt{11/8}<3/2$.
The speed is $\sqrt{(R+r\cos t)^2+r^2}$. Integrating its lower
bound $R+r\cos t$ gives $l$. Jensen's inequality bounds the upper
length by $2\pi\sqrt{R^2+3r^2/2}\le bl$, since $r\le R/2$.

Interpolate linearly between keeping and deleting the unwanted strands.
At each intermediate mass $m$ the average remaining length is at least
$l$ and the average length of the removed strands is at most $bl$.
If $L(m)$ denotes the interpolated total length, then
$$
 \frac{d}{d\log m}\log\frac{L(m)}{m^{3/2}}
     =\frac{L'(m)}{L(m)/m}-\frac32\le b-\frac32 .
$$
The factor $(1-1/m)^{-3/4}$ increases as $m$ decreases. Consequently
the quotient after deletion exceeds or equals the full quotient $F_T$
times $(M_T/M)^{3/2-b}$, for every choice of removed strands.

Choose any sequence within $o(M^{-1/4})$ of $G_M$. A bounded quotient
implies $T=O(\sqrt M)$ because every retained strand has length at
least $2\pi R\ge4\pi\sqrt3\,T$. The capacity formula gives
$M\le M_T=O(T^2)$ uniformly over partitions. Thus $T$ and $\sqrt M$
are comparable. The upper bound just proved and the deletion inequality
give $F_T\le\alpha_2(1+O(T^{-1/2}))$. The deficit estimates (23)–(31)
of Theorem 009 apply to every such competitive sequence, giving
$U/T\to1$, $q_T^0\to q_0/2$, and hence $M_T/T^2\to A$ by (24).
The full quotients tend to $\alpha_2$ by the fixed-$T$ lower bound
(35). The deletion inequality therefore forces $M_T/M\to1$ as well.
Finally $F_T\ge F_T^{\min}$ and
$\sqrt T(F_T^{\min}/\alpha_2-1)\to\mathcal C_*$. Multiplying by
$M^{1/4}/\sqrt T\to A^{1/4}$ gives the required lower limit.
