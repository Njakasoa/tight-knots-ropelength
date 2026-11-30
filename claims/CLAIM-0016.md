# Claim 016 — uniformly bounded additive error in component length

| Field | Evidence and scope |
| --- | --- |
| Exact statement | There is a uniform count bound $n\le L^2/(8\pi\sqrt3)+912914L$. Writing $\kappa=\sqrt{8\pi\sqrt3}$, it implies $\kappa\sqrt n-\kappa^2(912914)/2\le I_n\le\kappa\sqrt n+4\pi$. [Theorem 016](../proofs/THEOREM_016.md). |
| Knot/link family | A component of any finite link. The upper construction can put every turn on a single other filament. |
| Ropelength convention | The entire link has reach at least one. The length of the measured component is the objective. |
| Proof level | Analytic geometry, topology and explicit rational estimates. |
| Numerical evidence | The checker reproduces the positive gap in the stability contradiction, the interior depth 200, collar width 208 and the final constants. [Arithmetic](../experiments/certify_bounded_packing.py). |
| Topology verification | Cap-to-cap arcs live in the inverse image of the filaments in a parameter cylinder. Path lifting on local sheets distinguishes multiple passes even when the physical disk self-intersects. |
| Thickness verification | The disk and normal cylinder are translated together. Disjoint target tubes control intersection counts and nearest-point projection. Stable curvature estimates control the inverse normal map away from the boundary. |
| Counterexample checks | The proof allows repeated and opposite crossings, sheets overlapping in space, an empty interior region, and nonconvex intrinsic boundary. The analytic approximation step includes nonsmooth positive-reach inputs. |
| Closest sources | [Gulliver–Lesley, Plateau boundary regularity](https://doi.org/10.1007/BF00249089) · [Stable curvature estimates](https://arxiv.org/abs/0902.3572) · [Intrinsic metric disk](https://arxiv.org/abs/1611.05261) · [Planar packing inequality](https://doi.org/10.4153/CMB-1969-096-7). |
| Independent derivation | The collar estimate, continuation up to the end of the normal lift, count of charged arcs and explicit curvature calculation were independently checked. [Curvature proof](../proofs/STABLE_DISK_CURVATURE.md). |
| Novelty status | Improves the lab's logarithmic additive error to a constant independent of multiplicity. External priority and peer review remain open. |
| Open objections | The optimal additive constants and the exact finite law at arbitrary multiplicity remain unknown. The sufficient curvature criterion in the proof requires a suitable spanning disk. |
