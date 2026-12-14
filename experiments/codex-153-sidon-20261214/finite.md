# A finite error term and stability

With the notation and two certified bounds of [the short-gap argument](README.md), every integer Sidon set of size $n\ge2$ satisfies
$$
 G(A)\ge 30.012-160n^{-1/4}.
 \tag{1}
$$
The proof also gives a finite stability inequality. It replaces weak convergence by smoothing, with separate costs for translating differences and moving sums.

Put $u=n^{-1/4}$. When $u>1/5$ the right hand side in (1) is negative. Assume henceforth $n\ge625$ and $G(A)\le31$, since the other case is immediate. Write $\delta=D/n^2$. By uniqueness of positive differences and Cauchy–Schwarz,
$$
 0.49\le\delta\le1.4,\qquad \max_i d_i\le4n.
$$
Indeed $D\ge\binom n2$, $4D^2\le31t(t-1)$, and $d_i^2\le31t$.

Set $\eta=3u^3/2$, $T=4/u^2$. Let $X=(a/D+\eta U)/(1+\eta)$ with $a$ uniform on $A$, $U$ independent uniform on $[0,1]$. Write $f$ for its density and let $Y$ be an independent copy. Then $|X-a/D|\le\eta$ and
$$
 \begin{aligned}
 B=\|f\|_2^2
 &=\frac{1+\eta}{n^2\eta}\sum_{a,b\in A}(1-|a-b|/(\eta D))_+\\
 &\le(1+\eta)(\delta+2u/3)=\delta+\Delta,
 \qquad 0\le\Delta\le0.76u,\quad B\le1.56 .
 \end{aligned}
$$
Here the diagonal contributes $(1+\eta)/(n\eta)$, and the positive differences contribute at most the integral of the decreasing tent on the positive half-line before doubling. In particular $\delta\ge1-0.76u$. Define the nonnegative slack $E_0=\delta+\Delta-B$. The laws of $X+Y$ and $X-Y$ both have densities bounded by $B$ by Cauchy–Schwarz.

## 1. The short-gap transfer

Return to the windows of [Section 2](README.md#2-a-transfer-from-differences-to-short-gaps). For $0\le i<h\le4$, the count of $j$ with $|j|\le D\rho$ and $j+i\in E=(A-A)\setminus\{0\}$ divided by $n^2$ is at least
$$
 \Pr(|X-Y|\le\rho)-(4\eta+6/D)B-1/n .
$$
Indeed a difference moves by at most $2\eta$ under the coupling, and the shift costs at most $3/D$. Bound the lost mass at both ends by the density bound, then remove equal pairs. The number of tested integers is at most $2D\rho+1$.

Substitute into (1) and the window identity of the main note. With $W$ as there, this gives
$$
 \frac1t\sum_i(4-d_i)_+^2
 \ge\iint W(x,y)f(x)f(y)\,dx\,dy-\frac{47}{16}\delta-3.52u .
$$
Indeed $\sum_{h,p}h=18$ and $\sum_{h,p}p=9$. The factor $n^2/(4t)=n/(2(n+1))$ costs at most another $9/n$ since $W\le9$. The combined loss is bounded by
$$
 9(4\eta+6/D)B+18/n+9/(2n^2)\le3.52u,
$$
using $D\ge0.49u^{-8}$ and $u\le1/5$.

## 2. The weighted sum over gaps

Use $Q_T=\min(Q,T)$ continuously extended at the endpoints. Write $A_T=\int_0^2 a(Q_T)$ and $A_\infty=\int_0^2 a(Q)$. For $s\le1$ we have $Q(s)\le16/s$, whence $A_T\le18$. As $T\ge100$, any $s\le1$ with $Q(s)>T$ satisfies $s<16/T\le0.16$, and there $Q(s)\le12/s$ by the explicit formula. Consequently
$$
 A_\infty-A_T\le2\int_0^{12/T}\left(\sqrt{12/s}+1-\sqrt T\right)ds
 =12u+6u^2 .
$$
Using $a(Q_T)$ as a left Riemann sum on the mesh of the sums,
$$
 \frac2t\sum_{i<t}a(Q_T(s_i/D))d_i
 \ge 4\delta A_\infty-(73.92+0.81+2.82)u .
$$
The truncation costs $4\delta(12u+6u^2)\le73.92u$. The change from $4\delta$ to $2D/t$ costs at most $4\delta\cdot18/n\le0.81u$. Finally, the mesh is at most $4n/D$ and the total variation of the weight is at most $2(\sqrt T+1)$. Multiplying their product by $2D/t$ gives at most $32u^3(2+u)\le2.82u$.

For the other term in the integer gap inequality, first replace unordered pairs by ordered pairs. Adding the missing endpoint and then allowing for doubles costs at most $T/(n+1)$ above the ordered expectation. The distribution functions of the ordered sum divided by $D$ and of $X+Y$ differ by at most $2\eta B$, using the coupling and the density bound. Since $Q_T$ has total variation at most $2T$, integration by parts gives
$$
 \frac1t\sum_{i<t}Q_T(s_i/D)
 \le \mathbb E Q(X+Y)+4\eta BT+T/(n+1)
 \le \mathbb E Q(X+Y)+(37.44+0.80)u .
$$

## 3. Stability

Combining the estimates by the integer inequality (3) of the main note and applying its Schur bound gives
$$
 G(A)\ge30.01(1+\|f-f_*\|_1^2)+0.002\delta
       +M\lambda(\delta-B)
       -(3.52+73.92+0.81+2.82+37.44+0.80)u .
$$
Here $f_*=v/(ZR)$ is the explicit comparison density defined there. Since $53<M\lambda<53.1$ and $\delta-B=E_0-\Delta$, the additional loss from replacing $M\lambda(\delta-B)$ by $53E_0$ and $0.002\delta$ by $0.002$ is at most $(53.1+0.002)\cdot0.76u$. The total loss is less than $160u$. Thus in the stated range $n\ge625$, $G(A)\le31$,
$$
 G(A)\ge30.012-160n^{-1/4}+53E_0+30.01\|f-f_*\|_1^2,
$$
which proves (1).
