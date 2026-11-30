# Claim 019 — further unrestricted packing equalities

| Field | Evidence and scope |
| --- | --- |
| Exact statement | The unrestricted single-component infimum equals $2\pi+P_n$ for $n=89,91,94,95,102$. In conjunction with earlier results it holds for every positive integer through 91. [Theorem 019](../proofs/THEOREM_019.md). |
| Knot/link family | Any finite link, arbitrary measured component and any division of the turns among the other filaments. |
| Ropelength convention | Unit tube radius of the union. The measured component's length alone is minimized. |
| Proof level | Analytic pointwise and visibility inequalities with directed interval arithmetic over a continuum of radii. |
| Numerical evidence | Integer lattice hulls, outward-rounded upper perimeters and adaptive radius comparisons. [Certificate](../experiments/certify_sharp_tangent.py). |
| Topology verification | Theorem 014 gives separated points on a Plateau disk if the visibility bound excludes an interior sheet at every boundary point. The planar recovery in Theorem 008 attains the exact class minimum. |
| Thickness verification | The endpoint tangent-clearance estimate of Theorem 015 and its unit-reach smoothing argument apply to all centerlines in the statement. |
| Counterexample checks | The hyperbolic estimate covers both angular signs, angles outside the tangent correction region and the unbounded interval of maximum radii. The search does not assume a lattice optimum. |
| Closest sources | [Ekholm–White–Wienholtz on boundary visibility](https://arxiv.org/abs/math/0405483) · [Cantarella–Kusner–Sullivan](https://arxiv.org/abs/math/0103224). |
| Independent derivation | The analytic kernel and the lattice counts were checked separately from the integrated program. [Regression checks](../tests/test_sharp_tangent.py). |
| Novelty status | Improves the lab's certified finite range and closes its previous first uncovered count. No external priority determination has been made. |
| Open objections | The first remaining unrestricted count is 92. From 424 onward the cone criterion with its present flux multiplier provably fails against every possible packing hull. [Directed cutoff check](../tests/test_sharp_tangent.py). |
