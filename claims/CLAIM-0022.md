# Claim 022 — an effective large-count threshold

| Field | Evidence and scope |
| --- | --- |
| Statement | For all integers $n\ge10^{25}$, the minimum length of a single component of a link of reach at least one and total absolute linking number $n$ is $2\pi+P_n$. [Theorem 022](../proofs/THEOREM_022.md). |
| Repair | The root-mean-square tangent error controls the first Fourier frame. Bisecting arclength intervals bounds both fan area and lost passages by the length saved. [Frame estimate](../proofs/CIRCLE_FRAME_ENERGY.md) · [Repair](../proofs/DYADIC_CIRCLE_REPAIR.md). |
| Passage selection | Opposite-cap arcs of a translated prism cross the original graph with the full two-unit separation and boundary distance. [Proof](../proofs/ORIGINAL_GRAPH_PASSAGES.md). |
| Packing estimate | A center hull of perimeter $p\ge10^{10}$ can receive $k$ more centers at a cost of at most $26k/p+34/\sqrt p$. [Row construction](../proofs/PACKING_ROW_INSERTION.md). |
| Verification | [Rational comparisons](../experiments/certify_dyadic_packing.py) · [Independent checks](../tests/test_dyadic_packing.py). External mathematical review remains open. |
| Scope | $P_n$ is the planar enclosure optimum. Its numerical evaluation and minimization of the total length of all filaments are separate problems. The sufficient threshold need not be the least one. |
