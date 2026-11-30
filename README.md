# Tight Knots Lab

Reproducible research on thick knots and links. Thickness means rope **radius**;
ropelength is total component length divided by thickness. Start with
[NORMALIZATION.md](NORMALIZATION.md) and [STATE_OF_THE_ART.md](STATE_OF_THE_ART.md).
The full programme is [RESEARCH_MISSION.md](RESEARCH_MISSION.md).

M1 passed the independent [review](benchmarks/M1_REVIEW.md):27 tests, including
12 independent tests, with actual solver runs and audited proof/certificate paths.
M2 also passed for the bounded shell-discovery grammar. Three instrumented
Ridgerunner runs preserve the full-twist link type throughout 300 accepted
descent steps each. After rounding each moving polygon, all twelve closed tubes
of radius $23/50$ remain disjoint throughout each run. [Trajectory proof and replays](proofs/SOLVER_TRAJECTORY.md) · [Uniform radius bound](proofs/SOLVER_TRAJECTORY_TUBES.md) · [Reviewed results](RESULTS.md).

The lab's strongest asymptotic upper bound for full-twist torus links
uses bundles with stadium-shaped cross-sections. At unit tube radius,

```
limsup_{M→∞} Rop(T(M,M)) / [M(M−1)]^(3/4) < 10.26463.
```

In the two circular bundles of major radius $2S$ and minor radius at most $S$,
the optimal asymptotic coefficient for strands that wind once in each
direction lies strictly between **10.346 and 10.411**. Both angles may
reverse locally. The optimum equals an explicit variational minimum.
At every integer $M\ge2\cdot10^{18}$ the smooth stadium construction
already gives a finite upper bound of **10.30**.
[Underfilled stadium construction](proofs/STADIUM_RECOVERY.md) ·
[Circular optimum](proofs/THEOREM_007.md) · [Finite thresholds](proofs/STADIUM_FINITE.md).

For every multiplicity **1 through 148**, for **151**,
and for **every integer $n\ge2^{36}=68,719,476,736$**, the
minimum length of one component of arbitrary shape is exactly $2\pi+P_n$.
A planar component realizes it even when all turns link the same other
filament. In particular the minima for two and three turns are $4\pi+4$
and $4\pi+6$. [Finite packing theorem](proofs/THEOREM_014.md) ·
[Boundary collar](proofs/THEOREM_021.md) · [Passage disks](proofs/THEOREM_027.md) · [Exactness at 147 and 151](proofs/THEOREM_028.md) · [Theorem 029 threshold reduction](proofs/THEOREM_029.md) · [Multiscale certificate](experiments/certify_multiscale_rows.py) · [Manuscript supplement](publication/build/component-packing.pdf).

For unit-reach components admitting a convex planar
spanning majorizer of width at most four, with a contracting filling and
arclength-preserving boundary, the exact minimum is
$4\pi+4(n-1)$ for every $n\ge1$. A planar radius-two stadium with one other
filament attains it, and equality forces the parameter domain to be that
stadium up to rigid motion. [Theorem 030](proofs/THEOREM_030.md) ·
[Strip-patch certificate](experiments/certify_strip_patch.py).

For every positive count, allowing a spatial component can save less
than $46\pi$ in length compared with the planar minimum. [Weighted curvature and area bound](proofs/WEIGHTED_STABLE_CURVATURE.md).
The first unresolved multiplicity is **149**. The possible spatial saving
is below **0.11827** there and **0.07666** at 150. At 150 a rational
planar packing beats the best single triangular lattice by more than
**0.00558** in center-hull perimeter.
[Exact lattice optima and the free-center packing](proofs/TRIANGULAR_WITNESSES_149_150.md).
At 147 and 151, measuring
the variation of the offset on the two sides of a common point gives a
strict lower bound on the area missed by linked tubes together with
the isoperimetric deficit. At 143 the proof combines the
deficit in the linked tubes with a separate area loss on short cone
generators. [Short-generator estimate](proofs/SHORT_GENERATOR_STABILITY.md).
A separate all-count
criterion packs the meridional degree in nonconvex tube patches that
admit short cuts with controlled boundary lengths. [142-site proof](proofs/TRIANGULAR_WITNESS_142.md) · [Theorem 024](proofs/THEOREM_024.md).
At 140, replacing a lattice
boundary point by a pair of centers puts the packing below the collar
threshold. A second witness checks all 9,730 pair distances with integers.
[Boundary insertion](proofs/EDGE_INSERTION_CENTERS.md) · [Rational witness](proofs/FREE_CENTER_COLLAR_WITNESSES.md).
At 92 turns the new collar
estimate certifies the same lattice hull that missed the earlier cone
criterion. [The 92-site hull](proofs/TRIANGULAR_WITNESS_92.md).

**Exact for every number of turns in a slab.** If the measured component
fits between parallel planes at most $2\sqrt3$ apart, the minimum over
that class is $2\pi+P_n$ for every $n$. The other filaments are free to
leave the slab. The lower bound allows knotted components and arbitrary
crossings in the projection. [Diagram proof](proofs/SHORT_CROSSING_DIAGRAMS.md) ·
[Unit-reach trefoil of width three](proofs/SLAB_TREFOIL.md) ·
[Extension to spherical shells](proofs/SPHERICAL_SHELL_MULTIPLICITY.md).

For a planar component with total absolute linking multiplicity $n$, the
minimum component length is $2\pi+P_n$, where $P_n$ is the least
perimeter enclosing $n$ disjoint unit-disk interiors. The same bound
holds for nonplanar components of total curvature at most $4\pi$, and
for a component with a linear height strictly monotone on each of the
two arcs between its extrema.
An explicit pair attains $4\pi+4$ for two turns around the same other
component. [Planar-component theorem](proofs/THEOREM_008.md) ·
[Total-curvature extension](proofs/LOW_CURVATURE_MULTIPLICITY.md) ·
[Bridge-position proof](proofs/BRIDGE_MULTIPLICITY.md).

For a component of **arbitrary shape**, the least possible length at
multiplicity $n$ is asymptotic to $\sqrt{8\pi\sqrt3}\,\sqrt n$ as
$n\to\infty$, even when all turns link a single other filament. Thus
the lower coefficient for $T(pQ,Q)$ is at least
$\sqrt{8\pi\sqrt3}\,p^{-1/4}$ without a shape assumption.
The additive error in this single-component asymptotic is bounded by an
absolute constant for all $n$. A planar construction is within $4\pi$
above the leading term. At every $n\ge10^{20}$ the length already exceeds
$6.5974\sqrt n$. [Theorem 010](proofs/THEOREM_010.md) ·
[Finite thresholds](proofs/THEOREM_013.md) · [Bounded additive error](proofs/THEOREM_016.md).

For any count, the sharp lower bound also follows when the focal values
of a spanning disk satisfy a local clearance test at the filaments that
link it repeatedly. A disk can fail this test even for two turns. For a
component within a fixed additive error of its minimum, rescaling to
length \(2\pi\) gives uniform distance \(O(n^{-1/4})\) from a circle.
[Focal test and its scope](proofs/THEOREM_017.md) ·
[Plateau area and circle approximation](proofs/PLATEAU_PACKING_STABILITY.md).

These individual minima cannot be approached simultaneously in
$T(pQ,Q)$. At every fixed $p$ the total normalized liminf is strictly
above $\sqrt{8\pi\sqrt3}\,p^{-1/4}(1+10^{-14}/p^2)$, including the
full-twist family $p=1$. [Theorem 011](proofs/THEOREM_011.md).

The preceding variable-pitch circular construction has coefficient approximately 10.44450.
It also gives an explicit finite link below 10.5 in the same normalization.
[Theorem 005](proofs/THEOREM_005.md) · [Verification](claims/CLAIM-0005.md).

The earlier constant-speed family has leading coefficient below 10.614.
See [Theorem002](proofs/THEOREM_002.md),
[geometric review](proofs/ADVERSARIAL_REVIEW_002.md), and
[certificate review](proofs/CERTIFICATE_IMPLEMENTATION_REVIEW.md).
The coefficient is an asymptotic constructive upper bound. It is not a finite-M
bound with the same coefficient, a matching lower bound, or an exact optimum.
Publication novelty remains POSSIBLY NOVEL after bounded primary-source audits.
The [local manuscript PDF](publication/build/main.pdf) and its
[validation](publication/VALIDATION.md) are available; no external submission
has occurred. The independently reviewed first block correction selects
c*=sqrt(a/d)≈0.422785 within its specified asymptotic grammar.

Allowing different block sizes improves the first correction by
**13.288% to 13.897%** relative to the best uniform blocks. The limit
is sharp over every ordered partition of a fixed shell count.
[Theorem 009 and finite certificate](claims/CLAIM-0009.md).

[Theorem 004](proofs/THEOREM_004.md) compares two constructions of the same
link. For every sufficiently large integer $M$, choosing $c_*$ gives a
strictly shorter unit-thickness representative of $T(M,M)$ than choosing
$c=1$. The gain in length divided by $[M(M-1)]^{3/4}$ has order $M^{-1/4}$.

The actual maintained Ridgerunner2.3.1 and tsnnls2.5.1 builds passed4/4 and11/11
upstream tests. Two archived trefoil refinements and a pinned author atlas give
numerical controls. The independent geometry engine estimates polygonal Rawdon
thickness and extracts finite contacts; its smooth root search is explicitly
incomplete and is not a certificate.

Reproduce in the project-local scientific environment:

```bash
.venv/bin/python -m pytest -q
.venv/bin/python publication/reproduce.py --full
.venv/bin/python experiments/run_controls.py
.venv/bin/python experiments/run_ridgerunner_controls.py
.venv/bin/python experiments/inspect_recent_link.py
.venv/bin/python experiments/certify_shell_bound.py --N 512 --M 1024
.venv/bin/python experiments/run_shell_family.py --T 1 2 4 8 16 --include-staggered
```

Software build instructions and limitations are in
[ENVIRONMENT_AUDIT.md](ENVIRONMENT_AUDIT.md); pinned Python packages are in
[scripts/software/requirements-scientific.txt](scripts/software/requirements-scientific.txt).
Each runner creates a fresh output or refuses overwrite. Earlier failed and
superseded experiments remain archived; consult the latest review and result
index before using a number. No external publication or paid compute is assumed.
