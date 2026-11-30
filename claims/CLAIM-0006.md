# CLAIM-0006 — A strict asymptotic separation between shell geometries

For full twists $T(M,M)$, use total centerline length divided by tube
radius and by $D(M)=[M(M-1)]^{3/4}$. Both halves of the result concern
this same normalization.

| Family or quantity | Certified conclusion |
| --- | --- |
| Ropelength infimum, through all integer $M$ | Normalized limsup at most $C_{\rm st}<10.26817$ |
| One fixed smooth noncircular cross-section | Constructive normalized limsup below $10.26820$ |
| Regular circular shells in the geometry of Theorem 005 | Normalized liminf above $10.31$ for every admissible family |

The last row fixes major radius $2S$ and minor radii at most $S$. Strands
are degree-one meridional graphs on circular shells. In each bundle their
longitude derivatives approach one continuous field locally uniformly
in the radial interior. Radial positions, phase offsets, populations and
the two limiting fields may be chosen independently subject to clearance.
[Full hypotheses and lower-bound proof](../proofs/CIRCULAR_SHELL_OBSTRUCTION.md).

## Proof and replay

The upper construction packs normal offsets of a thin filled ellipse,
with one winding profile per block. A bound on straight chords gives
clearance within each bundle. A separate global two-angle estimate
separates the bundles. Deforming the filled ellipse into an inscribed disk
gives an isotopy to the standard doubled full twist. Retaining a core and
a strand at distance two guarantees tube radius one after deletion.
The smoothing estimate gives an explicit horizontal semiaxis $10^{-8}$
at vertical semiaxis $3/10$. [Geometric proof](../proofs/THEOREM_006.md).

The upper certificate checks every angle box covering the two cylindrical
sheets and encloses the winding period over every radial cell. The lower
certificate combines disk packing on meridional slices with affine lower
bounds on strand length. The interval checks validate trial parameters;
the final maximization over mass scales uses rational arithmetic.
Independent mathematical review covered both proofs, both numerical
schemes and the fixed-smoothing estimate.

Run these commands from the lab root with NumPy and `python-flint`.

```bash
python experiments/certify_stadium.py
python experiments/certify_circular_obstruction.py
python -m pytest -q tests/test_stadium_separation.py
```

The combined archive contains the two geometry bounds, the sheet-clearance
bound and the defining integral enclosure with rational endpoints.
[Certificates](../results/stadium_006.json).

## Scope

The construction uses the doubled-bundle and variable-pitch antecedents
documented in Theorem 005. The new comparison concerns the meridional
shape of a whole bundle. Later [finite upper bounds](../proofs/STADIUM_FINITE.md)
give sufficient counts for the 10.30 and 10.28 targets. The first count of
strict separation from competing finite constructions, a matching unrestricted
lower bound and the best noncircular cross-section remain open.
[Preceding result](../proofs/THEOREM_005.md) ·
[Classical planar packing theorem](https://arxiv.org/abs/1009.4322).

## Claim record

The underfilled stadium construction subsequently lowered the all-integer
asymptotic upper bound to **10.26463** at the same $h=3/10$ and $a=849/1000$.
An angular speed that varies around each shell uses the extra transverse
clearance. The proof covers smoothing, reach and deletion to the prescribed
number of strands. A $2048$ by $512$ interval computation certifies the
feasible profile. The internal reread covers this recovery argument.
[Geometric proof](../proofs/STADIUM_RECOVERY.md) · [Certificate](../results/stadium_recovery.json) · [Review](../publication/CONTRIBUTION_REVIEW.md).

| Field | Evidence and scope |
| --- | --- |
| Exact statement | The three inequalities in the opening table separate regular circular shells from an explicit noncircular construction. |
| Knot/link family | Full-twist links $T(M,M)$, with the geometric restrictions in the circular lower bound. |
| Ropelength convention | Total contour length at unit tube radius divided by $D(M)$. |
| Proof level | Level 4 upper and lower arguments, with Level 3 numerical certificates. |
| Numerical evidence | [Arb endpoints](../results/stadium_006.json) enclose the sheet separation and the saturated stadium coefficient. |
| Topology verification | Deforming the cross-section to a disk preserves the doubled full twist. |
| Thickness verification | Short chords, interbundle separation and the retained core contact establish the required tube radius. |
| Counterexample search | The [separation checks](../tests/test_stadium_separation.py) test sheet distance, the dual interpolation direction and the fixed-ellipse perturbation. |
| Closest literature | Klotz's doubled bundles, the Atkinson–Santangelo–Grason winding field and classical disk packing. See the [geometric proof](../proofs/THEOREM_006.md). |
| Independent derivation | The independent review described above covered both geometry arguments and both numerical schemes. The tests replay the archived inequalities. |
| Novelty status | VERIFIED RESULT in the specified geometry. The prior-art comparisons leave publication priority open. |
| Open objections | The optimal noncircular section and first finite count beating the circular class remain open. |
