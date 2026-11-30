# Claim 025 — exact component length from a trillion turns

| Result | Evidence |
|---|---|
| Unrestricted minimum | $I_n=2\pi+P_n$ at every $n\ge10^{12}$. The length of the other filaments is free. [Theorem 025](../proofs/THEOREM_025.md). |
| Every count | $A_{\min}\ge2\sqrt3 n-21L$ and $0\le 2\pi+P_n-I_n<46\pi$. [Weighted curvature bound](../proofs/WEIGHTED_STABLE_CURVATURE.md). |
| Local obstruction | A focal obstruction on an analytic least disk has intrinsic boundary depth in $(1,10\sqrt2)$. [Focal criterion](../proofs/THEOREM_017.md). |
| Verification | [Signed surface count](../proofs/SIGNED_REPAIR_FANS.md) · [Rational certificate](../experiments/certify_weighted_repair.py) · [Independent checks](../tests/test_weighted_repair.py). The geometry is a written proof awaiting external review. |
| First open count | The scalar offset bound can be saturated by a developed curve. A strict analytic competitor at 142 would have a positive cone area excess below $0.48979$. [Offset example](../proofs/SHARPNESS_DEVELOPED_COLLAR.md) · [Flux equality](../proofs/EQUALITY_IN_CONE_FLUX.md). |
| Open | The first unresolved unrestricted count is 142. The sufficient upper threshold need not be the first count from which the law always holds. |
