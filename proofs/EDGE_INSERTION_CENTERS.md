# Inserting a pair along a boundary row of a triangular lattice

Let a finite packing have all its centers on a triangular lattice of spacing two. Suppose a supporting line of the center hull contains three consecutive lattice sites in an oblique lattice direction of primitive physical length $d=2\sqrt3$, and that all three are occupied. Write the three sites as $(-d,0),(0,0),(d,0)$, with the packing in $y\le0$. Remove $(0,0)$, and add the two centers

$$
           (-1,q),\ (1,q),\qquad q=\sqrt{2\sqrt3}-1.
$$

This increases the count by one and the center-hull perimeter by at most

$$
   \Delta=2+2\sqrt{(2\sqrt3-1)^2+(\sqrt{2\sqrt3}-1)^2}
               -4\sqrt3 < 0.29233 .
$$

Indeed lattice rows parallel to the supporting line have separation one, since the primitive lattice cell has area $2\sqrt3$. The sites on the first inner row are $((j+\tfrac12)d,-1)$, $j\in\mathbb Z$. This follows directly by taking the primitive oblique direction to be the sum of the two standard length-two basis vectors at angle $\pi/3$: one basis vector has projection $d/2$ along their sum and unit normal component. On this first inner row the nearest possible old site to either new point is exactly two away, since $(\sqrt3-1)^2+(q+1)^2=4$. The rows at depth at least two already clear the new points. The retained sites on the supporting line have horizontal distance at least $d-1>2$ from either new point. The distance between the two new points is two.

On the old hull boundary replace the length-$2d$ segment between the retained endpoints by the polygonal path through both new centers in order. The resulting closed walk contains all the old extreme vertices and the new centers. Its convex hull therefore contains the new packing, and its length is the old perimeter plus $\Delta$. The perimeter of the hull of a closed polygonal walk is at most its length, by integrating the total variations of the directional projections. This proof also permits simultaneous replacements on boundary segments with disjoint relative interiors, provided no replacement removes an endpoint needed by another. New points from different replacements must additionally be checked to be at least two apart. Under these hypotheses $k$ replacements cost at most $k\Delta$.

## A 140-center packing

The 139-site polygon listed in the [collar verifier](../experiments/certify_collar_counts.py) has center-hull perimeter $50+14\sqrt3$. Its side from $(4,2)$ to $(8,0)$ in lattice coordinates contains the midpoint $(6,1)$ and has primitive physical step $2\sqrt3$. The replacement gives a 140-site perimeter of at most $50+14\sqrt3+\Delta<74.542$, below $2\pi\sqrt{141}>74.608$. These strict comparisons follow, for example, from $1.7320508<\sqrt3<1.7320509$, $1.8612097<\sqrt{2\sqrt3}<1.8612098$ and the rational bounds on $\pi$ in the collar verifier. The nearest-site witness at 141 has six oblique sides of just one primitive step each; none has the midpoint required for this insertion.

A separate 140-site witness uses rational coordinates throughout. On denominator $10^4$, the smallest squared intercenter distance has numerator $400046810$, and the center-hull perimeter is at most $74.54983386$. Its coordinates came from sequential linear optimization of the center perimeter starting from Eckard Specht's circle-container data. The verification enumerates all $9730$ pairs, computes the hull by integer orientation and bounds every edge length by an upward-rounded integer square root. [Coordinates](../experiments/witnesses/collar_off_lattice/140.csv) · [Exact verifier](../experiments/certify_collar_off_lattice.py) · [Starting configuration](https://www.packomania.com/cci/cci140.html)
