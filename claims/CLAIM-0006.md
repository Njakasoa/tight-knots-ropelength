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
shape of a whole bundle. An explicit first finite count, a lower bound
of this size for unrestricted embeddings, and optimality among noncircular
cross-sections remain open. Publication priority is unassessed.
[Preceding result](../proofs/THEOREM_005.md) ·
[Classical planar packing theorem](https://arxiv.org/abs/1009.4322).
