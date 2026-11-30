# CLAIM-0007 — Optimal circular-shell cost and finite stadium thresholds

At unit tube radius, divide total length by $D(M)=[M(M-1)]^{3/4}$.
For two Hopf bundles of major radius $2S$ and minor radius at most $S$,
the optimal asymptotic coefficient of embedded $(1,1)$ circular-shell
strands is the minimum of an explicit continuum variational problem.
The coefficient is strictly between **10.346 and 10.411**. Oblique
plane-coordinate slices count the algebraic crossings of a strand even
when it reverses direction. A staggered construction with a variable
angular speed recovers the continuum cost. The bound permits arbitrary
shell populations and independent winding profiles. [Theorem and
recovery proof](../proofs/THEOREM_007.md) · [Flux and oriented
intersection proof](../proofs/CIRCULAR_OBLIQUE_SLICES.md).

For the fixed smooth noncircular construction of Theorem 006 the ratio is
below **10.30** at every integer $M\ge2\cdot10^{18}$ and below **10.28**
at every $M\ge2\cdot10^{20}$. These are sufficient finite component
counts. The leading stadium coefficient remains below 10.26817.
The first component count of strict geometric separation and the optimum
over unrestricted link embeddings remain open. [Finite proof](../proofs/STADIUM_FINITE.md).

Run from the repository root with NumPy and python-flint:

~~~bash
python experiments/certify_circular_recovery.py
python experiments/certify_stadium_finite.py
python -m pytest -q tests/test_circular_recovery.py
~~~

The first command reproduces both numerical sides of the continuum
bound. Its floating-point search produces integer trial weights. The
mass, length and dual comparisons used for certification are all checked
by interval or rational arithmetic. [Certificate archive](../results/circular_007.json)

## Claim record

| Field | Evidence and scope |
| --- | --- |
| Exact statement | The circular coefficient equals the variational minimum and lies in $(10.346,10.411)$. Separate stadium thresholds are stated above. |
| Knot/link family | Embedded winding-$(1,1)$ strands on the specified circular shells in two Hopf bundles. The finite comparison uses stadium representatives of $T(M,M)$. |
| Ropelength convention | Total contour length at unit tube radius divided by $D(M)$. |
| Proof level | Level 4 necessity and recovery proofs with Level 3 primal, dual and finite certificates. |
| Numerical evidence | [Exact endpoints](../results/circular_007.json) and [finite threshold checks](../tests/test_circular_recovery.py). |
| Topology verification | Oriented intersections count algebraic winding, including reversals. The recovery construction gives full twists for the retained counts. |
| Thickness verification | Oblique slices constrain separated strands. The recovery proof supplies uniform short-chord clearance after approximation. |
| Counterexample search | The oblique-slice argument allows angular backtracking. The dual and feasible inequalities bound opposite sides of the variational minimum. |
| Closest literature | Klotz's toroidal bundles and the circular winding field discussed in [Claim 005](CLAIM-0005.md). |
| Independent derivation | The lower-bound implementation [evaluates affine supports](../experiments/certify_circular_obstruction.py). A [separate feasible-witness calculation](../experiments/certify_circular_recovery.py) bounds the other side. The replay tests use those implementations. |
| Novelty status | VERIFIED RESULT for the stated shell class. The bounded literature comparison leaves priority open. |
| Open objections | The exact numerical value of the variational minimum and the best geometry allowing strands to migrate between shells remain open. |
