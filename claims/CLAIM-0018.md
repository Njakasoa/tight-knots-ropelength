# Claim 018 — exact component length at every multiplicity in a slab

| Field | Evidence and scope |
| --- | --- |
| Exact statement | If the measured component fits in a closed slab of total width at most $2\sqrt3$, then $L\ge 2\pi+P_n$ for every $n$. A planar component attains the minimum within this class. [Theorem 018](../proofs/SHORT_CROSSING_DIAGRAMS.md). |
| Knot/link family | Any knot type satisfying the slab hypothesis. Other components may leave the slab or carry repeated turns. The projection may have transverse crossings. |
| Ropelength convention | Unit reach of the whole link, minimizing one component's length. Width is the distance between the two bounding planes. |
| Proof level | Geometric and topological. The polygonal version also applies with arbitrarily tall crossings if the chords used in one resolution avoid the open unit tubes of the repeatedly linking filaments. |
| Numerical evidence | A trefoil of width three has crossing-chord clearance at least $\sqrt7/2$ from other components of a unit-reach link. [Rational certificate](../experiments/certify_short_crossings.py). |
| Topology verification | Repeated crossing splits preserve the oriented boundary chain. Each terminal polygon bounds an embedded disk whose cover distinguishes the turns on a single filament. |
| Thickness verification | The variance identity gives squared seam clearance at least $d^2-h^2/4$ at endpoint clearance $d$ and chord length $h$. An independent tangent-chord argument checks the entire trefoil. [Example](../proofs/SLAB_TREFOIL.md). |
| Counterexample checks | Only self-crossings within a remaining loop require another cut. Different sheets may cross in space. The proof permits nonsmooth polygonal cuts, singleton filaments on a seam, and equality at the limiting slab width. |
| Closest sources | [Cantarella–Kusner–Sullivan on repeated punctures](https://arxiv.org/abs/math/0103224) · [Lytchak–Wenger on majorization](https://arxiv.org/abs/1611.05261) · [Previous slab estimate](../proofs/NEAR_PLANAR_MULTIPLICITY.md). |
| Independent derivation | The split order, leaf triangulations, geodesic gluing and nearest-point homotopy are justified in the proof. The trefoil certificate checks its finite arithmetic. |
| Novelty status | Gives full equality throughout a positive-width slab where the lab's previous projection estimate permitted a loss. Priority and external peer review remain open. |
| Open objections | No argument puts every possible shorter component in such a slab or supplies a resolution with clear chords in every thicker configuration. The optimal threshold for a width-only theorem is unknown. |
