# Why regular circular shells cannot attain the stadium bound

Every sequence in the circular-shell class below has

$$
\liminf_{M\to\infty}\frac{L}{[M(M-1)]^{3/4}}>10.31
$$

at unit tube radius. In contrast, [Theorem 006](THEOREM_006.md) constructs
links below this threshold with noncircular meridians. The lower bound is
on representatives in this class. The infimum over all embeddings of
$T(M,M)$ can be smaller.

## Geometric class and necessary density bound

Dilate by $S\to\infty$. In each of two circular bundles of major radius
$2S$, a strand lies at minor radius $Sx_j$, $0<x_j\le1$, with one
meridional turn $\theta$ and longitude lift $u=f_j(\theta)$ of degree one.
An optional central core per bundle is negligible. The strands have
mutual clearance at least two. Their radial positions, starting phases
and populations are arbitrary. The regularity hypothesis is that in each
bundle there is a continuous $p(x,\theta)$ on $(0,1)\times\mathbb S^1$,
periodic in $\theta$, of angular mean one, with

$$
\sup_{j:\, x_j\in J}\sup_\theta |f'_j(\theta)-p(x_j,\theta)|\to0
$$

for every compact interval $J\subset(0,1)$. The two bundles may have
different limits. This includes the blockwise profiles of Theorem 005.
Families with rapidly oscillating directions lacking a common local limit
are outside this assertion.

Fix one bundle. Normalize its radial count measure to
$\nu_S=S^{-2}\sum_j\delta_{x_j}$. On the slice $\theta=t$, points have
coordinates $(Sx_j,Sg u_j)$, where $u_j=f_j(t)\bmod 2\pi$. First take
$g=3$. The Euclidean distance between two actual slice points is at
most their distance in this flattened strip, using the shorter angular
increment. Indeed the constant-$t$ metric is
$S^2(dx^2+\rho^2du^2)$ with $\rho=2+x\cos t\le3$.
Thus ordinary planar disks of radius one about the strip points have
disjoint interiors. For a radial interval of width $d$, repeat the
rectangle after extending both periods by two. The planar disk-packing
theorem gives at most $(Sd+2)(6\pi S+2)/(2\sqrt3)$ points. This bounds
the total mass and shows every weak subsequential limit is absolutely
continuous with bounded density, including zero mass at both endpoints.
[Planar circle-packing theorem, Chang and Wang](https://arxiv.org/abs/1009.4322)

There is a sharper metric for each interior $x_0$ and slice $t$. Put
$\rho_0=2+x_0\cos t$, $p_0=p(x_0,t)$, and

$$
g=\frac{x_0\rho_0}{\sqrt{x_0^2+\rho_0^2p_0^2}} .
$$

In a narrow radial band about $x_0$, two strand points at scaled
differences $d=S\Delta x$, $s=S\Delta u$ with $d^2+g^2s^2\le4$
have bounded $d,s$. Compare the first point at angle $t$ to the second
strand at $t+h/S$. In the orthonormal radial, meridional and longitudinal
frame at the first point their displacement is

$$
d\,e_x +x_0h\,e_\theta + \rho_0(s+p_0h)e_u
    +O(\omega(\text{band width}))+o_{S\to\infty}(1).
$$

This follows by integrating $f'_j$ over the parameter increment and
Taylor expanding the smooth toroidal coordinates. The error is uniform
for bounded $d,s,h$ on an interior compact interval, with
$\omega(\eta)\to0$ by continuity and the regularity hypothesis. Choosing
$h=-\rho_0^2p_0s/(x_0^2+\rho_0^2p_0^2)$ minimizes the displayed
leading norm to $\sqrt{d^2+g^2s^2}$. Hence cross-sectional points of
distinct strands are at least $2-O(\omega)-o(1)$ apart in the flattened
strip. Larger separations already meet this bound.

Apply the same periodic rectangle argument with the new circumference
$2\pi Sg$ and disks of radius $1-O(\omega)-o(1)$. Divide by $S^2$,
then shrink the band about a Lebesgue point of the limiting density.
The resulting necessary bound on $d\nu/dx=(\pi/\delta)k(x)$,
$\delta=\sqrt3$, is

$$
0\le k(x)\le
\frac{x}{\sqrt{(x/\rho)^2+p(x,t)^2}},\qquad \rho=2+x\cos t. \tag{1}
$$

Use a countable dense set of slice angles, then continuity to obtain (1)
for every $t$ at almost every $x$. No row spacing, phase lattice, or
assumption of full shell occupancy enters this argument.

## Relaxed length and population

Let $\langle\cdot\rangle$ denote the normalized angular integral.
For each bundle set $e(x)=k(x)\langle\sqrt{x^2+\rho^2p^2}\rangle$.
Let $K$ and $E$ be the arithmetic means across the two bundles of
$\int_0^1 k\,dx$ and $\int_0^1 e\,dx$, respectively. Along a convergent
subsequence the population satisfies $M/S^2\to (2\pi/\delta)K$ and the
total length satisfies $\liminf L/S^3\ge (4\pi^2/\delta)E$. The length
estimate follows by integrating the exact strand speed on compact radial
interiors, using the slope convergence there, and exhausting $(0,1)$.
If $M=o(S^2)$ the ratio diverges since each component winds once at
cylindrical radius at least $S$, hence has length at least $2\pi S$.
Otherwise the geometric ratio is bounded below by
$\sqrt{2\pi\delta}\, E/K^{3/2}$. Subsequence compactness therefore
reduces the obstruction to an upper bound on $K^3/E^2$.

## Affine lower bounds verified shell by shell

Write $k=xv$. By (1) and $\langle p^2\rangle\ge1$,

$$
0\le v\le\left(1+\frac{2x^2}{(4-x^2)^{3/2}}\right)^{-1/2},
$$

using the angular mean of $(x/\rho)^2$ from Theorem 005. The function
inside the parentheses increases with $x$. Choose any trial numbers
$0\le b<2-x$ and $c\ge0$. At each angle set
$w=\sqrt{\rho^2-b^2}$, $z=\min(c,w)$. By the support inequality for the
Euclidean norm,

$$
k\sqrt{x^2+\rho^2p^2}\ge xk\sqrt{1-(z/\rho)^2}+z k p .
$$

Also $kp\le x\sqrt{1-k^2/\rho^2}$ by (1). Concavity of this last square
root as a function of $k$ bounds it above by its tangent at $b$, namely
$\rho/w-bk/(\rho w)$. Writing $z k p=c k p-(c-z)k p$ and averaging
therefore gives

$$
\frac{e(x)}x\ge A v-B,\quad
A=c+x\left\langle\sqrt{1-(z/\rho)^2}
                   +(c-z)b/(\rho w)\right\rangle,\quad
B=\left\langle(c-z)\rho/w\right\rangle. \tag{2}
$$

The verifier covers $x$ by 256 cells and $[0,\pi]$ by 128 angular cells.
The coefficients of (2) depend only on $\cos t$, so these half-circle
averages equal the full-circle averages even for asymmetric $p$.
Floating-point calculations propose several dyadic $(b,c)$ per radial
cell. Every proposal must pass the domain checks. For each trial and
angle bin the checker encloses $\rho\in[r_l,r_h]$, writing
$w_i=\sqrt{r_i^2-b^2}$. It bounds the square root in $A$ below by
$\max(b/r_h,\sqrt{(1-c^2/r_l^2)_+})$, and the second summand by
$(c-w_h)_+b/(r_hw_h)$. It bounds $B$'s integrand above by
$(c-w_l)_+r_l/w_l$, since $\rho/w$ decreases with $\rho$.
All operations are outward-rounded. Rounding $A$ down and $B$ up to
multiples of $10^{-6}$ leaves the line valid throughout the radial cell.

## Maximizing over all mass scales

For $K,E>0$,

$$
\frac{K^3}{E^2}=\max_{\tau\ge0}(3\tau^2 K-2\tau^3 E),
\qquad \tau_*=\frac KE .
$$

$K\le1/2$ and $E\ge K$ since $\langle \rho|p|\rangle\ge1$.
If $\tau_*<2/5$, the maximum is at most $2/25$. Otherwise use the
grid $\tau=i/40$, $16\le i\le40$. With $\mu=3/(2\tau)$, the upper
bound needed per radial cell is on $\mu v-e/x$. Each certified line (2)
gives $B+(\mu-A)_+v_{\max}$. A convex combination of two lines with
slopes bracketing $\mu$ gives another bound, its interpolated $B$.
Take the least certified bound and weight it by
$2\tau^3\int_{\rm cell}x\,dx$. These bounds also apply to the average
of the two bundles. The computation after the interval stage uses
exact rational arithmetic.

At the nearest grid point put $r=\tau/\tau_*$. The objective there
is $K^3/E^2$ times $1-(r-1)^2(2r+1)$. Since $|r-1|\le1/32$,
division by $1-(3+2/32)/32^2$ accounts for all intermediate scales.
The resulting certified upper bound on $K^3/E^2$ gives a lower
bound greater than $10.31$ on $\sqrt{2\pi\delta}\,E/K^{3/2}$.
[Reproducible verifier](../experiments/certify_circular_obstruction.py)
