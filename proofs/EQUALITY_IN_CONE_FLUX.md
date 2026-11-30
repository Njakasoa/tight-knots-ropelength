# Equality in the cone flux forces the planar packing law

Take the visual cone of a regular analytic unit-reach link at a boundary
point $q$ of the measured component, with aperture $V\ge3\pi$. Let
$\mathscr A_t$ be the remaining intrinsic area after removing the collar
of width $t<1$ in [Theorem 021](THEOREM_021.md). With the same total
absolute linking count $n$, define the unused area
$$
                  E=\lim_{t\uparrow1}\mathscr A_t-\pi n .
$$
The collars are nested, and $\mathscr A_t\ge\pi n$, so $E\ge0$.
The [offset inequality](CONE_COLLAR_AREA.md), keeping the actual
remaining area, gives
$$
                  L\ge4\pi+2\sqrt{\pi\big(\pi(n+1)+E\big)} .      \tag{1}
$$
Here $\beta=V-\pi\ge2\pi$, so both $\beta-2|\sin(\beta/2)|$ and
$\beta-\sin\beta$ are at least $2\pi$.

Orient the linked cores to make their linking positive. Their open tube
preimages miss every open collar, because a point reached there is less
than one from the measured component. The signed integral of the normal
area forms on those preimages is $\pi n$. This follows by letting the
radial cutoffs in the [cone flux argument](THEOREM_014.md) tend to one.
Their comass is at most one and the cone map contracts lengths. Hence
$E$ includes both the area outside these preimages in the limiting
remainder and the integral of one minus the signed normal area density
inside them. Each term is nonnegative.

If $E=0$, the signed normal Jacobian is one almost everywhere on each
open tube patch. Since $n>0$, choose a small polar rectangle in one
such patch avoiding stationary directions. There the physical cone
$F(\rho,\theta)=q+\rho\omega(\theta)$ is a regular isometric immersion.
The normal area form has value one on its oriented tangent planes
only when these planes are perpendicular to the tangent of the linked
core at the nearest point. In longitudinal arclength coordinates $s$
of that core, the local differential $ds$ is the tangent component
divided by the positive tube Jacobian $1-\boldsymbol\kappa\cdot(u,v)$.
Consequently $s\circ F$ has zero derivative almost everywhere on the
rectangle. It is locally Lipschitz, so is constant there. The physical
image lies in a single affine plane normal to the core at this fixed foot.
[Meridional coordinates and calibration in planar patches](CALIBRATED_TUBE_PATCHES.md).

For each angle of the rectangle its radial line contains two different
points in that plane. Thus the plane contains $q$ and a whole open arc
of the original component. Analyticity puts all of $K$ in the same
plane. The [planar packing theorem](THEOREM_008.md) now proves
$L\ge T_n$. In fact, for a nonplanar analytic $K$ the signed angular
loss is positive even before adding the unused area outside the tubes.

At 142, any strict analytic competitor has a point with $V\ge3\pi$ by
Theorem 014. At **each** such point, (1) and the feasible 142-center
perimeter $p=44+18\sqrt3$ force
$$
                0<E< p^2/(4\pi)-143\pi < 0.48979 .
$$
Thus a quantitative exclusion of this narrow interval would settle
the first open count. Strict positivity by itself gives no numerical
lower bound for $E$ as the link varies.
[Exact lattice witness](TRIANGULAR_WITNESS_142.md) ·
[Sharpness of the scalar offset](SHARPNESS_DEVELOPED_COLLAR.md).
