# Theorem 017 — a local obstruction to saving length by repeated linking

Let a finite link have reach at least one, let \(K\) be its measured component
of length \(L\), and put \(m_J=|\operatorname{lk}(K,J)|\),
\(n=\sum_{J\ne K}m_J>0\). Write \(P_n\) for the least perimeter enclosing
\(n\) disjoint unit-disk interiors in the plane. Let \(F:Z\to\mathbb R^3\)
be a smooth immersion of a compact oriented metric disk, including its
boundary, with the induced CAT(0) length metric. Its boundary traces \(K\)
once. Interior sheets may cross each other or \(K\). With unit normal
\(\nu\), shape operator \(S\), and \(W(z,t)=F(z)+t\nu(z)\), define

\[
 r=\min\Bigl(\{1\}\ \cup\
 \bigl\{|t|+\operatorname{dist}(W(z,t),J):
       m_J\ge2,\ |t|\le1,\ \det(I-tS_z)=0\bigr\}\Bigr).
 \tag{1}
\]

Then \(0<r\le1\), and

\[
                   L\ \ge\ 4\pi+r(P_n-2\pi).                 \tag{2}
\]

In particular the sharp lower bound \(L\ge 2\pi+P_n\) holds at
**every multiplicity** whenever \(r=1\). It suffices that
\(\|S_z\|_{\rm op}\le1\) at all base points with
\(\operatorname{dist}(F(z),J)<1\) for a repeatedly linking \(J\).
Indeed, at any focal parameter \(|t|<1\) the shape norm exceeds one and
\(\operatorname{dist}(F(z),J)\le |t|+\operatorname{dist}(W(z,t),J)\).
One can check each repeated filament separately. Singly linking filaments
require no curvature test. Reversing the disk normal replaces \(t\) by
\(-t\) and leaves (1) invariant.

## Counting on a shorter normal cylinder

The critical set in (1) is compact, excludes \(t=0\), and has positive
distance from that slice when nonempty. Fix \(0<s<r\). Translate the
spanning disk and its normal cylinder together by a generic vector \(b\)
of arbitrarily small norm, with \(|b|<\min(r-s,1-s)\). Linking persists
under this translation. On the cylinder \(Z\times[-s,s]\) the focal cost
after translation for any repeated \(J\) is at least \(r-|b|>s\).
Consequently \(W+b\) is a local diffeomorphism at **every** preimage
of \(J\) in the cylinder. Its side over \(\partial Z\) misses \(J\)
because \(s+|b|<1\) and \(\operatorname{dist}(K,J)\ge2\).

Make the caps and middle slice transverse to the filaments. For smooth
filaments generic translation suffices. For \(C^{1,1}\) filaments one
can first approximate the other centerlines in \(C^1\) by smooth ones
of reach \(>s\), keeping \(F,K\) fixed. The reach lower bound under the
heat smoothing in [Theorem 014](THEOREM_014.md) gives this with any
prescribed uniform error \(\epsilon\). The linking numbers persist and
both clearances and focal costs decrease by at most \(\epsilon\).
Take \(\epsilon+|b|<\min(r-s,1-s)\) in the argument below.

For a repeated filament the preimage is an oriented compact one-manifold.
Each of its components meeting \(t=0\) has the positive middle-slice
orientation for the normal map throughout, since its determinant cannot
change sign along that component. The signed crossings of the middle
slice on an interval telescope to half the difference of the signs of
its endpoint heights. A loop contributes zero. The total signed count,
up to one common orientation sign, is the intersection of the translated
disk with \(J\). Therefore at least \(m_J\) distinct arcs connect opposite
caps. Choose one middle crossing from each of \(m_J\) of them. For
\(m_J=1\), choose any middle intersection of the translated spanning disk
with \(J\), which exists by linking. Altogether there are \(n\) selections.

## Lifting only the segment that enforces separation

If two selections on the same filament were joined by a disk path of
length less than \(2s\), every point \(y\) on its translated image
would have distance \(a<s\) from \(J\), by using the nearer endpoint.
The nearest point on \(J\) is unique and varies continuously. Lift the
straight segment toward it, starting at the original point on \(t=0\).
At a regular inverse the normal component of the displacement is
\(dt=\nu\cdot dy\), hence \(|t|\le u\) at distance \(u\) along the
segment. The remaining distance to \(J\) is \(a-u\). Throughout the lift,

\[
             |t|+\operatorname{dist}(W(z,t)+b,J)\le a<s.       \tag{3}
\]

This compact sublevel for the fixed segment contains no critical point.
The lift misses both caps by \(|t|\le a<s\). It also misses the side,
since a side preimage satisfying (3) would give distance at most
\(|b|+a\) from \(K\) to \(J\). Compactness and local inversion extend the
lift to the endpoint. Finitely many inverse charts along each segment
give continuous dependence as its starting parameter varies. The resulting
path on the inverse image of \(J\) joins two distinct cap-to-cap arcs,
a contradiction. This is where the sum of the two distances in (1)
enters the proof. Global injectivity of the normal map is unnecessary.

Different filaments give separation at least \(2-2\epsilon>2s\) in
space. Every selection has intrinsic boundary clearance at least
\(2-\epsilon-|b|\). Majorize \(\partial Z\) inside \(Z\) by a
1-Lipschitz map from a convex planar disk of perimeter \(L\). It is onto
by boundary degree, so preimages of the selections retain both estimates.
Let their convex hull be \(C\), and \(B\) the planar unit disk. The
majorizing domain contains \(C+(2-\epsilon-|b|)B\), while \(C+sB\)
contains \(n\) disjoint radius-\(s\) disk interiors. Monotonicity and the
parallel-body perimeter formula give

\[
            L\ge sP_n+2\pi(2-\epsilon-|b|-s).
\]

Let \(\epsilon,|b|\to0\) and then \(s\uparrow r\) to get (2). The
construction of [Theorem 008](THEOREM_008.md) attains \(2\pi+P_n\)
with a flat disk for each \(n\), even with a single repeated filament.
[Intrinsic majorization](https://arxiv.org/abs/1611.05261) ·
[Earlier full-cylinder criterion](THEOREM_016.md).

## What the obstruction rules out

Any configuration beating the planar packing length must have \(r<1\)
for **every** such spanning disk. For an analytic link one can always
test a classical least-area disk as in Theorem 016. The relevant base
point for a violating focal value has \(\|S_z\|_{\rm op}>1\) and
\(\operatorname{dist}(F(z),J)<1\). On the least-area disk its intrinsic
boundary distance is then strictly greater than one (by distance to \(K\))
and at most 200 (by the stable interior estimate). This localizes the
remaining difficulty to an intermediate part of the disk and to a
repeated filament. The [explicit example](FOCAL_CYLINDER_EXAMPLE.md)
shows why a focal encounter on one chosen disk is insufficient to
deduce any saving in length. The unrestricted equality for all \(n\)
remains open.
