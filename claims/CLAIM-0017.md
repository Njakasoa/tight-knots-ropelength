# Claim 017 — focal values, disk area and near-minimizing shape

| Field | Evidence and scope |
| --- | --- |
| Exact statement | For an immersed CAT(0) spanning disk the focal cost \(r\) of its repeatedly linking filaments gives \(L\ge4\pi+r(P_n-2\pi)\). The full law holds when \(r=1\). [Theorem 017](../proofs/THEOREM_017.md). |
| Knot/link family | Any finite link for the area and stability estimates. The focal estimate requires the indicated spanning disk. All turns may link one other filament. |
| Ropelength convention | Unit reach of the union, with only the distinguished component's length charged. |
| Proof level | Analytic and topological proofs. Normal continuation uses a compact sublevel, and the area estimate uses intrinsic Voronoi cells and their planar adjacency graph. |
| Numerical evidence | Exact rational bounds give \(37/160<1/4\) for the tangent remainder in the example and more than 12 units of horizontal clearance from the origin. [Replay](../experiments/certify_focal_cylinder.py). |
| Topology verification | The normal preimages meeting the middle slice contribute at most one signed crossing per arc. In the example a single filament crosses the embedded disk twice with equal sign. |
| Thickness verification | A tangent-chord inequality checks every boundary pair in the example. The joining arcs use the separated construction of Theorem 008. |
| Counterexample checks | An isometrically embedded ellipse has focal cost \(1/2\) even though the exact lower bound holds there. [Construction](../proofs/FOCAL_CYLINDER_EXAMPLE.md). |
| Closest sources | [Cantarella–Kusner–Sullivan, multiplicity and flux](https://arxiv.org/abs/math/0103224) · [Lytchak–Wenger, intrinsic disks and majorization](https://arxiv.org/abs/1611.05261). |
| Independent derivation | Separate checks cover the orientation of each arc, the weighted length budget for lifts, the chord bound for the cylinder and the tangent-polygon area comparison. |
| Novelty status | Compared with the lab's Theorem 016, the curvature test only examines a weighted neighborhood of repeatedly linking filaments. The finite-curve area estimate quantifies the limiting circle result of Theorem 011. External assessment of priority remains open. |
| Open objections | A different choice of disk can change the focal cost. No choice giving \(r=1\) has been proved for every possible counterexample. Circle approximation in normalized coordinates allows growing errors in physical length units. [Area and stability proof](../proofs/PLATEAU_PACKING_STABILITY.md). |
