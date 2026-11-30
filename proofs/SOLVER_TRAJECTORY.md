# Embeddedness between successive accepted solver states

A recorded state lists all vertices of twelve oriented, closed, 48-edge
polygons in their solver order. Between two successive states, interpolate
each vertex linearly and join consecutive vertices by straight edges at
each time. This specifies a continuous polygonal motion for a discrete
solver. The checks below apply to that whole motion, including every
intermediate time.

## Identifying the motion

At the pinned Ridgerunner revision, the experiment uses the unconstrained,
steepest-descent mode. The `-a` option applies an initial positive scaling.
During an iteration a thickness correction can scale the link again, before
the accepted descent. The descent moves each vertex by a scalar times its
velocity; trial configurations rejected by the line search are discarded.
The capture therefore records the raw input, the initially scaled input, and
the states immediately before and after the accepted descent in each of the
300 iterations. Consecutive states also capture the scaling corrections.
The original run options, including the absence of Newton correction,
symmetrization and remeshing, matter here. A capture intended to support
other options must also expose the corresponding intervening motions.
[Initial scaling](https://github.com/designbynumbers/ridgerunner/blob/4ee3199e737dcd3580d8bfc5deb031cd53f5f554/src/ridgerunner_main.c#L704-L709) ·
[Correction and accepted step](https://github.com/designbynumbers/ridgerunner/blob/4ee3199e737dcd3580d8bfc5deb031cd53f5f554/src/stepper.c#L319-L359) ·
[Vertex motion](https://github.com/designbynumbers/ridgerunner/blob/4ee3199e737dcd3580d8bfc5deb031cd53f5f554/src/stepper.c#L745-L759).

The capture labels every event with its phase and iteration and records the
binary64 coordinates using C hexadecimal notation. The verifier reconstructs
the ordered hexadecimal stream from the packed array, including the final
step count, and checks its SHA-256 digest against the capture record. It also
checks the source revision, instrumentation patch hash, options, stopping
step, initial input and digest of the compressed array. To replay, run
`python experiments/certify_solver_trajectory.py DIRECTORY` for each capture
directory. [Capture implementation](../experiments/capture_solver_trajectory.py).

## Separating the moving edges

Write `q = floor(x * 2^25)` for a binary64 coordinate `x`. Multiplication
by this power of two is exact in the accepted finite range `|x| < 1024`.
The binary value belongs to `[q,q+1] / 2^25`. The checker uses the larger
box `[q-1,q+2] / 2^25`, which also accommodates the terminal decimal export.
For an integer projection vector `u`, the projection error in grid units
then belongs to a common interval of width `3 * sum(abs(u))`.
Every axis entry has magnitude at most 4096. Grid coordinates have
magnitude at most 2^35, so all dot products, differences of two dot
products, and projected edge increments fit in signed 64-bit arithmetic.

For each time block consider **every** unordered pair of nonadjacent
edges, including edges of different components. Disjoint enclosing
coordinate boxes separate many pairs immediately. For each remaining
pair, try an integer axis. Compute the projected minima and maxima over
both end vertices of each edge and over every state in the block. A
strict gap exceeding the error width certifies disjointness. Every
point on a moving edge is a convex combination of the four end vertices
of that edge at the two ends of the current time interval. Thus a fixed
separating axis works throughout that interval. Blocks that fail the
test are subdivided; an uncertified elementary transition fails the run.
Floating-point proposals only select the integer axes.

At each vertex require a single axis with positive projection on both
the incoming and outgoing oriented edge, throughout the block. Certify
each recorded increment above the same error width. An increment is
linear in time between states, so its projection stays strictly positive.
Both edges have positive length and meet only at their common vertex.
This also accepts straight, consistently oriented corners.

Together the pair and corner checks give an embedding at every time.
Finite polygonal motions of this kind give link isotopies; one can also
subdivide time into sufficiently small intervals, place disjoint vertex
balls and edge tubes for each initial polygon, and use the usual local
ambient isotopy of polygonal arcs in these neighborhoods. The initial
type is obtained independently by running the analytic sampling bound
on the actual first binary frame. This identifies the entire certified
motion with the initial full-twist type, up to the convention for mirror.
The terminal file is verified coordinate by coordinate against plCurve's
16-significant-digit export. Its coordinates differ from the binary frame by
at most one grid unit, checked exactly as rational numbers. The enlarged
enclosure therefore also certifies the short interpolation to the exported
decimal polygon. [plCurve VECT writer](https://github.com/designbynumbers/plcurve/blob/28c1ab74c02baab71ac77cd851e9163875c137a3/src/plCurve.c#L894).
[Sampling theorem](REFINEMENT_TOPOLOGY_CERTIFICATE.md) ·
[Exact integer trajectory checker](../experiments/certify_solver_trajectory.py).

The geometry check proves a topological statement. A lower bound on the
tube radius throughout the motion would require separate estimates. The
original September archives contain only some coordinates and scalar solver
logs. A new full capture certifies the states of that execution; old scalar
observations alone cannot identify every unrecorded coordinate.

## Result for the three refinements

| Seed | Accepted descent steps | Recorded states | Certified transitions | Time blocks |
| --- | ---: | ---: | ---: | ---: |
| [1729](../results/ridgerunner_trajectories/seed1729/capture.json) | 300 | 602 | 601 | 19 |
| [2718](../results/ridgerunner_trajectories/seed2718/capture.json) | 300 | 602 | 601 | 19 |
| [3141](../results/ridgerunner_trajectories/seed3141/capture.json) | 300 | 602 | 601 | 19 |

Each of the 57 time blocks covers 165,024 nonadjacent edge pairs and 576
corners. All 1,803 transitions preserve the type of the input link. All three
terminal exports match the historical VECT files after line-ending
normalization, and the capture comparison reproduces every one of the 900
historically logged progress rows. The complete hexadecimal coordinates were
observed in the instrumented replays. The original archives do not contain
full internal coordinates at every step.

The [moving-tube certificate](SOLVER_TRAJECTORY_TUBES.md) rounds the entire
motion and establishes a common closed tube radius of $23/50$ for all twelve
filaments. It uses direction and separation inequalities beyond the ones
needed to prove polygonal embeddedness.

From the repository root, the following command rechecks the first seed.
Replace `seed1729` by `seed2718` or `seed3141` to replay either other seed.

```sh
python experiments/certify_solver_trajectory.py results/ridgerunner_trajectories/seed1729
```
