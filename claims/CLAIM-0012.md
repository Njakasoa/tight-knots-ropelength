# Claim 012 — a uniform tube radius during three full-twist link refinements

For each of the three captured Ridgerunner executions, interpolate corresponding
vertices linearly between consecutive recorded states. At every time, replace
each polygon corner with a tangent circular fillet of radius $1/2$. The
resulting twelve-component link has reach at least $371/800$. Its closed normal
tubes of radius $23/50$ move continuously and remain embedded and pairwise
disjoint. The certificate covers the initial scaling and 300 accepted descent
steps in each run, with any intermediate correction scaling recorded separately.

| Field | Evidence and scope |
| --- | --- |
| Exact statement | The bound holds throughout all 601 transitions per execution for seeds 1729, 2718 and 3141. [Proof](../proofs/SOLVER_TRAJECTORY_TUBES.md). |
| Knot/link family | The twelve labeled components have type $T(12,12)$ up to the common mirror convention of the input construction. |
| Ropelength convention | Length sums the twelve centerlines. Thickness is the reach of their union in the archived solver coordinates. |
| Proof level | Level 3 computer-certified geometric lower bound, with an analytic smoothing and reach argument and independent internal review. |
| Numerical evidence | [Three exact binary traces](../results/ridgerunner_trajectories), including terminal VECT files and scalar progress logs. A second batch reproduced the full trace hashes. |
| Topology verification | The input satisfies the analytic sampling theorem. Swept-edge separation and oriented corners establish a polygonal isotopy. Continuous corner rounding preserves the link type. [Polygonal proof](../proofs/SOLVER_TRAJECTORY.md). |
| Thickness verification | Radius-$1/2$ fillets bound the curvature. Local tangent cones exclude close doubly critical chords in a neighborhood along each component. Integer projection bounds separate the other carriers throughout each transition. [Verifier](../experiments/certify_trajectory_tubes.py). |
| Counterexample search | The regression suite includes collisions between embedded snapshots, folded corners and failing separation cases. [Polygon tests](../tests/test_solver_trajectory.py) · [Tube tests](../tests/test_trajectory_tubes.py). |
| Closest literature | The reach criterion uses curvature and doubly critical distance for thick links. [Cantarella, Kusner and Sullivan, Lemmas 1–2](https://arxiv.org/pdf/math/0103224#page=3). The lab previously constructed fillets at the [three terminal polygons](../proofs/SMOOTH_ENDPOINTS.md). |
| Independent derivation | The internal reviewer checked control flow, coverage of intermediate times, integer arithmetic and tube-radius margins, and separately reran the three certificates. [Build and capture procedure](../scripts/software/TRAJECTORY_REPLAY.md). |
| Novelty status | VERIFIED RESULT for these three explicit motions. Publication priority for a general certification method remains unassessed. |
| Open objections | The largest attainable common tube radius and the global minimum ropelength remain unknown. Intermediate coordinates were captured on the instrumented replays. The surviving historical data permit direct comparison of the 900 scalar rows and terminal files. |
