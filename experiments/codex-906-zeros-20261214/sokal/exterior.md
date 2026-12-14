# A polynomial certificate away from 1

**Claim.** For \(q=(t-i)/(t+i)\), \(0\le t\le32\), the deformed exponential \(E_q\) has a unique, simple zero \(z_1\) of least modulus. Also \(\Re(-z_1)>2/3\).

This lower semicircular arc runs from \(q=-1\) to \(q=\exp[-2i\arctan(1/32)]\). The other half follows by conjugation. The overlap with [the small arc](arc.md) is strict since \(2\arctan(1/32)<1/16<(13/32)^3\).

## 1. What is certified

Linearly interpolate the radii \(R(t)\) in the following table.

| \(t\) |0|1|2|4|8|12|16|20|24|28|32|
|---|---|---|---|---|---|---|---|---|---|---|---|
| \(100R(t)\) |96|96|112|156|244|329|407|484|560|640|716|

For each closed subinterval \([a,b]\) in a dyadic subdivision of this table, set \(R=R(b)\), \(r=R(a)/R\). We find a polynomial \(P\), a nonzero complex \(\lambda\), and a positive rational \(L\le|\lambda|\) such that for every \(t\in[a,b]\) and \(|w|\le1\),
\[
 |P(w)E_{q(t)}(Rw)-(1-\lambda w)|
 <
 \min\left(\tfrac14,rL-1,
 \big(\Re(-R/\lambda)-\tfrac23\big)L/R\right).
 \tag{1}
\]
This excludes any zero of \(E_{q(t)}\) in the closed annulus \(r\le |w|\le1\) in scaled coordinates. In particular there is none on \(|z|=R(t)\). At \(q=-1\), \(E_{-1}(z)=\cos z+\sin z\) has only \(-\pi/4\) in the corresponding disk. By the argument principle and continuity there is exactly one zero, with multiplicity, inside the contour throughout the arc. For that zero \(z_1\), the last term of (1) gives \(|z_1-R/\lambda|<\Re(-R/\lambda)-2/3\) as required. No assertion about poles, zeros, or the accuracy of the method used to propose \(P\) is needed.

## 2. Arithmetic

Use the sum over coefficients of the absolute real and imaginary parts as a norm \(\|\cdot\|_1\). It is submultiplicative and dominates the supremum norm on the closed unit disk. Let \(q_0=q((a+b)/2)\), \(d=(b-a)/(1+a^2)\). Since \(|q'(t)|=2/(1+t^2)\), writing \(q=q_0(1+\xi)\) gives \(|\xi|\le d\). Put
\[
 K=56,\quad J=3,\quad S=2^{120},\quad \ell_k=k(k-1)/2,\quad
 A_k=\frac1S\left\lfloor S q_0^{\ell_k} R^k/k!\right\rfloor,
\]
where the floors act componentwise. For \(0\le j\le J\) put \(A^{[j]}(w)=\sum_{k=0}^K \binom{\ell_k}j A_k w^k\). An upper bound on the left side of (1) is
\[
 \begin{aligned}
 &\|P A^{[0]}-(1-\lambda w)\|_1+
 \sum_{j=1}^J d^j\|P A^{[j]}\|_1
 +\|P\|_1 (B_1+B_2+B_3),\\
 B_1&=\frac{R^{K+1}}{(K+1)!}\frac1{1-R/(K+2)},\\
 B_2&=\frac2S\sum_{j=0}^J d^j\sum_{k=0}^K\binom{\ell_k}j,\\
 B_3&=d^{J+1}\sum_{k=0}^K\binom{\ell_k}{J+1} R^k/k!.
 \end{aligned}
\]
Here \(B_1\) uses a geometric tail, \(B_2\) covers the floors, and \(B_3\) is Taylor's remainder for each \((1+\xi)^{\ell_k}\). In the latter use the integral remainder along the chord from 1 to \(1+\xi\) on which the modulus never exceeds 1. These three scalar bounds concern function values. They do not need extra factors to convert coefficient norms.

The routine `suggest` approximates the series inverse of \(A^{[0]}\) to degree 196, using fixed-point arithmetic. A ratio of its last two coefficients proposes \(\lambda\) and multiplication by \(1-\lambda w\) with truncation proposes \(P\). The checker takes the resulting integers divided by \(S\) as exact, with \(L=\lfloor S|\lambda|\rfloor/S\). Every bound and comparison uses only integers and rationals, including the integer square root. A failed proposal triggers bisection with a hard depth limit. The final coverage test includes both endpoints and every interval join.

## 3. Replay

Run `python3 -IB segment.py` with Python 3.9 or later. It covers the arc by 252 closed intervals. Three tests respectively erase the constant term of \(P\), reverse \(\lambda\), and set \(\lambda=0\). Each must fail at the indicated inequality. The checker does not use Python assertions or any precomputed roots.
