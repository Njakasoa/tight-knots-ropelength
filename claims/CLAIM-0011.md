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

## Claim record

| Field | Evidence and scope |
| --- | --- |
| Exact statement | The strict asymptotic inequality displayed above holds for each fixed integer $p\ge1$. |
| Knot/link family | Unrestricted representatives of torus links $T(pQ,Q)$. |
| Ropelength convention | Total contour length divided by tube radius and $[pQ(Q-1)]^{3/4}$. |
| Proof level | Level 4 rigidity and volume proof with exact rational checks of the strict margins. |
| Numerical evidence | The [rational checker](../experiments/certify_collective_gap.py) bounds the required and available volume factors for $p=1$ by $>1.031$ and $<1.017$, respectively. |
| Topology verification | Absolute pairwise linking is $p$. Disjoint circles link at most once, producing a separate obstruction when $p\ge2$. |
| Thickness verification | After common rescaling, disjoint normal tubes occupy volumes proportional to the lengths of the selected subarcs. |
| Counterexample search | The proof handles nearly parallel circle planes for $p=1$ and near-intersections of circles for $p\ge2$. Both cases allow arbitrary embedded representatives. |
| Closest literature | Klotz identifies simultaneous component minimization as a gap in the earlier packing bound. See the [primary-source comparison](../NOVELTY_LOG.md). |
| Independent derivation | The [internal reread](../publication/CONTRIBUTION_REVIEW.md) assessed the rigidity argument and its scope. The arithmetic verifier checks the inequalities used for contradiction. |
| Novelty status | VERIFIED RESULT for total length at fixed $p$. Publication priority remains open. |
| Open objections | An effective starting count $Q$, the sharp collective margin and the exact optimal total-length coefficient remain open. |
