# CLAIM-0004 — Uniform-block comparison at equal component count

For every sufficiently large integer $M$, the choice $c_*=\sqrt{a/d}$
produces a shorter unit-thickness representative of the torus link $T(M,M)$
than $c=1$ at the same $M$. The comparison includes odd counts. The
normalization uses total length and tube radius. After division by
$[M(M-1)]^{3/4}$ the difference (baseline minus optimized) is

$$
(\sqrt{3}\,q_0)^{1/4}\alpha_2(\sqrt d-\sqrt a)^2\,M^{-1/4}
+O(M^{-1/2}).
$$

The analytic proof gives the sign directly. It also gives a constructive
upper bound on the infimum for the link type. The full twists restrict to
full twists after deletion. Keeping a core and a first-shell component in
the same bundle fixes their distance at two and the tube radius at one.
[Theorem and proof](../proofs/THEOREM_004.md)

## Verification

An independent mathematical review checked the count at the first qualifying
shell index, the uniform deletion cost, the surviving contact and the change
of asymptotic variable. A separate exact-arithmetic implementation checked
the following enclosures for length divided by $[M(M-1)]^{3/4}$. Each example
keeps both cores and fills shells from the inside. The full constructions
have 468 components at $T=9$ for $c_*$ and 450 at $T=10$ for $c=1$.

| Retained components | Optimized blocks | Original blocks |
| ---: | ---: | ---: |
| 375 | $(12.91,13.19)$ | $(13.25,13.56)$ |
| 376 | $(12.90,13.18)$ | $(13.23,13.55)$ |

The checker encloses the shell populations and lengths using rational
arithmetic. It also exhibits a drop from 3210 to 3156 components between
successive indices for $c=2/5$, and checks that the first qualifying index
is selected. Transferring the reviewed integral enclosures gives
$5.712<K(c_*)<5.744$ and $7.947<K(1)<8.023$ for the coefficients in
Theorem 004. Replay from the repository root with
`python tests/test_equal_count_shells.py`.
[Checker](../tests/test_equal_count_shells.py) ·
[Integral certificate review](../proofs/BOUNDARY_CERTIFICATE_REVIEW.md)

## Scope and related work

This is a verified consequence of the lab's staggered-shell construction
and first-correction expansion. The comparison is between explicit
uniform-block schedules at equal count. A later proof gives a sufficient
threshold, and Claim 009 determines the best first correction among ordered
partitions in the same construction. The matching lower bound on the
unrestricted ropelength infimum remains open.
[Effective threshold](../proofs/EFFECTIVE_EQUAL_COUNT.md) · [Nonuniform schedules](CLAIM-0009.md) ·
[Prior shell constructions and related work](../references/FOCUSED_NOVELTY_AUDIT.md) ·
[Preceding expansion](../proofs/THEOREM_003_CANDIDATE.md)

## Claim record

| Field | Evidence and scope |
| --- | --- |
| Exact statement | The positive $M^{-1/4}$ difference displayed above, for all sufficiently large integer $M$. |
| Knot/link family | Two uniform-block constructions of $T(M,M)$. |
| Ropelength convention | Total contour length at unit tube radius, divided by $[M(M-1)]^{3/4}$. |
| Proof level | Level 4 analytic comparison, with exact independent finite checks in the Verification section. |
| Numerical evidence | Odd and even retained counts 375 and 376 are enclosed separately above. |
| Topology verification | Deleting strands restricts the full-twist braid to a full twist on the survivors. |
| Thickness verification | The retained core contact gives radius at most one. Clearance and curvature give radius at least one. |
| Counterexample search | The drop in population at successive indices falsifies a monotone-count shortcut. First qualifying indices handle this case. |
| Closest literature | The [boundary audit](../references/BOUNDARY_NOVELTY_AUDIT.md) compares the balancing argument with the Klotz–Thompson construction. |
| Independent derivation | The independent review and separate rational calculation are described under Verification. |
| Novelty status | VERIFIED RESULT within the stated construction. Publication priority remains unassessed. |
| Open objections | The [effective comparison](../proofs/EFFECTIVE_EQUAL_COUNT.md) gives a sufficient $M\ge10^{40}$. The least such threshold remains open. |
