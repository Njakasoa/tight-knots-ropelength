# Claim 020 — exact component length for every sufficiently large integer

| Field | Evidence and scope |
| --- | --- |
| Exact statement | $I_n=2\pi+P_n$ at every integer $n\ge10^{200}$. The spatial minimum is attained. [Theorem 020](../proofs/THEOREM_020.md). |
| Knot/link family | Arbitrary finite links. All turns may come from one other filament. |
| Ropelength convention | The union has reach at least one. Only the measured component length is minimized. |
| Proof level | Geometric proof using the lab's [area and circle stability estimate](../proofs/PLATEAU_PACKING_STABILITY.md). |
| Numerical evidence | [Exact rational arithmetic](../experiments/certify_eventual_packing.py) checks the margins at the threshold. |
| Topology verification | The chain after adding the removed-arc fans has the original boundary. Prism passage counts retain repeated turns on the same filament. [Passage argument](../proofs/LOCALIZED_PASSAGE_COUNT.md). |
| Thickness verification | Unit reach gives the tangent Lipschitz estimate on the original curve and unique projection onto a filament at distance strictly less than one. The replacement only needs a slope bound. [Straightening](../proofs/STRAIGHTENING_NEAR_CIRCLES.md). |
| Counterexample checks | The proof includes bad chords that touch a filament, arcs of either orientation and paths in the complete cone that might leave the spanning disk. The packing comparison allows every missing disk to be inserted separately. |
| Closest sources | [Cantarella, Kusner and Sullivan on ropelength and linking](https://arxiv.org/abs/math/0103224) · [Lytchak and Wenger on majorization and curvature bounds](https://arxiv.org/abs/1611.05261). |
| Arithmetic verification | [Tests of the finite budget and the uniform tail](../tests/test_eventual_packing.py). The geometric lemmas are proved in the linked notes. |
| Novelty status | The lab previously knew the leading term with a bounded additive error and a finite set of unrestricted equalities. External priority and independent peer review remain open. |
| Open questions | Determine the law at the remaining intermediate counts, beginning with 92, and lower the sufficient threshold. |
