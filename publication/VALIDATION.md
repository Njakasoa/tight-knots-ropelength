# Publication candidate validation

The 30 November 2026 source draft presents Theorems 001–011, the rounded
positive-radius endpoint certificate, and the effective equal-count
comparison. The table uses the tube-radius convention throughout. Historical
independent review of the September manuscript covers Theorems 001–003; the
later claims retain their narrower construction and hypothesis boundaries.
[Review record](CONTRIBUTION_REVIEW.md).

| Claim in the paper | Supporting evidence |
| --- | --- |
| Staggered shells have positive thickness and the stated full-twist topology | [Construction](../proofs/THEOREM_002.md) and [independent review](../proofs/ADVERSARIAL_REVIEW_002.md) |
| Uniform block schedules have a first correction with an optimal prefactor | [Asymptotic expansion](../proofs/THEOREM_003_CANDIDATE.md) and [certificate review](../proofs/BOUNDARY_CERTIFICATE_REVIEW.md) |
| The optimized schedule wins at equal component count, eventually | [Proof](../proofs/THEOREM_004.md) and [rational coefficient and deletion checks](../tests/test_equal_count_shells.py) |
| Varying pitch gives a coefficient below 10.44483 and a finite example below 10.5 | [Proof](../proofs/THEOREM_005.md) and [independent moment and finite checks](../tests/test_equal_pitch_finite.py) |
| A stadium limit gives a coefficient below 10.26817 and one fixed ellipse gives a coefficient below 10.26820 | [Proof](../proofs/THEOREM_006.md) and [interval and fixed-ellipse checks](../tests/test_stadium_separation.py) |
| An underfilled stadium recovery profile gives a certified limiting coefficient below 10.26463 | [Recovery proof](../proofs/STADIUM_RECOVERY.md), [certificate](../results/stadium_recovery.json), and [checker](../experiments/certify_stadium_recovery.py) |
| An exact variational characterization places the optimal circular-shell coefficient strictly between 10.346 and 10.411 | [Oblique slices for all embedded winding-(1,1) strands](../proofs/CIRCULAR_OBLIQUE_SLICES.md), [necessity and recovery](../proofs/THEOREM_007.md), [primal and dual computation](../experiments/certify_circular_recovery.py) |
| Every integer component count at least 2 × 10¹⁸ admits a stadium representative below 10.30, and every count at least 2 × 10²⁰ admits one below 10.28 | [Finite proof](../proofs/STADIUM_FINITE.md) and [exact rational verifier](../experiments/certify_stadium_finite.py) |
| A planar component obeys the sharp multiplicity law (L(K)\ge2\pi+P_n), with the stated one-filament equality case; the law also extends under bounded total curvature and bridge position | [Planar and one-filament proof](../proofs/THEOREM_008.md), [bounded-curvature extension](../proofs/LOW_CURVATURE_MULTIPLICITY.md), and [bridge proof](../proofs/BRIDGE_MULTIPLICITY.md) |
| A component in an arbitrary self-crossing shadow slab satisfies (L(K)\ge sP_n+2\pi(c-s)) for (c=\sqrt{4-h^2}), (s=\min(1,c/\sqrt2)) | [Shadow-slab proof](../proofs/NEAR_PLANAR_MULTIPLICITY.md) |
| The sharp first correction over all ordered staggered block partitions is \(\mathcal C_*\), with the equal-count rescaling and the stated endpoint behavior | [All-partition proof](../proofs/NONUNIFORM_BLOCKS.md) and [equal-count proof](../proofs/NONUNIFORM_EQUAL_COUNT.md) |
| The interval correction certificate encloses \(\mathcal C_*\) in (0.31537, 0.31698), and the (T=12) partition winner is certified | [Arb certificate](../results/nonuniform_009.json), [checker](../experiments/certify_nonuniform_correction.py) |
| The three archived variable-pitch endpoints admit explicit (C^{1,1}) fillet representatives with radius at least (497/1000) | [Rounded endpoint proof](../proofs/SMOOTH_ENDPOINTS.md), [certificate](../results/smooth_endpoints.json), and [checker](../experiments/certify_smooth_endpoints.py) |
| Each of three 300-step refinements admits twelve disjoint closed tubes of radius $23/50$ along the entire rounded motion | [Proof of the $371/800$ reach bound](../proofs/SOLVER_TRAJECTORY_TUBES.md), [binary trajectories and logs](../results/ridgerunner_trajectories), and [checker](../experiments/certify_trajectory_tubes.py) |
| The two fixed uniform schedules have a fully explicit equal-count comparison for every (M\ge10^{40}) | [Effective proof](../proofs/EFFECTIVE_EQUAL_COUNT.md) and [rational checker](../experiments/certify_equal_count_threshold.py) |
| Arbitrary unit-reach embeddings satisfy the sharp asymptotic multiplicity constant and the corresponding unrestricted (T(pQ,Q)) liminf | [Unrestricted multiplicity proof](../proofs/THEOREM_010.md) and [rational threshold checker](../experiments/certify_multiplicity.py) |
| The total unrestricted (T(pQ,Q)) liminf has a strict gap above the individual-component constant, with no finite threshold claimed | [Circle-rigidity and angle-volume proof](../proofs/THEOREM_011.md) and [rigidity details](../proofs/MULTIPLICITY_RIGIDITY.md) |

## Reproduction

The complete Linux replay ran all 21 stages against the [reviewed source](https://github.com/Njakasoa/tight-knots-ropelength/commit/ab7259cf85c5e245cbb7565f0c2e5cce3b54766f) in a clean checkout. All 88 tests passed, including the native plCurve controls. The three trajectory certificates each covered 601 transitions. The stadium certificate matched the archive exactly, and all three rounded-endpoint bounds matched. The run used Python 3.12.3, python-flint 0.9.0, NumPy 2.5.3, SciPy 1.18.1 and pytest 9.1.1. One SciPy warning came from the numerical discovery regression. The recorded hashes cover 35 sources or inputs and all 32 generated outputs. [Full trace, logs and results](../results/publication_replay_trajectory_20261130/reproduction.json).

From the repository root, use an environment with the dependencies in [requirements-lock.txt](requirements-lock.txt).

```sh
.venv/Scripts/python.exe publication/reproduce.py --check-only
.venv/Scripts/python.exe publication/reproduce.py --output-dir <fresh-temporary-directory>
.venv/Scripts/python.exe publication/reproduce.py --full --output-dir <fresh-temporary-directory>
```

The first command verifies the eleven pinned JSON inputs and their rational
endpoints. Pins use the repository's LF text representation so Git's Windows
line-ending conversion preserves verification. The default command runs the
original seven stages, then the nonuniform correction and finite-partition
certificate, the effective equal-count ledger, the explicit two-pass bridge
check, the unrestricted multiplicity thresholds, the underfilled stadium
recovery, the collective strict-gap arithmetic, and the rounded-endpoint checker. The latter receives an output path
inside the fresh replay directory, preserving the archived certificate.
Each new run records its UTC start, Git commit and dirty flag when available,
Python and machine details, elapsed time and code returned by each command.
The manifest identifies the checked inputs through the pinned-input file,
hashes the replay sources before the commands start, and hashes the logs and
generated artifacts in the replay directory as raw bytes. The full-mode
boundary and block-search outputs are written into that directory as well.
Supply `--output-dir` to choose a new directory.

The Windows replay for the [preceding manuscript revision](https://github.com/Njakasoa/tight-knots-ropelength/commit/88e96921e20eaacbf6aa3aa21f31ad2aecfcef09) used
`.venv/Scripts/python.exe` and passed all fourteen default stages (return code
zero for each), including the rational Theorem 010 thresholds and the
underfilled stadium witness. Its replay directory was temporary and is not represented as
a delivery artifact. Full mode also calls the entire repository suite,
block-boundary integration, the finite block search, the three endpoint
isotopy replays, and independent checks of the polygonal paths and moving
closed tubes for all three captured refinements. The tube radius $23/50$
applies from the initial, unscaled state to the terminal export.
[Proof and certificate](../claims/CLAIM-0012.md). The historical native controls use separately installed
plCurve and Ridgerunner checkouts. [September full run](../results/publication_reproduction_20260912T231317912269Z/reproduction.json) · [Typeset artifact and inspection](BUILD_STATUS.md).

## Bibliographic and geometric scope

The radius and pitch conditions of Theorem 007 apply to the specified two circular tori in Hopf placement. Theorem 010 now supplies the unrestricted asymptotic lower coefficient \(\sqrt{8\pi\sqrt3}\), about 6.598, and the corresponding \(T(pQ,Q)\) liminf; it does not supply the exact finite \(2\pi+P_n\) law for arbitrary nonplanar components. Klotz's November preprint sharpens the finite lower bound and details an additional toroidal clearance assumption. Atkinson, Santangelo and Grason supply the continuous circular winding antecedent. The manuscript gives links to the full finite-tube proofs. Publication priority and external peer review remain open. [Klotz, §§5.2.3 and 5.4](https://arxiv.org/html/2611.14234v1#S5.SS2.SSS3) · [Atkinson et al., §V.B](https://arxiv.org/pdf/1902.06325#page=24).

The T(4,4) control is independent of all coefficient proofs. In the publisher's supplement, summing the closed edges of each of the four 200-vertex components gives total length 38.98762776285629. Doubling this length at the nominal radius 0.5 gives 77.97525552571258. Using the measured polygonal thickness gives 77.9768728808478. The supplied table lists 77.47. The two arXiv versions discuss the optimization and display results graphically. The v2 acknowledgment describes changes to assumptions, transcription and a helical appendix. These records do not identify a coordinate file underlying 77.47. [Supplement provenance and independent plCurve check](../references/SOFTWARE_DATA.md) · [v1, §IV.3](https://arxiv.org/html/2603.02416v1#S4.SS3) · [v2, §VI](https://arxiv.org/html/2603.02416v2#S6).

## Finite component-packing supplement

The [supplementary manuscript](build/component-packing.pdf) adds Theorems
013–016 to the November research draft. Its four checks run from the
repository root with the existing Python environment (including python-flint).

~~~sh
python experiments/certify_whitney_packing.py
python experiments/certify_visual_packing.py
python experiments/certify_tangent_packing.py
python experiments/certify_bounded_packing.py
python -m pytest -q tests/test_whitney_packing.py tests/test_visual_packing.py tests/test_tangent_packing.py tests/test_bounded_packing.py
tectonic -X compile --only-cached --untrusted --outdir publication/build publication/component-packing.tex
~~~

The radius certificate covers every real radius from four to infinity
at each certified multiplicity. The original 21-stage archive
documents the earlier main manuscript. [Supplement source](component-packing.tex) ·
[Initial witnesses](../results/visual_packing_014.json) · [Tangent-clearance witnesses](../results/tangent_packing_015.json).

The full Linux suite for the revised supplement passed all **98 tests**
in 103.74 seconds, with one SciPy optimizer warning. The two new
checkers also passed on Windows. The 76-site regression compares a
strict upper bound for the older radius budget against a lower bound
for the witness perimeter. [Stable-disk arithmetic](../experiments/certify_bounded_packing.py) ·
[Finite-range regression checks](../tests/test_tangent_packing.py).
The full Windows run during the Theorem 013 check encountered six
failures in older tests involving native executables, path or hash
conventions, and the missing SymPy installation. The Linux replay used
the lab's plCurve, Ridgerunner and scientific Python dependencies.
Tectonic compiled the revised six-page supplement, and all pages were
rendered with Poppler and inspected for legibility.
