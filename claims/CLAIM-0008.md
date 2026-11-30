# CLAIM-0008 — Linking multiplicity at a planar component

If the whole link has unit tube radius and $K$ is planar, its length
is at least $2\pi+P_n$, where $n$ is the sum of the absolute linking
numbers with $K$ and $P_n$ is the least perimeter enclosing $n$ disjoint
unit-disk interiors. The bound is attained for every $n$ even with
a single other filament of linking number $n$ and unrestricted length.
For $n=2$ an explicit pair attains $L(K)=4\pi+4$. [Proof, sharpness and
centerline formulas](../proofs/THEOREM_008.md).

The same sharp lower bound holds for nonplanar $K$ with total curvature
at most $4\pi$. Its Plateau disk is embedded and intrinsically CAT(0),
so a convex planar domain of the same perimeter majorizes the disk.
[Proof and hypotheses](../proofs/LOW_CURVATURE_MULTIPLICITY.md).

The full bound also holds if a linear height is strictly monotone on
both arcs of $K$ between its extrema. This includes injective convex
projections with arbitrarily large total curvature.
[Bridge argument](../proofs/BRIDGE_MULTIPLICITY.md).

If $K$ stays within height $h\le\sqrt2$ of a plane, even when its
projection crosses itself, the loss in the component bound is at most
$2\pi(2-\sqrt{4-h^2})$, independent of the linking multiplicity.
[Slab estimate for all $h<2$](../proofs/NEAR_PLANAR_MULTIPLICITY.md).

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
