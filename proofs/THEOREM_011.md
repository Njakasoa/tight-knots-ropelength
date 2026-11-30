# Theorem 011 — a strict gap for total torus-link length

Write $\kappa=\sqrt{8\pi\sqrt3}$. For each fixed integer $p\ge1$,
$$
 \liminf_{Q\to\infty}
 \frac{\operatorname{Rop}(T(pQ,Q))}{[pQ(Q-1)]^{3/4}}
 \ >\ \kappa p^{-1/4}\left(1+\frac{10^{-14}}{p^2}\right).       \tag{1}
$$
For $p=1$ this makes the leading lower bound for the unrestricted
full-twist family strictly larger than the disk-packing coefficient.
The explicit margin is small. It gives a gap in the leading coefficient;
no component-count threshold for this stronger inequality is computed here.
The sharper finite lower bounds in the literature retain their own uses.
[Klotz, finite lower bounds](https://arxiv.org/html/2611.14234v1#S5.SS4).

The mechanism is geometric. One component can attain the packing
coefficient asymptotically with the help of long linked strands
([Theorem 010](THEOREM_010.md)). If almost every component were that
short, almost all would have to be close to round circles. Their
simultaneous linking would then demand more tube volume than fits.

## Quantitative circle approximation

We first record the stability estimate used in the proof. Consider a
sequence of individual components with multiplicity $n\to\infty$ and
$L/(\kappa\sqrt n)\le1+t$, for fixed small $t>0$. Scale each to length
$2\pi$, center at the arclength mean and parametrize with speed one.
Write $\gamma$ for any uniform subsequential limit, $E$ for the Dirichlet
energy of its harmonic extension, and $\Delta=1-E/\pi$. The triangle
comparison with that extension in the [rigidity proof](MULTIPLICITY_RIGIDITY.md)
gives
$$
 E\ \ge\ 2\sqrt3\limsup\frac{n}{(L/(2\pi))^2}
      \ \ge\ \frac{\pi}{(1+t)^2},\qquad 0\le\Delta\le 2t.
$$
Here and below the limsup is along the convergent subsequence.

Write $\gamma=f+g$ with $f=a\cos u+b\sin u$ the first harmonic and $g$
the sum of higher harmonics. With $S_j$ as in the rigidity proof,
$\sum_{j\ge2}j(j-1)S_j\le2\Delta$. Cauchy--Schwarz and
$\sum_{j\ge2}1/[j(j-1)]=1$ give $\|g\|_\infty\le\sqrt{2\Delta}$.
Denoting circular average by brackets, Parseval also gives
$$
 \langle|g'|^2\rangle\le2\Delta,\qquad
 1-2\Delta\le\langle|f'|^2\rangle\le1,\qquad
 \langle1-|\gamma'|^2\rangle\le\Delta.
$$
For the middle lower bound use $S_1=2E/\pi-\sum_{j\ge2}jS_j$ and
$j\le j(j-1)$ for $j\ge2$. Since $|\gamma'|\le1$, expanding
$|\gamma'|^2=|f'+g'|^2$ gives
$\langle|1-|f'|^2|\rangle\le3\Delta+2\sqrt{2\Delta}$.
The squared speed of $f$ is a constant plus a second harmonic. That
harmonic's amplitude is at most twice the last average, by integration
against a shifted cosine. The two eigenvalues of the Gram matrix of
$a,b$ therefore differ from one by at most $8\Delta+4\sqrt{2\Delta}$.
The polar decomposition of the two-column matrix $[a\ b]$ puts it
within this same operator-norm distance of an orthonormal two-frame:
$|\sigma-1|\le|\sigma^2-1|$ for every singular value. Thus $\gamma$
is uniformly within $16t+10\sqrt t$ of some parametrized unit circle.
These estimates also give the exact limiting circle and strong tangent
convergence at $t=0$ as detailed in the rigidity proof.

## Selecting many short components

Set $n=p(Q-1)$ and $S=\kappa\sqrt n/(2\pi)$. Scale every coordinate by
$1/S$, so unit physical tube radius becomes $1/S$. Write
$\lambda_j=L_j/(2\pi S)$ for a component's normalized speed when its
parameter runs from $0$ to $2\pi$. Inequality (1) of Theorem 010 gives
$\min_j\lambda_j\ge1-o(1)$ uniformly; otherwise the violating
components would form a sequence below that theorem's lower limit.

Put $t=10^{-12}/p^2$. If (1) here failed, we could take representatives
on a sequence $Q\to\infty$ with mean $\lambda_j\le1+t/100+o(1)$.
Indeed the ratio of conversion factors tends to one since
$(Q/(Q-1))^{1/4}\to1$. Representatives may approximate each infimum
arbitrarily closely. At least a fraction $0.99-o(1)$ of all components
then have $\lambda_j\le1+t$; denote their number by $G$. This follows
by subtracting the common lower bound before applying Markov's inequality.

Every such good component, for all sufficiently large indices in the
sequence, is uniformly within
$$
                 e=2\cdot10^{-5}/p
$$
of a parametrized circle of radius **one at the common scale**. To
verify uniformity, select any putative violating components, center
and rescale each by its own length, and take a uniformly convergent
subsequence as in the stability estimate. Passing back to the common
scale gives an upper limit for the approximation error of
$(1+t)(16t+10\sqrt t)+t<e$, since every limit of the speeds belongs
to $[1,1+t]$. Each good component has its own circle center and
orthonormal two-frame. Denote its unoriented plane normal by $\nu_j$.

## When every pair links once

Here $p=1$ and $Q/S^2\to\pi/(2\sqrt3)$. Fix a good root $i$. Its
circle spans a flat unit disk $D_i$. Every other good component $J$
contains a point at distance at most $e$ from $D_i$. Indeed the disk
and the straight homotopy between its boundary and the actual root
span the root. If $J$ missed this chain its linking number would be
zero. The homotopy stays within $e$ of the boundary circle.

Put $s_{ij}=\sqrt{1-(\nu_i\cdot\nu_j)^2}$ and $\eta=1/250$. The height
of the proxy circle of $J$ above the plane of $D_i$ changes at speed
at most $s_{ij}$ with respect to its circle parameter. At the selected
parameter the physical curve is within height $e$. Over parameter
distance
$$
 u_{ij}=\frac{\eta-3e}{\max(s_{ij},2/3)}
$$
on either side its actual height stays within $\eta$: passing twice
between the circle and the curve costs $2e$. Its horizontal position
stays within radius $1+e+2\eta$ of the disk center, since the actual
speed is at most $1+t$ and $u_{ij}\le3\eta/2$. Thus inside this one
cylinder the component contributes at least $2u_{ij}(1-o(1))$ of
normalized arclength. The lower speed estimate is uniform over the link.

For fixed $0<\tau<1$ the normal disks of radius $(1-\tau)/S$ on all
these subarcs are disjoint and occupy volume equal to $\pi(1-\tau)^2/S^2$
times the summed arclength. They lie in the cylinder enlarged radially
and vertically by $(1-\tau)/S$. Use this bound for every good root and
average the inequalities. The mean of
$1/\max(s_{ij},2/3)$ over ordered, distinct good pairs is at least
$7/6-o(1)$. Indeed for $|x|\le1$ the truncated inverse sine is at least
$1+x^2/2$. The matrix $B=G^{-1}\sum_i\nu_i\nu_i^{\mathsf T}$ has trace
one and is positive semidefinite. Hence
$G^{-2}\sum_{i,j}(\nu_i\cdot\nu_j)^2=\operatorname{tr}(B^2)\ge1/3$.
The omitted diagonal has weight $1/G$.

Taking the limit in the summed cylinder estimates and then
$\tau\downarrow0$ requires
$$
 0.99\,\frac{\pi}{2\sqrt3}\,\frac76
       \left(1-\frac{3e}{\eta}\right)
       \ \le\ (1+e+2\eta)^2 .                              \tag{2}
$$
The left side exceeds $1.031$ while the right side is below $1.017$.
This contradicts (2).

## When each pair links at least twice

For $p\ge2$ any two good proxy circles are within distance $2e$.
Otherwise both actual components can be homotoped to their circles
without ever meeting. Two disjoint round circles have absolute
linking number at most one: the plane of the first intersects the
second in at most two transverse points of opposite sign, and its
spanning disk selects a subset. A small perturbation covers tangency
or coplanarity. Thus every other good component comes within $3e$ of
one fixed good proxy circle $C$.

Put $r=1/(1000p)>3e$. Each such component contributes at least $r$
units of arclength in the distance-$2r$ tube about $C$, by taking a
subarc of length $r$ from its selected point. The disjoint normal disks
of radius $1/(2S)$ on these arcs lie in the distance-$3r$ tube for large
$Q$. Its volume is $2\pi^2(3r)^2$, the tube formula for a unit circle.
It follows that $(G-1)/S^2\le72\pi r$. But the lower limit of the left
side is at least $0.99\,\pi/(2\sqrt3\,p)>72\pi/(1000p)$.
This contradiction proves (1) for the remaining values of $p$.

The [rational certificate](../experiments/certify_collective_gap.py)
checks the strict numerical comparisons. The geometry, compactness
and ordering of limits are proved above.
