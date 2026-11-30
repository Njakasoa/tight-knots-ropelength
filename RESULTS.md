# Reviewed results

The initial laboratory objective produced three independently reviewed
mathematical results and a local publication candidate. The fourth result
compares two constructions at equal component count. The fifth improves
the leading asymptotic coefficient. The sixth separates circular and
noncircular meridian geometries. The seventh identifies the exact
variational problem governing optimal circular shells. The eighth gives
a sharp planar component-length bound under repeated linking and the ninth
optimizes nonuniform blocks. The tenth gives the sharp leading cost for one
arbitrary component. The eleventh proves that the total length of a torus
link must exceed the sum of these individual leading minima by a positive
asymptotic fraction. Global optimality and publication priority remain open.

## Component length under repeated linking

The exact unrestricted law holds at every count through **148**, at **151**,
and for every integer $n\ge2^{36}=68,719,476,736$.
At 147 and 151 the two sides of the developed offset share a single
Fourier deficit. An estimate for their increments from a common point
excludes a strict competitor with total area budget at most $1.295$.
The feasible 151-site center hull has budget below $1.29428$.
The same budget $1.295$ holds for every $n\ge147$ by subdividing the
radius of the comparison circle. [Theorem 028](proofs/THEOREM_028.md).

At 149 and 150 the exact least center-hull perimeters on the triangular
lattice of spacing two are $46+18\sqrt3$ and $34+22\sqrt3+2\sqrt7$.
They exceed the current test by $0.11826096\ldots$ and $0.08223292\ldots$.
At 150 a rational free-center packing has center perimeter below
$77.39104$, strictly below the best lattice value. The possible spatial
savings are below $0.11827$ at 149 and $0.07666$ at 150.
[Lattice proof](proofs/TRIANGULAR_WITNESSES_149_150.md) ·
[Width enumeration and witnesses](experiments/certify_lattice_149_150.py).

At 145 and 148 the proof counts overlapping disks about passages through the
linked cores. Integration on the nearest-center cells and a degree estimate
on an enlarged disk give a tube deficit of at least $0.98$ for a hypothetical
strict competitor with total budget at most $1.1$. The capped cone also bounds
its angular excess. The two estimates together close the length comparison
at both counts.
[Theorem 027](proofs/THEOREM_027.md) · [Arithmetic certificate](experiments/certify_three_passages.py).

At 142 and 144, a pair of nearby passages forces a calculable loss
of tube flux. Below the applicable loss budget each cluster carries signed
degree at most one. Closing the fan of the remaining cone disk preserves
the distances needed to transfer its passages to a planar packing.
[Theorem 026](proofs/THEOREM_026.md).

At 143, inserting two centers in place of one on the 142-site hull
leaves a deficit budget below $0.853$. At least $\pi/4$ is required
inside the linked tubes, and the uncovered short rays plus the signed
isoperimetric deficit cost more than $7/80$ outside that charge.
Their sum excludes any saving. Theorem 027 strengthens the alternative
length bound to $4\pi+2\sqrt{\pi(\pi(n+1)+1.05)}$ for every $n\ge142$,
with $1.084$ in place of $1.05$ through 148.

At a boundary point with angular variation at least
$3\pi$, develop its spanning cone and remove the inner collar of width
one, understood as a limit from below. The linked tubes clear that
collar. Closing the remaining boundary by a chord gives the alternative
length bound $4\pi+2\pi\sqrt{n+1}$. At all other boundary points the
existing visibility argument applies when the variation is below
$3\pi$ everywhere. Thus any two-separated planar center hull of
perimeter at most $2\pi\sqrt{n+1}$ certifies exactness.
[Theorem 021](proofs/THEOREM_021.md) · [Count certificate](experiments/certify_collar_counts.py).

At 140, a single triangular lattice exceeds the center-perimeter budget
by at least 0.00331893. Replacing the midpoint of a boundary row of the
139-site packing by two off-lattice centers gives a perimeter below
74.542. A separate packing of 140 rational points clears the same budget
by at least 0.05885787. [Boundary insertion](proofs/EDGE_INSERTION_CENTERS.md) · [Rational certificate](proofs/FREE_CENTER_COLLAR_WITNESSES.md).

Theorem 029 lowers the sufficient threshold for $I_n=2\pi+P_n$ from
$10^{12}$ to $2^{36}$. A Fourier estimate for the mean tangent on each
initial arc allows two levels of ternary subdivision followed by five-way
subdivision. Each discarded passage assigned to a costly chord contains a
crossing of the original middle surface near the chord. The crossing sits
at the midpoint of a length-two subarc, whose normal tube bounds how many
such passages fit along the chord. With $k=n-m$ omitted centers, costly
saving $S_*>0.107$, and $p=P_m-2\pi>6.26\sqrt n$, the estimate
$k<54000S_*$ pays for the row insertion at cost at most
$8\pi k/(p-2)+8\sqrt{2\pi/p}$.
A weighted stability estimate localizes possible focal obstructions on
an analytic least-area disk to intrinsic depths between one and
$10\sqrt2$. It gives $A_{\min}(K)\ge2\sqrt3\,n-21L$, so the possible
saving over the planar minimum is less than $46\pi$ at every count.
Counting signed intersections on the ruled surfaces of a chord repair
reduces the cost of restoring lost centers. The remaining unrestricted
counts lie in $[149,2^{36})$, with 151 settled.
[Theorem 029](proofs/THEOREM_029.md) · [Multiscale certificate](experiments/certify_multiscale_rows.py) · [Historical Theorem 025](proofs/THEOREM_025.md) · [Curvature estimate](proofs/WEIGHTED_STABLE_CURVATURE.md) · [Signed repair](proofs/SIGNED_REPAIR_FANS.md) · [Arithmetic replay](experiments/certify_weighted_repair.py).

For every $n\ge1$, a unit-reach component that admits a convex planar
spanning majorizer of width at most four, a contracting filling, and an
arclength-preserving boundary has exact minimum
$4\pi+4(n-1)$. A planar radius-two stadium with one repeatedly linked
filament attains the value. Equality forces the parameter majorizer to be
that stadium up to rigid motion. The proof uses the strip-patch statement
below and a convex minorant of each upper first-exit path.
[Theorem 030](proofs/THEOREM_030.md).

For any convex planar majorizer in the same unit-reach problem, its
inradius $R$ gives $L\ge2\pi+\pi(R-1+n/(R-1))$. The signed tube
flux fits in the parameter disk after its width-one boundary collar is
removed. At 149 and 150 any component shorter than the planar minimum
must therefore have $R>9.0447$ and $R>9.0877$, respectively, in
every such majorizer. [Inradius bound](proofs/THEOREM_030.md#an-inradius-test-without-a-strip-assumption).

The local strip-patch statement is independent of convexity. For an
arbitrary nonconvex planar patch in a width-$2r$ parameter strip, a
contracting meridional map with boundary norm $r$ and degree $q$ has
$|q|$ pairwise $2r$-separated zero centers, even when the zero set contains
intervals. Different patches may use different strip directions.
A full radius-$r$ neighborhood of a planar arc or closed curve of
reach greater than $r$ also supplies $|q|$ disjoint-interior disks.
There the centers can be chosen by arclength along the curve.
[Proof for both geometries](proofs/THEOREM_030.md) ·
[Finite example checks](experiments/certify_strip_patch.py).

For 142 centers on one spacing-two triangular lattice the exact minimum
hull perimeter is $44+18\sqrt3$. This packing supplies the comparison
perimeter in the proof at 142. At 144 a different cut of the same initial
hexagon gives $48+16\sqrt3$. [Construction and exhaustive lattice lower bound at 142](proofs/TRIANGULAR_WITNESS_142.md).

A strictly shorter analytic component at 142 would leave less than
$0.48979$ units of area beyond the required tube flux on every visual
cone of aperture at least $3\pi$. Zero excess forces an open arc of
the component into a plane, hence the entire analytic component.
[Area interval and equality argument](proofs/EQUALITY_IN_CONE_FLUX.md).

At 92 turns the least **center-hull** perimeter of 92 sites on one
triangular lattice of spacing two is $32+16\sqrt3$. Enumeration reduces
all candidate hulls to 127 containing hexagons and their corner cuts.
At radius $97/5$ the endpoint-tangent test of Theorem 019 requires a
center perimeter below $59.65960$. Every such lattice witness misses
the older budget by more than $0.053$. The new budget $2\pi\sqrt{93}$
accepts this same lattice packing and proves the unrestricted equality.
[Enumeration and cone comparison](proofs/TRIANGULAR_WITNESS_92.md).

At any multiplicity a convex patch of a planar spanning map that carries
meridional degree $m$ can accommodate $|m|$ disjoint-interior unit disks,
even when its entire zero fiber is one point. Thus convexity of all
patches of absolute charge at least two suffices for the component law.
The bound can be sharp on a round parameter disk. [Degree and convex tube preimages](proofs/CONVEX_TUBE_PATCHES.md).

For a nonconvex tube patch partitioned by short seams, boundary winding
gives an upper bound on the sum of the signed degrees in any collection
of cells. In a union of disks of radii at most one, with no point in
three closed disks, two overlapping unit disks cannot carry the same
nonzero cell degree. This supplies the required disk packing at every
degree in that class. A connected example realizes degree 142, and the
construction extends to every positive degree. [Theorem 024 and examples](proofs/THEOREM_024.md).

For every $n\ge1$, the minimum over components in a slab of total width
at most $2\sqrt3$ equals the planar packing length. The lower bound
allows a knotted measured component and a single other filament carrying
every turn. Splitting a projected diagram along crossing chords gives
embedded disk pieces. Their intrinsic gluing retains the original
boundary length. A path shorter than two between passages on a repeated
filament cannot cross a chord of unit clearance. [Theorem 018](proofs/SHORT_CROSSING_DIAGRAMS.md) ·
[Trefoil and reach verification](proofs/SLAB_TREFOIL.md). The same bound
holds for a radial shell of thickness at most $2\sqrt3$ about any center.
[Spherical diagram proof](proofs/SPHERICAL_SHELL_MULTIPLICITY.md).

At unit tube radius the exact minimum for any component shape is
$2\pi+P_n$ for each $1\le n\le91$ and for $n=94,95,96,102$. A bound on the
angular length of the component as seen from each boundary point
excludes interior contact of its Plateau disk with the boundary.
The branched cover then counts the turns of a single other filament
separately. This yields $4\pi+4$ for double linking and $4\pi+6$
for triple linking. A lattice witness bounds the
planar optimum from above during the proof. Using the tangent at the far
end of each cone segment reduces its area available to other tubes and
extends the range from Theorem 014. [Theorem 014](proofs/THEOREM_014.md) ·
[Theorem 015](proofs/THEOREM_015.md) ·
[Hyperbolic gain and directed certificate](proofs/THEOREM_019.md) · [Supplement](publication/build/component-packing.pdf).

For **every** $n$, the length infimum satisfies
$\kappa\sqrt n-\kappa^2(912914)/2\le I_n\le\kappa\sqrt n+4\pi$,
where $\kappa=\sqrt{8\pi\sqrt3}$. The lower proof counts separated passes
on the interior of a least-area disk. Its uncounted boundary region
costs at most a constant times $L$ in the count. This gives a uniform
additive length error. A translated triangular lattice proves the upper
bound. [Theorem 016](proofs/THEOREM_016.md) · [Explicit constants](claims/CLAIM-0016.md).

At any count, a component shorter than the planar value must have a
repeatedly linking filament \(J\) and a focal value \(F(z)+t\nu(z)\)
with \(|t|+\operatorname{dist}(F(z)+t\nu(z),J)<1\) on every smooth
immersed CAT(0) spanning disk. The example realizes this obstruction on
one disk of a twice-linked component that still satisfies the sharp bound.
[Theorem 017](proofs/THEOREM_017.md) · [Example](proofs/FOCAL_CYLINDER_EXAMPLE.md).

The least parametrized spanning disk area is at least
\(2\sqrt3(n-912912L)\). After scaling to length \(2\pi\), any sequence
with \(L\le I_n+O(1)\) approaches a parametrized unit circle with
uniform position and root-mean-square tangent errors \(O(n^{-1/4})\).
[Intrinsic packing and Fourier proof](proofs/PLATEAU_PACKING_STABILITY.md).

At large multiplicity $n$ the infimum of the length of one component,
over arbitrary shapes, is asymptotic to $\sqrt{8\pi\sqrt3}\sqrt n$.
The constant is attained in the limit even if all $n$ turns link one
other filament. This yields an unrestricted lower coefficient of
$\sqrt{8\pi\sqrt3}\,p^{-1/4}$ for $T(pQ,Q)$ at fixed $p$. The proof
counts signed passages through prisms on the triangular faces of a
spanning chain. The boundary error is of lower order than the disk
packing term. At $n\ge10^{16}$ it already proves $L>6.5\sqrt n$.
[Theorem 010](proofs/THEOREM_010.md) · [Finite checks](claims/CLAIM-0010.md).

Theorem 013 reduces the additive lower error in component length from
$O(n^{1/4})$ to $O(\log(2+n))$. The upper construction stays within
$8\pi$ of the leading term. A convex planar filling is subdivided
more finely near its boundary, so the total perimeter charged by the
prism estimate grows only as $O(L\log L)$. At every $n\ge10^{20}$
this gives $L>6.5974\sqrt n$.
[Proof and thresholds](proofs/THEOREM_013.md) · [Verification](claims/CLAIM-0013.md).

For total link length the coefficient is strictly higher. An
asymptotically shortest single component approaches a circle at fixed
rescaled length. If most components were this short, their mutual
linking would exceed the volume available to their tubes. The total
normalized liminf strictly exceeds
$\sqrt{8\pi\sqrt3}\,p^{-1/4}(1+10^{-14}/p^2)$ for every fixed $p\ge1$.
[Shape theorem](proofs/MULTIPLICITY_RIGIDITY.md) · [Collective bound](claims/CLAIM-0011.md).

### Exact finite result for a planar component

When a planar filament $K$ is linked $n$ times in total, counted by
absolute linking number per other filament, its attained minimum length
at unit tube radius is $2\pi+P_n$. Here $P_n$ is the least perimeter
enclosing $n$ unit disks with disjoint interiors, and other filament
lengths are free. An explicit two-component example attains $4\pi+4$
for double linking. The same bound holds for space curves of total curvature
at most $4\pi$. In that case an embedded minimal disk allows repeated
passages of one strand to be counted separately. [Theorem 008](proofs/THEOREM_008.md) ·
[Total-curvature proof](proofs/LOW_CURVATURE_MULTIPLICITY.md) ·
[Hypotheses and verification](claims/CLAIM-0008.md).

The exact same packing bound holds when some height has two strictly
monotone arcs on the component. Examples with convex shadow can then
have arbitrarily large total curvature. For any component within height
$h\le\sqrt2$ of a plane the loss is at most $2\pi(2-\sqrt{4-h^2})$,
even for a self-crossing shadow. [Bridge proof](proofs/BRIDGE_MULTIPLICITY.md) ·
[Slab proof](proofs/NEAR_PLANAR_MULTIPLICITY.md).

## Optimal circular-shell cost and a finite stadium construction

Underfilling the outer stadium shells allows a strand to make more
of its longitudinal turn on the inner side. An all-integer construction
gives a normalized limsup below **10.26463**. This is strictly below
the saturated stadium coefficient, certified above 10.26485.
[Recovery proof](proofs/STADIUM_RECOVERY.md) · [Rational bounds](results/stadium_recovery.json).

The best circular-shell coefficient lies between **10.346 and 10.411**
in the Hopf placement with major radius $2S$ and minor radii at most $S$.
Both angular coordinates of a strand may reverse as it winds once around
each direction of its own shell. Oriented intersections with tilted slices
give a local constraint on the density and winding of strands. Conversely,
every admissible mass and angular flux can be approximated in cost by
actual disjoint, unit-thick tubes. The resulting formula gives the same
infimum for arbitrary motions on those shells and for increasing angular
profiles in two identical bundles. [Theorem 007](proofs/THEOREM_007.md).

The fixed smooth stadium construction gives a coefficient below **10.30**
for every integer $M\ge2\cdot10^{18}$ and below **10.28** for every
$M\ge2\cdot10^{20}$. Determining the first finite count of strict
dominance would also require finite lower bounds for circular shells.
[Uniform finite proof](proofs/STADIUM_FINITE.md) · [Replay](claims/CLAIM-0007.md).

## Noncircular bundles beat the regular circular-shell class

In total length divided by $[M(M-1)]^{3/4}$ at unit tube radius, the
stadium limiting construction gives an all-integer asymptotic upper bound
below **10.26817**. A fixed smooth cross-section gives a bound below
**10.26820**. The two bundles retain positive clearance and the full-twist
link type. [Construction and certificates](proofs/THEOREM_006.md).

Every regular circular-shell family in the double-torus geometry of
Theorem 005 has a normalized liminf above **10.31**. The proof allows
arbitrary phases, populations and radial placements with one continuous
limiting slope field per bundle. Planar disk packing bounds the possible
number of strands crossing a slice. Exact inequalities then bound how
much length those strands require. The minimum over general embeddings
remains open. [Obstruction](proofs/CIRCULAR_SHELL_OBSTRUCTION.md) ·
[Reproduction instructions](claims/CLAIM-0006.md).

## Variable pitch on circular shells

Theorem 005 gives unit-thickness representatives of $T(M,M)$ with
normalized length bounded asymptotically by $C$, where $10.44417<C<10.44483$.
This improves the constant-speed coefficient $\alpha_2\approx10.61356$. On each block
of shells the angular speed varies so that the transverse spacing on its
first shell is constant to first order. A bound integrated along straight
chords certifies separation of the physical tubes on every shell.
The limit covers every integer component count by deletion.

A separate algebraic estimate and interval calculation give a finite
representative with exactly 313,390,901,004 components and total length
less than $10.5[M(M-1)]^{3/4}$. [Proof](proofs/THEOREM_005.md) ·
[Certificates and scope](claims/CLAIM-0005.md).

## Earlier constant-speed upper bound

In the convention thickness=rope radius, with total component length,

    limsup_{M→∞} Rop(T(M,M)) / [M(M−1)]^(3/4) ≤ alpha2 <10.614.

Here alpha2=√(√3/2) l0/(√2 q0^(3/2)), with explicit elementary/integral
constants in proofs/THEOREM_001.md and THEOREM_002.md. The accepted outward
endpoint is10.613733558728498…; the smaller approximate value10.6135570633…
is diagnostic. An unstaggered construction gives the intermediate coefficient
alpha1<11.406. These are asymptotic upper bounds; no matching lower bound or
minimum is asserted. Arbitrary integersM are covered by deleting components
from a slightly larger full-twist construction.

Proof obligations covered: exact same/cross-shell distance inequalities,
curvature and all self-critical chords, proper Hopf-core doubling, full-twist
framing/signs, all-integer limiting passage, interval integral error and exact
rational endpoints. Independent proof and arithmetic reviews all pass.

## First correction inside the block grammar

For the exact constructed length F(T,b), as b→∞ andb/T→0,

    F(T,b)=alpha2[1+a/b+d*b/T+O(b^-2+(b/T)^2+T^-1)].

Among fixedc>0 withb=floor(c√T), the first correction is uniquely minimized at
c*=√(a/d)≈.4227848052. The exact inequalityd>a proves c*<1 and strict
improvement overc=1 without decimals. Theorem 003 compares complete shell
families whose component counts can differ.

Exhaustive finite block searches supplied the observed smaller prefactor;
the analytic expansion explains it. All1024 population floors forT1024,b13
are independently certified, giving4,976,348 components. Finite searched
lengths are kept separate from the asymptotic certificate.

In a separate optimization at fixed shell count $T$, the smallest
normalized length over all ordered block partitions is
$\alpha_2(1+\mathcal C_*/\sqrt T+o(T^{-1/2}))$. The correction is
13.288% to 13.897% smaller than for the best uniform block size. At
$T=12$, exact floor comparisons and interval lengths give a unique
winner among 2,048 partitions, with 794 components.
[Theorem 009](proofs/NONUNIFORM_BLOCKS.md) · [Certificates](claims/CLAIM-0009.md).

Actual minimizing partitions converge in mean to the predicted
block-size profile on every compact interior radial interval.
At a fixed component count $M$, optimizing over all these partitions
and all deletions retaining a touching pair gives the relative correction
$(\sqrt3 q_0)^{1/4}\mathcal C_* M^{-1/4}+o(M^{-1/4})$.
[Equal-count theorem](proofs/NONUNIFORM_EQUAL_COUNT.md).

## Shorter links at equal component count

For every sufficiently large integer $M$, the optimized uniform-block
construction of $T(M,M)$ is strictly shorter than the original construction
with the same $M$ and the same unit tube radius. After dividing by
$[M(M-1)]^{3/4}$, their respective lengths have the expansion
$\alpha_2+K(c)M^{-1/4}+O_c(M^{-1/2})$. The calculated coefficients are
approximately $K(c_*)=5.728$ and $K(1)=7.985$. The positive difference
also follows analytically. To reach the target count, both constructions
retain a touching pair of tubes and delete excess components. Deletion
changes the normalized length by at most order $M^{-1/2}$.

The optimized expansion gives an upper bound for the ropelength infimum.
A rational remainder estimate proves strict improvement for every
$M\ge10^{40}$. The least threshold and the sharp value of the
infimum remain open. [Effective bound](proofs/EFFECTIVE_EQUAL_COUNT.md) · [Proof](proofs/THEOREM_004.md) ·
[Certified finite examples and replay command](claims/CLAIM-0004.md).

## Laboratory and discovery validation

M1 and the bounded M2 shell-discovery engine passed independent review.
The full Linux suite passed all 88 tests on 30 November 2026, including
the native plCurve controls and eleven polygonal-motion and tube regressions.
All 21 publication replay stages passed in a clean checkout. [Run record](results/publication_replay_trajectory_20261130/reproduction.json).
The original M2 review included 17 focused
independent tests. Actual Ridgerunner/plCurve controls and upstream builds were run;
this is not a mock optimization environment. The T44 supplied coordinates
agree with plCurve at77.97687288, while their companion table says77.47;
that discrepancy remains explicit and is not used by the new proofs.

The generator varies shell count, populations, radii, periodic shell pitch,
phase, single/double closure and positive ambient scaling. Its exact smooth
isotopy proof is distinct from its numerical thickness objectives. Three
multistart final polygons also have dedicated exact-input topology certificates:
rigorous analytic sampling bounds followed by explicit alternative PL isotopies
cover all165024 nonadjacent edge pairs and576 corners per configuration.

Three fresh Ridgerunner captures certify the optimization paths under linear
interpolation of each accepted vertex move. Each seed contributes 602 states,
including the initial rescaling and both sides of every accepted descent.
All 1,803 transitions preserve the initial full-twist link type. The 900
progression rows and all three terminal coordinate files match the September
archives. The binary intermediate coordinates come from the new instrumented
runs. [Trajectory proof and captures](proofs/SOLVER_TRAJECTORY.md).

Rounding each polygon along these paths with tangent circular arcs of radius
$1/2$ gives a continuous deformation through $C^{1,1}$ links of reach at least
$371/800$. The twelve closed tubes of radius $23/50$ therefore stay embedded
and mutually disjoint throughout every replay, including the initial rescaling.
[Uniform tube certificate](proofs/SOLVER_TRAJECTORY_TUBES.md).

Rounding the three certified endpoints by tangent circular arcs gives
$C^{1,1}$ representatives with tube radius at least 0.497. Their respective
ropelength upper bounds are 706.901, 720.297 and 751.255. For each endpoint
the checker handles 162,720 separated edge pairs and 4,032 local tangent
comparisons. The three bounds concern the rounded filaments at the end of the
search. [Construction](proofs/SMOOTH_ENDPOINTS.md) · [Interval certificates](results/smooth_endpoints.json).

## Publication and novelty

The [manuscript](publication/build/main.pdf) and its [LaTeX source](publication/main.tex)
cover Theorems 001–011. The [validation table](publication/VALIDATION.md) links
each result to its proof and checks. The [build record](publication/BUILD_STATUS.md)
identifies the typeset version. Reproduce from the lab root with
`.venv/bin/python publication/reproduce.py --full`.

The possible contributions include the sharp unrestricted component asymptotic,
the positive gap for total length, and the bounds from the circular and stadium
constructions. Toroidal helices, hexagonal packing, doubling, equal-population
shells and reciprocal-linear square-root balancing have published antecedents.
The proofs have received internal review. Priority and external peer review
remain open. [Comparison with the primary sources](NOVELTY_LOG.md).

For physical tube radius $r$, a unit-thickness construction of length $L$
gives an admissible total contour length $rL$ for its separate closed filaments.
