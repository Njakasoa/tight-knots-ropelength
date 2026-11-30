# Theorem 029 — exact component length from \(2^{36}\) turns

Let \(P_n\) be the least perimeter of a convex planar region enclosing
\(n\) open unit disks with pairwise disjoint interiors. For a component
\(K\) of a finite spatial link of reach at least one, put
\(n=\sum_{J\ne K}|\operatorname{lk}(K,J)|\). For every integer
\(n\ge 2^{36}=68\,719\,476\,736\),
\[
         \min \operatorname{Len}(K)=T_n:=2\pi+P_n .
\]
The minimum allows repeated linking with the same other component.
[Planar attainment](THEOREM_008.md) supplies the upper bound with just
one other filament. We prove the lower bound by excluding a shorter
competitor. As in [Theorem 025](THEOREM_025.md), approximation and
dilation reduce a strict inequality to the regular analytic case.

## The mean tangent on a root interval

Write \(L=\operatorname{Len}(K)\), \(R=L/(2\pi)\), and \(N=2^{36}\).
The area and planar length bounds in Theorem 025 imply
\(L>6.58\sqrt n\) and \(\delta L\le92\pi<290\) also here. Indeed
\(L>\sqrt{8\pi\sqrt3}\sqrt n-42\pi\), while \(L<T_n\le
\sqrt{8\pi\sqrt3}\sqrt n+4\pi\). Use the centered unit-speed curve
of period \(2\pi\) at scale \(1/R\). Denote its first harmonic by \(f\),
the remaining modes by \(g\), and its unit tangent by \(T=f'+g'\).
For the coefficients \(a_j,b_j\) put \(S_j=|a_j|^2+|b_j|^2\).
Then \(\sum_{j\ge2}j(j-1)S_j=2\Delta\le2\delta\),
\(\|g\|_\infty\le\sqrt{2\delta}\), and \(G=\langle|g'|^2\rangle
\le2\delta\), where brackets denote phase average.
[Harmonic disk energy](PLATEAU_PACKING_STABILITY.md).

The mean of \(|f'|^2\) is \(1-G\). For a second harmonic
\(w=\cos(2t-\phi)\), only the third mode \(g'_3\) contributes to
\(\langle f'\cdot g'w\rangle\). The third-mode part of \(wf'\) has
mean square \(\langle|f'|^2\rangle/4\le1/4\) by the product formulas.
Also \(\langle|g'_3|^2\rangle=9S_3/2\le3\delta/2\). Testing
\(1=|f'+g'|^2\) against \(2w\) consequently bounds the second-harmonic
amplitude of \(|f'|^2\) by \(\sqrt{6\delta}+2G\).
The squared singular values of the first harmonic are the extreme
values of \(|f'|^2\), hence differ from one by at most
\(D=6\delta+\sqrt{6\delta}\). The polar frame circle and its tangent
\(\tau\) differ from \(f,f'\), respectively, by at most
\(D/(1+\sqrt{1-D})<0.0166\). The position error from this circle is
less than \(0.035R\) in physical coordinates.

Take \(\lfloor L/B\rfloor\) equal root intervals with \(B=7350\).
Their lengths satisfy \(B\le\ell\le b=7382\). Put \(x=\ell/R\le0.027\).
The mean of \(g'\) on an interval is its endpoint difference divided
by \(x\). Weighted Cauchy–Schwarz bounds its squared norm by
\(2\delta K(x)/x^2\), where
\[
 K(x)=\sum_{j\ge2}\frac{2-2\cos(jx)}{j(j-1)}
 =2(1-\cos x)[1-\log(2\sin(x/2))]+(\pi-x)\sin x.
\]
The identity follows by taking real parts of
\(\sum_{j\ge2}z^j/[j(j-1)]=z+(1-z)\log(1-z)\) at \(z=e^{ix}\).
Using \(2\sin(x/2)\ge2x/\pi\) bounds \(K(x)\) by
\(\pi x+x^2[1-\log(2x/\pi)]\). The function
\(x[1-\log(2x/\pi)]\) increases here. Thus the squared mean is at most
\(304/\ell\) since \(\delta L<290\).
The circle mean over the root differs from its midpoint tangent \(e\)
by at most \(\eta^2/6\), where \(\eta=b/(2R)<0.01345\).
The mean original tangent \(V\) satisfies
\(|V-e|\le\sqrt{304/B}+0.0166+\eta^2/6<0.2203\).

## Repair and the cone

Subdivide each root into three equal intervals at each of the first
two levels, then into five at subsequent levels. At depth \(j\) use its
root direction \(e\) and allowance \(a_j=0.2203+\sum_{i<j}d_i\), where
\[
 (d_0,d_1,d_2,d_3,d_4)=(0.0758,0.0614,0.0810,0.0791,0.0808),
 \qquad d_j=0\quad(j\ge5).
\]
Retain a node if \(|T-e|\le0.600\) throughout. Otherwise inspect its
children. If all their means meet the next allowance, recurse. If
one fails, replace the node by its chord. Every entered mean meets
its allowance and \(a_j\le0.5984\). Unit curvature gives
\(|T-V|\le\ell/2\) on a node of length \(\ell\). Hence every node
entered at depth ten is retained.

On a replaced node with \(q\) children, the offending child mean differs
from \(V\) by more than \(d_j\). The other \(q-1\) differences sum to
its negative. Jensen's inequality first on each child and then on the
remaining differences gives
\[
 \ell(1-|V|^2)=\int|T-V|^2\,ds\ge\ell d_j^2/(q-1).
\]
The saving \(S=\ell(1-|V|)\) therefore satisfies
\(S\ge\ell d_j^2/[2(q-1)]\). The unit chord direction has acute angle
with \(e\) and sine at most \(a_j\), by tangency to the ball about \(e\).

The affine chord interpolation of the circle adds at most \(b^2/(8R)\)
to the physical position error, by the Dirichlet interpolation estimate.
The repaired curve has normalized error below \(\epsilon=0.0351\).
Every repaired tangent has acute angle to \(\tau\) with sine less than
\(0.600+\eta\). The azimuthal unit vector differs in angle from \(\tau\)
by at most \(\arcsin\epsilon\). These estimates give positive azimuthal
derivative, and the straight homotopy to the circle gives winding one.
Thus the repaired boundary is a simple polar graph.

Choose the cone apex on the vertical axis on a chord between opposite
azimuths. Its height has absolute value at most \(\epsilon R\). As in
[Theorem 025](THEOREM_025.md), the opposite generators give a complete
intrinsic CAT(0) cone. Its height function is globally
\(\lambda=0.79\)-Lipschitz. Indeed its radial slope has absolute value
at most \(g_0=2\epsilon/(1-\epsilon)\). A total slope of at least
\(\lambda\) would give the unit normal an absolute component along
\(\tau\) at least
\[
 \frac{\sqrt{\lambda^2-g_0^2}\sqrt{1-\epsilon^2}-g_0\epsilon}
      {\sqrt{1+\lambda^2}}>0.600+\eta.
\]
This is the increasing-slope estimate of Theorem 025. The normal is
orthogonal to the boundary tangent, which gives the opposite inequality.
Integration extends the slope bound over the full conical graph.

## Counting passages at their original middle crossings

Use the [signed interpolation argument](SIGNED_REPAIR_FANS.md) with a
uniform translation in the open ball of radius \(r=1/4\), a prism of
vertical half-height \(H=8/5\), and \(c=\sqrt{1+\lambda^2}\).
A chord is costly when \(\ell S/2>h^2\), \(h=0.15\).
Every other interpolating surface is within \(h\) of its original
arc. Its translated wall clears the cores since \(h+r+H=2\).
Write \(S_*\) for the sum of costly savings.

The expected signed contribution of each costly interpolation is at most
\(A/\pi+\beta\ell\), where \(A\le\ell^{3/2}\sqrt{S/6}\). Splitting
the edge primitive at \(t=0.1\) gives
\[
 \beta\le(1/t-t)/(2\pi)
       +2t\,\arcsin(r+t)/(4\pi r^3/3)<2.7 .
\]
The expected absolute intersection count on the costly wall is at most
\(W\ell\), \(W=2H\,2\arcsin(r)/(4\pi r^3/3)\). These follow from the
normal disk integral and translated area formula in the signed argument.
Choose one generic translation attaining the combined bound. Signed
crossings on each inverse arc in the prism telescope, so the number
of opposite-cap passages plus these errors bounds \(n\).

On each such passage choose one zero of the **original** relative height
\(z-h_{\rm cone}(x,y)\). The translated and original relative heights
differ by at most \(cr\), so such a zero lies between the caps. Discard
the passage only if this chosen zero projects within \(2+r\) of a
translated costly chord. Assign it to one such chord. The projection
is then within \(2+2r\) of the original chord. Both lie on the original
global graph, so the zero is within \((2+2r)c\) in space. From the zero
along the passage to either cap the relative height changes by at least
\(H-cr>c\). Consequently the centered subarc of length two lies in the
passage. Distinct assigned subarcs have disjoint interiors. Their normal
unit disks fit in the capsule of radius \(C=(2+2r)c+2\) about the
original chord. Dividing the capsule volume by the tube volume per
subarc bounds their number by \(C^2\ell/2+2C^3/3\).

For completeness, each retained zero is inside the original disk. If
its projection had to cross the original boundary on the segment back
to its untranslated footprint coordinate, that boundary would be
within \(cr\) in space. This contradicts either the \(2-h\) clearance
of a good seam or the \(2+r\) projection test for a costly seam. Each
zero clears the original costly chords by two, the economical chords
by \(2-h\), and the original filaments other than its own by the
unit-reach separation. Two retained zeros on the same filament cannot
be joined in the full cone by a path of length less than two. The
endpoints' clearance prevents a visit to the boundary. Each point
of the path is at distance \(a<1\) from the filament by measuring from
the nearer endpoint. On a segment of length \(a\) to its nearest point,
at distance \(u\le a\), the translated relative height is at most
\(c(u+r)<H\). An exit through a good wall would put the filament within
\(r+c(u+r)+a-u\le r+c(1+r)<2-h\) of its original seam. A costly wall
cannot be reached within the combined path length of less than two
from the nearer selected zero. This also prevents a first exit of the
original path, by taking \(u=0\). Continuous nearest projection would
therefore join distinct passages in the translated prism, a contradiction.
The [cap gluing and majorization argument](RESTORED_CHORD_PASSAGES.md)
now restores clearance two at each economical seam. Keeping at most \(n\)
centers gives \(m=n-k\), with \(L-S_*\ge T_m\) for \(m>0\), and
\[
 k\le\sum_{\rm costly}
 [A/\pi+(\beta+W+C^2/2)\ell+2C^3/3].
\]

## Paying for the omitted turns

If the original curve has everywhere positive azimuthal derivative, it
already has a simple projection and satisfies the sharp bound.
[Simple-projection criterion](STRAIGHTENING_NEAR_CIRCLES.md). Otherwise at some
\(s_0\) the tangent makes angle at least \(\arccos(0.035)\) with
\(\tau(s_0)\) by the original position error. No retained interval
can contain this point. On a replaced interval incident to \(s_0\)
the unit chord direction \(v\) makes angle more than
\(\theta=0.875\) with \(T(s_0)\), since
\(\arccos(0.035)-\eta-\arcsin(0.599)>\theta\).
Some tangent on this interval makes angle at least \(\theta\) with
\(T(s_0)\). Otherwise \(V\cdot T(s_0)>\cos\theta\), whereas
\(V=|V|v\) gives \(V\cdot T(s_0)\le\cos\theta\).
The spherical tangent is 1-Lipschitz in arclength by unit curvature.
On the side containing that tangent one can thus integrate over length
\(\theta\), also when \(s_0\) is a subdivision endpoint. This gives
\[
 S=\int(1-v\cdot T)\,ds\ \ge\ \theta-\sin\theta>0.107 .
\]
Since \(\ell\ge\theta\), this interval is costly.

For the upper bound, summing \(S\le\frac12\int|T-e|^2\) over replacements
gives \(S_*\le\int|T-\tau|^2+(\pi b)^2/L<2500\), using the
[frame energy estimate](CIRCLE_FRAME_ENERGY.md) with singular values
between \(0.983\) and \(1.017\). At depth \(j<10\) divide \(b,B\)
by the product of the preceding arities to obtain \(u_j,v_j\).
On a costly chord,
\(2S/\ell\ge z_j^2\) for
\(z_j=\max\{d_j/\sqrt{q-1},\,2h/u_j\}\).
The coefficients above satisfy \(2(\beta+W+C^2/2)<82\) and
\(4C^3/3<188\). The loss per unit saved is at most
\[
 \frac{0.184\,u_j}{z_j}+\frac{82+188/v_j}{z_j^2}<54000
 \qquad(0\le j<10).
\]
Here \(1/(\pi\sqrt3)<0.184\). Thus \(k<54000S_*\),
\(m>0.998n\) and \(p=P_m-2\pi\ge2\pi(\sqrt m-1)>6.26\sqrt n\).

The [full row and partial row bound (5)](PACKING_ROW_INSERTION.md)
now gives, for \(k>0\),
\[
 \frac{P_n-P_m}{S_*}
 \le\frac{8\pi\,54000}{p-2}
        +\frac8{0.107}\sqrt{\frac{2\pi}{p}}<1
 \qquad(n\ge 2^{36}).
\]
For \(k=0\) the difference is zero. In either case
\(L\ge T_m+S_*>T_n\), contradicting strict competition.
[Exact arithmetic](../experiments/certify_multiscale_rows.py) ·
[Independent interval checks](../tests/test_multiscale_rows.py).
