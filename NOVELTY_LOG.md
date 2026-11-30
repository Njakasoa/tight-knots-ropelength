# Novelty log

No novel result asserted. Exact circle and Hopf controls will be labeled KNOWN.
Mathematical proof status and publication novelty are independent axes.
Every proposed result must use claims/CLAIM-XXXX.md with all mission fields.

## CLAIM-0001 preliminary search, 2026-09-12

Queried public search for `ropelength shell-specific`, `torus links 11.405`,
`torus links 11.4`, and `toroidal helices inner radius packing`.
No matching coefficient or shell-specific asymptotic construction was found in
these bounded searches. This is weak evidence, not proof of absence.
Closest retrieved older primary article: Olsen/Bohr, Geometry of the toroidal
N-helix: optimal-packing and zero-twist (2012),
https://doi.org/10.1088/1367-2630/14/2/023063 . It must be inspected in the
focused novelty audit before elevating the claim status. Klotz 2026 explicitly
uses common h=2T for its maximum-occupancy asymptotic construction; root's
candidate instead uses the individual h_i=R-r_i. Review still pending.

## Focused preliminary prior-art check, 2026-09-12 UTC

Queries: ropelength shell hexagonal torus; ropelength staggered;
ropelength10.614; Geometry of the toroidal N-helix Olsen Bohr2012.
No matching staggered equal-population block theorem was found in these queries.
This absence is weak evidence only. Primary relevant earlier work is Olsen–Bohr,
*Geometry of the toroidal N-helix: optimal-packing and zero-twist*, NJP14(2012)
023063, https://doi.org/10.1088/1367-2630/14/2/023063 . Its general-N section and
conclusion study toroidal helix contact restrictions, packing volume fractions,
and strain–twist coupling; these ideas precede this lab. Full inspection of its
formulas and the later citing literature remains necessary. Hexagonal packing,
phase staggering, and toroidal helices themselves are not novelty claims.

## Boundary correction: narrower claim after primary-source attack

Theorem003 exact expansion and unique fixed-c correction optimum passed
independent mathematics and interval review (Level5). Its coefficients include
J=∫n'e, with floors/incompleteblocks controlled uniformly. This is VERIFIED
RESULT for mathematics, POSSIBLY NOVEL for publication. The nearest2025 paper
already contains reciprocal-linear balancing and a square-root optimum, so
neither the balance method nor the square-root exponent is a novelty claim.
See references/BOUNDARY_NOVELTY_AUDIT.md and claims/CLAIM-0003.md.

The M2 phase search rediscovershalfphase staggering and the numerical variable-
pitch/refinement/contact experiments are not new-theorem claims. The local
publication candidate states these distinctions and has received internal
adversarial review, not external peer review.

## Linking multiplicity and total length, 30 November 2026

Cantarella, Kusner and Sullivan distinguish packing bounds that count distinct
linked components from bounds that count linking with multiplicity. Klotz gives
a finite packing improvement for `T(Q,Q)` and explicitly identifies two open
steps in that approach: extending the packing estimate to repeated linking and
quantifying the excess from minimizing all component lengths together.
[Cantarella, Kusner and Sullivan, Theorems 10–11](https://arxiv.org/pdf/math/0103224#page=11) ·
[Klotz, introduction and §5.4](https://arxiv.org/html/2611.14234v1).

[Theorem 010](proofs/THEOREM_010.md) identifies the sharp leading constant for
one measured component, even when one other filament accounts for all the
linking. [Theorem 011](proofs/THEOREM_011.md) gives an explicit positive gap
for the normalized total length at each fixed winding parameter. The optimal
finite-multiplicity bound for unrestricted shapes and the exact leading total
length of `T(Q,Q)` remain open. This comparison covers the two cited primary
sources. Publication priority and external peer review remain unassessed.

### Finite repeated linking

CKS ask whether multiple passages by a single filament yield the same
packing obstruction as separated punctures. Their Figure 7 discusses
linking number two and their Figure 5 gives the small planar packing
perimeters. [CKS, Theorem 11 and discussion](https://arxiv.org/pdf/math/0103224#page=12).
The November preprint also distinguishes this problem from packing
distinct neighbors. [Klotz, §5.4](https://arxiv.org/html/2611.14234v1#S5.SS4).

[Theorem 014](proofs/THEOREM_014.md) proves the exact single-component
law for multiplicities through 75 and two additional counts. The
longitudinal flux is inherited from CKS, boundary-density comparison
from Ekholm, White and Wienholtz, and intrinsic majorization from
Lytchak and Wenger. The lab combines these with the angular estimate
at a boundary point and the repeated-passage selection in a branched
cover. [Theorem 013](proofs/THEOREM_013.md) separately improves the
finite error at all multiplicities. These comparisons establish the
scope relative to the cited sources. External review and priority
remain open.

### A uniform error at unrestricted multiplicity

[Theorem 015](proofs/THEOREM_015.md) strengthens the boundary-cone
calculation and certifies additional finite counts.
[Theorem 016](proofs/THEOREM_016.md) uses a different surface in the
count: the normal neighborhood of a stable Plateau disk, considered on
its parameter domain. The tube-flux and intersection ideas have antecedents
in CKS. Stable-disk curvature estimates, normal coordinates and Oler's
inequality are classical. The lab uses control of the inverse normal map
to separate all interior passages and charges a boundary collar to a
linear error in the count. This yields a bounded additive error in length.
The result is an improvement over the lab's Theorem 013. The comparison
establishes no priority claim for the wider literature.
[CKS](https://arxiv.org/pdf/math/0103224#page=12) ·
[Stable curvature estimate](https://arxiv.org/abs/0902.3572) ·
[Folkman–Graham](https://doi.org/10.4153/CMB-1969-096-7).

### Focal obstruction and finite-curve stability

[Theorem 017](proofs/THEOREM_017.md) localizes the normal continuation
of Theorem 016 using the sum of normal height and distance to a repeated
filament. An [isometric cylinder](proofs/FOCAL_CYLINDER_EXAMPLE.md)
shows failure of that test on a particular disk at unit link reach.
The [intrinsic packing estimate](proofs/PLATEAU_PACKING_STABILITY.md)
counts deep points on the Plateau disk itself. Its area controls the
Fourier deficit for individual boundary curves, giving a finite-error
version of the lab's earlier compactness argument. These comparisons
concern the lab's previous results. Independent peer review remains open.

### The exact law in a positive-width slab

The lab's [earlier slab estimate](proofs/NEAR_PLANAR_MULTIPLICITY.md)
flattened the measured component, losing boundary clearance. The
[short-crossing argument](proofs/SHORT_CROSSING_DIAGRAMS.md) retains its
spatial boundary and resolves a diagram into embedded disk pieces.
Reassembling the intrinsic disks keeps full clearance at the original
boundary. Internal chords need only avoid the open unit tubes of the
repeated filaments. This gives equality up to total width $2\sqrt3$,
including knotted components. Optimality of the threshold is open.

The [radial version](proofs/SPHERICAL_SHELL_MULTIPLICITY.md) uses the
classical triangulation of a spatial polygon with a simple spherical
projection to extend the width bound to spherical shells.
[Barequet, Dickerson and Eppstein](https://doi.org/10.1016/S0925-7721(98)00005-4).

[Theorem 019](proofs/THEOREM_019.md) refines the tangent comparison of
Theorem 015. The hyperbolic change of variable gives an analytic lower
bound at every angle. It closes five previously uncovered counts. The
certificate supplies upper bounds on planar packing perimeters, and
the unrestricted equality does not require the lattice witnesses to
minimize those perimeters.

### Eventual equality for arbitrary component shapes

[Theorem 020](proofs/THEOREM_020.md) replaces Theorem 016's bounded
additive error by equality at each integer above an explicit sufficient
threshold. The proof uses the shape stability estimate, a localized count
of passages lost when arcs are replaced by chords, and a planar estimate
for inserting one disk. The finite interval of unresolved counts begins
at 92. This comparison records progress within the lab. Independent
expert review and an assessment of priority remain open.

### A visual-cone collar and the first triangular-lattice gap

[Theorem 021](proofs/THEOREM_021.md) uses the original curve's unit
reach to keep an entire intrinsic collar embedded. The signed area of
the offset after closing its concave corner gives a stronger finite
criterion than the earlier endpoint estimate at 92. The triangular
lattice now certifies all integers through 139 and also 141. The
[convex-patch degree bound](proofs/CONVEX_TUBE_PATCHES.md) counts
separated disks under a separate geometric hypothesis for every degree.

### Closing the gap at 140 with free centers

On a boundary row of the 139-site packing, replace the middle of three
consecutive sites by two centers. This gives a 140-center perimeter below
74.542. A separate rational witness, obtained by optimizing a circular
packing for the hull-perimeter objective, passes an exact integer
verification. Together with the lattice cases these prove the component
law for all counts through 141. [Local construction](proofs/EDGE_INSERTION_CENTERS.md) · [Rational witness and source data](proofs/FREE_CENTER_COLLAR_WITNESSES.md).

### An effective tail from \(10^{25}\) turns

The first eventual proof gave a sufficient threshold of \(10^{200}\).
Counting arcs with a translated prism and selecting their crossings on
the original spanning graph recovers full boundary clearance. A common
bound per unit of length saved on repairs at every scale, together with
a perimeter estimate for inserting many disks, gives equality from
\(10^{25}\) onward. [Theorem 022](proofs/THEOREM_022.md).

### Signed boundary flux and reattachment of chord caps

Counting signed intersections in the boundary collar of a Plateau disk
reduces the coefficient of $L$ in the area loss to 40. The possible
length saving over the planar minimum is now less than $84\pi$ at every
count. Restoring the original arcs over small-deviation chords removes
them from the passage-loss estimate. The resulting sufficient threshold
for exactness is $10^{14}$. [Theorem 023](proofs/THEOREM_023.md).

### Packing degree in nonconvex patches and the 142-site lattice optimum

A short cut with endpoints on the tube boundary has a bounded change of
meridional angle. Cancelling internal cuts gives an inequality for any
set of cells. It proves disk packing at every degree in nonconvex disk
unions without triple overlap and in a class specified by measured cut
lengths. Independently, sharp bounds on the lengths of the six corner
cuts give the exact 142-site triangular-lattice perimeter $44+18\sqrt3$
and a spatial saving below $0.04095$ at that count.
[Cut proof](proofs/THEOREM_024.md) · [Single-lattice optimum](proofs/TRIANGULAR_WITNESS_142.md).

### Weighted curvature estimate and signed intersections on repaired arcs

A quadratic radial test in the stability inequality and the classical
Ricci identity for a minimal immersion give the explicit intrinsic bound
$d|A|\le20$. Applying it in the lab's collar estimate reduces the area
loss coefficient from 40 to 21. Using the signed normal-disk form on the
interpolating surfaces of the boundary repair reduces the sufficient
threshold for unrestricted equality from $10^{14}$ to $10^{12}$.
[Ricci identity](https://arxiv.org/abs/1206.1620) · [Derivation of the constant](proofs/WEIGHTED_STABLE_CURVATURE.md) · [Theorem 025](proofs/THEOREM_025.md).

### Signed degree of nearby passages on the visual cone

The difference between the area of a two-disk union and half its
perimeter bounds the meridional flux lost when two core preimages are
close. An area estimate for a short loop winding twice limits the signed
degree of each isolated class. Closing the cone's apex fan gives a
shorter intrinsic boundary for the planar majorization. Coupling the
deficit inside the tubes with the area unavailable outside them settles
every count from 142 through 144 and also 146. The calibration, comparison geometry, and
planar packing inequalities have published antecedents. Publication
priority and external review remain open. [Theorem 026](proofs/THEOREM_026.md)
· [Claim record and primary sources](claims/CLAIM-0026.md).
