# Theorem 009 — the minimum first correction over all staggered block partitions

Status: analytic result for the first-order schedule class and for the finite
minimum over **all** integer partitions of a fixed `T` within the reviewed
grammar.  The result is not a theorem about the unrestricted ropelength
infimum.  The finite floor and boundary errors are the same exact errors used in
`THEOREM_003_CANDIDATE.md`; this note makes the schedule-dependence explicit
and does not silently claim uniformity outside the stated regime.

## 1. Schedule and notation

Put

\[
 \delta=\sqrt3,\qquad g=2-\sqrt3,
\]

and partition the shell indices `{1,...,T}` into consecutive blocks with
integer lengths

\[
 (b_{T,1},\ldots,b_{T,K_T}),\qquad \sum_{k=1}^{K_T}b_{T,k}=T.
\]

The start of block `k` is

\[
 s_{T,k}=1+\sum_{m<k}b_{T,m},\qquad x_{T,k}=(s_{T,k}-1)/T,
\]

and `j(i)=s_{T,k}` on that block.  Use exactly the reviewed geometry,

\[
 r_i=\delta i+gk(i),\qquad R=2r_T+2,
\]

with common population on each block,

\[
 N_i=\left\lfloor A(r_{j(i)},R-r_{j(i)})\right\rfloor-1,
 \qquad A(r,h)=\frac{\pi rh}{\sqrt{r^2+h^2}},
\]

and alternating offsets `0,pi/N_i` inside a block.  The separation, self-
thickness, doubled Hopf-core construction, and full-twist type proof from
Theorem 002 apply to every such partition: adjacent gaps are `delta` inside
a block and `delta+g=2` at a boundary, so only the block lengths have
changed.  Write `Q=1+sum_i N_i`, `M=2Q`, and let `L_bundle` be the exact
one-bundle length (including its core), so `L_total=2 L_bundle`.

The smooth functions are those of Theorems 001--003:

\[
 n(x)=\frac{2\pi x(2-x)}{\sqrt{x^2+(2-x)^2}},\qquad
 e(x)=\int_0^{2\pi}\sqrt{(4+2x\cos t)^2+4x^2}\,dt,
\]

\[
 q_0=\int_0^1n,\qquad l_0=\int_0^1ne,
 \qquad
 \alpha _2=\frac{\sqrt{\delta/2}\,l_0}{\sqrt2\,q_0^{3/2}}.
\]

For a schedule define the two endpoint sums

\[
 S_T(f)=\frac1{T^{3/2}}\sum_{k=1}^{K_T}b_{T,k}^2f(x_{T,k}),
 \qquad
 R_T(f)=\frac1{\sqrt T}\sum_{k=1}^{K_T}f(x_{T,k}).
 \tag{1}
\]

The first is the block-width (lag) measure and the second is the block-density
measure.  They are different measures; replacing one by the other is the
mistake that loses the nonuniform optimization.

## 2. Uniform first-order expansion for a regular schedule family

Call a sequence of partitions **first-order regular** if

\[
 K_T=O(\sqrt T),\qquad
 \max_k b_{T,k}=o(T),\qquad
 \sum_k b_{T,k}^3=o(T^{5/2}).
 \tag{2}
\]

The last condition is the explicit remainder condition needed when the block
left endpoint is used in a Taylor expansion.  It is compatible with the
singular profile in §5 (its largest terminal block is of order `T^(2/3)`),
while excluding a macroscopic block.  Formula (4) is not asserted for
schedules outside (2); §5 treats their possible role in the global minimum
by a separate deficit argument.

Define

\[
 H(x)=\frac{3}{2q_0}-\frac{e(x)}{l_0},
\]

\[
 W(x)=\frac{n'(x)}2H(x),
 \qquad
 V(x)=\frac g\delta n(x)H(x).
 \tag{3}
\]

Then every first-order regular family satisfies

\[
 \boxed{
 \sqrt T\left(\frac{L_{\rm total}}
 {[M(M-1)]^{3/4}\alpha _2}-1\right)
 = S_T(W)+R_T(V)+o(1).
 }
 \tag{4}
\]

Equivalently, let `beta` be continuous (Riemann-integrable is enough) with
uniform bounds `0<beta_min<=beta<=beta_max<infinity`, and generate the
partition greedily by rounding `sqrt(T) beta` at each current block start.
Every nonterminal block then has a uniform `O(1)` rounding error; only the
truncated final block can fail that bound, and its single contribution is
`o(1)` in the first-correction sums.  Such schedules satisfy
`b_{T,k}=sqrt(T) beta(x_{T,k})+o(sqrt(T))` in the required summed sense, and
then

\[
 \frac{L_{\rm total}}{[M(M-1)]^{3/4}}
 =\alpha _2\left[1+\frac{\mathcal C[\beta]}{\sqrt T}
 +o(T^{-1/2})\right],
 \tag{5}
\]

where

\[
 \boxed{\quad
 \mathcal C[\beta]=\int_0^1\left(W(x)\beta(x)+\frac{V(x)}{\beta(x)}\right)dx.
 \quad}
 \tag{6}
\]

### Derivation and exact error bookkeeping

The floor rule gives, without any Diophantine assumption,

\[
 A(r_{j(i)},R-r_{j(i)})-2<N_i
 \le A(r_{j(i)},R-r_{j(i)})-1.
 \tag{7}
\]

Thus floors and the subtraction of one contribute `O(T)` to `Q` and
`O(T^2)` to `L_bundle`, below the displayed corrections.  The derivative
bounds used in Theorem 003 (`|A_r|,|A_h|<=pi` and the corresponding bounded
length derivatives) remain uniform here.  Under (2), the perturbations
`g k(i)` and `i-j(i)` are `o(T)` and the second Taylor remainder is controlled
by `K_T^2+T^{-1}sum_k b_k^3=o(T^{3/2})` for `Q`, with the analogous
`T`-multiple bound for `L_bundle`.

For a `C^2` function `f`, left-endpoint block summation gives

\[
 \sum_{i=1}^Tf(j(i)/T)
 =T\int_0^1f(x)dx-
 \frac1{2T}\sum_kb_{T,k}^2f'(x_{T,k})
 +O\left(1+\frac1{T^2}\sum_kb_{T,k}^3\right).
 \tag{8}
\]

In the weighted population-length sum the population factor is frozen at
the block start while $e$ is evaluated on each actual shell. The lag
term therefore contains $n'e$. Expanding around the shell
index and then using the homogeneity identities

\[
 2\psi=\phi-x\phi',\qquad 2\eta=E-xE',
 \tag{9}
\]

for `phi=n/2`, `E=e/2`, `psi=A_h(x,2-x)`, and the fixed-`r` major-radius
derivative `eta` gives the following pre-quotient formulas:

\[
 \frac{Q-\frac{\delta q_0}{2}T^2}{T^{3/2}}
 =-\frac\delta4S_T(n')
 +g\left(q_0R_T(1)-\frac12R_T(n)\right)+o(1),
 \tag{10}
\]

\[
 \frac{L_{\rm bundle}-\frac{\delta^2l_0}{4}T^3}{T^{5/2}}
 =-\frac{\delta^2}{8}S_T(n'e)
 +\delta g\left(\frac{3l_0}{4}R_T(1)-\frac14R_T(ne)\right)+o(1).
 \tag{11}
\]

For completeness, the identities behind the radial terms are

\[
 2\int_0^1\psi+\phi(1)=q_0,
 \qquad
 2\int_0^1(\psi E+\phi\eta)+\phi(1)E(1)=\frac{3l_0}{4}.
 \tag{12}
\]

They follow by integrating (9), and are why the cumulative block-count term
cancels from the normalized quotient.  Since `Q` is comparable to `T^2` in
(2), replacing `[M(M-1)]^(3/4)` by `M^(3/2)` costs relative `O(T^(-2))`.
Combining (10)--(11) gives (4), with exactly the two measures in (1).

For a constant profile `beta=c`, (6) reduces to Theorem 003:

\[
 \int_0^1W=d,
 \qquad \int_0^1V=\frac g{2\delta}=a,
 \qquad \mathcal C[c]=dc+\frac ac.
 \tag{13}
\]

Thus the present formula genuinely extends, rather than changes, the reviewed
uniform-block correction.

## 3. Positivity and the variational solution

The bounds already used in Theorem 003 imply

\[
 e(x)\le 2\pi\sqrt{22},\qquad l_0\ge8\pi q_0,
\]

and therefore

\[
 H(x)\ge\frac{6-\sqrt{22}}{4q_0}>0.\tag{14}
\]

Also

\[
 n'(x)=\frac{4\pi(1-x)(x^2-2x+4)}{(x^2+(2-x)^2)^{3/2}}\ge0.
\]

Consequently `W,V` are nonnegative on `[0,1]`, with only the expected
endpoint zeros (`V(0)=0`, `W(1)=0`).  Pointwise arithmetic-geometric mean
gives, for every positive profile,

\[
 W\beta+V/\beta\ge2\sqrt{WV}.
\]

The formal optimizer and the sharp infimum are therefore

\[
 \boxed{\quad
 \beta_*(x)=\sqrt{\frac{V(x)}{W(x)}}
 =\sqrt{\frac{2g}{\delta}\frac{n(x)}{n'(x)}}
 \quad} \tag{15}
\]

and

\[
 \boxed{\quad
 \mathcal C_* =2\int_0^1\sqrt{W(x)V(x)}\,dx
 =\sqrt{\frac{2g}{\delta}}
 \int_0^1H(x)\sqrt{n(x)n'(x)}\,dx.\quad} \tag{16}
\]

The cancellation of `H` in the ratio `V/W` is exact.  The optimizer is not a
bounded continuous function at the endpoints:

\[
 \beta_*(x)\sim\sqrt{\frac{2g}{\delta}}\sqrt{x}\quad(x\downarrow0),
 \qquad
 \beta_*(x)\sim\sqrt{\frac{2g}{3\delta}}(1-x)^{-1/2}\quad(x\uparrow1).
 \tag{17}
\]

Hence no profile bounded above and below attains (16), but clipping
`beta_*` to `[epsilon,epsilon^(-1)]` and then taking `epsilon` down to zero
shows that (16) is the infimum over all bounded positive profiles.  For each
fixed clipped profile, greedily rounding `sqrt(T) beta` at the current block
start, truncating the final block at `T`, gives a valid partition and (5);
the cumulative `O(1)` rounding shifts are `o(1)` in (6).  A diagonal choice
of clipping parameters gives a constructive sequence attaining `C_*` at
first order.

The improvement over every constant profile is strict: `n/n'` is not
constant on `(0,1)`, so equality in the pointwise AM--GM bound cannot hold
for a constant `beta`.  In particular `C_*<2 sqrt(a d)` analytically, before
the diagnostic decimal evaluation below.

## 4. A matching liminf in the first-order regime

The expansion also gives a clean lower bound for arbitrary (not necessarily
smooth or convergent) schedules satisfying (2).  Put
`h_k=b_{T,k}/T` and `beta_k=b_{T,k}/sqrt(T)`.  The two summands in (4) can be
rewritten exactly as endpoint quadrature of a piecewise-constant profile:

\[
 S_T(W)+R_T(V)
 =\sum_kh_k\left(W(x_{T,k})\beta_k+\frac{V(x_{T,k})}{\beta_k}\right).
 \tag{18}
\]

The difference between (18) and the same integral with `W(x),V(x)` in place
of their left endpoints is

\[
 O\left(\frac1{T^{5/2}}\sum_kb_{T,k}^3+T^{-1/2}\right)=o(1),
 \tag{19}
\]

because `W,V` are `C^1` and (2) holds.  Applying AM--GM on every block now
gives the **matching first-order liminf**

\[
 \boxed{\quad
 \liminf_{T\to\infty}\sqrt T\left(
 \frac{L_{\rm total}}{[M(M-1)]^{3/4}\alpha_2}-1\right)
 \ge\mathcal C_*\quad}
 \tag{20}
\]

for every first-order regular schedule sequence.  Together with the clipped
profile construction, (20) closes the variational problem in this regime.
It does **not** yet assert anything about an arbitrary inefficient schedule;
the next section shows that such schedules cannot be finite minimizers.

## 5. Removing the regularity hypothesis: all finite partitions

The preceding expansion is convenient for a prescribed regular family.  A
global finite minimizer need not be regular a priori.  The following physical
coordinate argument removes that hypothesis for the minimization problem.
It is also useful for checking that no hidden leading-order gain is available
from very many short blocks or from one very long block.

Put

\[
 U=\frac{r_T}{\delta}=T+\frac g\delta K_T,\qquad h=U^{-1},
 \qquad p=\frac n2,\qquad E=\frac e2,
 \tag{21}
\]

Since `1<=K_T<=T`, one always has `T<=U<1.16T`; in particular the physical
cell width `h` is uniformly comparable to `1/T` even before efficiency is
known.

Normalize the physical shell positions by `x_i=r_i/r_T`. Consecutive
shells inside a block have spacing `h` in this coordinate, while a block
boundary has an additional gap `(g/delta)h`.  For shell `i` let

\[
 I_i=(x_i-h,x_i],\qquad y_i=x_{j(i)}.
\]

The cells `I_i` together with the initial gap and the block-boundary gaps
partition `[0,1]` exactly.  In particular, the total gap length is
`(g/delta)K_T/U`.  Since `p` is nondecreasing, for every non-first shell in
a block, `y_i<=x_i-h` and hence

\[
 \int_{I_i}p(x)dx-h\,p(y_i)\ge0.\tag{22}
\]

For the first shell of a block, `y_i=x_i` is the right endpoint and (22) can
fail, but by the uniform bound on `p'` its total failure over all blocks is
at most `C K_T h^2 <= C/U`.  This is the only first-shell overshoot; it is
not a hidden bulk error.

Define the dimensionless population and energy sums

\[
 q_T^0=h\sum_{i=1}^T p(y_i),\qquad
 \ell_T^0=h\sum_{i=1}^T p(y_i)E(x_i),
\]

and the full continuum values `q=q_0/2`, `ell=l_0/4`.  The cell decomposition
produces a submeasure $0\le\sigma_T\le p(x)\,dx$. Its density is $p(x)$ on
gaps, $p(x)-p(y_i)$ on non-first cells, and zero on first cells. Thus

\[
 q-q_T^0=\sigma_T([0,1])+O(U^{-1}),\qquad
 \ell-\ell_T^0=\int_0^1E\,d\sigma_T+O(U^{-1}).
 \tag{23}
\]

The second relation uses the Lipschitz bound for `E`: replacing `E(x)` on a
cell by the shell value `E(x_i)` costs `O(h^2)` per cell, hence `O(U^{-1})`
globally.  The same estimate handles the first-shell overshoots.  Equations
(22)--(23) are valid for every partition, with no assumption on `K_T` or on
the block lengths.  In the unhalved notation this is exactly a `q_0` mass
deficit and an `l_0` energy deficit of the form `int e dA`; the factors two
and four above only keep the physical capacity and shell length notation
short.

The exact floor and boundary estimates give, uniformly over all partitions,

\[
 \frac{\delta Q}{r_T^2}=q_T^0+O(T/U^2),\qquad
 \frac{\delta L_{\rm bundle}}{r_T^3}=\ell_T^0+O(T/U^2).
 \tag{24}
\]

Indeed, each capacity floor costs `O(1)`, each shell length is
`r_T E(x_i)+O(1)`, and there are `T` shells; the core and the `+2` in
`R=2r_T+2` are smaller.  Since `U>=T`, this is `O(T^{-1})`.  Therefore,
whenever the population mass stays bounded below (in particular for every
near-efficient sequence), the exact normalized quotient is the physical quotient

\[
 F_T=\sqrt{\frac\delta2}\,
 \frac{\ell_T^0+O(T/U^2)}{(q_T^0+O(T/U^2))^{3/2}}
 \left(1+O(Q^{-1})\right).
 \tag{25}
\]

When the deficit is `O(T^{-1/2})`, (25) is an expansion with a uniform
`O(T^{-1})` remainder after the linear deficit term.  This is the requested
exact-to-`O(1/T)` statement; the error does not depend on how the individual
floors sit relative to integers.

### Uniform deletion monotonicity

Let `E_min=4 pi` and `E_max=pi sqrt(22)`.  The elementary speed bounds give
`E_min<=E<=E_max` and

\[
 E_{\max}<\frac32E_{\min}.\tag{26}
\]

For any submeasure $0\le\sigma\le p(x)\,dx$ with remaining mass
`q_sigma=q-sigma([0,1])` and energy
`ell_sigma=ell-int E d sigma`, remove the deficit continuously as
`s sigma`, `0<=s<=1`.  The logarithmic derivative of the quotient is

\[
 \frac d{ds}\log\frac{\ell-s\int E\,d\sigma}
 {(q-s\sigma([0,1]))^{3/2}}
 =\frac{\sigma([0,1])}{q-s\sigma([0,1])}
 \left(\frac32-
 \frac{\int E\,d\sigma/\sigma([0,1])}
 {(\ell-s\int E\,d\sigma)/(q-s\sigma([0,1]))}\right).
 \tag{27}
\]

The average in the numerator is at most `E_max`, while the remaining average
in the denominator is at least `E_min`.  Thus (27) is bounded below by
`c_0 sigma([0,1])/(q-s sigma([0,1]))`, where
`c_0=3/2-E_max/E_min>0`.  In particular, deleting any positive density
strictly worsens the normalized quotient, uniformly even at intermediate
densities, and

\[
 \frac{\ell_\sigma/q_\sigma^{3/2}}
 {\ell/q^{3/2}}
 \ge\left(\frac q{q_\sigma}\right)^{c_0}.\tag{28}
\]

The clipped-profile construction gives a partition with
`F_T<=alpha_2(1+O(T^{-1/2}))`. Every strand has length at least
$2\pi r_T$, including the core, so $F_T\ge 2\pi r_T/\sqrt{2Q}$.
A bounded quotient therefore forces `Q=Omega(U^2)`, so the population
mass in (25) is bounded below.  Thus every actual finite minimizer is
`O(T^{-1/2})`-competitive.  Equations (25)--(28) then force

\[
 \sigma_T([0,1])=O(T^{-1/2}).\tag{29}
\]

### Consequences for an efficient minimizer

Let `K_eta` be the number of block-boundary gaps whose normalized location is
at least a fixed `eta>0`.  Each such gap has length `(g/delta)/U`, and
`p(x)>=p(eta)` there.  Equations (23) and (29) give

\[
 K_eta=O(U/\sqrt T).\tag{30}
\]

At most `O(eta U)` blocks can lie entirely below `x=eta`, because every block
consumes physical radial span at least `delta+g=2`.  Hence
`K_T/U=O(eta)+O(T^{-1/2})`; first let `T` tend to infinity and then
`eta` tend to zero.  Consequently

\[
 K_T/T\longrightarrow0,qquad U/T\longrightarrow1.\tag{31}
\]

On every compact interior interval `[eta,1-eta]`, `p'` is bounded below by a
positive constant.  Summing the non-first-cell lag deficits in (22) over a
block gives

\[
 \sigma_T([\eta,1-\eta])
 \ \ge\ c_eta h^2\sum_{k:\,I_k\subset[\eta,1-\eta]}b_{T,k}^2
 -O(K_Th^2).
 \tag{32}
\]

Together with (29) and (31), this yields
`sum b_{T,k}^2=O(T^(3/2))` on every compact interior interval and hence
`max b_{T,k}/T=o(1)` there.  Blocks crossing an interior endpoint obey the
same conclusion after applying (32) to their interior portion.  This is the
needed local mesh control; no bound is imposed at the two endpoints, where
the limiting variational weights vanish.

### Liminf for all partitions and the finite global minimum

For a block of `b` shells starting at `y`, the non-first-cell lag deficits
have the local expansion

\[
 \sum_{i=1}^{b-1}\left(\int_{I_i}p-p(y)h\right)
 =\frac12p'(y)h^2b^2
 +O\left(h^2b+h^3b^3\right),
 \tag{32a}
\]

uniformly on compact interior intervals.  The boundary gap following the
block contributes exactly `(g/delta)h p(z)` at a boundary location `z`, up
to an error $O(h^2)$ from integrating across the gap. Moving the
evaluation from $z$ to the block start costs $O(bh^2)$, whose sum over
all blocks is $O(T h^2)$. Multiplication by the
quotient deficit weight

\[
 \frac3{q_0}-\frac{4E(x)}{l_0}=2H(x)
 \tag{32b}
\]

turns the two leading terms into `W h^2 b^2` and `V h`, respectively.  The
remainder in (32a), summed over interior blocks and multiplied by `sqrt(T)`,
is `o(1)` by (32) and the resulting local mesh bound.

On an interior block write `beta_k=b_{T,k}/sqrt(T)` and
`xi_{T,k}=x_{s_{T,k}}` for its physical left endpoint.  Taylor expansion of
the positive deficit in (22), using (31)--(32), gives for the quotient's
linear deficit term

\[
 \sqrt T\left(\frac{F_T}{\alpha_2}-1\right)
 \ge \sum_{k\subset[\eta,1-\eta]}\frac{b_{T,k}}U
 \left(\frac TU W(\xi_{T,k})\beta_k+
 \frac{V(\xi_{T,k})}{\beta_k}\right)-o(1).
 \tag{33}
\]

Here the first summand is the lag deficit (`p'` times the squared active
width) and the second is the boundary gap; the factor `T/U` from the lag
term tends to one by (31).  The Taylor remainder is controlled by
`max b/T` times `sum b^2`, and is `o(1)` after the displayed `sqrt(T)`
scaling.  The endpoint deficits are positive and have been dropped.

Blockwise AM--GM in (33), followed by the interior mesh limit, gives

\[
 \liminf_{T\to\infty}\sqrt T\left(\frac{F_T}{\alpha_2}-1\right)
 \ge 2\int_\eta^{1-\eta}\sqrt{W(x)V(x)}\,dx.
 \tag{34}
\]

Letting `eta` decrease to zero proves the same lower bound `C_*` for every
sequence of `O(T^{-1/2})`-competitive partitions, in particular for every
finite global minimizer.  The clipped-profile upper construction gives the
opposite inequality.  If `F_T^min` denotes the minimum over **all** integer
partitions of `T`, then

\[
 \boxed{\quad
 \lim_{T\to\infty}\sqrt T\left(\frac{F_T^{\min}}{\alpha_2}-1\right)
 =\mathcal C_* .\quad}\tag{35}
\]

This is an all-partition theorem for the reviewed staggered shell grammar.
It is not a lower bound for arbitrary geometric representatives of
`T(M,M)`.

### The profile attained in the interior by actual minimizing partitions

On each active physical cell set $B_T=b_k/\sqrt T$, using the size of
its block. On the omitted radial gaps set $B_T=1$. Every sequence
attaining the limit (35), including the actual minimizing partitions,
satisfies, on every closed interval $J\subset(0,1)$,

$$
 \int_J\left(|B_T-\beta_*|+
                  |B_T^{-1}-\beta_*^{-1}|\right)dx\longrightarrow0.
$$

To see this, choose a fixed interior interval $J'$ whose interior
contains $J$. All blocks meeting $J$ eventually lie in $J'$ by the
local lag estimate (32), applied on a slightly larger interval if
necessary. The integrals of $B_T$ and $1/B_T$ there are bounded:
on fully included blocks their active contributions are respectively
$\sum b_k^2/(U\sqrt T)$ and $(\sqrt T/U)\sum 1$, controlled by
(32) and (30). Gap length on $J'$ tends to zero.

For any smaller $\eta$ with $J'\subset(\eta,1-\eta)$ apply (33) on
that larger interval. From each block's right side subtract its
AM--GM lower bound. The remainders are nonnegative. The sum of the
remainders on blocks meeting $J$ thus has upper limit at most
$\mathcal C_*-2\int_\eta^{1-\eta}\sqrt{WV}$, by the mesh limit.
Let $\eta\downarrow0$. The resulting zero surplus also bounds the
integral on $J$ itself. Replacing endpoint weights by their values on
the cells costs $o(1)$ by the interior mesh bound, the two bounded
moments and uniform continuity. The finite-$T$ optimizing speed in
(33) is $\sqrt{U/T}\,\beta_*$. The two moment bounds and $T/U\to1$
allow us to replace the factor $T/U$ by one at cost $o(1)$ in the
integral. The resulting remainder on active cells is
$W(B_T-\beta_*)^2/B_T$. The contribution of the gaps is $o(1)$.
Since both $W$ and $\beta_*$ are bounded away from zero on $J$,
Cauchy--Schwarz with the two bounded moments proves the two asserted
limits. In particular $K_T(J)/\sqrt T\to\int_J 1/\beta_*$ for the
number of block starts in $J$; at most two partly included blocks
change the reciprocal integral by $O(\sqrt T/U)$. Here $U/T\to1$.

## 6. Numerical value and endpoint behavior

Diagnostic quadrature gives

\[
\begin{aligned}
 q_0&\approx2.732166854279056, & l_0&\approx72.8402568726584,\\
 \alpha_2&\approx10.613557063258956, &
 \mathcal C_*&\approx0.316174080561881,\\
 2\sqrt{ad}&\approx0.365908463294339.
\end{aligned}
\]

Thus the normalized first correction is approximately
`alpha2*C_* = 3.35573164597`, versus `3.88359035510` for the optimized
constant block size in Theorem 003 (a 13.6% reduction in the correction
coefficient, not in the leading coefficient).

The endpoint singularity suggests a schedule for finite experiments. A
greedy integer schedule using `b_k` nearest to `sqrt(T)*beta_*(x_k)` has
unit-scale inner blocks, regular `sqrt(T)` blocks in the bulk, and a terminal
outer transition on the scale `T^(2/3)`. Indeed, from the second asymptotic in (17), if
`m=T(1-x)` shells remain then `b` is asymptotic to a constant times
`T/sqrt(m)`; the last-block condition `b~m` gives `m~T^(2/3)`.  Comparing
the resulting recurrences with the integrable density `1/beta_*`
gives `K_T=O(sqrt(T))` and `max b=o(T)`.  This is consistent with (2): the
terminal contribution to `sum b^3` is only `O(T^2)` (the singular bulk can
add a logarithm, still `o(T^(5/2))`).

`experiments/check_nonuniform_blocks.py` uses floating-point capacities
and radii and high-order quadrature for lengths. Its residual is
`sqrt(T)*(F/alpha2-1)`, expected to approach `C_*`; all displayed values are
floating diagnostics rather than interval certificates:

| `T` | beta profile | blocks | max block | residual |
|---:|:---|---:|---:|---:|
| 128 | greedy `beta_*` | 36 | 12 | 0.30739 |
| 1024 | greedy `beta_*` | 105 | 46 | 0.31624 |
| 4099 | greedy `beta_*` | 210 | 111 | 0.31607 |
| 8192 | greedy `beta_*` | 297 | 186 | 0.31636 |
| 1024 | uniform `c_*` | 74 | 14 | 0.36564 |
| 4099 | uniform `c_*` | 152 | 27 | 0.36464 |

The interval calculation encloses $\mathcal C_*$ in $(0.31537,0.31698)$ and the
best uniform correction in $(0.36554,0.36628)$. The relative reduction
lies between 13.288% and 13.897%. For $T=12$ a separate checker exhausts
all 2,048 ordered partitions. Its unique minimum uses seven singleton
blocks followed by blocks of lengths two and three. The 794-component
construction has quotient below 11.47385 and every rival exceeds 11.48963.
[Certificate and replay](../claims/CLAIM-0009.md).

## Scope boundary

The result optimizes the first correction **within the reviewed staggered
equal-population block grammar** and proves the fixed-`T` partition minimum
asymptotically.  It does not prove a global ropelength minimum or a lower
bound for all geometric representatives of `T(M,M)`.  The regular-family
expansion in §2 is not asserted uniformly outside (2); the all-partition
argument in §5 instead uses physical deficits and only invokes local mesh
control for competitive minimizers.
