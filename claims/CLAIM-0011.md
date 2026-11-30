# CLAIM-0011 — collective linking costs more than the single-component minimum

For each fixed $p\ge1$ the unrestricted normalized leading lower
coefficient of $T(pQ,Q)$ strictly exceeds
$$
 \sqrt{8\pi\sqrt3}\,p^{-1/4}(1+10^{-14}/p^2).
$$
The multiplier provides an explicit asymptotic margin. Compactness enters
the proof, so it supplies no numerical starting $Q$ for the stronger
bound. The actual optimal coefficient remains unknown.
[Theorem and detailed estimates](../proofs/THEOREM_011.md).

A single asymptotically shortest component approaches a round circle
after rescaling to fixed length. If almost all components approached
their individual minimum, their linked circles would place too much
arclength in the same cylinders. For $p=1$ the normals of their
planes enter the estimate. For $p\ge2$ the linking number forces
each approximating circle to approach a fixed one.
[Shape theorem](../proofs/MULTIPLICITY_RIGIDITY.md).

Replay the rational stability and cylinder comparisons with Python.

```sh
python experiments/certify_collective_gap.py
```
