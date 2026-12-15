# All coefficient signs for sufficiently large complete graphs

This is a proposed asymptotic answer to the stronger graph-series question in [Sokal's research programme, pp. 6–7](https://www.homepages.ucl.ac.uk/~ucahad0/sokal_EPSRC_research.pdf#page=6). The order threshold is ineffective. The degree of the Taylor coefficient is unrestricted.

Write $C_n(v)$ for the generating polynomial of connected simple graphs on $n$ labelled vertices by edge count, and put
$$
 T_n(q)=\frac{C_n(q-1)}{(q-1)^{n-1}},\qquad
 \widehat C_n(q)=\frac{(-1)^{n-1}C_n(q-1)}{(n-1)!},\qquad
 A_n(q)=\widehat C_n(q)^{1/n}.
$$
Take the branch with $A_n(0)=1$. In fact $C_n(-1)=(-1)^{n-1}(n-1)!$ by the exponential formula at $q=0$.

**Claim.** For all sufficiently large $n$, simultaneously for every integer $m\ge1$,
$$
 [q^m]A_n(q)<0 .
$$
Consequently $1-A_n$ is the generating function of a probability law on the positive integers, since $A_n(1)=0$. All coefficients of positive degree of $\widehat C_n^{-a}$ are strictly positive for every $a>0$, by the binomial expansion.

We use the [uniform Airy estimate](edge.md), the asymptotic [reliability argument](reliability.md) for both its local zero count and its eventual zero-freeness on $|q|\le1$, and the [reciprocal sign proof](inverse.md) including its third-derivative inequality. The final input is the [Airy profile check](sign_bounds.md), established using the first three sections below without the coefficient conclusion. A direct third-derivative inequality for $A_n$ would run into a negative band at the Airy scale. Integrating against $1-\cos(m\theta)$ lets a positive interval near the origin dominate that band for every frequency.

## 1. Notation and smoothness at the Airy scale

Let $z_j(q)$ be the zeros of the deformed exponential in increasing modulus, with multiplicities, and put
$$
 \eta=-1/z_1,\qquad
 d_j=2^{-1/3}a_j,\quad \operatorname{Ai}(-a_j)=0,\quad
 0<a_1<a_2<\cdots.
$$
All complex powers near the right half-plane use principal arguments. Write $D=q\partial_q=i\partial_\theta$ on $q=e^{-i\theta}$. Set
$$
 N=n^{3/2},\quad p=1-1/n,\quad
 c_n=\left(\frac{n^{n-2}}{(n-1)!}\right)^{1/n}\to e,\quad
 M_n(s)=\frac{T_n(e^{-s/N})}{n^{n-2}}=\mathbb E e^{-sY_n},
 \qquad \mu_n=\mathbb E Y_n .
$$
Here $Y_n=X/n^{3/2}$ is the nonnegative random variable given by tree activity in the reliability argument. Write $s=iu$ for real $u$, and $q=e^{-s/N}=e^{-i\theta}$, with $\theta=u/N$. It suffices to analyze $0\le\theta\le\pi$ by real symmetry.

On this half-circle, as $\theta=h^3\downarrow0$,
$$
 \eta(e^{-i\theta})=e(1-e^{-i\theta})
        \big(1-d_1(i\theta)^{2/3}+O(\theta)\big),
 \qquad H(\theta)=\log\frac{e(1-e^{-i\theta})}{\eta(e^{-i\theta})}
      =d_1(i\theta)^{2/3}+O(\theta).
 \tag{1}
$$
Both expansions are smooth in $h$ up to $h=0$, in the sense that Taylor expansion to any fixed order with differentiated remainders is valid. To verify this directly, use the integral in the [small-arc third-derivative certificate](derivative.md). There the zero is written $u_1=\exp(h^2 w(h))$ in the scaled zero variable, and
$$
 \eta=i h^3\exp(1+i h^3/2-h^2 w(h)).
$$
The exponent of its defining integral, after the cancellation of apparent singularities, is a sum of polynomial factors in the integration variable $x$ times $e^{h^2 w}$ and entire divided differences $\varphi_k(ihx)$, or their products. Every fixed parameter derivative grows at most polynomially in $|x|$ along the two rays by the integral formula for $\varphi_k$, since $\Re(ihx)\le0$. The bound $e^{-4t}$ for the integrand beyond $t=12$ in that certificate works for all these fixed derivatives after multiplication by a polynomial. Thus all derivatives extend continuously to the endpoint. The limiting root is simple by the Airy limit or the slope certificate there. The implicit derivatives of $w$ exist to every fixed order and have finite limits at 0. The leading coefficient in (1) follows from the Airy zero expansion.

In particular $H^{(j)}(\theta)=O_j(\theta^{2/3-j})$ near 0 for every fixed $j$, and $\eta$ has angular derivatives of orders $j\le3$ bounded by $O_j(\theta^{1-j})$. Its third derivative satisfies the stronger $O(\theta^{-4/3})$. Away from 0 these estimates persist with enlarged constants by smoothness of the simple branch.

## 2. Uniform tree moments

The [moment calculation](reliability.md) gives $\mu_n\to\mu=\sqrt{\pi/8}$ and $\mathbb E Y_n^2\to5/12$. We will also use
$$
 \mathbb E Y_n^r=O_r(1)\quad\text{for each fixed integer }r\ge1,\qquad
 \limsup_n\mathbb E Y_n^3<0.315.
 \tag{2}
$$
Here is an elementary justification. For $r\ge3$, the $r$-th falling factorial moment of $X$ equals $r!$ times the number of connected labelled graphs with $n-1+r$ edges divided by $n^{n-2}$. Strip pendant trees and contract maximal paths of internal degree-two vertices. The resulting connected multigraph, loops allowed, has minimum degree three, with at most $2(r-1)$ vertices and at most $3(r-1)$ edges by counting excess. There are only finitely many such multigraphs for fixed $r$. With $T=xe^T$ the rooted tree series, each can be decorated by a rooted tree at each vertex and a sequence of rooted trees on each edge. Allowing all sequences gives a coefficientwise upper bound by a fixed sum of constants times $T^v/(1-T)^l$ for $l\le3(r-1)$.

For precision in the cubic case, number the $v$ vertices, and at vertex $i$ number the $d_i$ incident half-edges. Pair all half-edges and orient each pair by its fixed labels for inserting the sequence. For simple final graphs each graph contributes $v!\prod d_i!$ labelings when all ordered degree lists are included, with the division by $\prod d_i!$ done for each list. Indeed the incidences in a simple expanded graph are distinguished by the neighbors at each vertex. This reasoning includes both orientations of a loop. Dropping connectedness of the pairing and all simplicity restrictions only increases the upper bound. Thus for $r=3$, the only term with $l=6$ has $v=4$, all degrees three. Its coefficient is bounded by
$$
 \frac{11!!}{4!(3!)^4}.
$$
For $R_j=(n)_j/n^j$ the Lagrange inversion identity $n![x^n]T^j=n^{n-1}jR_j$ and $R_j\le e^{-j(j-1)/(2n)}$ show that such a term, divided by $n^{n-2}$, contributes $O(n^{1+(l+1)/2})$. This is $O(n^{3r/2})$ as needed. For $r=3$ the term with $l=6$ alone can survive normalization, and the same Gaussian Riemann sum gives
$$
 \limsup_n\mathbb E Y_n^3
 \le 6\frac{11!!}{4!(3!)^4}\frac1{5!}\int_0^\infty t^6 e^{-t^2/2}\,dt
 <0.315.
$$
Lower factorial moments make vanishing contributions here. This proves (2).

## 3. The two limiting functions

On $q=e^{-iu/N}$ write
$$
 R_n(u)=\frac{\widehat C_n(q)}{\eta(q)^n}
       =\sum_{j\ge1}(z_1(q)/z_j(q))^n
       =\frac{\kappa_n M_n(iu)}{N(1-q)}\exp(nH(\theta)),
 \qquad
 \kappa_n=\frac{N n^{n-2} e^{-n}}{(n-1)!}\longrightarrow\frac1{\sqrt{2\pi}} .
 \tag{3}
$$
The power sum is from the Hadamard product. In (3) a continuous logarithm for $H$ along the half-circle suffices.

For fixed $u>0$, the Airy expansion and the local count in Section 2 of the reliability argument imply
$$
 R_n(u)\to 1+r(u)=\sum_{j\ge1}\exp(-(d_j-d_1)(iu)^{2/3}).
$$
For clarity, the strip estimate there is summable from any sufficiently large starting strip for every fixed $n|\theta|^{2/3}=u^{2/3}>0$. Indeed its tail is bounded by a constant times $\sum_{k\ge K}(k+2)^{3/2}e^{-u^{2/3}(k/2-C)}$, and the region outside the local count contributes $O(|\theta|^{-1}e^{-cn})$. The count bounds the number below any fixed strip. Hence passage from fixed-index limits to the sum is justified.

Using (1) in (3) now gives
$$
 M_n(iu)\to M(iu)=\sqrt{2\pi}\,iu\sum_{j\ge1}e^{-d_j(iu)^{2/3}},\qquad M(0)=1 .
 \tag{4}
$$
The convergence is smooth on compact $u$-intervals including 0. Indeed (2) bounds derivatives of every fixed order uniformly there, so compactness and uniqueness of the pointwise limit give convergence with every fixed number of derivatives. In this proof primes on functions of $s=iu$ denote derivatives with respect to $s$, equivalently $-i$ times differentiation in $u$.

## 4. Uniform derivative tails

For some $c>0$ and fixed $U$ sufficiently large we have, for $U\le u\le\pi N$,
$$
 \left|\left(\frac d{du}\right)^j(R_n(u)-1)\right|
 \le C e^{-c u^{2/3}}\qquad(0\le j\le3).
 \tag{5}
$$
First take $j=0$. Near $q=1$ the Airy expansion of the first two zeros gives $|z_1/z_2|\le\exp(-c_0|\theta|^{2/3})$. Bound half the power of each ratio by this estimate and sum the remaining powers by the same local strip count as above with exponent $n/2$. The latter sum is uniformly bounded for $n|\theta|^{2/3}\ge U^{2/3}$. In the distant region the factor $|\theta|^{-1}$ is at most $N/U$ here. Away from $q=1$, compactness, the strict modulus gap and the uniform bound on the sum of squared inverse zero moduli give $O(e^{-c_1 n})$. This proves the value bound.

To differentiate it, note that (3) gives for any fixed $k$ the crude bound
$$
 |R_n^{(k)}(u)|\le C_k e^{C_* u^{2/3}}\qquad(U\le u\le\pi N)
$$
with the same $C_*$ for all $k$. In fact the exponent $nH(u/N)$ has real part $O(u^{2/3})$ and $k$-th derivative $O_k(u^{2/3-k})$ for $k\ge1$. The derivatives of $1/(N(1-q))$ are $O_k(u^{-1-k})$, and those of $M_n(iu)$ are bounded by (2).

For an elementary interpolation argument, on an interval of length $\delta\le1$ on one side of $u$, Taylor-expand to order $k-1$ at $u$ and interpolate at $k$ equally spaced points. This gives
$$
 |f^{(j)}(u)|\le C_k(\delta^{-j}\sup|f|+\delta^{k-j}\sup|f^{(k)}|)
 \qquad(j<k).
$$
Apply it to $f=R_n-1$ with $\delta=e^{-a u^{2/3}}$, first taking $a>0$ small enough to keep exponential decay in the first term for $j\le3$, then taking $k$ so large that $(k-3)a>C_*$. Shifting the argument by at most one changes $u^{2/3}$ by a bounded amount. This proves (5).

## 5. Small degrees agree exactly

[Sokal, p. 6](https://www.homepages.ucl.ac.uk/~ucahad0/sokal_EPSRC_research.pdf#page=6)
already states the equivalent approximation for the reciprocal.
We include an elementary derivation. For every $n$ one has
$$
 A_n(q)=\eta(q)+O(q^n)\quad(q\to0).
$$
Indeed set $Q(z,q)=E_q(-z)/(1-\eta(q)z)$. Modulo $q^{k+1}$ the
numerator is a polynomial in $z$ of degree at most $k+1$, and it
vanishes at $1/\eta$. Since $\eta(0)=1$ the leading coefficient of
the linear divisor is a unit. Its quotient is a polynomial of degree
at most $k$. Thus $[q^k]Q$ has degree at most $k$ for all $k$, and
$Q(z,0)=1$. The same degree bound holds for $\log Q$ by multiplication.
The exponential formula now gives
$$
 \widehat C_n=-n[z^n]\log E_q(-z)=\eta^n+O(q^n).
$$
Taking the normalized root gives the assertion. This handles
$1\le m<256$ for large $n$ using just the finite coefficient check in
[inverse.py](inverse.py).

## 6. The Fourier kernel

On $q=e^{-i\theta}$ write $D=i\partial_\theta$ and
$P(\theta)=\sum_{k=1}^{255} p_k\cos(k\theta)$ as in the reciprocal
sign proof. For $m\ge256$ we have the exact identity
$$
 -\frac{\pi m^3}{2}[q^m]A_n
 =\int_0^\pi(\Re D^3 A_n+P)(1-\cos(m\theta))\,d\theta .
 \tag{K1}
$$
To check it, set $V=\Im A_n(e^{-i\theta})-\sum_{k=1}^{255}
p_k\sin(k\theta)/k^3$. Then $V'''=\Re D^3 A_n+P$. Integrate by
parts three times, using $V(\pi)=V''(\pi)=0$ by real symmetry.
At zero the terms are $O_n(\theta^p)$, since
$V^{(j)}=O_n(\theta^{p-j})$ for $j\le3$ by
$A_n=c_n(1-q)^p(T_n/n^{n-2})^{1/n}$ and $T_n(1)>0$, and the
kernel has a double zero. The remaining sine integral is the Taylor
coefficient by continuity on the closed disk.

Put
$$
 L_n(u)=\frac{u^2}{e n^2}(\Re D^3 A_n(e^{-iu/N})+P(u/N)),\quad
 K(v)=\left(\frac{\sin(v/2)}{v/2}\right)^2,\qquad \lambda=m/N.
$$
After changing variables, the right side of (K1) is a positive
constant times $\int_0^{\pi N} L_n(u)K(\lambda u)\,du$.

## 7. Limiting profile and numerical input

Use $s=iu$, $M$ as in (4), and write
$$
 L(u)=1+\Re\big[s^2(s\log M(s))'''\big]_{s=iu},\quad
 a_*=(5/2)^{3/2},\quad b_*=(9/2)^{3/2},\qquad L_-=\max(0,-L).
$$
The [Airy profile check](sign_bounds.md) gives $M(iu)\ne0$ on the entire nonnegative axis and
$$
\begin{gathered}
 L(u)>0\quad(u\notin[a_*,b_*]),\qquad
 L(u)>5/8\quad(0\le u\le2),\\
 \int_0^{a_*} L(u)\,du>9/4,\qquad
 \int_{a_*}^{b_*} L_-(u)\,du<23/16,\qquad
 \int_{a_*}^{b_*} L_-(u)u^{-2}\,du<3/64 .
\end{gathered}
\tag{K2}
$$

## 8. Passing to finite $n$

On compact intervals of $u>0$, $L_n\to L$ uniformly. To see this,
write $w=N(1-e^{-s/N})$, so
$$
 A_n(e^{-s/N})=c_n N^{-p}w^p M_n(s)^{1/n}.
$$
Use the logarithm of $M_n$ from $M_n(0)=1$. By (K2) and smooth
compact convergence of $M_n$, the logs converge with three derivatives
on the compact portion of the imaginary axis in question. Also
$w=s+O(1/N)$ with three derivatives there. Consequently away from zero,
with three derivatives,
$$
 n(w^p M_n(s)^{1/n}-s)\longrightarrow s(\log M(s)-\log s).
$$
Now $D=-N\partial_s$, $N^{3-p}/n^2=nN^{1-p}$,
$N^{1-p}\to1$ and $(s\log s)'''=-1/s^2$. These identities give
precisely $L_n\to L$.

Near zero set $B_n=(w/s)^p M_n^{1/n}$. Uniformly for $0\le u\le1$
and sufficiently large $n$ we have $B_n(0)=1$ and $B_n^{(j)}=O(1/n)$
for $1\le j\le3$, by the same compact convergence and the removable
quotient $w/s$. Using $n p(p-1)(p-2)=p(1+1/n)$, we get
$$
 L_n(u)=\frac{c_n}e N^{1-p} u^{-1/n}
 \left[p(1+1/n)\cos\frac{\pi}{2n}+O(u)\right]+O(u^2/n^2).
$$
In particular $L_n\ge 3/4$ on some fixed interval $(0,\epsilon]$
for all sufficiently large $n$.

Finally $L_n>0$ throughout $U\le u\le\pi N$ for $U$ large and
$n$ sufficiently large. In fact the reciprocal proof gives a
uniform lower bound
$$
 \Re D^3\eta(e^{-i\theta})+P(\theta)\ \ge\ c\,\theta^{-4/3}
 \qquad (0<\theta\le\pi)
$$
for some $c>0$, by its small-arc estimate and strict positivity on
compact arcs. By (5) and
$A_n=\eta\exp((\log R_n)/n)$,
$$
 |D^3(A_n-\eta)|\le C n^2 u e^{-c' u^{2/3}}
 \quad (U\le u\le\pi N).
$$
Here the log on this arc is the small one, agreeing at $q=-1$ by
reality, normalization and absence of zeros on the real segment.
To get the estimate differentiate in $u$ three times using
$|\partial_u^j\eta|\le C u^{1-j}/N$ for $0\le j\le3$, and multiply
by $N^3$. Since $\theta^{-4/3}=n^2 u^{-4/3}$ the error is dominated
for large $U$.

It follows that, for all sufficiently large $n$, $L_n>0$ outside
$[a_*,b_*]$ on its domain and $L_n>3/5$ on $(0,2]$. The two strict
upper bounds on negative integrals in (K2) transfer directly by
uniform convergence. Also $\int_0^{a_*} L_n>9/4$ eventually by Fatou's
lemma, using nonnegativity there.

## 9. All frequencies at once

For $0<\lambda\le1/2$, $K(\lambda u)\ge0.7$ on $[0,a_*]$ since
$a_*<4$ and $\sin(1)^2>0.7$. Since $0\le K\le1$ everywhere, the
weighted integral in (K1), after the change of variables, is at least
$$
  0.7\cdot9/4-23/16>0 .
$$
For $\lambda\ge1/2$, $K(\lambda u)\ge0.9$ on
$[0,1/\lambda]\subset[0,2]$. On the negative portion use
$K(\lambda u)\le4/(\lambda u)^2$. This gives the lower bound
$$
 \frac{0.9\cdot(3/5)}{\lambda}
      -\frac{4\cdot(3/64)}{\lambda^2}>0.
$$
Both kernel inequalities follow from monotonicity of $\sin t/t$
on $[0,1]$ and Taylor bounds at $1$ and $1/2$. This proves every
sign in the claim.
