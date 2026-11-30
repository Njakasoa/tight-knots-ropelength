# Follow-up research after the main laboratory objective

M1, the bounded M2 discovery engine and the reviewed geometric results are
summarized in RESULTS.md. A local publication candidate and reproduction bundle
are in publication/. Publication novelty remains provisional; nothing has been
submitted or communicated externally.

Useful next questions, not conclusions of the present results:

1. Find an explicit threshold above which the optimized blocks win at every
   component count. [Theorem 004](proofs/THEOREM_004.md) proves eventual
   strict improvement at equal count and bounds the cost of deleting components.
2. Optimize nonuniform block schedules and determine whether a true finite-T
   block minimizer has the predicted scale, beyond the fixed-c correction theorem.
3. Extend continuous reach certificates to the variable-pitch grammar; its
   smooth isotopy and three endpoint topology certificates do not certify the
   numerical ropelength values.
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
8. Determine whether the multiplicity bound for a planar component
   extends to arbitrary embeddings of $T(pQ,Q)$ with $p>1$. The general
   flat cone can have nonembedded patches inside the other tubes.
   [Known sufficient conditions](proofs/MULTIPLICITY_CRITERION.md).

The final proof-tool and typeset-output reviews are recorded in the relevant
review files, with immutable result hashes. Earlier failures remain archived.
