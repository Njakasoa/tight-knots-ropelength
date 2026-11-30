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
