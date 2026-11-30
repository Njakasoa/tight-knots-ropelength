# Claim 013 — finite error in the sharp multiplicity asymptotic

| Field | Evidence and scope |
| --- | --- |
| Exact statement | The component-length infimum at multiplicity \(n\) lies between \(\sqrt{8\pi\sqrt3}\sqrt n-C\log(2+n)\) and \(\sqrt{8\pi\sqrt3}\sqrt n+8\pi\). [Finite inequality and proof](../proofs/THEOREM_013.md). |
| Knot/link family | All finite thick links, including two components with linking number of absolute value \(n\). |
| Ropelength convention | Unit reach for the union. Only the distinguished component's length is minimized. |
| Proof level | Analytic geometric inequality with independently checked mesh, prism and boundary arguments. |
| Numerical evidence | Exact rational bounds yield coefficients 6.57, 6.5974 and 6.59781 at all multiplicities from \(10^{16},10^{20},10^{24}\), respectively. [Checker](../experiments/certify_whitney_packing.py). |
| Topology verification | The oriented exposed edges have winding one about an interior point of the convex domain. Their projected and translated images represent the component in each filament complement. |
| Thickness verification | Reach supplies separation two, unique nearest projection in the open unit tube and the tube-volume bound in [Theorem 010](../proofs/THEOREM_010.md). |
| Counterexample search | The exact mesh replays include point contact, edge contact, an oblique polygon, a thin strip and transitions between square sizes. [Regression tests](../tests/test_whitney_packing.py). |
| Closest literature | Reshetnyak majorization provides the contracting filling. The classical multiplicity bound uses cone area. [Lytchak–Wenger, §3.2](https://arxiv.org/pdf/1611.05261#page=8) · [Cantarella–Kusner–Sullivan, Theorems 10–11](https://arxiv.org/pdf/math/0103224#page=11). |
| Independent derivation | Two derivations used right triangles in a dyadic covering. The outer covering handles all exterior edges by convex projection and degree. The checker independently enumerates incidences on the finest grid. |
| Novelty status | Verified improvement on the lab's \(O(n^{1/4})\) lower error. Priority remains unassessed. |
| Open objections | The optimal additive error and general exact finite packing law remain open. |
