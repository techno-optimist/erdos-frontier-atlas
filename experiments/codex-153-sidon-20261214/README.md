# Short differences force short gaps in Sidon sumsets

Research draft for [Erdős #153](https://www.erdosproblems.com/153), 14 December 2026. Let $A$ be a set of $n$ integers whose unordered pair sums, including doubles, are distinct. Translate its minimum to 0 and put $D=\max A$, $t=n(n+1)/2$ and
$$
 A+A=\{0=s_1<\cdots<s_t=2D\},\quad d_i=s_{i+1}-s_i,\qquad
 G(A)=\frac1t\sum_{i=1}^{t-1} d_i^2 .
$$

**Latest bound**  The [three-shift argument](triangle.md) strengthens the estimate below to
$$
 G(A)\ge30.062-160n^{-1/4},\qquad \liminf_n\min_{|A|=n,\ A\ \mathrm{Sidon}}G(A)\ge30.062.
$$
Its input is the proof on this page and its [finite version](finite.md). The [random model](model.md) shows that the resulting leading two-point constraints, even when imposed simultaneously at every nonzero shift, leave room for bounded mean squared gaps. This is a limitation of the relaxation. It provides no Sidon sequence.

**First bound**  As $n\to\infty$,
$$
 \liminf_n\ \min_{|A|=n,\ A\ \mathrm{Sidon}} G(A)\ge 30.012 .
$$
We also obtain a stability inequality for the shape of sets approaching this bound. The question of divergence remains open.

For comparison, [Shlok Bendkule, aiXiv:2612.03871v2, Section 3](https://aixiv.online/html/2612.03871v2) reports $28.0121689\ldots$ via a weighted gap estimate, an $L^2$ constraint and a Legendre matrix certificate. We use the first two ideas. Our additional input is that clusters in the difference set force some gaps to lie well below their local target sizes. This yields a correction to the integral kernel. A singular positive test function handles both ends of the interval. See also [the near-minimal diameter bound](https://aixiv.online/abs/2612.00136) and [Davis's gap distribution results](https://itsdavis.com/solved-conjectures/results/erdos-153-sidon-gaps/).

## 1. Limit densities

Consider any sequence on which $G(A)\to L<\infty$. Cauchy–Schwarz gives $D=O(n^2)$, and the largest gap is $O(n)$. Since positive differences in $A$ are all distinct, $D\ge\binom n2$. Pass to a subsequence such that $D/n^2\to\delta$ and the uniform probability measures on $A/D$ converge weakly to $\nu$ on $[0,1]$.

Then $\nu=f(x)\,dx$ with
$$
 f\ge0,\qquad \int_0^1 f=1,\qquad 1\le\|f\|_2^2\le\delta .
$$
Indeed for any continuous compactly supported nonnegative function $\psi$ of integral one, put $P(z)=\int\psi(y)\psi(y+z)\,dy$. For the empirical measures $\nu_n$,
$$
 \|\nu_n*\psi\|_2^2\le P(0)/n+\frac1{n^2}\sum_{k\in\mathbb Z}P(k/D)
$$
by uniqueness of nonzero differences. The right side tends to $\delta$ by a Riemann sum. The left side converges by weak convergence against the bounded continuous kernel $P(x-y)$. Use an approximate identity and weak compactness in $L^2$ to get the claim.

The empirical probability measures of the $s_i/D$ converge to the density $g=f*f$ on $[0,2]$. Indeed the diagonal and the discrepancy between ordered and unordered sampling together cost $O(1/n)$. Likewise the measure giving mass $1/n^2$ to each element of
$$
 E/D,\qquad E=(A-A)\setminus\{0\}
$$
converges to the law of $X-Y$ for independent $X,Y$ of density $f$. In particular this law has no atoms.

## 2. A transfer from differences to short gaps

Write $N_k(S)=\#\{a\in S:a+k\in S\}$ for $k\ge1$. Integer spacing gives
$$
 \sum_{i=1}^{t-1}(4-d_i)_+^2
 \ \ge\ 5N_1(A+A)+3N_2(A+A)+N_3(A+A)
 \ \ge\ \frac14\sum_{h=3,4}\sum_{k=1}^{h-1}(h-k)N_k(E).
 \tag{1}
$$
For the first inequality group the pairs by their smaller sum. If its next gap is 1, 2 or 3, the total charge is at most 9, 4 or 1, respectively. For the second, suppose $e=a-b$ and $e+k=c-d$ belong to $E$. The ordered pairs producing them are unique. The sums $a+d,c+b$ are at distance $k$, and each such pair of sums has at most four preimages by the Sidon property. Hence $4N_k(A+A)\ge N_k(E)$. The weights $5,3,1$ are the sum of the triangular weights for windows of length 3 and 4.

More generally, put $m_j=|E\cap\{j,\ldots,j+h-1\}|$. Counting windows containing each pair gives
$$
 \sum_{k=1}^{h-1}(h-k)N_k(E)
 =\sum_{j\in\mathbb Z}\binom{m_j}2
 =\sum_{p=1}^{h-1}\sum_{j\in\mathbb Z}(m_j-p)_+ .
$$
For arbitrary positive numbers $\rho_{hp}$, keep the terms with $|j|\le D\rho_{hp}$ in the inner sum and use $(m_j-p)_+\ge m_j-p$. After division by $n^2$ the resulting lower bound tends to
$$
 h\Pr(|X-Y|\le\rho_{hp})-2p\delta\rho_{hp}
$$
for each fixed $h,p$. Indeed the $h$ translates in $m_j$ each give the same limiting mass since the boundary has measure zero.

In order of increasing $p$ take
$$
 (\rho_{31},\rho_{32})=(44,11)/64,\qquad
 (\rho_{41},\rho_{42},\rho_{43})=(52,26,6)/64.
$$
With $W(x,y)=\sum_{h=3,4}\sum_{p=1}^{h-1}(h/2)\mathbf1_{\{|x-y|\le\rho_{hp}\}}$, equation (1) and $n^2/(4t)\to1/2$ imply
$$
 \liminf\frac1t\sum_i(4-d_i)_+^2
 \ge \iint W(x,y) f(x)f(y)\,dx\,dy-\frac{47}{16}\delta .
 \tag{2}
$$
Here $47/16=\sum_{h,p}p\rho_{hp}$. This transfer uses no choice of analytic weight.

## 3. A gap inequality for integers

For $q\ge16$ put
$$
 a(q)=\min_{k=1,2,\ldots}\frac{k^2+q}{2k}.
$$
An integer $k$ is active exactly when $k(k-1)\le q\le k(k+1)$, by comparison with its neighbors. The envelope is continuous, nondecreasing and satisfies $\sqrt q\le a(q)\le\sqrt q+1$. For every integer $d\ge1$,
$$
 d^2\ge 2a(q)d-q+(4-d)_+^2 .
 \tag{3}
$$
For $d\ge4$ this follows from the definition. For $d<4$ use the candidate $k=4$, which leaves the extra nonnegative slack $(1-d/4)(q-16)$.

Use the singular weight
$$
 M=239/20,\qquad Q(s)=16+M\left(\frac1s+\frac1{2-s}-2\right),\qquad
 K(x,y)=Q(x+y)-W(x,y).
$$
We have $Q\ge16$ on $(0,2)$ and $0\le W\le9$, so $K$ is positive. Equations (2) and (3) give
$$
 L\ge\left(4\int_0^2 a(Q(s))\,ds-\frac{47}{16}\right)\delta
       -\iint K(x,y)f(x)f(y)\,dx\,dy.
 \tag{4}
$$
First use $q=\min(Q(s_i/D),T)$ in (3) for fixed $T>16$, extending the truncation continuously to the endpoints. Divide by $t$ and sum. The first term is a Riemann sum times $2D/t\to4\delta$ with mesh $O(1/n)$. The second converges by weak convergence of the sums. Finally send $T$ to infinity by monotone convergence. The envelope integral is finite by the square root bound, and the kernel integral is finite by the next step.

## 4. A Schur test with a remainder

Take $\lambda=\pi\sqrt2$ and define
$$
 v(x)=x^{-1/4}+(1-x)^{-1/4}-1,\qquad
 R(x)=M\lambda v(x)-\int_0^1 K(x,y)v(y)\,dy .
$$
The finite checks below give
$$
 R(x)>0\quad(0<x<1),\qquad
 Z^{-1}>30.01\quad\text{where } Z=\int_0^1\frac{v(x)}{R(x)}\,dx,
 \qquad
 \int_0^2 a(Q(s))\,ds>14.008 .
 \tag{5}
$$
This test uses the weighted harmonic mean of the remainder. It allows $R$ to be smaller on a part of the interval.

Indeed multiply
$$
 2f(x)f(y)\le f(x)^2v(y)/v(x)+f(y)^2v(x)/v(y)
$$
by $K(x,y)$ and integrate. Symmetry gives
$$
 \iint K(x,y)f(x)f(y)\,dx\,dy
 \le M\lambda\|f\|_2^2-\int_0^1\frac{R f^2}{v}.
$$
With $f_*=v/(ZR)$ the last integral equals
$$
 Z^{-1}\left(1+\int_0^1\frac{(f-f_*)^2}{f_*}\right)
 \ge Z^{-1}(1+\|f-f_*\|_1^2)
$$
by Cauchy–Schwarz. Since $4\cdot14.008-47/16-M\cdot4.442884>0.002$ and $4.44<\lambda<4.442884$, substituting in (4) proves the stability inequality
$$
 L\ge30.01+0.002\delta+
 53(\delta-\|f\|_2^2)+30.01\|f-f_*\|_1^2 .
 \tag{6}
$$
The claimed bound follows from $\delta\ge1$. This argument applies to every subsequential limit with bounded mean squared gap.

## 5. Removing the singularities

Put $\alpha=1/4$ and define
$$
 A_0(x)=\int_0^1\frac{z^{\alpha-1}}{1+xz}\,dz,\qquad
 B_0(x)=\int_0^1\frac{(1-y)^{-\alpha}-1}{x+y}\,dy.
$$
The identity
$$
 \int_0^1\frac{y^{-\alpha}}{x+y}\,dy=\lambda x^{-\alpha}-A_0(x)
$$
follows by integrating first to infinity using the beta integral $\pi/\sin(\pi\alpha)$, then substituting $z=1/y$ in the omitted tail. Since $v$ is symmetric and $\int_0^1 v=5/3$, this gives the continuous expression
$$
 \begin{aligned}
 R_0(x)&=M\left(A_0(x)+A_0(1-x)-B_0(x)-B_0(1-x)-\lambda\right)
            +(2M-16)\cdot5/3,\\
 R(x)&=R_0(x)+\sum_{h,p}\tfrac h2 J_{\rho_{hp}}(x),\\
 J_\rho(x)&=F(x+\rho)-F(x-\rho),\qquad
 F(x)=\tfrac43(x^{3/4}+1-(1-x)^{3/4})-x.
 \end{aligned}
 \tag{7}
$$
Extend $F(x)=\int_0^x v$ constantly outside $[0,1]$.

Only $0\le x\le1/2$ is needed. The function $B_0$ is convex and $A_0''\le2/(2+\alpha)$, so $R_0''\le16M/9<22$ in the interior. By continuity, on each subinterval of length $h_0$ the base term $R_0$ is bounded below by the smaller endpoint value minus $22h_0^2/8$, by subtracting a quadratic to obtain a concave function. Also each $J_\rho$ is bounded below by its smaller endpoint value. Indeed it is nondecreasing up to $\rho$ on this half interval, and nonincreasing thereafter because $v(x+\rho)\le v(x-\rho)$ for $\rho\le x\le1/2$ by symmetry and monotonicity.

## 6. Exact arithmetic and replay

Run the three scripts from this directory with Python 3.9 or later.

~~~sh
python3 -IB gaps.py
python3 -IB audit.py
python3 -IB presscheck.py
~~~

For the first bound the first two scripts divide $[0,1/2]$ into 256 equal cells. On each they bound $R$ below by summing the five window minima and the base estimate from Section 5. They bound the contribution to $Z$ above by dividing the cell mass, computed from $F$, by this positive lower bound. Double by symmetry. All decisions use rational or integer arithmetic.

[gaps.py](gaps.py) encloses $\lambda$ using alternating arctangent bounds in Machin's formula for $\pi$. Two series with nonnegative terms are
$$
 A_0(x)=\frac1{1+x}\sum_{m\ge0}
 \left(\frac{x}{1+x}\right)^m \int_0^1 z^{\alpha-1}(1-z)^m\,dz,\qquad
 B_0(x)=\sum_{m\ge1}\frac{(1+x)^{-m}}{m(4m-1)}.
$$
They follow from geometric expansions about $z=1$ and $y=1$, respectively. The verifier keeps 20 terms for a lower bound on $A_0$. For $B_0$ it rounds powers and summands up to multiples of $10^{-12}$ and bounds the tail after $m=2048$ by $(1+x)^{-m}/(3m)$ using $k(4k-1)\ge3k^2$. For $F$ it brackets each power $x^{3/4}$ using two integer square roots and verifies by fourth powers. Each power is rounded down with error below $10^{-12}$. Since they enter with opposite signs, padding $F$ by $2\cdot10^{-12}$ in both directions suffices.

Finally $Q$ decreases up to 1, and $Q(s)\ge M/s-2\ge(3.4557)^2/s$ for $0<s\le1/256$. The integral of $a(Q)$ from 0 to $1/256$ is at least $3.4557/8$. Use right sums with step $1/131072$ up to 1, then double by symmetry. At each node an integer square root proposes the active $k$, both inequalities defining activity are verified, and the resulting rational value is rounded down to a multiple of $10^{-12}$.

## 7. Independent quadrature and controls

[audit.py](audit.py) checks the same inequalities with different enclosures at the nodes. It uses $\pi<355/113$ from the positive integral
$$
 \int_0^1 \frac{x^8(1-x)^8(25+816x^2)}{1+x^2}\,dx=9940-3164\pi
$$
verified by polynomial division. In $A_0,B_0$ substitute a fourth power and one minus a fourth power, respectively. The two integrands on $[0,1]$ become
$$
 \frac4{1+xz^4},\qquad
 \frac{4z^2}{1+z+z^2+z^3}\frac{1-z^4}{1+x-z^4}.
$$
Use 8192 equal cells. The first integrand decreases, so right endpoints give a lower sum. For the upper bound on the other, evaluate its increasing first factor at the right endpoint and the decreasing second factor at the left. The code rounds these bounds outwards to multiples of $10^{-10}$ and evaluates masses by integer bisection on the powers in $F$. For the envelope it uses right sums on the mesh $(j/524288)^2$ up to 1 and doubles. It tests the integers on either side of $\sqrt{Q}$, since the objective decreases to that point and then increases.

The two lower bounds on $Z^{-1}$ exceed $30.0185$ and $30.0163$, respectively. The integral lower bounds exceed $14.0090$ and $14.0094$. The audit also checks the discrete transfer on all 145 Sidon sets contained in $[0,11]$ with minimum 0 and at least two elements. It requires the original verifier to reject a raised Schur target of 31 and a multiplier reduced to 11. These checks concern the arithmetic and small examples. The limit argument and analytic inequalities require mathematical review.
