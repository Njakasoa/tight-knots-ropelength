# CLAIM-0010 — sharp leading cost for repeated linking

For unit tube radius and total absolute linking multiplicity $n$ of a
single component, the minimum attainable length to leading order is
$\sqrt{8\pi\sqrt3}\,\sqrt n$. This optimizes over arbitrary embedded
links. A planar component and one other filament give a matching upper
construction. For $T(pQ,Q)$ the resulting lower coefficient is
$\sqrt{8\pi\sqrt3}\,p^{-1/4}$ at fixed $p$ as $Q$ grows.
[Theorem 010, explicit finite inequality and proof](../proofs/THEOREM_010.md).

The proof counts signed crossings of triangular faces, including repeated
crossings by one physical strand. Points representing passages through the
interior of a face form a planar disk packing. The total error from its
edges, the spanning annulus and the other faces is $O(L^{3/2})$ for
component length $L$. The exact finite-length law in Theorem 008 still
requires geometric hypotheses.

| Multiplicity | Rigorous component length |
| --- | --- |
| $n\ge10^{16}$ | $L>6.5\sqrt n$ |
| $n\ge10^{20}$ | $L>6.58\sqrt n$ |
| $n\ge10^{24}$ | $L>6.596\sqrt n$ |

To get these bounds take $m=\lceil n^{1/4}\rceil$ in (1). If
$L\le k\sqrt n$ and $x=n^{1/4}$, the right-hand side divided by $n$
is at most
$$
 \frac{k^2}{8\pi\sqrt3}
 +\frac{3k^2+56k/3}{x}
 +\frac{98k}{3x^2}+\frac{43}{x^3}+\frac{43}{x^4}.
$$
This decreases in $x$. The rational checker proves it is below one at
each indicated threshold using alternating bounds in Machin's formula
for $\pi$. It also checks the constants used in the proof. The geometric
argument is analytic. Run from the repository root:

```sh
python experiments/certify_multiplicity.py
```

## Claim record

| Field | Evidence and scope |
| --- | --- |
| Exact statement | $I_n/\sqrt n\to\sqrt{8\pi\sqrt3}$ even with a single other filament carrying all turns. The finite thresholds are listed above. |
| Knot/link family | One distinguished component in a finite link of arbitrary shape. The corollary applies to $T(pQ,Q)$ at fixed $p$. |
| Ropelength convention | Whole-link reach at least one. $I_n$ is the infimum of the distinguished component's length at total absolute linking multiplicity $n$. |
| Proof level | Level 4 analytic theorem with an exact arithmetic check of its finite consequences. |
| Numerical evidence | [Threshold calculation](../experiments/certify_multiplicity.py) verifies the displayed constants using rational inequalities. |
| Topology verification | Algebraic intersection with the spanning chain equals linking number, with signed crossings counted per other component. |
| Thickness verification | Reach controls the volume of normal disks and gives unique nearest-point projection inside the open unit neighborhood. |
| Counterexample search | The prism argument treats multiple crossings on the same physical strand, opposite signs, overlapping faces and wall errors. |
| Closest literature | Cantarella–Kusner–Sullivan and Klotz's November preprint, compared in the [novelty log](../NOVELTY_LOG.md). |
| Independent derivation | The [internal reread](../publication/CONTRIBUTION_REVIEW.md) covers the geometric proof. The separate planar construction in [Theorem 008](../proofs/THEOREM_008.md) gives the matching upper bound. |
| Novelty status | VERIFIED RESULT for the leading coefficient. The literature comparison leaves publication priority open. |
| Open objections | The exact finite law $L\ge2\pi+P_n$ remains open in unrestricted geometry. |
