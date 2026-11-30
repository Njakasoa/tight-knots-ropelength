# Theorem 022 — the exact component law from \(10^{25}\) turns onward

For a component of a finite Euclidean link of reach at least one, let $n$ be its total absolute linking number with the other components. Let $I_n$ be the infimum of its length and $P_n$ the least convex perimeter enclosing $n$ unit disks with disjoint interiors. Then

$$
                      I_n=2\pi+P_n \qquad(n\ge10^{25}).
$$

The [planar construction](THEOREM_008.md) attains the value with a single other filament carrying all $n$ turns. The threshold in [Theorem 020](THEOREM_020.md) was $10^{200}$. The argument below combines a repair on nested arclength intervals, a passage count with exact boundary clearance, and a single estimate for adding a whole row of disks. The [finite collar witnesses](THEOREM_021.md) independently prove the law through 141. The first unresolved count is 142.

## What a shorter component would imply

Write $T_n=2\pi+P_n$. As in Theorem 020, a strict inequality $I_n<T_n$ produces a real-analytic unit-reach competitor with $L<T_n$. Smoothing and restoring the reach by dilation preserve linking and converge in length. With $\kappa^2=8\pi\sqrt3$, [Theorem 016](THEOREM_016.md) gives

$$
 \kappa\sqrt n-\tfrac12\kappa^2\cdot912914\le L<T_n
                    \le\kappa\sqrt n+4\pi .
$$

Hence $5\sqrt n<L<8\sqrt n$ throughout this range. The [Plateau deficit](PLATEAU_PACKING_STABILITY.md) is at most $(8\pi+4\pi Q)/L$ for $Q=2\sqrt3\cdot912912$, since $1-\kappa^2 n/L^2\le2(L-\kappa\sqrt n)_+/L$. For the resulting comparison circle of radius $R=L/(2\pi)$, the [Fourier frame estimate](CIRCLE_FRAME_ENERGY.md) gives uniform position error below $0.007R$ and tangent energy $E=\int|T-\tau|^2<2.5\cdot10^8$.

If the horizontal azimuth of the curve has strictly positive derivative everywhere, its degree-one projection is simple and [Theorem 018](SHORT_CROSSING_DIAGRAMS.md) gives $L\ge T_n$. Otherwise use the [dyadic chord repair](DYADIC_CIRCLE_REPAIR.md). Its repaired graph spans a disk in a complete CAT(0) cone and is globally $1/2$-Lipschitz over its horizontal footprint, with an extension to the whole plane. Write $S=L-L'$ for the length saved, $M$ for the number of replacement chords, and $\ell_i$ for their original arclengths. The estimates needed below are

$$
 S\ge10^{-3},\qquad S<3\cdot10^8,\qquad
 \sum_i\ell_i\le{2S\over(0.0018)^2},\qquad
 M\le{2S\over0.08(0.0018)^2}.
$$

For each replacement let $j$ be its depth, $b=6.01\cdot10^9$, and $\Delta_j=0.045\,2^{-j}+0.0018$. Its length is at most $b2^{-j}$, and the difference between the mean tangents of the interval and one half-interval has magnitude at least $\Delta_j$. Thus $S_i\ge\ell_i\Delta_j^2/2$. The [area of its attached fan](REPAIR_AREA_SAVING.md) is at most $\ell_i^{3/2}\sqrt{S_i/2}\le(\ell_i/\Delta_j)S_i$. In particular the total fan area satisfies $A_F\le b S/0.045$.

## Replacing the lost centers

Count opposite-cap arcs in the [translated prism](ORIGINAL_GRAPH_PASSAGES.md) and take their crossings on the original graph. This yields $m=n-k$ planar centers with mutual separation two, boundary clearance two, and

$$
 \begin{aligned}
 L'&\ge 2\pi+P_m,\\
 k&\le \tfrac92 A_F+158\sum_i\ell_i+2304M
       < 6.2\cdot10^{11}\, S .
 \end{aligned}
$$

The second line first proves $m>0$: even at the smallest allowed $n$, fewer than $0.01n$ centers are lost. Start from an optimal planar packing at $m$ and write $p=P_m-2\pi$ for its center-hull perimeter. By planar isoperimetry $p\ge2\pi(\sqrt m-1)>6\sqrt n$ on this whole range. If $k>0$, the [row-insertion bound](PACKING_ROW_INSERTION.md) gives

$$
         P_n-P_m\le {26k\over p}+{34\over\sqrt p}
                      <0.86 S+0.01 S<S .
$$

Indeed $26(6.2\cdot10^{11})/(6\sqrt{10^{25}})<0.86$, and $34/\sqrt{6\sqrt{10^{25}}}<10^{-5}\le0.01S$. Both left-hand coefficients decrease as $n$ increases. For $k=0$ the perimeter difference vanishes directly. In either case $L=L'+S>T_n$, a contradiction. The [rational certificate](../experiments/certify_dyadic_packing.py) replays the numerical implications independently of the geometric arguments.
