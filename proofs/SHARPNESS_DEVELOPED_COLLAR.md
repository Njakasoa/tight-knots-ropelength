# Sharpness of the developed collar scalar family

This note records a \(C^{1,1}\) intrinsic-sector model showing that the
scalar estimates in the \(\beta=2\pi\) case cannot be sharpened by a
quantitative defect of the developed offset alone.  It is not a spatial-link
construction.

Fix \(n\ge1\), put

\[
        a=\sqrt{n+1},\qquad S=1+a,
\]

and use the uncut sector \(0\leq\theta\leq3\pi\).  Let \(X\) be the following
counterclockwise \(C^{1,1}\) path, written as a polar graph over that sector:

* on \(0\leq\theta\leq\pi/2\) and \(5\pi/2\leq\theta\leq3\pi\), use the
  unit circle centered at \(i\), whose polar equation is
  \[
                  r_s(\theta)=2\sin\theta;
  \]
* on \(\pi/2\leq\theta\leq5\pi/2\), use the circle of radius \(S\) centered
  at \(i(2-S)\), whose positive polar root is
  \[
      r_\ell(\theta)=-(S-2)\sin\theta
        +\sqrt{S^2-(S-2)^2\cos^2\theta}.
   \]

Both circles pass through \(2i\), and the two pieces join there with the
same left-pointing tangent.  The first and last pieces meet the sector
vertex \(0\) with one-sided tangent \(+1\).  The two occurrences of \(2i\)
are distinct points of the uncut sector (their angular coordinates are
\(\pi/2\) and \(5\pi/2\)); only their developed images coincide.  Thus this
is a legitimate polar graph in the cut sector, even though its development
has a repeated point.

## Metric and curvature checks

Every circle is traversed at unit speed after arclength parametrization.  The
small circle has curvature \(1\), and the large circle has curvature \(1/S\),
so the tangent is Lipschitz and

\[
                         |k_X|\leq1 .
\]

At the two joins the tangent is continuous; the curvature may jump, which is
allowed for \(C^{1,1}\).  The total tangent turn is \(2\pi+2\pi=4\pi\), as
required by \(V+\pi\) for \(V=3\pi\).  The original length is

\[
              L=2\pi(1+S)=4\pi+2\pi\sqrt{n+1}.             \tag{1}
\]

The aperture derivative also has the required bound.  It is exactly
\(\theta'=1/2\) on the unit circle, since \(r_s=2\sin\theta\).  For the
large circle write \(d=S-2\) and parametrize it by
\(X=-id+Se^{i\varphi}\).  Then

\[
 r^2=S^2+d^2-2Sd\sin\varphi,
 \qquad
 \theta'=\frac{S-d\sin\varphi}{r^2}.
\]

Since \(S=d+2\),

\[
 r^2-2(S-d\sin\varphi)
       =2d(d+1)(1-\sin\varphi)\ge0 .                       \tag{2}
\]

Also \(S-d\sin\varphi\ge S-d=2>0\).  Hence

\[
                         0<\theta'\le\tfrac12
\]

on the large circle as well.  At the vertex \(r_s(\theta)=2\sin\theta\)
gives the correct one-sided tangents \(T(0+)=T(3\pi-)=1\).

## All offsets from one fixed \(X\)

For \(0<t<1\), let \(Y_t=X+tN\), with \(N=iT\).  Since both circles are
counterclockwise, their inward offsets have radii \(1-t\) and \(S-t\), with
the same centers.  Thus \(Y_t\) is the two-loop developed path consisting of

\[
   |z-i|=1-t,
   \qquad |z-i(2-S)|=S-t,
\]

both traversed counterclockwise and joined at \(i(2-t)\).  Its two endpoint
images are both \(it\).  Consequently

\[
 \ell(Y_t)=2\pi\bigl((1-t)+(S-t)\bigr)=L-4\pi t,              \tag{3}
\]

and its signed area is

\[
       \operatorname{Area}_{\rm sgn}(Y_t)
             =\pi\bigl((S-t)^2+(1-t)^2\bigr).                \tag{4}
\]

The exact signed-isoperimetric defect of this developed path is

\[
 \ell(Y_t)^2-4\pi\operatorname{Area}_{\rm sgn}(Y_t)
       =8\pi^2(S-t)(1-t).                                   \tag{4a}
\]

Thus the extra loop is quantitatively small at the limiting offset: its
radius is \(1-t\), and the defect in (4a) tends to zero.

Here \(\beta=2\pi\), so closing \(Y_t\) by the zero-length developed chord
and applying the collar area identity gives

\[
 A_{\rm rem}(t)
   =\pi\bigl((S-t)^2+(1-t)^2-t^2\bigr).                     \tag{5}
\]

Writing \(\varepsilon=1-t\), the bracket in (5) is

\[
       (a+\varepsilon)^2+\varepsilon^2-(1-\varepsilon)^2
       =n+2(a+1)\varepsilon+\varepsilon^2\ge n.              \tag{6}
\]

Therefore \(A_{\rm rem}(t)\ge\pi n\) for every \(0<t<1\), using one and the
same \(X\).  At \(t\uparrow1\), (3)--(6) converge to equality in the scalar
collar bound:

\[
 L=4\pi+2\pi\sqrt{n+1},
 \qquad
 A_{\rm rem}(t)\downarrow\pi n .                            \tag{7}
\]

The developed offset has tangent index \(2\) and position winding \(1\), but
its second loop has radius \(1-t\).  Hence its isoperimetric excess tends to
zero as \(t\uparrow1\); tangent winding by itself supplies no positive
limiting defect.

## A necessary curvature jump in a spatial realization

There is a further restriction on any proposed spatial lift of this
particular model. A unit-speed spherical lift in \(x=q+r\omega(\theta)\)
preserves radial distances and lengths of the polar boundary arcs.
The two arcs departing from \(q\), one in each direction around the
component, therefore have length \(\pi\) up to the respective copies
\(P_+,P_-\) of \(2i\), and \(|P_\pm-q|=2\).

For any unit-speed arc of length \(\pi\) and curvature at most one,
\[
 \left|\int_0^\pi T(s)\,ds\right|^2
 \ge\int_0^\pi\int_0^\pi\cos(s-t)\,ds\,dt=4 .
\]
Indeed the spherical distance between the tangents is at most
\(|s-t|\). Equality forces all tangent scalar products to equal
\(\cos(s-t)\), by continuity and nonnegativity of the difference.
The tangents \(e=T(0)\) and \(v=T(\pi/2)\) are then orthonormal, and
the scalar products with these two vectors determine
\(T(s)=e\cos s+v\sin s\). The arc is a planar unit semicircle with
endpoint \(q+2v\) and initial curvature vector \(v\).

Consequently \(P_\pm=q+2v_\pm\) for the two one-sided curvature
vectors at \(q\), using outward arclength on each side. Their shorter
intrinsic separation along the closed component is \(2\pi\), since the
other arc has length \(2\pi S\). On a curve of reach at least one,
points at Euclidean distance less than two have shorter arclength
distance less than \(\pi\).
[Metric distortion, Theorem 1](https://doi.org/10.1007/s41468-019-00029-8).
It follows that \(|P_+-P_-|\ge2\), hence
\[
                      |v_+-v_-|\ge1,\qquad
                      \angle(v_+,v_-)\ge\pi/3 .
\]
In particular an embedded \(C^2\) component of unit reach cannot realize
this model: its two one-sided curvature vectors at \(q\) would agree.
The unit-reach problem permits \(C^{1,1}\) curves. The jump obstruction
concerns exact realization of these two semicircles and supplies no
uniform positive margin for approximating curves. Whether spatial
tubes can improve the bound at 142 remains open.
