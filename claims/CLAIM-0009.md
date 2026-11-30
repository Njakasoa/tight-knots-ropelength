# CLAIM-0009 — optimal block sizes at fixed shell count

For $T$ shells, let $F_T^{\min}$ be the smallest length divided by
$[M(M-1)]^{3/4}$ over the $2^{T-1}$ ordered partitions in the
constant-speed staggered construction. Each partition uses its own
component count $M$. The minimum satisfies

$$
F_T^{\min}=\alpha_2\left(1+\frac{\mathcal C_*}{\sqrt T}
              +o(T^{-1/2})\right).
$$

The lower bound treats all partitions, including those with unbounded
block-size ratios. Clipping and rounding the optimal continuous profile
gives the matching upper bound. The improvement is in the correction
to $\alpha_2$ for this construction. [Proof](../proofs/NONUNIFORM_BLOCKS.md).

On every interior radial interval, minimizing partitions converge in
mean to the predicted block-size profile after division by $\sqrt T$.
At a prescribed component count $M$, allowing arbitrary deletions at fixed
radii that retain a touching pair gives the optimal relative correction
$(\sqrt3 q_0)^{1/4}\mathcal C_* M^{-1/4}$.
[Equal-count proof](../proofs/NONUNIFORM_EQUAL_COUNT.md).

The interval certificate gives $0.31537<\mathcal C_*<0.31698$, compared
with $(0.36554,0.36628)$ for the best uniform-block correction. At
$T=12$ the unique minimizing ordered partition is $(1,1,1,1,1,1,1,2,3)$.
This separate finite calculation resolves every population floor with
Arb, bounds quadrature error, and compares the winning upper endpoint
with all 2,047 rival lower endpoints. [Archived rational endpoints](../results/nonuniform_009.json).

Replay both calculations from the repository root with python-flint.

```sh
python experiments/certify_nonuniform_correction.py
```

## Claim record

| Field | Evidence and scope |
| --- | --- |
| Exact statement | The fixed-shell optimum and the prescribed-count correction are stated above. |
| Knot/link family | Ordered block schedules in the constant-speed staggered full-twist construction. |
| Ropelength convention | Total contour length at unit tube radius divided by $[M(M-1)]^{3/4}$. Here $M$ depends on the partition until the prescribed-count comparison. |
| Proof level | Level 4 asymptotic proof with Level 3 interval and exhaustive finite comparisons. |
| Numerical evidence | [Archived intervals](../results/nonuniform_009.json) compare all 2,048 ordered partitions at $T=12$. |
| Topology verification | Partition choice preserves the winding and the full-twist construction. At fixed $M$, the proof accounts for deletion. |
| Thickness verification | Shell gaps and staggering retain the clearance proved in [Theorem 002](../proofs/THEOREM_002.md). The equal-count optimization retains a contact pair. |
| Counterexample search | The lower bound includes partitions with unbounded ratios of block sizes and controls the ends where the optimal limiting profile is singular. |
| Closest literature | Klotz–Thompson's reciprocal-linear balance and the preceding uniform schedule, discussed in the [boundary audit](../references/BOUNDARY_NOVELTY_AUDIT.md). |
| Independent derivation | The [internal reread](../publication/CONTRIBUTION_REVIEW.md) covers both proofs. The exhaustive [finite solver](../experiments/certify_block_partitions.py) compares the partitions directly. |
| Novelty status | VERIFIED RESULT within the ordered shell construction. Publication priority remains open. |
| Open objections | The first and last block sizes of general finite minimizing schedules remain open. |
