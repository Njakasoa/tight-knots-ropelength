# Signed area of the developed cone collar

This note records the calculation used after the intrinsic collar has been
shown to be embedded for every width \(0<t<1\).  The calculation does **not**
require the developed inner boundary to be simple.  It is a calculation for
an oriented parametrized disk, so that overlaps in the planar development are
counted with their multiplicity.

Let \(V\geq 3\pi\) be the angle of the visual cone at the chosen boundary
point \(q\), and put

\[
        \beta=V-\pi\geq2\pi .
\]

Use the uncut angular coordinate \(0\leq\theta\leq V\), and develop the
polar boundary of the cone disk to the plane.  Write this open boundary as

\[
 X:[0,L]\longrightarrow\mathbb C,
 \qquad X(0)=X(L)=0,
\]

where \(s\) is arclength.  With the traversal from the first copy of \(q\)
to the second one, the endpoint tangents are

\[
 T(0+)=1,
 \qquad T(L-)=-e^{iV}.
\]

Let \(N=iT\) be the inward normal and write \(T'=kN\) on the regular
pieces.  The cone curvature estimate gives \(|k|\leq1\), and the continuous
choice of the tangent angle gives

\[
              \int_0^L k(s)\,ds=V+\pi.                 \tag{1}
\]

Indeed the tangent angle is $\theta+\arg(r'+i r\theta')$. The second term
has a continuous branch in $[0,\pi]$ because $r\theta'\ge0$ and the speed
is one. Its endpoint values are zero and $\pi$. The tangent is Lipschitz
across isolated stationary directions, so integration gives (1) there
as well.

## Offset and chord

For \(0<t<1\), set \(Y_t=X+tN\).  Since

\[
              Y_t'=(1-tk)T,
\]

the offset has no reversal and its length is

\[
              \ell(Y_t)=L-t(V+\pi).                    \tag{2}
\]

At the two copies of the apex,

\[
 Y_t(0)=it,
 \qquad
 Y_t(L)=-it e^{iV}=t e^{i(V-\pi/2)}.
\]

The missing part of the inner boundary is the clockwise circular fan arc
from \(Y_t(L)\) to \(Y_t(0)\).  Its angular size is \(\beta=V-\pi\), and its
length is \(t\beta\).  Replace this arc by the oriented straight chord
from \(Y_t(L)\) to \(Y_t(0)\), and call the resulting closed path
\(\Gamma_t\).  The chord length is

\[
              \ell(C_t)=2t\,\bigl|\sin(\beta/2)\bigr|.
\]

Consequently, even if \(Y_t\) has self-intersections,

\[
 \ell(\Gamma_t)
 =L-t(V+\pi)+2t\bigl|\sin(\beta/2)\bigr|.              \tag{3}
\]

## Signed area

Let \(\mathscr A_t\) be the signed area of the remaining parameter disk,
after the embedded collar of width \(t\) has been removed.  The orientation
is the one induced by \(d\rho\wedge d\theta\).  The physical cone map is
length nonincreasing, but the polar development is an intrinsic local
isometry; hence its signed area counts every developed sheet positively.
In particular, the tube-flux estimate in the remaining disk gives

\[
                    \mathscr A_t\geq\pi n.              \tag{4}
\]

This is a statement about the parametrized disk, not about the area of its
set-theoretic planar image.

For completeness, the shoelace calculation is explicit.  Orient the fan arc
clockwise from \(Y_t(L)\) to \(Y_t(0)\).  Its contribution to
\(\frac12\int(x\,dy-y\,dx)\) is

\[
                 -\frac{t^2\beta}{2},
\]

whereas the oriented chord contributes

\[
                 -\frac{t^2\sin\beta}{2}.
\]

Replacing the arc by the chord therefore changes the signed area by

\[
 \operatorname{Area}_{\rm sgn}(\Gamma_t)
 =\mathscr A_t+\frac{t^2}{2}(\beta-\sin\beta).          \tag{5}
\]

Formula (5) is valid for a multi-covered or self-overlapping development:
for a polygonal approximation it is exactly the oriented shoelace sum, with
each traversal counted, and passage to the rectifiable limit gives the
displayed line integral.  No absolute values are put on individual lobes.

The signed isoperimetric inequality is likewise valid for every closed
rectifiable planar path, with arbitrary self-intersections and
multiplicity:

\[
 \ell(\Gamma)^2\geq4\pi\,\bigl|\operatorname{Area}_{\rm sgn}(\Gamma)\bigr|.
\]

Indeed, after arclength parametrization and subtraction of the mean, the
shoelace integral is bounded by Cauchy--Schwarz and the periodic Wirtinger
inequality.  Applying this inequality to (3)--(5), using (4), gives

\[
 L\geq t\bigl(2\pi+\beta-2|\sin(\beta/2)|\bigr)
     +2\sqrt{\pi\left(\pi n+\frac{t^2}{2}(\beta-\sin\beta)\right)}.
\]

There is no simplicity assumption in this step.  Simplicity is used only
earlier, to identify the collar and the remaining parameter disk and to keep
the flux area out of the collar.

Finally, for \(\beta\geq2\pi\),

\[
 \beta-2|\sin(\beta/2)|\geq2\pi,
 \qquad
 \beta-\sin\beta\geq2\pi.
\]

(The functions are nondecreasing on each sign interval, and their values at
\(2\pi\) are \(2\pi\).)  Letting \(t\uparrow1\) gives

\[
                 L\geq4\pi+2\pi\sqrt{n+1}.
\]
