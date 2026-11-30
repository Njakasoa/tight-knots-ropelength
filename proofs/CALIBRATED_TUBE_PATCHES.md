# Calibrated area and equality rigidity for a planar tube patch

A planar tube patch that attains its signed area bound is a disk and
has absolute charge one.

## Set-up and the signed Jacobian

Let \(r>0\), let \(U\subset {\mathbb R}^{2}\) be a nonempty bounded connected
open patch, and let \(\rho: \overline U\to[0,r]\) be the continuous norm
of the meridional coordinates, with \(\rho=r\) on \(\partial U\). On
a locally finite cover by connected charts, write these coordinates as

\[
        f_a:U_a\longrightarrow \overline B_r\subset{\mathbb R}^{2}.
\]

Each \(f_a\) is locally \(1\)-Lipschitz (for the intrinsic metric, hence also
locally for the Euclidean metric), and on an overlap

\[
        f_b=R_{ba}f_a,
        \qquad R_{ba}\in SO(2)
\]

with \(R_{ba}\) constant on every connected overlap. This is the normal
frame compatibility in a tube. The abstract formulation permits
\(\rho=r\) at interior points; for an actual open tube preimage one has
\(\rho<r\) in \(U\) and \(\rho=r\) on \(\partial U\).

The determinant

\[
        J=\det Df_a
\]

is independent of \(a\), because the transition rotations have determinant
one. It is therefore a globally defined a.e. function. Local contraction
gives

\[
        |J|\le 1 \quad\text{a.e. on }U.                 \tag{1}
\]

Let \(q\) be the signed meridional intersection number, equivalently the
relative degree at the zero section. The signed area/Thom identity is

\[
       \int_U J\,dx
       =q\,|B_r|
       =q\,\pi r^2 .                                    \tag{2}
\]

For a single global chart this is the ordinary degree formula. In the tube
formulation, use the fiber area form \(dx_1\wedge dx_2\), or a compactly
supported Thom representative before taking the radius-\(r\) limit. It is
unchanged by the constant rotations \(R_{ba}\), so its pullback glues across
all seams. A normalized radial form of fiber integral one represents
the Thom class of the oriented two-plane bundle. Its pullback by the
section pairs with \(U\) to give \(q\), since its support stays away
from \(\partial U\). This gives (2) by exhaustion of the open fiber disk.
If \(\rho=r\) on an interior set of positive measure then \(D\rho=0\)
almost everywhere on that set. There \(Df_a\) has rank at most one and
contributes zero determinant.

Consequently,

\[
             |U|\ \ge\ \pi r^2 |q|.                     \tag{3}
\]

There is also an exact calibrated defect. If \(q\ne0\) and
\(\sigma=\operatorname{sgn}q\), then

\[
 |U|-\pi r^2|q|
   =\int_U (1-\sigma J)\,dx\ \ge 0.                    \tag{4}
\]

The integrand is nonnegative by (1) and also accounts for sheets of the
opposite orientation.

## Exact eroded-area inequalities

Set

\[
       U_t:=\{x\in U:\operatorname{dist}(x,\partial U)>t\},
       \qquad 0\le t\le r.                              \tag{5}
\]

The norm is intrinsically \(1\)-Lipschitz. Indeed, on each chart
\(|\rho(x)-\rho(y)|\le|f_a(x)-f_a(y)|\), and the inequality integrates along
paths; rotations do not change the norm. If
\(\delta(x)=\operatorname{dist}(x,\partial U)\), a closest boundary point
can be joined to \(x\) by the straight segment of length \(\delta(x)\): its
open part lies in \(U\). Hence

\[
          r-\rho(x)\le \delta(x).                       \tag{6}
\]

For \(s=r-t\), every preimage of a target point of norm \(<s\) lies in
\(U_t\). Applying the signed area formula to the radial sublevel set

\[
          E_s:=\{x\in U:\rho(x)<s\}\subset U_t
\]

gives, by approximating the radial indicator from below with smooth
cutoffs and using dominated convergence for the signed Jacobian,

\[
       \int_{E_s}J\,dx=q\,\pi s^2 .                    \tag{7}
\]

Using \(|J|\le1\), we obtain the exact family of necessary inequalities

\[
       |U_t|\ \ge\ \pi |q|(r-t)^2,
       \qquad 0\le t\le r.                             \tag{8}
\]

There is a sublevel version of the calibrated defect:

\[
 |U_t|-\pi |q|(r-t)^2
 \ \ge\ \int_{E_{r-t}}(1-\sigma J)\,dx\ \ge 0.          \tag{9}
\]

Equations (8)--(9) remain valid for a disk-bundle atlas: \(E_s\) is defined
by the fiber norm, and (7) is the Thom identity for the radius-\(s\) fiber
disk.

## Rigidity in the equality case

Suppose \(q\ne0\) and equality holds in (3). By (4),

\[
             J=\sigma \quad\text{a.e. on }U.             \tag{10}
\]

Both singular values of \(Df_a\) are at most one, while their product is
one. Therefore \(Df_a\) is an orthogonal matrix a.e., with determinant
\(\sigma\). A locally \(W^{1,\infty}\) map with this property is a rigid
motion. For completeness, when \(\sigma=+1\), write \(f_a=(u,v)\). The
orthogonal derivative gives the weak Cauchy--Riemann equations

\[
       u_x=v_y,\qquad u_y=-v_x.
\]

Weyl's lemma makes \(u+iv\) holomorphic, and its derivative has modulus one
a.e. The derivative is continuous and a holomorphic function of constant
modulus is constant, hence \(f_a(x)=Q_a x+a_a\). For \(\sigma=-1\), apply
the same argument to the conjugate map. Equivalently, in both cases there
are \(Q_a\in SO(2)\), a fixed orthogonal matrix \(A_\sigma\) of determinant
\(\sigma\), and a point \(c_a\)
such that

\[
          f_a(x)=Q_a A_\sigma(x-c_a).                    \tag{11}
\]

The centers in (11) agree on overlaps. Indeed, on an overlap
\(f_b=S_{ba}f_a\) with \(S_{ba}\in SO(2)\). Equality of two affine maps on an
open set forces their unique zeros to coincide, so \(c_b=c_a\). Propagating
through the connected overlap graph gives one common center \(c\). This
works without choosing a global frame around holes. In particular,

\[
              \rho(x)=|x-c| \quad (x\in U).              \tag{12}
\]

Since \(\rho=r\) on \(\partial U\), every boundary point lies on the circle
\(\partial B(c,r)\). A bounded connected open set whose boundary is contained
in one circle must be the bounded component of its complement, namely

\[
                         U=B(c,r).                       \tag{13}
\]

The rigid chart then has one zero of sign \(\sigma\), so \(q=\sigma\) and
\(|q|=1\). Thus equality in the calibrated area bound is possible exactly
for a single radius-\(r\) disk with charge \(+1\) or \(-1\). In particular,
for \(|q|>1\) the inequality (3) is strict. The size of the gap as
the patch varies remains undetermined by this argument.
