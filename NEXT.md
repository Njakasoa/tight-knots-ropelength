# Follow-up research after the main laboratory objective

M1, the bounded M2 discovery engine and the reviewed geometric results are
summarized in RESULTS.md. A local publication candidate and reproduction bundle
are in publication/. The reviewed milestones are available on the
repository's master branch. Journal submission and expert assessment
of priority and authorship remain open.

Useful next questions, not conclusions of the present results:

1. Lower the sufficient threshold $10^{40}$ for optimized uniform blocks
   to beat the original at every equal component count. The least such
   threshold is unknown. [Effective comparison](proofs/EFFECTIVE_EQUAL_COUNT.md).
2. Determine the sizes of the first and last blocks of actual finite
   minimizing partitions. The [interior convergence theorem](proofs/NONUNIFORM_BLOCKS.md)
   identifies their bulk profile, and the [equal-count theorem](proofs/NONUNIFORM_EQUAL_COUNT.md)
   determines the sharp first correction after deletions.
3. Determine the largest common radius supported by smoothings of the three
   refinement paths. [The full-trajectory certificate](proofs/SOLVER_TRAJECTORY_TUBES.md)
   gives reach at least $371/800$ and closed tubes of radius $23/50$. The
   [endpoint certificate](proofs/SMOOTH_ENDPOINTS.md) gives radius 0.497
   for the three rounded terminal polygons.
4. Resolve what changes when strands may migrate between shells or when
   the meridional shape itself is optimized. [Theorem 007](proofs/THEOREM_007.md)
   determines the circular variational problem including angular reversals.
   The [finite stadium bound](proofs/STADIUM_FINITE.md) begins at
   $2\cdot10^{18}$ components for the 10.30 threshold. The unrestricted
   asymptotic lower bound near 6.598 leaves a gap to the stadium upper
   bound. The first count of strict dominance remains unknown.
5. Identify the coordinates or convention underlying the published T44
   table entry 77.47. The supplied samples force a lower bound above
   77.9742 even for a smooth curve interpolating them in order.
   [Sample certificate](experiments/certify_t44_samples.py).
6. Expand the source-labelled small atlas with complete type/contact/symmetry
   and smooth-upper certificates; current blank fields are deliberate unknowns.
7. Have a human domain expert assess contribution and authorship before any
   external publication or contact. Such external action needs user authorization.
8. The completion criterion for this research is to establish the exact
   law \(I_n=2\pi+P_n\) for every positive integer. Determine whether the
   lower inequality $L\ge2\pi+P_n$ holds
   for the remaining multiplicities of arbitrary components with repeated linking.
   [Theorem 015](proofs/THEOREM_015.md) proves equality of the unrestricted
   minimum to the planar value for every count through 88 and also 90 and 96.
   [Theorem 019](proofs/THEOREM_019.md) adds 89, 91, 94, 95 and 102.
   [Theorem 020](proofs/THEOREM_020.md) proves the unrestricted law for
   every $n\ge10^{200}$. [Theorem 021](proofs/THEOREM_021.md) proves
   the law through 141 using a [boundary insertion at 140](proofs/EDGE_INSERTION_CENTERS.md).
   [Theorem 022](proofs/THEOREM_022.md) reduces the upper endpoint of
   the unresolved interval to $10^{25}$ by charging passage losses to the
   length saved and inserting the lost centers in rows.
   [Theorem 023](proofs/THEOREM_023.md) lowers the upper endpoint to $10^{14}$
   with signed collar flux and reattachment of the small-deviation chords.
   [Theorem 025](proofs/THEOREM_025.md) lowers it to $10^{12}$ by
   localizing the possible focal obstruction and counting signed intersections
   on the ruled surfaces used to repair the boundary.
   [Theorem 026](proofs/THEOREM_026.md) settles 142 through 144 and 146 by counting
   signed passages on a capped cone disk and bounding the uncovered area.
   [Theorem 027](proofs/THEOREM_027.md) settles 145 and 148 by controlling
   the losses of overlapping passage disks and the angular excess of the cap.
   [Theorem 028](proofs/THEOREM_028.md) adds 147 and 151 by measuring the
   Fourier variation on the two sides of a common point. The first
   uncovered counts are 149 and 150. The [exact single-lattice minima](proofs/TRIANGULAR_WITNESSES_149_150.md)
   exceed the new test at both counts. At 150 the rational free-center
   improvement leaves a gap below $0.07666$. Extending the count to larger excess area requires
   stronger control of interacting clusters, uncovered rays, or the
   planar comparison perimeter. For counts from 326 onward, Oler's
   inequality excludes all witnesses for the original collar test
   $p\le2\pi\sqrt{n+1}$ on the center-hull perimeter.
   [Theorem 029](proofs/THEOREM_029.md) subsequently lowers the large-count
   endpoint to $2^{36}=68,719,476,736$ using interval Fourier root means,
   mixed subdivisions, and signed chord repairs.
   The remaining counts are 149, 150, and the integers from 152 to
   $2^{36}-1$. [Arithmetic certificate](experiments/certify_multiscale_rows.py).
   [Theorem 030](proofs/THEOREM_030.md) shows that a strict competitor
   would require a nonconvex patch of absolute charge at least two and
   minimum width greater than two in every planar majorizer. In a full
   unit neighborhood of a planar curve of reach greater than one, the
   required disks fit along the curve. [Strip examples](experiments/certify_strip_patch.py).
   The same majorizer must have inradius greater than 9.0447 at 149
   and greater than 9.0877 at 150. [Inradius test](proofs/THEOREM_030.md#an-inradius-test-without-a-strip-assumption).
   The new angular collar overcomes the [former 92-site obstruction](proofs/TRIANGULAR_WITNESS_92.md).
   The [convex patch result](proofs/CONVEX_TUBE_PATCHES.md) reduces a
   further route to disk placement in nonconvex patches of higher charge.
   [Theorem 024](proofs/THEOREM_024.md) handles patches cut into cells
   whose exterior arcs and internal seams meet explicit angular budgets,
   including disk unions without triple overlap. For general patches,
   an interior junction of three cells need not map to the target circle.
   In a fixed polygonal projection the alternative diagram route is equivalent
   to finding a safe maximal independent set of the crossing-interlacement
   graph. [Diagram test](proofs/GAUSS_SAFE_RESOLUTIONS.md).
   At 142 the single-lattice optimum misses the collar budget by about
   $0.04094634$. [Width-by-width proof](proofs/TRIANGULAR_WITNESS_142.md).
   A fixed developed boundary saturates the scalar collar inequalities
   across all offset widths. Improving this budget requires additional
   information about the spatial link or its tube flux, as used in Theorem 026.
   [Sharpness example](proofs/SHARPNESS_DEVELOPED_COLLAR.md).
   For a strictly shorter analytic component at 142, the limiting cone
   area left over after subtracting the signed tube flux would have
   to lie strictly between zero and $0.48979$ at every apex with
   $V\ge3\pi$. Equality at zero forces a planar component.
   [Rigidity and the remaining area interval](proofs/EQUALITY_IN_CONE_FLUX.md).
   Global embeddedness would be too strong even for an unknot. Hass,
   Lagarias and Thurston construct smooth unknots whose every embedded
   spanning disk has area greater than $L^2/(4\pi)$. Rescaling to unit
   reach preserves this ratio. A contracting image of a convex disk of
   perimeter $L$ has area at most $L^2/(4\pi)$, so local control near
   the linked tubes is essential for that approach.
   [Area bounds for embedded spanning disks, Theorem 1.3](https://arxiv.org/abs/math/0306313).
   From 424 on, even the exact angular
   minimum for the current cone multiplier cannot certify the law against
   any planar hull, including an optimal one. Theorem 019 proves this
   limitation analytically.
   The leading coefficient
   is settled by [Theorem 010](proofs/THEOREM_010.md). [Theorem 013](proofs/THEOREM_013.md)
   reduces the additive error to $O(\log(2+n))$ for arbitrary shapes.
   [Theorem 016](proofs/THEOREM_016.md) now bounds that error by an absolute
   constant. Its normal-map argument proves the finite law if a spanning
   CAT(0) disk has all principal curvatures of magnitude at most one.
   [Theorem 017](proofs/THEOREM_017.md) now confines a possible failure
   to a focal value near a filament linking at least twice. On an analytic
   least-area disk its base point must be at intrinsic boundary distance
   in \((1,10\sqrt2)\) by the [weighted curvature estimate](proofs/WEIGHTED_STABLE_CURVATURE.md).
   Controlling this region or replacing the disk remains
   open. The finite law also holds for components of total curvature
   at most $4\pi$ and in [one-bridge position](proofs/BRIDGE_MULTIPLICITY.md),
   and for any component in a slab of total width at most $2\sqrt3$.
   A possible shorter component must be wider in every direction.
   For polygons, every generic diagram and every complete splitting of it
   must use a chord meeting the open unit tube of a repeated filament.
   [Short crossing chords and exact slab law](proofs/SHORT_CROSSING_DIAGRAMS.md).
   Its radial version shows that the component must also have radial
   spread greater than $2\sqrt3$ about every center.
   [Spherical shells](proofs/SPHERICAL_SHELL_MULTIPLICITY.md).
   Bounded additive length excess permits both minimum widths to diverge,
   even with a simple projection. Thus circle stability alone does not
   supply a thin shell. [Explicit family](proofs/NEAR_MINIMIZERS_OUTSIDE_SHELLS.md).
   The general flat cone can have nonembedded
   patches inside the other tubes. [Curvature criterion](proofs/LOW_CURVATURE_MULTIPLICITY.md) ·
   [Slab bound](proofs/NEAR_PLANAR_MULTIPLICITY.md) ·
   [Tube-patch criteria](proofs/MULTIPLICITY_CRITERION.md).

The final proof-tool and typeset-output reviews are recorded in the relevant
review files, with immutable result hashes. Earlier failures remain archived.
