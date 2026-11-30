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
