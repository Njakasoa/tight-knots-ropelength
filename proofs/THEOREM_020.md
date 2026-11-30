# Theorem 020 — exact component packing at every sufficiently large multiplicity

Let a finite link in Euclidean three-space have reach at least one. Let $K$ be one of its components, $L$ its length and $n=\sum_{J\ne K}|\operatorname{lk}(K,J)|$. Let $I_n$ be the infimum of $L$ at fixed $n$, and let $P_n$ be the least perimeter of a convex planar region enclosing $n$ unit disks with pairwise disjoint interiors. Then

$$
                      I_n=2\pi+P_n \qquad(n\ge10^{200}).
$$

All other component lengths are free. The minimum is attained even if a single other filament carries all the linking. Together with [Theorem 019](THEOREM_019.md), this confines the undecided counts to a finite subset of $[92,10^{200})$. Which intermediate counts satisfy the law remains a geometric question.

## Reduction to a single strict competitor

Write $T_n=2\pi+P_n$. The [planar realization](THEOREM_008.md) gives $I_n\le T_n$. If $I_n<T_n$, there is a link with $L<T_n$. By periodic analytic smoothing and dilation to restore unit reach, take all its components to be regular analytic curves, with the same linking and still $L<T_n$. The length gap need only be positive for this one competitor. [Smoothing argument](THEOREM_014.md)

Use $\kappa^2=8\pi\sqrt3$ and $Q=2\sqrt3\cdot912912$. The lower bound of Theorem 016 and its explicit lattice construction give

$$
 \kappa\sqrt n-\tfrac12\kappa^2\cdot912914
       \ \le\ L<T_n\ \le\ \kappa\sqrt n+4\pi .
$$

In particular $5\sqrt n<L<8\sqrt n$ in the stated range. Normalize to length $2\pi$. The [Plateau area and Fourier estimate](PLATEAU_PACKING_STABILITY.md) gives a single reference circle with uniform position error and root-mean-square tangent error at most $8\delta+5\sqrt{2\delta}$, where

$$
 0\le\delta\le\min(1,(8\pi+4\pi Q)/L).
$$

Indeed $1-\kappa^2n/L^2\le2(L-\kappa\sqrt n)_+/L$. This uses the explicit upper bound on $T_n$, so the stability estimate applies to our strict competitor even if it is far above $I_n$. Return to physical arclength $s$ and radius $R=L/(2\pi)$. Write $T$ for the unit tangent and $\tau$ for the unit tangent to the reference circle at angle $s/R$. Since $8\delta+5\sqrt{2\delta}<16\sqrt\delta$ for $0<\delta\le1$, we have

$$
  \int_0^L |T-\tau|^2\,ds < 10^{11}.
$$

The normalized position error is at most $16\sqrt{10^8/L}<1/1000$, and $R>10^{23}$. Thus the number of localized tangent excursions of fixed size is bounded independently of $n$.

## Repair and count

The [straightening lemma](STRAIGHTENING_NEAR_CIRCLES.md) gives two alternatives. In the first, $K$ already has a simple polar projection and satisfies $L\ge T_n$. In the second, $M\le10^{20}$ parameter arcs, disjoint in their interiors and each of length at most $2\cdot10^{15}$, are replaced by their chords. The resulting curve $K'$ has length $L'$ and bounds an embedded radial graph disk of slope at most $1/2$. Its intrinsic realization lies in a complete CAT(0) Euclidean cone. Every marked block saves length, and at least one witnesses a nonpositive azimuth derivative. Averaging the two lower bounds on the same saving gives

$$
       L-L'\ge\max(1/50,\,2\cdot10^{-6}M)\ge 1/100+10^{-6}M.
$$

The original, potentially knotted component and the replacement can have different linking numbers.

Use the [localized passage count](LOCALIZED_PASSAGE_COUNT.md) with a common translation of length less than $\epsilon=10^{-3}$. The chain consisting of the graph disk and the fans over the removed arcs has boundary $K$ before translation. Counting on this chain provides $m\ge n-2\cdot10^{42}M$ points of the translated graph, with **mutual intrinsic separation two** and **boundary clearance $2-\epsilon$** in the full cone. Briefly, walls over unchanged arcs miss the filaments. The fans, the walls over chords and the part of the graph close to those chords have bounded total area. Averaging their unsigned intersection count over translations charges all lost turns to that area. In the remainder, signed crossings select different arcs of the filaments through a vertical prism. Nearest-point projection in the unit tube separates even arcs of the same filament.

Majorize the boundary of the graph disk in its complete intrinsic cone. The contracting map from a convex planar region covers the enclosed disk by boundary degree. The region has perimeter $L'$. Preimages of the selected points are still two-separated and at distance at least $2-\epsilon$ from the region's boundary. If $C$ is their planar hull and $B$ the closed unit disk, the region contains $C+(2-\epsilon)B$, and $C+B$ contains the $m$ unit disks. Thus

$$
                  L'\ \ge\ P_m+2\pi-2\pi\epsilon .
$$

The fixed translation costs only boundary perimeter. A loss in mutual separation would instead multiply the unknown perimeter $P_m$.

## Recover the missing centers

The [planar insertion bound](PACKING_PERIMETER_INCREMENT.md) gives $P_{j+1}-P_j\le 9j^{-1/4}$ for every $j\ge1$. Discard extra selections if necessary so $m\le n$. For $k=n-m\le2\cdot10^{42}M\le2\cdot10^{62}$,

$$
 P_n-P_m\le\frac{9k}{(n-k)^{1/4}}
       \le\frac{36\cdot10^{42}M}{10^{50}} .
$$

Here $n-k\ge n/2$ and $2^{1/4}<2$. Combining the three bounds gives

$$
 L\ge T_n+(1/100-2\pi\,10^{-3})+(10^{-6}-36\cdot10^{-8})M>T_n .
$$

This contradicts the strict competitor in the second alternative as well. The planar realization now attains the unrestricted infimum. The threshold is sufficient and gives no value for the least possible threshold. The theorem determines the spatial minimum in terms of the planar packing problem, whose numerical optimum need not be known.
