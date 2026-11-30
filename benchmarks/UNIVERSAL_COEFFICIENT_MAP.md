# Universal versus family-specific coefficient map

Convention: thickness is tube radius; link length is the sum of component
lengths. Write `c` for crossing number and `κ = sqrt(8πsqrt(3)) ≈ 6.59781666`.
This bounded source audit makes no best-in-all-literature or priority claim.

| Scope | Current information | What follows here |
|---|---|---|
| Universal crossing lower coefficient | The classical Buck–Simon baseline is `(4π/11)^(3/4) ≈ 1.105`. Klotz's November preprint reports `2.0996`, with the qualifications below. | This project does not improve the universal coefficient in `Rop ≥ A c^(3/4)`. |
| One component, arbitrary embedding and linking multiplicity `n` | [Theorem 010](../proofs/THEOREM_010.md) proves `I_n/sqrt(n) → κ`, where only that component's length is minimized. | Sharp even with one other filament carrying all turns; its length is free. This is not sharpness for total link length. |
| `T(pQ,Q)`, each fixed integer `p ≥ 1` | [Theorem 011](../proofs/THEOREM_011.md) proves total-length liminf strictly above `κ p^(-1/4)(1 + 10^(-14)/p²)`, normalized by `[pQ(Q−1)]^(3/4)`. | Unrestricted embeddings of this topological family; an explicit asymptotic margin, with no explicit finite-`Q` threshold. |
| Full-twist upper construction `T(M,M)` | [Underfilled stadium recovery](../proofs/STADIUM_RECOVERY.md) gives an all-integer limsup at most `C_uf < 10.26463`. | Stronger than the full-capacity stadium `<10.26817` and circular-shell `<10.614` witnesses; none is asserted to be globally optimal. |
| Hypothetical best universal lower coefficient for all links | A coefficient required to hold for every link must also hold along the full-twist family. | It is at most `C_uf < 10.26463`; this does not establish the best obstruction among all known families. |
| Knots-only coefficients and special classes | A multi-component family does not constrain a knots-only constant. Stronger bounds for alternating or other classes retain their own hypotheses. | No knots-only obstruction or universal upper construction follows from the stadium family. |

For full-twist links the current interval is

```text
κ(1 + 10^(-14)) < liminf Rop(T(M,M))/[M(M−1)]^(3/4)
                 ≤ limsup Rop(T(M,M))/[M(M−1)]^(3/4)
                 ≤ C_uf < 10.26463.
```

This neither proves existence of the limit nor identifies its value.
The exact finite law `L(K) ≥ 2π + P_n` remains open for arbitrary nonplanar
components; [Theorem 008](../proofs/THEOREM_008.md) and its extensions retain
their geometric hypotheses. Theorem 010's finite inequality is different.
The older finite stadium thresholds `<10.30` at `M ≥ 2·10^18` and `<10.28`
at `M ≥ 2·10^20` remain valid; they are not thresholds for `10.26463`.
[Finite stadium certificate](../proofs/STADIUM_FINITE.md).

## Status of the reported universal coefficient 2.0996

Checked against [Klotz, arXiv:2611.14234v1](https://arxiv.org/abs/2611.14234v1),
submitted 10 November 2026, on 30 November 2026. The introduction claims a
knots-and-links improvement, but §2 explicitly formulates its derivation for
a smooth knot. Sections 2.9–2.10 report `Rop(K) ≥ 2.0996 c(K)^(3/4)` using
the rounded numerical energy coefficient `4.674`. They distinguish this from
the uncertified optimized value yielding approximately `2.0998146`, identify
interval certification of the global numerical maximum as remaining work,
and qualify the derivation by its separation and tube-packing inputs.
Accordingly, `2.0996` is recorded here as a reported, qualified preprint
improvement, not an independently certified replacement for the classical
universal baseline or an audited extension to all links.
[Primary-source status discussion, §§2.9–2.10](https://arxiv.org/html/2611.14234v1#S2.SS10).

The preprint also improves finite `T(Q,Q)` packing bounds and separates its
cylindrical occupancy result from clearance after toroidal bending.
[Primary-source scope, §§5.2.3 and 5.4](https://arxiv.org/html/2611.14234v1#S5.SS2.SSS3).
These are distinct from this repository's Theorems 010–011 and stadium
recovery. Earlier bounded audits remain in
[CLASSICAL_FRONTIER](../references/CLASSICAL_FRONTIER.md) and
[RECENT_TORUS_AUDIT](../references/RECENT_TORUS_AUDIT.md).
