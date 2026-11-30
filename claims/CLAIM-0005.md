# CLAIM-0005 — Variable pitch improves the leading ropelength bound

For $D(M)=[M(M-1)]^{3/4}$, the torus links $T(M,M)$ satisfy
$\limsup_{M\to\infty}\operatorname{Rop}(T(M,M))/D(M)\le C$.
Here $C=\sqrt{2\pi\sqrt3}/I^{3/2}$, with $I$ the integral of transverse
spacing defined in the proof. Direct interval quadrature gives
$10.44417<C<10.44483$.
The earlier constant-speed construction has $\alpha_2>10.61338$ from the
archived rational lower endpoint. The comparison concerns constructive
upper bounds on the infimum, in the tube-radius convention, across all
integer component counts. [Theorem 005](../proofs/THEOREM_005.md) ·
[Preceding coefficient certificate](../results/certificate_shell_N512M1024_noguard/certificate.json).

## Geometry and verification

- The shell profile maximizes the minimum infinitesimal transverse spacing
  among increasing profiles with one winding on a fixed shell. A common
  profile on each block makes the lifted phase usable along an arbitrary
  short straight chord. Its gradient bound certifies clearance for all
  pairs of strands, including unequal-radius neighbors.
- Curvature and critical-chord estimates give individual self-thickness.
  A core and a strand at distance two make the full link's tube radius
  exactly one, including after deletion with that pair retained.
- Interpolating the profiles to ordinary winding gives an isotopy to the
  doubled full twist. Restricting the surviving strands preserves the
  link type up to a common mirror. A first qualifying shell index transfers
  the leading bound to odd as well as even component counts.
- A separate review rederived all four derivative bounds needed for the
  Simpson error and checked the transfer from the period residual to the
  shell spacing. Run `python experiments/certify_equal_pitch.py`
  to recompute the two-sided coefficient enclosure using `python-flint`.
  [Interval checker](../experiments/certify_equal_pitch.py) ·
  [Archived exact endpoints](../results/equal_pitch_005.json).
- An independent moment estimate gives $C<10.47$ using 4096 radial cells.
  With 250,000 shells, the same estimate certifies the floors of all 499
  occupied blocks and gives normalized length below $21/2$ for a link
  with exactly 313,390,901,004 components. Replay from the lab root with
  `python -m pytest -q tests/test_equal_pitch_finite.py` using
  `python-flint`. [Finite and moment checks](../tests/test_equal_pitch_finite.py)

## Relation to earlier work

The winding law on the representative shell is the splay-free toroidal
field of Atkinson, Santangelo and Grason at one winding. Equation (35)
gives the same period constraint under the change of variables in the proof.
The claim here concerns its use in a discrete construction with certified
positive thickness and an explicit ropelength coefficient.
[Atkinson, Santangelo and Grason (2019), §V.B](https://arxiv.org/pdf/1902.06325#page=24).

Klotz's doubled toroidal bundles and the lab's staggered-shell geometry
are the other antecedents. Klotz's November 2026 paper discusses which
non-overlap estimates apply to cylindrical and toroidal helices in its
construction. The chord estimate here takes place in the embedded torus.
Priority for the resulting coefficient is unassessed. Global ropelength
optimality, the best construction among general varying profiles and the
finite-size correction to $C$ remain open.
[Klotz, original construction](https://arxiv.org/abs/2603.02416) ·
[Klotz, November 2026, §5.2.3](https://arxiv.org/html/2611.14234v1#S5.SS2.SSS3) ·
[Earlier staggered-shell construction](../proofs/THEOREM_002.md).

## Claim record

The finite search also supplies three explicit rounded representatives of
$T(12,12)$ up to mirror. For seeds 1729, 2718 and 3141, rounding the final
polygons gives tube radius at least $0.497$ and total ropelength below
706.901, 720.297 and 751.255, respectively. The proof uses an isotopy from
each endpoint to its fillets. The interval checker covers 162,720 nonlocal
edge pairs and 4,032 local tangent comparisons per seed. These are Level 3
finite witnesses with no publication novelty claim.
[Construction and hypotheses](../proofs/SMOOTH_ENDPOINTS.md) · [Exact endpoints](../results/smooth_endpoints.json).

| Field | Evidence and scope |
| --- | --- |
| Exact statement | The two-sided enclosure for the constructive coefficient $C$ and the all-integer upper bound displayed above. |
| Knot/link family | Variable-pitch circular-shell representatives of $T(M,M)$. |
| Ropelength convention | Total contour length divided by tube radius and $D(M)$. |
| Proof level | Level 4 geometric proof with Level 3 interval enclosures. |
| Numerical evidence | [Arb endpoints](../results/equal_pitch_005.json) bound $C$. The separate moment estimate gives the finite witness quoted above. |
| Topology verification | One-winding profile interpolation and braid restriction under deletion preserve the full twist up to mirror. |
| Thickness verification | Short-chord clearance controls distinct strands. Curvature and critical chords control each strand. |
| Counterexample search | The proof includes unequal neighboring radii, retained contact and odd component counts. The moment estimate tests the tight quadrature independently. |
| Closest literature | Atkinson–Santangelo–Grason supply the winding field and Klotz supplies the doubled-bundle antecedent. See Relation to earlier work. |
| Independent derivation | The separate derivative review and the [moment calculation](../tests/test_equal_pitch_finite.py) check complementary parts of the computation. |
| Novelty status | VERIFIED RESULT for this discrete construction. Priority for the coefficient remains unassessed. |
| Open objections | Optimality over general shell profiles and the finite-size correction to this construction remain open. |
