# Theorem 004 — staggered shells at equal component count

For every sufficiently large integer $M$, the optimized uniform-block construction
of [Theorem 003](THEOREM_003_CANDIDATE.md) gives a strictly shorter representative
of the torus link $T(M,M)$ than the original uniform-block construction at the
**same** $M$. Both representatives have tube radius one.

## Construction and statement

Fix $c>0$. For every integer $T\ge1$ take the doubled link of
[Theorem 002](THEOREM_002.md) with uniform block size
$b_T=\min\{T,\max\{1,\lfloor c\sqrt T\rfloor\}\}$. The clipping affects only
finitely many indices. Write $M_T$ for its component count, $L_T$ for its total
length and $D(m)=[m(m-1)]^{3/4}$. For each target integer $M\ge2$, choose the
*least* $T$ with $M_T\ge M$. Keep the core of the first bundle and its
phase-zero component on its first shell. Retain any $M-2$ of the other
components. Denote the resulting link by $H_{M,c}$ and its total length by
$\ell(H_{M,c})$.

Use the constants of Theorem 003. Put $\delta=\sqrt3$, $g=2-\delta$, and define

$$
\begin{aligned}
n(x)&=\frac{2\pi x(2-x)}{\sqrt{x^2+(2-x)^2}},&
e(x)&=\int_0^{2\pi}\sqrt{(4+2x\cos t)^2+4x^2}\,dt,\\
q_0&=\int_0^1 n(x)\,dx
=\pi\left(\frac{3\operatorname{arsinh}(1)}{\sqrt2}-1\right),&
l_0&=\int_0^1n(x)e(x)\,dx,\\
J&=\int_0^1n'(x)e(x)\,dx,&
\alpha_2&=\frac{\sqrt{\delta/2}\,l_0}{\sqrt2\,q_0^{3/2}},\\
a&=\frac{g}{2\delta},&
d&=\frac{3n(1)}{4q_0}-\frac{J}{2l_0}.
\end{aligned}
$$

Set $A=\delta q_0$ and $K(c)=A^{1/4}\alpha_2(a/c+dc)$. Then $H_{M,c}$
has type $T(M,M)$ up to a common mirror, has thickness exactly one, and
as $M\to\infty$ through the integers satisfies

$$
\frac{\ell(H_{M,c})}{D(M)}
=\alpha_2+K(c)M^{-1/4}+O_c(M^{-1/2}). \tag{1}
$$

For each fixed $c$ the remainder bound and its starting index depend only
on $c$, uniformly in the permitted deletions.

The minimum of $K(c)$ over fixed $c>0$ occurs at $c_*=\sqrt{a/d}$.
Writing $\operatorname{Rop}(T(M,M))$ for the infimum of total length divided
by thickness gives the all-integer upper bound

$$
\frac{\operatorname{Rop}(T(M,M))}{D(M)}
\le \alpha_2+2A^{1/4}\alpha_2\sqrt{ad}\,M^{-1/4}+O(M^{-1/2}). \tag{2}
$$

For the two constructed representatives the signed comparison is

$$
\frac{\ell(H_{M,1})-\ell(H_{M,c_*})}{D(M)}
=A^{1/4}\alpha_2(\sqrt d-\sqrt a)^2M^{-1/4}+O(M^{-1/2}). \tag{3}
$$

Theorem 003 proves $d>a>0$. Hence (3) is positive for all sufficiently
large $M$, including odd $M$. Formula (2) bounds the infimum from above.
Formula (3) compares the lengths of the explicit representatives.

## Proof

**Population at the first crossing.** Write $b=b_T$ and $\lambda=\delta+g/b$.
The population expansion of Theorem 003, with $M_T=2Q$, gives

$$
M_T=\lambda\left(q_0T^2-\tfrac12 b\,n(1)T\right)+O(T+b^2).
$$

Since $b=c\sqrt T+O(1)$ and $1/b=c^{-1}T^{-1/2}+O_c(T^{-1})$,

$$
M_T=A T^2+B_c T^{3/2}+O_c(T),\qquad
B_c=\frac{gq_0}{c}-\frac{\delta c\,n(1)}2. \tag{4}
$$

Thus $M_T\to\infty$ and every first crossing exists. Consecutive values of
the two displayed powers in (4) differ by $O(T)$ and $O(\sqrt T)$ respectively.
The two remainders differ by $O_c(T)$ by the triangle inequality, giving
$|M_T-M_{T-1}|=O_c(T)$. At the first crossing $T\to\infty$ as $M\to\infty$,
and for $T\ge2$ we have

$$
M_{T-1}<M\le M_T,\qquad 0\le M_T-M\le M_T-M_{T-1}=O_c(T).
$$

This argument applies even when the population drops at other indices.
In particular $M=A T^2+B_c T^{3/2}+O_c(T)$.

**Cost and geometry of deletion.** Each component has length at most
$2\pi(8T+2)$. Indeed $r_i=\delta i+g\lceil i/b\rceil\le2T$ and
$R=2r_T+2\le4T+2$. The speed on shell $i$ is
$\sqrt{(R+r_i\cos t)^2+r_i^2}\le R+2r_i$. The core has speed $R$, and
the other bundle is a rigid copy. Hence the deleted total length
$L_T-\ell(H_{M,c})$ lies between zero and $C_c T^2$ for some constant
$C_c$ and all sufficiently large $T$, uniformly over the allowed choices.

The full-twist description of [Theorem 001](THEOREM_001.md) restricts
to a full twist on any surviving $M$ strands, giving the asserted type.
Reflection preserves length and thickness if the chosen sign gives its mirror.
Every pair has absolute linking number one, so any diagram needs at least
two crossings per pair. The standard full-twist braid has $M(M-1)$ crossings.
Thus $D(M)$ is exactly the crossing number raised to the power $3/4$.
All unit-radius tube clearances persist after deletion. The retained first-shell
component has minor radius $r_1=2$. Each of its points has the core point of
the same longitude as its nearest point on the core, at distance exactly two.
Tubes of any common radius greater than one about these two components
intersect. Thus the surviving link has thickness exactly one.

**Normalized length.** For fixed $c$, (4) gives $M\asymp T^2$ and
$D(M)\asymp T^3$ at the crossing. Since $M_T-M=O_c(T)$, both $M_T/M$
and $(M_T-1)/(M-1)$ are $1+O_c(T^{-1})$, giving
$D(M_T)/D(M)=1+O_c(T^{-1})$. Theorem 003 gives

$$
\frac{L_T}{D(M_T)}
=\alpha_2+\alpha_2(a/c+dc)T^{-1/2}+O_c(T^{-1}).
$$

At the crossing the identity

$$
\frac{\ell(H_{M,c})}{D(M)}=
\frac{L_T}{D(M_T)}\frac{D(M_T)}{D(M)}
-\frac{L_T-\ell(H_{M,c})}{D(M)}
$$

has a bounded first factor $L_T/D(M_T)$, while the last term is
$O_c(T^2)/D(M)=O_c(T^{-1})$. Thus the change in normalized length is
$O_c(T^{-1})$.
Finally $M=A T^2(1+O_c(T^{-1/2}))$ gives
$T^{-1/2}=A^{1/4}M^{-1/4}+O_c(M^{-1/2})$ and $T^{-1}=O_c(M^{-1/2})$.
This proves (1). Minimizing $a/c+dc$ gives (2), and subtracting (1)
at $c_*$ from (1) at $1$ gives (3).

## Effective version

An explicit comparison of the finite remainders gives strict dominance
at every integer $M\ge10^{40}$. [Proof and checker](EFFECTIVE_EQUAL_COUNT.md).
