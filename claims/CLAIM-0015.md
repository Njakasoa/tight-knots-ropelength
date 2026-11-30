# Claim 015 — exact component lengths through 88 linking turns

| Field | Evidence and scope |
| --- | --- |
| Exact statement | $I_n=2\pi+P_n$ for $1\le n\le88$ and $n=90,96$. A planar component attains the minimum even when one other filament carries all turns. [Theorem 015](../proofs/THEOREM_015.md). |
| Knot/link family | Finite spatial links with arbitrary component shapes and pairwise linking numbers. |
| Ropelength convention | The union has reach at least one. The sum $n$ counts absolute linking multiplicity with one component $K$. Only $L(K)$ enters the objective. |
| Geometric proof | The curvature bound gives the exact exclusion distance $\sqrt{3+w^2}-w$ from the far endpoint of a cone generator with angular speed factor $w$. Integrating the resulting decrease in available flux area strengthens the boundary visibility estimate. |
| Numerical evidence | Directed interval arithmetic covers 951 finite radius intervals in total and the entire remaining half-line at each of the 15 tested counts. [Verifier](../experiments/certify_tangent_packing.py) · [Lattice witnesses](../results/tangent_packing_015.json). |
| Proof level | Analytic cone and tube comparison with a directed-rounding certificate. |
| Topology verification | Boundary visibility below $3\pi$ permits the branched-cover selection of Theorem 014. |
| Thickness verification | The endpoint tangent and curvature bound restrict the portion of each generator that can intersect the other tubes. |
| Closest literature | [Cantarella, Kusner and Sullivan, Theorem 11](https://arxiv.org/pdf/math/0103224#page=12). |
| Novelty status | Verified extension of the lab's finite criterion. Publication priority remains open. |
| Previous evidence | Theorem 014 establishes the exact law through 75 and at 79 and 85. The new checks cover the whole interval 76–88 and the additional values 90 and 96. [Theorem 014](../proofs/THEOREM_014.md). |
| Independent checks | Tests verify the local clearance against a unit circle, check the angular estimate, recount lattice sites by Pick's theorem, and replay all radial intervals. [Tests](../tests/test_tangent_packing.py). |
| Scope | For multiplicities with unknown $P_n$, the result identifies the exact minimum with the planar packing optimum. Other link types and simultaneous minimization of all component lengths require separate attainment arguments. |
