# Claim 014 — exact component lengths for 77 linking multiplicities

| Field | Evidence and scope |
| --- | --- |
| Exact statement | $I_n=2\pi+P_n$ for every $1\le n\le75$ and for $n=79,85$. For $n=2,3,4,5$ this is $4\pi+2n$. A planar component attains the minimum even when one other filament carries all turns. [Theorem and proof](../proofs/THEOREM_014.md). |
| Knot/link family | All embeddings of finite links, with $n$ the sum of absolute linking numbers of one distinguished component. No planarity or total-curvature assumption. |
| Ropelength convention | The reach of the entire link is at least one. Only the distinguished component is minimized. |
| Proof level | Geometric proof of a sufficient integral inequality, followed by rigorous interval arithmetic where needed. |
| Numerical evidence | 77 triangular-lattice witnesses, 1,718 finite radius intervals altogether and the full infinite tail for each count. [Reproducible witness data](../results/visual_packing_014.json). |
| Topology verification | Boundary density below $3/2$ forces a Plateau disk to miss its boundary in the interior. The longitude criterion and the cyclic branched cover then isolate each repeated passage. |
| Thickness verification | Tangent normal balls bound angular speed. Disjoint unit tubes calibrate an oriented cone. Nearest-point projection separates the selected passages by two. |
| Counterexample search | The certificate checks the entire real radius range, degenerate hulls and distinct lattice sites. Tests independently count sites and verify weighted quadrature moments. [Tests](../tests/test_visual_packing.py). |
| Closest literature | CKS explicitly pose the repeated-puncture problem after Theorem 11. EWW supply the pointwise boundary-density estimate, and Lytchak and Wenger the intrinsic CAT(0) disk. [CKS](https://arxiv.org/pdf/math/0103224#page=12) · [EWW](https://arxiv.org/pdf/math/0405483#page=7) · [Lytchak–Wenger](https://arxiv.org/abs/1611.05261). |
| Independent derivation | Separate derivations checked the reach and visibility bounds, the cyclic-cover argument and the Jensen factorization. Each finite threshold is replayed using directed 100-bit balls and a direct lattice-hull check. [Verifier](../experiments/certify_visual_packing.py). |
| Novelty status | Verified advance over the lab's formerly shape-restricted finite result. No external assessment of priority. |
| Open objections | The first uncovered count is 76. Formula (1) of the proof cannot imply the exact law at all large multiplicities. The sharp total length when both filaments are minimized remains open. |
