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
uniform-block schedules at equal count. An effective threshold, a matching
lower bound on the ropelength infimum and the optimal nonuniform schedule
remain open. Publication priority is unassessed for this extension.
[Prior shell constructions and related work](../references/FOCUSED_NOVELTY_AUDIT.md) ·
[Preceding expansion](../proofs/THEOREM_003_CANDIDATE.md)
