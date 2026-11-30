# Uniform tubes on the three Ridgerunner refinements

Round every polygon on each captured piecewise-linear vertex trajectory by
tangent circular arcs of radius $1/2$. In the original solver coordinates,
these rounded links have **reach at least $371/800=0.46375$ at every
time**. Their closed normal tubes of radius $23/50=0.46$ form an isotopy
of twelve solid tori. The isotopy includes the raw input, the initial
scaling, the subsequent scaling corrections and every accepted descent.
The explicit centrelines are $C^{1,1}$ in space. The final paragraph gives
the same closed tube radius for spatially $C^\infty$ approximations.

| Seed | Vertex transitions | Certified time blocks | Nonlocal carrier pairs per block | Corners per block |
| --- | ---: | ---: | ---: | ---: |
| [1729](../results/ridgerunner_trajectories/seed1729/capture.json) | 601 | 19 | 163,296 | 576 |
| [2718](../results/ridgerunner_trajectories/seed2718/capture.json) | 601 | 19 | 163,296 | 576 |
| [3141](../results/ridgerunner_trajectories/seed3141/capture.json) | 601 | 19 | 163,296 | 576 |

From the root, run the following command with each seed directory and its
seed number. It rechecks the capture provenance, initial topology, accepted
states and final export before checking the tube inequalities.
[Trajectory and capture conventions](SOLVER_TRAJECTORY.md) ·
[Quantitative checker](../experiments/certify_trajectory_tubes.py).

```sh
python experiments/certify_trajectory_tubes.py results/ridgerunner_trajectories/seed1729 --seed 1729
```

## Three inequalities throughout the motion

Number the oriented edges cyclically within each component and denote their
vectors by $v_i$. A carrier is an original polygon edge. The checker proves
the following for every time in each block.

1. Every edge has length greater than $1/3$. At each vertex, both incident
   oriented directions lie in a common circular cone of half-angle strictly
   smaller than $\arccos(99/100)$. Thus the turning angle $\alpha$
   satisfies $\cos(\alpha/2)>99/100$.
2. Oriented edges on the same component have positive dot product whenever
   their cyclic indices differ by one through six.
3. Distinct-component carriers, and same-component carriers at cyclic
   distance at least five, are separated by more than $15/16$. There are
   $12(\binom{48}{2}-4\cdot48)+\binom{12}{2}48^2=163296$ such pairs.

Set $G=2^{16}$. Each coordinate is enclosed in $[q-1,q+2]/G$ where
$q=\lfloor Gx\rfloor$. The padding also includes the decimal terminal
export. For an integer projection axis $u$ with $|u_j|\le4096$, projection
of a vertex difference can deviate from the grid computation by at most
$3\sum_j |u_j|$ in grid units. Every upper estimate $N$ for an integer
vector norm is checked by the exact inequality $N^2\ge\sum_j v_j^2$.
Floating-point computations only propose axes and trial integer square roots.

For (1), project both edges on the same axis. The lower projected value is
required to exceed $G N(u)/3$ and to exceed $(99/100)N(u)N(v)$, where
$N(v)$ bounds the true grid-scaled edge norm using the coordinate
magnitudes $|v_j^{\rm grid}|+3$. Both constraints are convex in the edge
vector. Checking them at the ends of each elementary transition proves
them throughout its linear interpolation.

For (2), the true grid-scaled edge differs from its integer vector $v$
by at most 3 per coordinate. The error in a dot product with another
integer edge vector $w$ is at most $3\sum_j(|v_j|+|w_j|)+27$.
On each transition both moving edge vectors are convex combinations of
their two end values. The four dot products between these values bound
the entire bilinear interpolation. The checker verifies each lower
endpoint is positive.

For (3), coordinate boxes separated by more than the required gap
certify a pair immediately. For each remaining pair find an integer
axis and require that, in a consistent order, each projected endpoint
difference at every recorded time exceed $(15/16)G N(u)+3\sum_j |u_j|$.
Each of the four endpoint differences is affine in time on an elementary
transition. Their positivity above the threshold therefore persists at
synchronous intermediate times. Taking convex combinations along the two
edges proves their distance bound. The recursive time-block verifier
covers every transition.

All operations that decide an inequality fit in signed 64-bit arithmetic.
The input prerequisite $|x|<1024$ gives $|q|\le2^{26}$. Each edge
coordinate therefore has magnitude at most $2^{27}$, plus at most 3
for the norm bounds. The largest squared norm or absolute edge dot product
is at most $3(2^{27}+3)^2<2^{56}$. The length and angle tests multiply
edge-axis products by at most 100, with axes bounded coordinatewise by
4096. The resulting integers are below $2^{49}$. The separate axis
projection and box comparisons have smaller bounds.

## Fillets, reach and tube isotopy

At turn $\alpha$, trim each incident edge by
$t=\tfrac12\tan(\alpha/2)<1/14$, since
$\tan(\alpha/2)<\sqrt{199}/99<1/7$. Each edge retains positive
length. Insert the minor tangent arc of radius $1/2$ and suppress
zero-angle arcs. Each half-arc projects into its incident original
segment and stays within $\tfrac12(1-\cos(\alpha/2))<1/200$ of it.
This is the half-arc carrier construction used for the final polygons.
[Endpoint fillet lemma](SMOOTH_ENDPOINTS.md).

For carriers at cyclic distance at most four, the connecting subarc
uses directions within a window of at most six index differences,
including the incident half-arcs on either end. A fillet tangent is a
nonnegative linear combination of its two incident directions. Thus
all tangent pairs in this window have positive dot product. Integrating
the tangent along the connecting subarc gives a nonzero chord whose
projection on either endpoint tangent is positive. This excludes both
intersections and doubly critical chords there. All remaining point
pairs are separated by more than
$$
           15/16-2/200=371/400 .
$$
The resulting curve is embedded, with curvature at most 2 almost
everywhere. The curvature and doubly-critical-chord characterization
of reach gives the stated lower bound
$\min(1/2,371/800)=371/800$. Decreasing every fillet trim and radius
continuously to zero preserves separation and local embeddedness, so
the rounded link has the certified input type $T(12,12)$, up to the
same mirror convention.
[Cantarella, Kusner and Sullivan, Lemmas 1–2](https://arxiv.org/pdf/math/0103224#page=3).

Lengths, trim points and unit tangents of the rounded links vary
continuously with time after parametrization by normalized arclength.
At a vanishing turn the arc length and the variation of its tangent
both tend to zero. Periodic orthonormal normal frames can be transported
continuously in time. Start with a frame on each initial circle of
parameters and on sufficiently short time intervals rotate the initial
tangent to the current tangent by the unique shortest rotation. Compactness
gives a finite partition into such intervals. Adding the two normal-frame
vectors times disk coordinates gives continuous embeddings of the closed
disks over the centrelines at radius $23/50<371/800$. Each embedding
extends radially a little, so the resulting solid-torus isotopy also
extends to an ambient isotopy.

For a spatially $C^\infty$ version, convolve each normalized-arclength
parametrization on the unit parameter circle with the same smooth periodic
approximate identity. The curves and first derivatives converge uniformly
over all times and components. Writing $\ell$ for component length, the
original speed is $\ell$, and the second derivative has essential norm
at most $2\ell^2$. Lengths have a positive common lower bound. Hence the
smoothed curvature is uniformly at most $2+o(1)$. On a common short
parameter window the original tangents, and then the smoothed tangents,
have pairwise positive dot products. For pairs outside those windows,
compactness and $C^1$ convergence preserve embeddedness. Any sequence of
doubly critical chords of length at most $2(23/50)$ for vanishing
smoothing scales would limit to such a chord for an original rounded link.
The uniform reach bound excludes that chord. All sufficiently small fixed
smoothing scales therefore give a continuous family of spatially smooth
links supporting the same closed tube radius. The explicit numerical
certificate concerns the circular fillets.

## Bending energy of the explicit filaments

Let $s>0$ be the physical length of one solver unit and $A>0$ the filament's
bending stiffness. The rounded configuration then supports closed tubes of
physical radius $23s/50$. A turn of angle $\alpha_i$ contributes an arc of
length $s\alpha_i/2$ and curvature $2/s$. Straight segments have zero curvature
and the tangents agree at each join. Summing over all twelve filaments gives,
at every time,
$$
 E_{\rm bend}=\frac A2\int\kappa^2\,d\ell
 =\frac As\sum_{i=1}^{576}\alpha_i
 <\frac{1152A}{s}\arccos(99/100).
$$
This is the bending energy of the specified motion. A physical equilibrium
model would also need its loads, contact laws and boundary conditions.
