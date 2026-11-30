# Bounded length excess allows unbounded slab and shell widths

The circle approximation for near-minimizing components does not force
the width hypotheses of Theorem 018. Let $R\to\infty$, $a=R+\sqrt R$,
$b=R-\sqrt R$, and set

$$
 K_R(t)=(a\cos t,b\sin t,\sqrt R\cos 3t).
$$

There are unit-reach links with measured component $K_R$, a single other
filament, and multiplicity $n_R\to\infty$ for which
$0\le L(K_R)-I_{n_R}=O(1)$. Yet every slab containing $K_R$ has width
at least $\sqrt{2R}$, and every spherical shell containing it has radial
thickness at least $\sqrt R/4$, for sufficiently large $R$.

## Linking and length

The projected filled ellipse $E$ contains $bB$, where $B$ is the unit
disk. Hence $(1-2/b)E+2B\subset E$. Translating a triangular lattice
of spacing two over a fundamental cell gives at least
$$
 n_R=\left\lfloor\frac{\pi ab(1-2/b)^2}{2\sqrt3}\right\rfloor
     =\frac{\pi R^2}{2\sqrt3}+O(R)
$$
sites in this shrunken ellipse for some translation. Take upward stems
at that many sites and downward stems outside $E$ far from its boundary.
Close them into one filament using the high and low separated joins of
[Theorem 008](THEOREM_008.md), beyond the full height of $K_R$ and
beyond height zero. Flattening $K_R$ vertically preserves its distance
from the stems in the horizontal projection and misses the joins. The
resulting planar ellipse has linking number $n_R$ with the filament.

The measured curve has reach at least one for large $R$. Its chord at a
parameter increment $|\delta|\le\pi$ has length at least
$2b\sin(|\delta|/2)\ge 2b|\delta|/\pi$, by projection. Its acceleration
has norm at most $a+9\sqrt R$. Taylor's formula bounds the component of
the chord normal to the initial tangent by its squared length times
$\pi^2(a+9\sqrt R)/(8b^2)<1/2$ for large $R$. The tangent-ball
criterion therefore applies. The other filament has unit reach by its
construction, and the intercomponent distance is at least two.

The mean squared speed of $K_R$ is $R^2+11R/2$. Cauchy--Schwarz gives
$L(K_R)\le 2\pi R+O(1)$. With $\kappa=\sqrt{8\pi\sqrt3}$ the lattice
count gives $\kappa\sqrt{n_R}=2\pi R+O(1)$. The lower bound
$I_{n_R}\ge\kappa\sqrt{n_R}-O(1)$ from [Theorem 016](THEOREM_016.md)
proves bounded excess.

## Width in every direction and about every center

For a unit vector $v$, the circular variance of $v\cdot K_R$ is
$(a^2v_x^2+b^2v_y^2+Rv_z^2)/2\ge R/2$ for $R\ge4$, by orthogonality.
A real function of range width $W$ has variance at most $W^2/4$ by
comparison with its midrange. This gives the slab assertion.

Fix any center $o$. The squared radius $|K_R-o|^2$ has Fourier
coefficient $2R\sqrt R$ at $\cos 2t$. At $\cos t,\sin t,\cos 3t$ the
coefficients are respectively $-2a o_x,-2b o_y,-2\sqrt R\,o_z$.
The oscillation of a function bounds the absolute value of each such
coefficient, by subtracting its midrange before integration. To pass
from squared radii to radii, divide the oscillation by the sum of the
extreme radii, which is at most $2(|o|+2R)$. For $|o|\le2R$ the second
harmonic alone gives width at least $\sqrt R/4$. For $|o|>2R$ some
coordinate has magnitude at least $|o|/\sqrt3$ and its coefficient gives
width at least $\sqrt R/(2\sqrt3)$. This proves the assertion uniformly
over all centers.

These examples satisfy the exact lower bound because their horizontal
projection is an embedded convex ellipse. Their role is to show that
bounded excess alone cannot place a component in a shell of fixed
thickness. The example asserts neither equality nor a saving for its
own length. [Convex-shadow criterion](BRIDGE_MULTIPLICITY.md) ·
[Normalized circle stability](PLATEAU_PACKING_STABILITY.md).
