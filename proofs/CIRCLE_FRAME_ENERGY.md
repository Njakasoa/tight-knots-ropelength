# Tangent energy relative to the first Fourier frame

Let $K$ be a unit-speed spatial curve of length $L$, with unit tangent $T$. Assume the hypotheses of the [Plateau and Fourier deficit estimate](PLATEAU_PACKING_STABILITY.md). In the notation there, take $Q=2\sqrt3\cdot912912$. Suppose additionally that

$$
 n\ge10^{25},\qquad 5\sqrt n<L<8\sqrt n,\qquad
 \delta\le(8\pi+4\pi Q)/L .
$$

For the same comparison circle $c$ of radius $R=L/(2\pi)$ and the same phase used in that estimate, its corresponding unit tangent $\tau$ satisfies

$$
          E:=\int_0^L |T(s)-\tau(s)|^2\,ds<2.5\cdot10^8.       \tag{1}
$$

The uniform position error in physical coordinates, after centering at the arclength mean, is less than $0.007R$.

## Controlling the two singular values in mean square

Work in the centered length-$2\pi$ normalization. Denote its unit-speed curve by $\gamma$, write $f(t)=a\cos t+b\sin t$ for the first harmonic and put $g=\gamma-f$. Write brackets for the mean over one turn. Let $\sigma_1\ge\sigma_2\ge0$ be the singular values of $A=[a\ b]$. The orthonormal frame $U$ supplied by polar decomposition gives the comparison circle $c_0(t)=U(\cos t,\sin t)^{\mathsf T}$. Fourier orthogonality gives the exact identity

$$
 \big\langle|\gamma'-c_0'|^2\big\rangle
    =G+\tfrac12\big[(\sigma_1-1)^2+(\sigma_2-1)^2\big],
       \qquad  G=\langle |g'|^2\rangle .
$$

Indeed the two terms are the energy of the higher modes and one half of the squared Frobenius norm of $A-U$. The Fourier proof cited above gives $0\le\Delta\le\delta$, $G\le2\Delta$, $\|g\|_\infty\le\sqrt{2\Delta}$ and

$$
                 |\sigma_i^2-1|\le6\Delta+4\sqrt{2\Delta}.
$$

Set $d_i=\sigma_i^2-1$. After a change of phase (and possibly reversal) for this mean-square computation, $|f'|^2-1=d_1\cos^2t+d_2\sin^2t$. Therefore

$$
 \left\langle(|f'|^2-1)^2\right\rangle
      ={3d_1^2+2d_1d_2+3d_2^2\over8}\ge{d_1^2+d_2^2\over4}.
$$

On the other hand $||f'|-1|\le|g'|$ since $|\gamma'|=1$, and $|f'|+1\le1+\sigma_1$. Consequently

$$
 \frac12\sum_i(\sigma_i-1)^2
       \le 2\left({1+\sigma_1\over1+\sigma_2}\right)^2G .
$$

Combining the last estimate with the orthogonality identity yields

$$
 \left\langle|\gamma'-c_0'|^2\right\rangle
   \le 2\left[1+2\left({1+\sigma_1\over1+\sigma_2}\right)^2\right]\delta .
                                                                    \tag{2}
$$

## Physical constants

The inequalities $\pi<22/7$ and $\sqrt3<1.733$ give $8\pi+4\pi Q<4\cdot10^7$. Also $L>5\sqrt{10^{25}}>1.56\cdot10^{13}$. Thus $\delta<2.6\cdot10^{-6}$, and $6\delta+4\sqrt{2\delta}<0.0092$. In particular $\sigma_i\in[0.99,1.01]$. It follows that the coefficient in (2) is at most $2[1+2(2.01/1.99)^2]<6.1$. Returning to physical arclength multiplies the normalized **mean** by $L$; hence $E<6.1(8\pi+4\pi Q)<2.44\cdot10^8$, proving (1).

Finally $\|f-c_0\|_\infty\le\|A-U\|_{\rm op}=\max_i|\sigma_i-1|<0.0092/1.99$. Adding $\|g\|_\infty\le\sqrt{2\delta}$ gives a normalized position error below $0.007$. Multiplication by $R$ gives the asserted supremum estimate relative to the same frame.
