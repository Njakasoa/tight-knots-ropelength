# Effective equal-count dominance (Theorem 004, finite version)

This note supplies one completely explicit (and intentionally very wasteful)
threshold for item 1 of `NEXT.md`. It is a finite supplement to
`THEOREM_004.md`; it does not change the geometric construction or claim a
finite-`T` minimizer among arbitrary schedules.

## Statement

Let

\[
 c_* = \sqrt {a/d},\qquad I=[2/5,43/100],\qquad M_0=10^{40}.
\]

The rational interval certificate in
`results/reviewer_boundary_20260913.json` puts `c_*` in the interior of `I`.
For `c>0`, let `H_{M,c}` be the first-crossing/deletion construction of
Theorem 004 (with `b_T=floor(c sqrt(T))` after the harmless small-`T`
clipping). Then, for every integer `M >= M_0`,

\[
  \ell(H_{M,1})>\ell(H_{M,c_*}).                 \tag{E.1}
\]

In particular the optimized fixed-block construction is strictly shorter than
the original `c=1` construction at the same component count, for every count
above an explicit threshold. The threshold is not intended to be sharp.

The proof below is deliberately written with rational majorants. The only
non-rational inputs are the already reviewed integral enclosures for `q_0`,
`l_0`, `J`, `alpha_2`, `a`, `d`, and `c_*`; the checker
`experiments/certify_equal_count_threshold.py` reads their exact numerator /
denominator endpoints and performs the remaining comparisons using
`fractions.Fraction`.

## Constants used by the finite estimates

Put `delta=sqrt(3)`, `g=2-delta`, `n_1=n(1)`, and
`A=delta*q_0`. The following rational enclosures are all strict; weakening
an endpoint only makes the estimates below less sharp:

\[
\begin{array}{c|c}
\text{quantity}&\text{enclosure used}\\ \hline
5/3<\delta<2,&0<g<1/3,\\
2<q_0<3,&70<l_0<73,\\
4<n_1<5,&|J|<600,\\
10<\alpha _2<11,&7/100<a<2/25,\\
2/5<d<9/20,&2/5<c_*<43/100.
\end{array}                                      \tag{E.2}
\]

The two intervals involving `a,d` are verified directly from the exact
reviewed endpoints. The analytic derivative bounds needed for the elementary
sum estimates are

\[
\begin{array}{c|c}
|n|\le5&|n'|\le20\quad |n''|\le100\\
|e|\le30&|e'|\le20\\
|(ne)'|\le700&|(n'e)'|\le3400 .
\end{array}                                      \tag{E.3}
\]

For completeness, Jensen applied to the speed gives
`e(x)<=2 pi sqrt(16+6x^2)<=2 pi sqrt(22)<30`; also
`|e'(x)|<=4 pi sqrt(2)<20`. If
`u=x(2-x)` and `D=x^2+(2-x)^2`, then `0<=u<=1`, `D>=2`,
`|u'|<=2`, `|D'|<=4`, and `|D''|=4`. Differentiating
`n=2 pi u D^(-1/2)` twice and applying these bounds gives
`|n''|<54<100`; the displayed formula for `n'` similarly gives
`|n'|<18<20`. Finally
`|(ne)'|<=20*30+5*20<700` and
`|(n'e)'|<=100*30+20*20<3400`. Thus no decimal quadrature is used in the
finite estimates.

We use one common range `2/5 <= c <= 1`, which covers both the baseline and
`c_*`. For `T >= 10^10`,

\[
 b=\lfloor c\sqrt T\rfloor,
 \qquad {3\over10}\sqrt T\le b\le\sqrt T,
 \qquad {b^2\over T}\le1.                       \tag{E.4}
\]

The first inequality follows from `c sqrt(T)>=4` and
`floor(x)>=3x/4` for `x>=4`.

## A finite sum lemma, including the last block

Write `j(i)=1+b floor((i-1)/b)` and `lag_i=i-j(i)`. Grouping complete
blocks and bounding the (possibly incomplete) last block gives, for every
`C^2` function `f`,

\[
 \sum_{i=1}^T f(j(i)/T)
 =T\int_0^1f(x)\,dx-
 {b\over2}\int_0^1f'(x)\,dx+E_f,
\]

with the following explicit consequences of (E.3):

\[
 \left|E_n\right|\le400,
 \qquad
 \left|E_{ne}\right|\le10000,                   \tag{E.5}
\]

where in the second line the lag term is expanded only in `n`; explicitly,

\[
\begin{aligned}
 \sum_i n(j(i)/T)&=Tq_0-{b\over2}n_1+E_n,\\
 \sum_i n(j(i)/T)e(i/T)&=Tl_0-{b\over2}J+E_{ne}.
\end{aligned}
\]

Here is a direct bound showing that (E.5) includes floors and the incomplete
block. The exact block identity gives

\[
 \left|\sum_i\operatorname{lag}_i h(i/T)-{bT\over2}\int h\right|
 \le {\|h\|_\infty\over2}(T+b^2)+b^2\|h'\|_\infty
      +{b\|h'\|_\infty\over2}.
\]

Taylor's remainder contributes at most
`||f''||_infty b^2/(2T)`, and the ordinary right Riemann sum error is at most
`||f'||_infty`. The extra `b^2 ||h'||` term is the within-block covariance
(it is present even for a linear `h`); it is why the lag estimate is not just
a Riemann-sum estimate. Substitution of (E.3) and (E.4) gives respectively
less than `200` and `7000`; the displayed `400` and `10000` retain a margin.
No divisibility assumption on `b` or `T` occurs here.

## Population and length estimates with explicit remainders

Set `lambda=delta+g/b`. The exact radius identities are

\[
 r_i=\lambda i+\rho_i,\quad 0\le\rho_i<g,
 \qquad R=2\lambda T+\sigma,\quad 2\le\sigma<2+2g.
\]

The capacity map `A(r,h)=pi r h/sqrt(r^2+h^2)` has both first partials bounded
by `pi`. The length map

\[
 E(R,r)=\int_0^{2\pi}\sqrt{(R+r\cos t)^2+r^2}\,dt
\]

has `|E_R|<=2 pi` and `|E_r|<=2 pi sqrt(2)`. Therefore, including the
subtraction of one and the integer floor,

\[
 \left|N_i-{\lambda T\over2}n(j(i)/T)\right|<20,
 \qquad
 \left|E(R,r_i)-{\lambda T\over2}e(i/T)\right|<25.       \tag{E.6}
\]

Using (E.5), (E.6), `lambda<=2`, `n<=5`, `e<=30`, and the core contribution
`2 pi R`, direct multiplication gives the following deliberately rounded
finite formulas:

\[
\begin{aligned}
 M_T(c)&=\lambda\left(q_0T^2-{b n_1T\over2}\right)+\varepsilon_M,
 &|\varepsilon_M|&\le2000T,\\
 L_T(c)&={\lambda^2\over2}\left(l_0T^3-{bJT^2\over2}\right)+\varepsilon_L,
 &|\varepsilon_L|&\le30000T^2 .                  \tag{E.7}
\end{aligned}
\]

`M_T` is the doubled component count and `L_T` is the doubled total length.
The first line includes the `+1` core population; the second includes both
cores. Notice that (E.7) is an absolute estimate, so it does not assume that
the integer populations vary monotonically with `T`.

Expanding `1/b` and `b` around `c sqrt(T)` in the first line of (E.7) gives

\[
 M_T(c)=A T^2+B(c)T^{3/2}+R_T(c),
\quad
 B(c)={gq_0\over c}-{\delta c n_1\over2},
\quad |R_T(c)|\le3000T.                           \tag{E.8}
\]

For example, from (E.4),
`|T^2/b-T^(3/2)/c| <= (25/3)T`; the other three rounding terms in (E.7)
are below `6T`, `5T`, and `T`, respectively. The constant `3000` is therefore
more than sufficient.

## Quotient estimate at a full crossing

Let

\[
 F_T(c)={L_T(c)\over [M_T(c)(M_T(c)-1)]^{3/4}},
 \qquad
 \beta(c)=\alpha _2\left({a\over c}+dc\right).
\]

Substitution of (E.5)--(E.7) into the quotient, with `q_0>=2`, `l_0>=70`,
`lambda>=5/3`, and `T>=10^10`, gives the finite bound

\[
 \left|F_T(c)-\alpha _2-\beta(c)T^{-1/2}\right|
 \le {10^8\over T},
 \qquad 2/5\le c\le1.                            \tag{E.9}
\]

Some details are recorded to make the large constant auditable. In the
quotient expansion use

\[
 u={bn_1\over2q_0T},\qquad v={\varepsilon_M\over\lambda q_0T^2},
 \qquad z={bJ\over2l_0T},\qquad
 w={2\varepsilon_L\over\lambda^2l_0T^3},
\]

so that (E.4), (E.7), and (E.2) imply
`|u|<=5/(4 sqrt(T))`, `|v|<=600/T`, `|z|<=30/(7 sqrt(T))`, and
`|w|<=400/T`. On
`|u|+|v|<1/100`, the second-derivative Taylor remainder for
`(1-u+v)^(-3/2)` is bounded by `20(u^2+v^2)`. The numerator is
exactly `1-z+w`. Finally

\[
 \sqrt{\lambda/\delta}=1+{a\over b}+r_b,
 \qquad |r_b|\le {1\over b^2},
\]

and the crossing denominator contributes at most `4/M_T`. Multiplying the
bounds, and then using `b^2/T<=1`, gives the following rational majorant for
`T` times the discarded terms. The first line is the direct expansion of
`(1-z+w)(1+3(u-v)/2+R)` with `|R|<=20(u^2+v^2)`; the next lines are the
square-root, floor, and denominator substitutions:

\[
\begin{array}{rcl}
 T\,|P-(1+3u/2-z)|&<&2\,000,\\
 T\,|\sqrt{\lambda/\delta}(1+db/T)-(1+a/b+db/T)|&<&10,\\
 T\,|a/b-a/(c\sqrt T)|+T\,|db/T-dc/\sqrt T|&<&100,\\
 T\,|[M_T(M_T-1)]^{-3/4}M_T^{3/2}-1|&<&10,\\
 25(2\,000+10+100+10)&<&10^8 .
\end{array}                                      \tag{E.10}
\]

Here `P` denotes the quotient bracket before the square-root factor. For the
first line, `T u^2<=25/16`, `T v<=600`, `T w<=400`, and
`T z u<=75/14`; these give the displayed `2,000` with room to spare. For the
second line use `g/(delta b)<=1/(5b)` and
`|sqrt(1+x)-1-x/2|<=x^2`; for the third use (E.4). The denominator line uses
`M_T>=2T^2` and `(1-1/M_T)^(-3/4)-1<2/M_T`. Every entry is a rational
comparison at `T=10^10` (all displayed bounds improve with `T`), and the
checker repeats these comparisons. In the last line the factor 25
covers $\alpha_2<11$, the factor $\sqrt{\lambda/\delta}<1.1$ and the
denominator multiplier (below $1.1$ on this range). The bracket and
the first-order approximation are both below two in absolute value.

## First crossing without monotonicity

Fix a target integer `M` and let `T` be the least index with `M_T(c)>=M`.
For `M>=10^{40}`, the crude capacity bound `N_i<7T` gives `T>10^10`:
for `T<=10^10`, `M_T<16T^2<=1.6\cdot10^{21}`. Thus (E.8) applies at
both indices. Minimality of the first crossing
gives `M_{T-1}(c)<M<=M_T(c)`. From (E.8), `A<6`, `|B(c)|<8`, and
`T^{3/2}-(T-1)^{3/2}<3 sqrt(T)/2`, hence

\[
  0\le M_T-M\le M_T-M_{T-1}<10000T.               \tag{E.11}
\]

The same two inequalities give

\[
  |M-A T^2|\le5000T^{3/2},
  \qquad 2T^2\le M\le7T^2.                        \tag{E.12}
\]

The lower bound in (E.12) uses `T>=10^10`; it is the only place where we need a
large starting index rather than merely an asymptotic statement. In
particular, (E.11) explicitly covers downward jumps of the population sequence.

The elementary mean-value estimate for `x -> x^(-1/4)` in (E.12) is

\[
 \left|T^{-1/2}-A^{1/4}M^{-1/4}\right|\le {2000\over T}.
                                                               \tag{E.13}
\]

The checker verifies (E.13) from `A>=10/3`, `|M-AT^2|<=5000T^(3/2)` and
`T>=10^10`.

## Deletion cost and equal-count bound

At a crossing, delete `M_T-M` components, retaining the prescribed core
and touching first-shell phase of Theorem 004. Every component has length at most
`2 pi(8T+2)<70T`; therefore (E.11) gives

\[
  0\le L_T-\ell(H_{M,c})<700000T^2.                \tag{E.14}
\]

Also `M>=2T^2` and (E.11) imply

\[
 \left|{D(M_T)\over D(M)}-1\right|<{20000\over T},
 \qquad F_T(c)<20.                                 \tag{E.15}
\]

Using (E.14), `D(M)>T^3`, and (E.15) in the exact identity

\[
 {\ell(H_{M,c})\over D(M)}
 =F_T(c){D(M_T)\over D(M)}
 -{L_T-\ell(H_{M,c})\over D(M)}
\]

and then (E.9), (E.13), gives the uniform equal-count estimate

\[
 \left|{\ell(H_{M,c})\over D(M)}-\alpha _2- K(c)M^{-1/4}\right|
 \le {5\cdot10^8\over \sqrt M},
 \qquad K(c)=A^{1/4}\beta(c),                 \tag{E.16}
\]

for `M>=10^40` and `2/5<=c<=1`. The constant `5*10^8` includes `10^8` from
(E.9), `1.1*10^6` from deletion and denominator rescaling, and the smaller
conversion terms from (E.13), followed by the safe factor
`T^{-1}<=sqrt(7) M^{-1/2}` under (E.12). This remains valid after expressing
everything in `M`.

## Strict coefficient gap

For `c in I`, convexity of `a/c+dc` means its maximum on `I` is at an endpoint.
Using (E.2),

\[
 \max_{c\in I}\left({a\over c}+dc\right)
 \le \max\left\{{2/25\over2/5}+{9/20}{2\over5},
 {2/25\over43/100}+{9\over20}{43\over100}\right\}
 = {19\over50}.                                  \tag{E.17}
\]

On the other hand, `a+d>7/100+2/5=47/100`. Hence

\[
 K(1)-K(c)
 =A^{1/4}\alpha _2\left(a+d-{a\over c}-dc\right)
 >1\cdot10\left({47\over100}-{19\over50}\right)
 ={9\over10},\qquad c\in I,                    \tag{E.18}
\]

because `A=delta q_0>10/3>1`. Combining (E.16) for `c=1` and `c=c_*`
therefore yields

\[
 {\ell(H_{M,1})-\ell(H_{M,c_*})\over D(M)}
 \ge {9\over10}M^{-1/4}-10^9M^{-1/2}.
\]

For `M>=10^40`, `M^{1/4}>=10^10> 10^9/(9/10)`, so the right hand
side is strictly positive. This proves (E.1), including odd `M` and all
possible downward population jumps.

## Scope and reproducibility

The argument is an effective version of the fixed-`c` expansion already
reviewed for Theorem 003. It uses the exact floor rule and finite last-block
bounds; it does not replace the geometric proof of thickness or topology.
It also does not claim that `c_*` is the minimizer among integer `b` at each
finite `T`, nor does it compare nonuniform schedules. Run

```text
.venv/bin/python experiments/certify_equal_count_threshold.py
```

from the repository root to recheck the rational endpoint, coefficient-gap,
first-crossing, deletion, and `10^40` threshold inequalities.
