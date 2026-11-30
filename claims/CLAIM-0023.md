# Claim 023 — an area bound at every count and exactness above \(10^{14}\)

| Field | Evidence and scope |
| --- | --- |
| Geometric statement | A component of length $L$ and total absolute linking count $n$ in a unit-reach link has least spanning-disk area at least $2\sqrt3 n-40L$. [Signed collar](../proofs/SIGNED_PLATEAU_COLLAR.md). |
| Exact minimum | $I_n=2\pi+P_n$ for $n\ge10^{14}$. At every positive count $0\le2\pi+P_n-I_n<84\pi$. [Theorem 023](../proofs/THEOREM_023.md). |
| Loss and recovery | Small-deviation chords admit reattachment at full boundary clearance. Larger chords pay both lost passages and planar insertion. [Cap proof](../proofs/RESTORED_CHORD_PASSAGES.md) · [Scale estimates](../proofs/SIGNED_DYADIC_SCALES.md). |
| Verification | [Rational checks](../experiments/certify_signed_collar_packing.py) · [Independent Arb comparisons](../tests/test_signed_collar_packing.py). The geometry is a written proof pending external mathematical review. |
| Remaining scope | The unrestricted universal law is open starting at 142. The threshold is sufficient. Other component lengths are free. |
