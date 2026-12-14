# A numerical choice of the scale in degree nine

Use exactly $P,F_s,\rho,f_s,P_s$ of [the degree-nine proof](paths.md). For **every** $0<s\le10^{-12}$, the zeros of $f_s$ are simple of modulus $\rho=1-s^{10}$. A connected set joining two zeros in $\{|f_s|<1\}$ has one-dimensional Hausdorff measure greater than
$$
                         2+\frac{3s}{20}.
$$
In particular $s=10^{-12}$ gives an explicit monic polynomial with Gaussian rational coefficients. One component really does contain two zeros. This example can thus be checked without an unspecified choice of a small parameter.

All finite bounds use [paths.py](paths.py) and [scale.py](scale.py). Put $b=i a_*$ and $\zeta_j=e^{2\pi i j/9}$ as in the original proof.

## Roots

The sum of the absolute values of the four low coefficients of $P$ is less than 10. For $|z-\zeta_j|=t$ with $t=s^2$ or $2s^2$,
$$
 |z^9-1|\ge 9t-2^9 t^2,\qquad
 |F_s(z)-(z^9-1)|\le20(1+t)^8s^5 .
$$
Rouché's theorem gives one zero in each of the two nested discs. The reciprocal conjugate of the inner zero lies in the larger one by the bound $s^2/(1-s^2)<2s^2$. It must be the same zero by the symmetry of $F_s$. Consequently the zeros $z_j$ of $f_s$ satisfy $|z_j-\zeta_j|<2s^2$.

## Critical levels

On $|w|\le1.21$ the errors $|P_s-P|$ and $|P_s'-P'|$ are at most $10(1.21)^8 s$ and $80(1.21)^7s$, respectively. Thus all eight $10^{-6}$ critical discs persist by the same Rouché estimate as before. On each disc the displacement of $P_s(w)$ from the original value at its center is below
$$
               (3+175)10^{-12}+10(1.21)^8s<0.23\cdot10^{-9}.
$$
Also $|P_s|<100$ on these discs. It follows that seven critical points have real level below $-0.25\cdot10^{-9}$ in the $P_s$ coordinate, and the eighth has real level between $9\cdot10^{-9}$ and $12\cdot10^{-9}$.

In the scaled $f_s$ coordinate use the exact equivalence
$$
 |f_s(\rho s w)|<1
 \quad\Longleftrightarrow\quad
 \Re P_s(w)>\tfrac12 s^9|P_s(w)|^2
                -\frac{\rho^{-18}-1}{2s^9}.
$$
The last positive fraction is at most $10s$ by the mean value theorem. Thus just the eighth point lies above the value disc. Write $w_*$ for it in the $w$ coordinate, $v_*=f_s(\rho s w_*)$. Since $|1-z|\ge1-\Re z$,
$$
  0<\frac{1-|v_*|}{\rho^9s^9}
  \le\frac{\rho^{-9}-1}{s^9}+\Re P_s(w_*) < 2\cdot10^{-8}.
$$

## Identifying the joined roots

Along either ray $w=b+x\zeta_j$, $j=0,3$, take $0\le x\le1/s$.

* For $x\le1$ the two lower polynomials of [paths.md](paths.md) are at least $4\cdot10^{-9}$. For $1\le x\le4$ they are above $0.9$ by the same positive-polynomial estimates there. Subtract at most $10(1.21)^8s$ on the first segment and $10\cdot 5^8s$ on the second. On both segments $|P_s(w)|\le 5^9+10\cdot 5^4+10\cdot 5^8s<3\cdot10^6$. The scaled inequality holds.
* For $x\ge4$ put $C=1+0.186/4$. The leading term, lower powers and reflected powers give
  $$
     |P_s(w)/x^9-1|\le C^9-1+10 C^4/4^5+10s C^8/4<0.6.
  $$
  Therefore $|1-s^9P_s(w)|\le 1-0.4(sx)^9<1$ by the triangle inequality.

The terminal point in the $z$ coordinate has distance $s|b|<s$ from $\zeta_j$. On this entire radius-$s$ ball one has $|F_s|\le(1+s)^9-1+20(1+s)^8s^5<1$. This connects each endpoint to the corresponding root after applying the contraction. The covering argument of [paths.md](paths.md) now gives the unique double component.

## The slit

On $|w-b|=10^{-3}$ compare $P_s(w)-P_s(w_*)$ with $P''(b)(w-b)^2/2$. The quadratic has modulus above $0.55\cdot10^{-6}$. The error is bounded by
$$
 0.006\cdot10^{-9}+\frac{1700}{6}10^{-9}
     +10(1.21)^8s+0.23\cdot10^{-9}<0.3\cdot 10^{-6}.
$$
This leaves more than the scaled slit length, so the two local preimages of every slit value in the double component stay in this disc. The same two-sheet argument bounds the Hausdorff measure below by
$$
 |z_0-\rho s b|+|z_3-\rho s b|-0.002\rho s
 \ \ge\ 2-4s^2+\rho s\big(-a_*\sqrt3/2-0.002\big)
 \ >\ 2+0.15s.
$$
The first inequality for the two distances uses orthogonal projection onto the directions $\zeta_0$ and $\zeta_3$. The path-length bound follows at once.
