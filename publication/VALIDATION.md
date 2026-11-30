# Publication candidate validation

The 30 November 2026 draft presents Theorems 001–007. Section 5 gives proof outlines for the later theorems and links to the full arguments. The table uses the tube-radius convention throughout. Historical independent review of the September manuscript covers Theorems 001–003. [Review record](CONTRIBUTION_REVIEW.md).

| Claim in the paper | Supporting evidence |
| --- | --- |
| Staggered shells have positive thickness and the stated full-twist topology | [Construction](../proofs/THEOREM_002.md) and [independent review](../proofs/ADVERSARIAL_REVIEW_002.md) |
| Uniform block schedules have a first correction with an optimal prefactor | [Asymptotic expansion](../proofs/THEOREM_003_CANDIDATE.md) and [certificate review](../proofs/BOUNDARY_CERTIFICATE_REVIEW.md) |
| The optimized schedule wins at equal component count, eventually | [Proof](../proofs/THEOREM_004.md) and [rational coefficient and deletion checks](../tests/test_equal_count_shells.py) |
| Varying pitch gives a coefficient below 10.44483 and a finite example below 10.5 | [Proof](../proofs/THEOREM_005.md) and [independent moment and finite checks](../tests/test_equal_pitch_finite.py) |
| A stadium limit gives a coefficient below 10.26817 and one fixed ellipse gives a coefficient below 10.26820 | [Proof](../proofs/THEOREM_006.md) and [interval and fixed-ellipse checks](../tests/test_stadium_separation.py) |
| An exact variational characterization places the optimal circular-shell coefficient strictly between 10.346 and 10.411 | [Oblique slices for all embedded winding-(1,1) strands](../proofs/CIRCULAR_OBLIQUE_SLICES.md), [necessity and recovery](../proofs/THEOREM_007.md), [primal and dual computation](../experiments/certify_circular_recovery.py) |
| Every integer component count at least 2 × 10¹⁸ admits a stadium representative below 10.30, and every count at least 2 × 10²⁰ admits one below 10.28 | [Finite proof](../proofs/STADIUM_FINITE.md) and [exact rational verifier](../experiments/certify_stadium_finite.py) |

## Reproduction

From the repository root, use an environment with the dependencies in [requirements-lock.txt](requirements-lock.txt).

```sh
python publication/reproduce.py --check-only
python publication/reproduce.py
python publication/reproduce.py --full
```

The first command verifies the seven pinned JSON inputs and their rational endpoints. Pins use the repository's LF text representation so Git's Windows line-ending conversion preserves verification. The default command additionally runs the equal-count, variable-pitch, and noncircular checks, recomputes the two Theorem 007 circular bounds and finite stadium inequalities, regenerates the original shell certificate, and draws the block-discovery figure. Each run writes fresh command logs and a source-hash manifest. Supply `--output-dir` to choose a new directory.

The November Windows default replay passed all seven stages, including five targeted pytest cases in its variable-pitch and stadium stage. Full mode also calls the entire repository suite, block-boundary integration, the finite block search and three endpoint isotopy replays. Its historical native controls use separately installed plCurve and Ridgerunner checkouts. [September full run](../results/publication_reproduction_20260912T231317912269Z/reproduction.json) · [Typeset artifact and inspection](BUILD_STATUS.md).

## Bibliographic and geometric scope

The radius and pitch conditions of Theorem 007 apply to the specified two circular tori in Hopf placement. The unrestricted leading lower coefficient remains about 6.598. Klotz's November preprint sharpens the finite lower bound while preserving this coefficient. It also proves the cylindrical occupancy estimate and details the additional toroidal clearance assumption. Atkinson, Santangelo and Grason supply the continuous circular winding antecedent. The manuscript gives links to the full finite-tube proofs. Publication priority and external peer review remain open. [Klotz, §§5.2.3 and 5.4](https://arxiv.org/html/2611.14234v1#S5.SS2.SSS3) · [Atkinson et al., §V.B](https://arxiv.org/pdf/1902.06325#page=24).

The T(4,4) control is independent of all coefficient proofs. In the publisher's supplement, summing the closed edges of each of the four 200-vertex components gives total length 38.98762776285629. Doubling this length at the nominal radius 0.5 gives 77.97525552571258. Using the measured polygonal thickness gives 77.9768728808478. The supplied table lists 77.47. The two arXiv versions discuss the optimization and display results graphically. The v2 acknowledgment describes changes to assumptions, transcription and a helical appendix. These records do not identify a coordinate file underlying 77.47. [Supplement provenance and independent plCurve check](../references/SOFTWARE_DATA.md) · [v1, §IV.3](https://arxiv.org/html/2603.02416v1#S4.SS3) · [v2, §VI](https://arxiv.org/html/2603.02416v2#S6).