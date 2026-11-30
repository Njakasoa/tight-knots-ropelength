# Physical meaning of the reviewed geometric upper bound

## Fixed tension and bending stiffness

Suppose each rigidly impenetrable circular tube has radius $r>0$.
For a collection of closed filaments consider the energy
$\mathcal E=\sigma L+(A/2)\sum_i\int\kappa_i^2\,ds$ with fixed
tension $\sigma>0$ and fixed bending stiffness $A\ge0$. There is no
container or imposed material twist. For the circular-shell class of
[Theorem 007](THEOREM_007.md), the optimal asymptotic coefficient of
$\mathcal E/(\sigma r[M(M-1)]^{3/4})$ equals $C_{\rm circ}$.
In the stadium family the same normalized energy has a constructive
limsup below 10.26817.

For the lower bound drop the nonnegative bending term. For the upper
bound fix any smooth recovery profile and any radial truncation from
Theorem 007, or a fixed sufficiently small ellipse from
[Theorem 006](THEOREM_006.md). In unit-radius coordinates, every strand
has curvature bounded by $B/S$ for a constant $B$ depending on those
fixed choices. This includes the central circle and ordinary strand.
Their combined length and that of all other components is $O(S^3)$,
so $\sum_i\int\kappa_i^2\,ds=O(S)$. Deleting excess components can only
reduce both terms and $M$ remains of order $S^2$. Dilation by $r$
multiplies length by $r$ and bending by $1/r$. The bending contribution
after division by $\sigma rD(M)$ is therefore
$O(A/(\sigma r^2M))$ on each fixed construction. First let $M$ tend
to infinity, then approximate the circular minimum or send the stadium
smoothing to zero. This order allows the curvature constants to depend
on the chosen profile. The conclusion concerns leading energy for this
specified hard-tube model. Thermal fluctuations, material twist and
confinement enter other physical models.

## Earlier constant-speed length comparison

Theorem002 concerns the link T(M,M), which has **M separate closed components**.
It therefore bounds the total contour length of an assembly of M linked closed
filaments. It is not directly a bound for a single DNA ring or a single knotted
filament; those require knot families with one component.

If every ideal hard circular filament has radius r, uniform scaling of the
reviewed unit-radius construction gives

```
limsup_{M→∞} L_total,min(r,T(M,M)) /
             (r [M(M−1)]^(3/4)) ≤ alpha2 < 10.614.
```

Here L_total,min is the geometric infimum without an imposed container, bending
energy, friction, stretching, thermal fluctuations or excluded solvent effects.
The inequality provides configurations of sufficiently small **sufficient total
length**. It does not say that every physical assembly is shorter than that,
or that this total length is necessary.

The family lower bound with leading coefficient sqrt(8πsqrt3)≈6.598 supplies
the opposite, necessary constraint. The remaining asymptotic coefficient gap
is about4.016, a ratio below1.609 when using the certified upper endpoint.
No equality or physical free-energy optimum follows. An Euler–Bernoulli or
worm-like-chain bending term A/2 integral(kappa² ds) changes the objective and
can favor a longer geometry with gentler curvature.

The fixed endpoint10.614 is asymptotic. For a particular finite M, use an
explicit certified finite construction and its length endpoint; do not multiply
10.614 by a small crossing count. The finite-family output gives component
counts, interval lengths and the exact geometry parameters for that purpose.
