# CLAIM-0008 — Linking multiplicity at a planar component

If the whole link has unit tube radius and $K$ is planar, its length
is at least $2\pi+P_n$, where $n$ is the sum of the absolute linking
numbers with $K$ and $P_n$ is the least perimeter enclosing $n$ disjoint
unit-disk interiors. The bound is the exact infimum for $K$ even with
a single other filament of linking number $n$ and unrestricted length.
For $n=2$ an explicit pair attains $L(K)=4\pi+4$. [Proof, sharpness and
centerline formulas](../proofs/THEOREM_008.md).

For certain nonplanar components, criteria on a spanning disk also allow
the punctures to be counted with multiplicity. An unknotted boundary
with a spanning disk whose interior avoids it gives intrinsic separation
via a cyclic branched cover. A separate test uses primitive relative
classes inside tubes. Planar development is required for the perimeter
comparison. Whether a qualifying flat disk exists for every component
of arbitrary $T(pQ,Q)$ embeddings with $p>1$ remains open.
[Precise tube-patch hypotheses](../proofs/MULTIPLICITY_CRITERION.md).

The proof is analytic. Run the following to check the explicit two-pass
construction's matching and rational derivative bounds.

~~~bash
python experiments/certify_planar_double.py
~~~
