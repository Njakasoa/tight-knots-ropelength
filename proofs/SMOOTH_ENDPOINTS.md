# Explicit positive-radius smoothings of the three M2 endpoints

This note gives a quantitative rounded representative for each final polygon
in `results/variable_pitch_20260912T224501767133Z`, seeds 1729, 2718 and
3141. The endpoint polygons already have an independently replayed topology
certificate in `results/topology_path_20260912T231158562188Z`. That certificate
identifies each endpoint as the analytic full-twist type `T(12,12)`, up to a
common mirror, but deliberately says nothing about smooth reach. This note
does not upgrade the numerical Ridgerunner path and makes no optimum or
novelty claim.

The executable checker is `experiments/certify_smooth_endpoints.py`; its
output is `results/smooth_endpoints.json`. Coordinates are the exact decimal
tokens in the stored VECT files. Because a Windows checkout may expose those
text files with CRLF line endings, the output records both raw and canonical
LF hashes for the source geometry, topology certificates and checker. The
archive omits runtime metadata so repeating a run on the same checkout gives
identical JSON.

## Construction

Write one closed component as

\[
 P_0,P_1,\ldots,P_{47},\qquad e_i=[P_i,P_{i+1}],
\]

with cyclic indices. At a vertex let `u_-` and `u_+` be the incoming and
outgoing unit edge tangents and put

\[
 \alpha_i=\arccos(u_-\mathbin{\cdot}u_+).
\]

Use a fixed fillet radius

\[
 R=\frac{497}{1000}.
\]

Remove from each incident edge the distance

\[
 t_i=R\tan(\alpha_i/2)
\]

and join the trim points by the minor circular arc of radius `R`. The arc is
tangent to the two retained straight pieces; the resulting closed curve is
`C^{1,1}`. (Curvature jumps from zero on a line to `1/R` on an arc.) This is
the regularity used by the standard local reach/tube-radius lemma. A
`C^infinity` approximation can be made inside the strict margins below, but
is not part of the numerical claim.

## Exact input and non-local checks

For each seed the checker verifies the status and final-file hash recorded by
the hardened topology certificate, then parses all 576 vertex triples as exact
`Fraction` values. There are twelve 48-vertex components. The local tangent
argument below handles same-component carrier edges at cyclic distance at
most five, so the projection enumeration contains all intercomponent pairs
and all same-component pairs at cyclic distance at least six:

\[
 12\left(\binom{48}{2}-48\cdot5\right)
 +\binom{12}{2}48^2=162720.
\]

For every such pair, a floating closest-point computation proposes a unit
direction `n`. The proposed components of `n` are immediately decoded as
exact binary rationals. If `I_i(n)` is the interval between the two exact
endpoint projections of edge `e_i`, Arb checks one of

\[
\min I_i(n)-\max I_j(n)>\frac{9999}{10000},
 \quad\text{or}\quad
\min I_j(n)-\max I_i(n)>\frac{9999}{10000}.
\]

The exact binary axis is renormalized by Arb using
`sqrt(n dot n)` before this comparison; this matters because a decoded
binary64 unit vector need not have exact norm one. An endpoint projection
interval contains the projection of the whole segment, so the resulting
number is a rigorous lower bound on the Euclidean segment distance. All
162720 rows pass for all three seeds. The smallest normalized gaps are:

| seed | minimum certified projection gap | rounded length upper bound | ropelength upper bound |
| ---: | ---: | ---: | ---: |
| 1729 | 0.99999756150696446 | 351.32962469387516 | 706.900653307596 |
| 2718 | 0.99999899316202257 | 357.98755838612957 | 720.296898161227 |
| 3141 | 0.99999986518195965 | 373.37327500352584 | 751.254074453775 |

The gap entries round downward and both upper-bound columns round upward;
rational Arb endpoints in `results/smooth_endpoints.json` are authoritative.

## Angle, trim and local tangent bounds

The checker proves, from exact rational squared lengths and dot products,
that every original edge has length strictly greater than `2/5`. At every
vertex it proves

\[
 (u_-\mathbin{\cdot}u_+)^2>
 \left(\frac{19601}{20000}\right)^2,
 \qquad u_-\mathbin{\cdot}u_+>0.
\]

Since

\[
 \frac{19601}{20000}=2\left(\frac{199}{200}\right)^2-1,
\]

we have the strict half-angle bound

\[
 \cos(\alpha_i/2)>\frac{199}{200}.
\]

The checker independently evaluates each trim with directed Arb arithmetic
and proves

\[
 t_i<\frac{51}{1000}.
\]

In particular, each retained edge is nonempty: its length is larger than
`2/5-2(51/1000)=149/500`. The half-angle bound alone is not used to
infer a tangent bound of `1/10`.

To control the five-edge local window, the checker also verifies, using exact
rational inequalities, that every pair of original edge directions separated
by at most seven cyclic edge indices has positive dot product, in fact

\[
 u_i\mathbin{\cdot}u_j>\frac1{10}.
\]

The tangent to a minor fillet arc is a positive spherical interpolation of
the two endpoint edge directions. Thus all tangents encountered while moving
between carriers whose cyclic indices differ by at most five have pairwise
positive dot product. Each carrier contains its retained edge and the
adjacent half-arcs, so a window from carrier `i` through carrier `j` uses
only original directions `i-1,...,j+1`. Their extreme index difference is
at most seven. If `s<t` are two parameters in this local window, the
chord is the integral of the unit tangent,

\[
 \gamma(t)-\gamma(s)=\int_s^t T(v)\,dv.
\]

Its dot product with either endpoint tangent is strictly positive. Hence no
pair in this local window can satisfy the two doubly-critical equations
`(gamma(t)-gamma(s)) dot T(s)=0` and
`(gamma(t)-gamma(s)) dot T(t)=0`. The only remaining local obstruction is
curvature, whose radius is exactly `R=497/1000`.

## Non-local separation and tube radius

Split every arc at its angular midpoint. Assign the first half to the
incoming edge and the second half to the outgoing edge. In coordinates
with `P_i=(0,0)` and incoming tangent `(1,0)`, the arc is

\[
 X(\theta)=(-t_i+R\sin\theta,
             R(1-\cos\theta)),
 \qquad 0\leq\theta\leq\alpha_i;
\]

On the first half, `0<=theta<=alpha_i/2`, the orthogonal projection onto
the incoming line has coordinate `-t_i+R sin(theta)` between `-t_i` and
zero, because `sin(theta)<=tan(alpha_i/2)`. The projection therefore lies
on the original incident edge, within its trimmed segment. The distance
to that segment is `R(1-cos(theta))`. Reflection about the angle bisector
gives the same assertion for the outgoing half. Thus every rounded point
has distance to its assigned original carrier segment strictly below

\[
 d_*=R\left(1-\frac{199}{200}\right)
     =\frac{497}{200000}=0.002485.
\]

The checker also verifies this half-arc displacement bound directly at
every vertex. Retained straight points have zero carrier displacement.
The exact projection certificate gives the rounded non-local separation

\[
 d_{\rm nonlocal}>\frac{9999}{10000}-2\frac{497}{200000}
 =\frac{99493}{100000}>2R.
\]

The tangent-cone argument excludes all same-component carrier pairs through
five edges from the doubly-critical test. For the remaining pairs, half the
separation is strictly larger than `497/1000`; the fillet curvature radius is
exactly `497/1000`. In the usual `C^{1,1}` thickness characterization,

\[
 \operatorname{reach}(\Gamma)=\min\left\{\frac1{\|\kappa\|_\infty},
 \frac12\inf_{s\ne t}\{|\gamma(s)-\gamma(t)|:
 (\gamma(s)-\gamma(t))\cdot T(s)=
 (\gamma(s)-\gamma(t))\cdot T(t)=0\}\right\},
\]

with the infimum restricted to genuine non-local pairs when a local tangent
cone rules them out. The thickness and reach equivalence, including the
curvature and doubly-critical-distance characterization, is given in
[Cantarella, Kusner and Sullivan, Lemmas 1–2](https://arxiv.org/pdf/math/0103224#page=3).
It therefore gives

\[
 \boxed{\operatorname{thickness}(\Gamma_{\rm fillet})
        \geq\frac{497}{1000}=0.497.}
\]

The inequalities used by the checker are strict, so the displayed rational
number is a valid lower endpoint, not a rounded estimate. Notice that the
archived link has intercomponent separations near one, so a link-wide tube
radius near one would be impossible without first moving the components; the
`0.497` value is consistent with this elementary ceiling.

## Length and ropelength

The exact Arb computation uses

\[
 L_{\rm fillet}
 =\sum_i\bigl(\lvert e_i\rvert-t_i-t_{i+1}\bigr)
   +R\sum_i\alpha_i .
\]

It evaluates square roots and `acos` from exact rational squared lengths and
dot products at 192-bit precision. As a sanity bound, each arc length is at
most `2t_i`, so `L_fillet <= L_polygon`; the stored `rounded_length_upper`
is the sharper directed-Arb value. Dividing by the exact positive radius
lower endpoint `497/1000` gives the three finite smooth ropelength upper bounds
in the table.

Finally, increase the fillet radius continuously from zero to `R`, with
`t_i` scaled by the same factor. The strict edge, local tangent-cone and
non-local projection inequalities persist (the largest displacement occurs
at the final radius). This is an embedded piecewise-smooth isotopy from the
archived polygon to its rounded representative. Isotopy extension preserves
the certified endpoint type `T(12,12)` up to the same common mirror
qualification.

This is an explicit constructive upper certificate only. It is not a claim
about the true ropelength infimum, a critical configuration, the numerical
Ridgerunner trajectory, or publication novelty.
