# Claim 026 — exact component length at 142, 143, 144 and 146 turns

| Item | Result and evidence |
|---|---|
| Exact statement | $I_n=2\pi+P_n$ at $n=142,143,144,146$. For $n\ge142$ the alternative to the planar value is at least $4\pi+2\sqrt{\pi(\pi(n+5/4)+1/16)}$. The possible saving at 145 is below $0.0150$. [Theorem 026](../proofs/THEOREM_026.md). |
| Family and normalization | Any measured component of a finite link of reach at least one. The other components have free length, and repeated turns may all come from one filament. |
| Topology and thickness | Signed local meridional degrees sum to the linking count by excision. Unit reach keeps the zero-centered disks in their original tube sheet. The added intrinsic cone cap preserves their required pairwise and boundary distances. |
| Proof and numerical evidence | Written geometric proof. The certificates check feasible hulls, the excluded distance intervals and the final inequalities using directed arithmetic. [142 and uniform bound](../experiments/certify_passage_clusters.py) · [144-site witness](../experiments/certify_144_clusters.py). |
| Counterexample and independent checks | The [two-circle example](../proofs/SHARPNESS_DEVELOPED_COLLAR.md) attains the earlier scalar bound. The chord-endpoint exclusion gives positive unused area there and persists under deformation. [Geometric argument](../proofs/SHORT_GENERATOR_STABILITY.md) · [Short-generator check](../experiments/certify_short_generators.py). The signed-winding estimate also applies to loops that reverse their angular direction. |
| Closest literature | The tube-flux calibration is due to Cantarella, Kusner and Sullivan. The disk majorization and planar packing inequalities used here are classical. [On the minimum ropelength of knots and links](https://arxiv.org/abs/math/0103224) · [Folkman and Graham](https://doi.org/10.4153/CMB-1969-096-7). |
| Novelty and open questions | Publication priority and external review remain open. The unrestricted law for all multiplicities and the exact numerical planar perimeters at 142–144 remain separate problems. |
