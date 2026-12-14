# Deterministic derivative zeros at arbitrarily slow superlinear growth

This is a candidate strengthening of known constructions for [Erdős 906](https://www.erdosproblems.com/906). See the references below for earlier existence claims, a random order-one example, and precedents for the method. No priority claim is intended. See [the general schedule theorem](binomial.md) for irregular rates. The argument through the envelope criterion is independent of [the spiral estimate](spiral.md). A final comparison explains how that estimate gives extra information for slowly increasing slopes. See also [the mesh bound and its converse](fourier.md).

Write $Z(g)$ for the zero set of $g$, $\nu(g)$ for the counting measure with multiplicity, $M_f(r)=\max_{|z|=r}|f(z)|$, and $dA$ for planar area. Property (C) means every nonempty open disk meets $Z(f^{(n)})$ for every sufficiently large $n$. Failure on a single disk gives a subsequence missing that disk, so this is exactly the all-subsequences condition in #906. We require $f$ to be transcendental.

## Statement

Let $L_j>0$, with

$$
 L_j\to\infty,\qquad L_j=o(j),\qquad
 |\log L_{j+1}-\log L_j|\le A/j
$$

eventually, for some constant $A$. No monotonicity is needed. Define $A_0=1$, $A_j=\prod_{s=1}^j L_s$. Suppose $|\xi_m|\le1$ and for some $a>0$ and every nonnegative integer $h$,

$$
 \sup_{b\ge0}\left|\sum_{m=b}^{b+N-1}
 (\xi_{m+h}\overline{\xi_m}-a\,\mathbf1_{h=0})\right|=o_h(N)
 \quad (N\to\infty).
 \tag{1}
$$

Then

$$
 f(z)=\sum_{j\ge0}\xi_j A_j\frac{z^j}{j!}
 \quad\text{satisfies}\quad
 \frac1{L_n}\log\frac{|f^{(n)}(z)|}{A_n}
 \longrightarrow |z|\quad\text{in }L^1_{\rm loc}(\mathbb C).
 \tag{2}
$$

In particular,

$$
 \frac{\nu(f^{(n)})}{L_n}\ \longrightarrow\
 \frac{dA(z)}{2\pi |z|}\qquad\text{locally weakly}.
 \tag{3}
$$

Thus (C) holds. The same $f$ works simultaneously for all fixed targets $w\in\mathbb C$ with $Z(f^{(n)}-w)$ in place of $Z(f^{(n)})$. In fact (2) and (3) hold with $f^{(n)}-w_n$ for any $\log^+(|w_n|/A_n)=o(L_n)$, with $\log^+0=0$.

Examples include $\xi_m=\exp(i\pi\alpha m^2)$ for **any irrational** $\alpha$, since for $h>0$ the sum in (1) is geometric with ratio $\exp(2\pi i\alpha h)$. The real choices $\cos(\pi\alpha m^2)$ and Rudin–Shapiro signs are treated below.

## Proof

The series is majorized by an entire series by $L_j=o(j)$, and (1) at $h=0$ guarantees infinitely many nonzero coefficients. Put $T=L_n$. On $|z|=r$ the terms of $g_n=f^{(n)}/A_n$ are $\xi_{n+j}W_j(r)e^{ij\arg z}$, where

$$
 W_j=W_j(r)=\frac{r^j}{j!}\prod_{s=1}^j L_{n+s},
 \qquad D_j=\frac{W_j}{W_{j-1}}=\frac{rL_{n+j}}{j}\quad(r>0).
$$

Fix $R>0$. For all large $n$, on $1\le j\le\varepsilon n$ with $\varepsilon>0$ sufficiently small in terms of $A$,

$$
 L_{n+j}\le 2T,\qquad
 \frac{1}{4j}\le \log(D_j/D_{j+1})\le \frac{2}{j}.
 \tag{4}
$$

Indeed $\left|\log(L_{n+j}/T)\right|\le Aj/n$ and the log ratio in (4) differs from $\log(1+1/j)$ by at most $A/n$. For $j>\varepsilon n$, $D_j=o_R(1)$ uniformly for $0<r\le R$, by $L_m=o(m)$ and $(n+j)/j\le 1+1/\varepsilon$. Consequently $D_j\le1/2$ for $j>K T$ with any fixed $K>4R+1$, eventually. Up to $K T$ we have

$$
 W_j=\frac{(rT)^j}{j!}\exp O_A(j(j+1)/n).
$$

The geometric tail and the exponential series give the uniform bound

$$
 \log|g_n(z)|\le\log\sum_{j\ge0} W_j(|z|)\le T|z|+o_R(T)
 \qquad (|z|\le R).
 \tag{5}
$$

For fixed $0<r\le R$ let $k$ be the last maximizing index of $W_j$. Unimodality follows from (4) and the tail bound. We have $k\sim rT$ by $D_j=(rT/j)(1+o_R(1))$ up to $K T$. Comparing with $j=\lfloor rT\rfloor$ and using Stirling gives $\log W_k\ge rT-o_r(T)$. Also $\log D_k=O(1/k)$ by the crossing at $k$, so (4) gives $W_{k+m}\ge c W_k$ for $|m|\le\sqrt{k}$, with some absolute $c>0$. Thus

$$
 S=\sum_j W_j^2\ge c'\sqrt{k}\,W_k^2.
 \tag{6}
$$

For the measures $|g_n(re^{i\theta})|^2 d\theta/(2\pi S)$ and each $h\ge0$ the $h$-th Fourier coefficient minus $a\,\mathbf1_{h=0}$ is

$$
 \frac{1}{S}\sum_{j\ge0}(\xi_{n+j+h}\overline{\xi_{n+j}}-a\,\mathbf1_{h=0}) W_{j+h}W_j.
 \tag{7}
$$

For $\delta>0$, (1) bounds the sum of the centered products on **any** interval of length $s$ by $\delta s+C_{\delta,h}$. Put $V_j=W_{j+h}W_j$ extended by zero to negative $j$. Then $\sum_j V_j\le S$ by Cauchy–Schwarz and $\sum_j |V_{j+1}-V_j|\le4W_k^2$ by unimodality of each factor. Decompose the positive superlevel set $\{j:V_j>t\}$ into integer intervals. Its total length integrated in $t>0$ is $\sum_j V_j$, and its number of intervals integrated in $t$ is half the variation, by counting crossings of each level. Integrating the interval estimate bounds (7) in modulus by $\delta+2C_{\delta,h}W_k^2/S$. Let $n\to\infty$, then $\delta\downarrow0$. This proves weak convergence to $a\,d\theta/(2\pi)$ by trigonometric polynomial approximation.

Every fixed nonempty open subarc therefore has a point with $|g_n|\ge c_{\rm arc}\sqrt S$ for all large $n$. There $T^{-1}\log|g_n|\ge r-o(1)$. Replacing $g_n$ by $g_n-w_n/A_n$ under the stated growth bound leaves (5) and these lower witnesses at fixed $r>0$ unchanged at the displayed precision.

Here is a direct $L^1$ argument. Let $u_n$ be the corresponding normalized log modulus. On the disk of radius $R+4$, (5) bounds $u_n$ above by $|z|+\delta_n$ with $\delta_n\downarrow0$. For $0<\varepsilon<1$, cover $\{|z|\le R\}$ by $O_R(\varepsilon^{-2})$ disks $D(z,\varepsilon)$ with fixed nonzero centers in $\{|z|\le R+1\}$. For every center there is a point $v=v_n$ on its centered-at-zero circle with $|z-v|<\varepsilon$ and $u_n(v)\ge |v|-o(1)$. By nonnegativity and the area submean inequality,

$$
 \int_{D(z,\varepsilon)} (|\zeta|+\delta_n-u_n(\zeta))\,dA
 \le \int_{D(v,2\varepsilon)} (|\zeta|+\delta_n-u_n(\zeta))\,dA
 \le 4\pi\varepsilon^2(2\varepsilon+o(1)).
$$

Summing over the fixed finite cover and sending $\varepsilon\downarrow0$ after the limsup proves (2). The distributional identities $\Delta\log|g|=2\pi\nu(g)$ for nonzero holomorphic functions and $\Delta|z|=1/|z|$ give (3). The flux through a shrinking circle about zero tends to zero, so there is no extra atom. Positivity upgrades convergence on smooth tests to convergence on compactly supported continuous tests by a smooth cutoff and uniform approximation. Every nonempty disk has positive limit mass and null boundary.

## Explicit real coefficients

For $\xi_j=\cos(\pi\alpha j^2)$ with irrational $\alpha$, the product-to-sum identity gives (1) with $a=1/2$. The difference phase is linear and sums geometrically for $h>0$, or is constant for $h=0$. The sum phase has the form $u_j=e^{2\pi i(\alpha j^2+\lambda j+\mu)}$ after exponentiation. On any $N$-interval replace $u_j$ by $H^{-1}\sum_{t=1}^H u_{j+t}$ at cost $O(H)$ in the sum. The mean squared modulus of this replacement is $1/H+O_{\alpha,H}(1/N)$ by expanding and summing the off-diagonal geometric progressions. Cauchy–Schwarz, first letting $N\to\infty$, then $H\to\infty$, gives the required uniform $o(N)$.

Define $r_0=1,\ r_{2j}=r_j,\ r_{2j+1}=(-1)^j r_j$. Write $c_h(j)=r_j r_{j+h}$, $d_h(j)=(-1)^j c_h(j)$. Group terms in pairs starting at even indices. The two pair sums for $c_h,d_h$ are

$$
\begin{array}{c|cc}
 h & c_h(2j)+c_h(2j+1) & d_h(2j)+d_h(2j+1)\\\hline
 2q &(1+(-1)^q)c_q(j)&(1-(-1)^q)c_q(j)\\
 2q+1&(-1)^q d_q(j)+d_{q+1}(j)&(-1)^q d_q(j)-d_{q+1}(j).
\end{array}
$$

At $h=1$, $d_0(j)=(-1)^j$ has interval sums bounded by 1. Removing at most two endpoints, the maximum absolute interval sum of $c_1,d_1$ on intervals of length at most $N$ is at most 3 plus that on intervals of length at most $\lfloor N/2\rfloor$. This gives $O(\log(2N))$. For every $h>1$ the right sides use strictly smaller positive lags, so induction gives $O_h(\log(2N))$, uniformly in the starting point. This proves (1).

## Matched growth and arbitrary envelopes

If $L_j\ge1$ is nondecreasing, diverges and $L_{j+1}-L_j\le A/j$ eventually, then

$$
 \log M_f(r)\sim r L_{\lfloor r\rfloor}.
 \tag{8}
$$

Put $s=\lfloor r\rfloor,\ L=L_s$ and $J=\lceil4rL\rceil$. We have $L_J\le L+O(1+\log L)$. The terms through $J$ are bounded in sum by $\exp(rL_J)$. Their tail is bounded by a geometric series with ratio $1/2$, since $L_j/j$ decreases eventually by the increment bound and $L_j>A$. By (1) at lag zero there exists $m=\lfloor rL\rfloor+O(1)$ with $|\xi_m|\ge\sqrt{a/2}$. The Cauchy coefficient inequality gives $M_f(r)\ge\sqrt{a/2}\, A_m r^m/m!$, and $\log A_m\ge (m-s)\log L$. Stirling's formula proves (8).

For **any** positive envelope $\Omega(r)\to\infty$, monotone or otherwise, set

$$
 B_j=\max\left(1,\tfrac12\inf_{t\ge j}\Omega(t)\right),\qquad
 L_1=1,\quad L_{j+1}=\min(B_{j+1},L_j+1/j).
$$

The $L_j$ are nondecreasing since $B_j$ is. They tend to infinity by divergence of the harmonic series after $B_j$ exceeds any proposed bound. Then $L_j=O(\log(2j))$, so (8) gives an example with (C), real coefficients if desired, of order one and infinite type with $\log M_f(r)\le r\Omega(r)$ eventually. Separately $L_j=j^\beta$ for $0<\beta<1$ gives examples of any order $p=1/(1-\beta)>1$ with $\log M_f(r)\sim r^p/p$. Indeed the majorant terms $r^j/(j!)^{1/p}$ peak at $j=\lfloor r^p\rfloor$ and decay geometrically after $2^p r^p$. Stirling gives the claimed main log term, and (1) at zero supplies a coefficient within bounded distance of the peak for the lower bound.

## Necessary growth and a lower bound on mesh

For every transcendental entire $f(z)=\sum a_j z^j/j!$, let $n=n(R)$ maximize $\mu(R)=|a_n|R^n/n!$. Then $n(R)\to\infty$ as $R\to\infty$, since a later nonzero coefficient eventually dominates each fixed finite prefix. For $|z|<R$,

$$
 |f^{(n)}(z)/a_n|\le\sum_{j\ge0}\binom{n+j}{j}(|z|/R)^j
 =(1-|z|/R)^{-n-1}.
$$

For any fixed $K>0$ and $R\ge4K$, Jensen's formula at $2K$ yields

$$
 \nu(f^{(n)})(\{|z|\le K\})\log 2
 \le (n+1)\log(1-2K/R)^{-1}\le 4K(n+1)/R.
 \tag{9}
$$

Property (C) forces the left side to diverge with $n$, by packing arbitrarily many disjoint fixed disks inside. Thus $n(R)/R\to\infty$. Since $M_f(2R)\ge 2^n\mu(R)$ and $\mu(R)\to\infty$, necessarily

$$
 \lim_{r\to\infty}\frac{\log M_f(r)}{r}=+\infty.
$$

Together with the construction, this gives an exact envelope criterion. There exists a transcendental example satisfying (C) with $\log M_f(r)\le r\Omega(r)$ eventually if and only if $\Omega(r)\to\infty$.

Fix a bounded open disk $U$ and put $m_n(U)=\sup_{z\in U}\operatorname{dist}(z,Z(f^{(n)}))$, allowing infinity. If also $\Omega$ is nondecreasing and $f$ satisfies (C) and the growth bound above, then

$$
 m_n(U)\gtrsim_U \Omega(n)^{-1/2}\quad\text{for infinitely many }n.
$$

Indeed $2R\le n$ eventually at these maximal terms. By Cauchy's inequality $n\log 2\le\log M_f(2R)\le2R\Omega(n)$ for large $R$. In (9) take $K$ large enough to contain the unit neighborhood of $U$. At most $O_K(\Omega(n))$ zeros there are available to cover $U$ by disks of radius less than 1. Comparing areas gives the claim. For examples satisfying (3), the same area bound gives $m_n(U)\gtrsim_U L_n^{-1/2}$ for **all** large $n$.

Similarly $\log M_f(r)=O(r^p)$, $p>1$, implies $n=O(R^p)$, so (9) gives $m_n(U)\gtrsim_{f,U} n^{-(1-1/p)/2}$ infinitely often. This is attained in order of magnitude by the badly approximable examples in [the mesh note](fourier.md).

The same subsequence also exhibits the smaller central scale. Set $V=(n+1)/R$. For $|z|\le1/(8V)$, the absolute sum of the nonconstant terms of $f^{(n)}(z)/a_n$ is at most $e^{1/4}-1<1$. Thus there are no zeros there. For $1/V\le s\le K$, apply (9) at $2s$ to get $O(sV)$ zeros within $2s$. Covering the annulus $s/2<|z|<s$ by neighborhoods of these zeros requires radius at least $c\sqrt{s/V}$, with the bound automatic for radii larger than $s$. This holds simultaneously over that range of $s$. In the two growth settings above one may replace $V$ in the lower bounds by a constant times $\Omega(n)$ or $n^{1-1/p}$, respectively.

## Direct comparison with the fixed spiral

For $\xi_j=\eta^{j^2}$, $\eta=e^{i\pi\alpha}$, put $\omega=\eta^2$. The fixed series

$$
 F(w)=\sum_{j\ge0}\eta^{j^2}\frac{w^j}{j!}=E_\omega(\eta w)
$$

is the one in [the spiral calculation](spiral.md), with $E_\omega$ as in [the deformed exponential note](deformed.md). For $T=L_n=o(\sqrt n)$, uniformly on $|w|\le R T$ for any fixed $R$,

$$
 G_n(w)=\eta^{-n^2}\,\frac{f^{(n)}(\omega^{-n}w/T)}{A_n}
 =F(w)+O_R\!\left(\frac{e^{|w|}(1+|w|)^2}{n}\right).
$$

Indeed the $j$-th term acquires the positive multiplier $\prod_{s=1}^j(L_{n+s}/T)$. Its logarithm is $O_A(j(j+1)/n)$, so through $j=\lfloor\sqrt n\rfloor$ the multiplier differs from 1 by $O_A(j(j+1)/n)$. Summation against $|w|^j/j!$ gives the displayed error. At the cutoff both absolute terms are $O_A(2^{-\lfloor\sqrt n\rfloor})$ by Stirling, and subsequent absolute ratios are at most $1/2$ by the tail argument after (4) and $RT=o(\sqrt n)$.

Suppose $\alpha$ is badly approximable. On any fixed annulus $0<a\le |z|\le b<\infty$ in the original derivative plane the corresponding $|w|$ is comparable to $T$. In the normalization of [the perturbation estimate](spiral.md#5-perturbations-and-counting), the error is $O_{a,b}(T^{9/4}/n)$, hence $o(1)$ if $T=o(n^{4/9})$. If $T=O(n^{4/15})$, which includes all slopes used in the arbitrary-envelope construction, it is $O(T^{-3/2})$. Thus the individual zero refinement (6) there applies in the $w$ coordinate, using a slightly larger annulus for the approximation and mapping back by $z=\omega^{-n}w/T$. For larger slopes or the real cosine choice, [the moving-maximum calculation](fourier.md) works directly on the derivative terms.

## Prior work and scope

* [Hou, *Cofinite Zeros of High Derivatives*, Theorem 1.2 and §4](https://arxiv.org/pdf/2607.20816) gives a random Fock construction and identifies a quantifier gap in the contrary printed Theorem 1 of Boas and Reddy. [The #906 survey](https://erdosproblems.ai/wiki/problems/analysis/E0906) lists additional claims. In particular [He’s deterministic sparse Fock construction](https://erdosproblems.ai/wiki/problems/analysis/E0906/claims/2026_09_17_he) claims annular mesh $O(n^{-1/6})$ at order two. That page is a secondary source, and its linked formalization has not been checked here.
* [Kohlmeyer and Kruer, *Cofinite derivative zeros at the order-one threshold*, Theorems 2 and 10 and Proposition 3](https://hexagonmath.org/pdf/2611.00759v1) give a random witness with $\log M_f(r)=O(r\log r\log\log r)$, rule out finite exponential type, and obtain the same limiting density as (3) on their scale. The claim here concerns deterministic examples at every diverging envelope and the necessity of actual divergence, even along the liminf.
* [Eremenko and Ostrovskii, Theorem 3](https://arxiv.org/pdf/0710.2870) prove completely regular growth for the fixed factorial series with irrational quadratic phase. [Benatar, Borichev and Sodin, Theorem 1](https://arxiv.org/pdf/1908.09161) relate this to the Wiener spectrum. [Their later paper, especially Theorems 4a and 6a](https://arxiv.org/pdf/2104.04812#page=7) studies zero distribution for fixed smooth weights, including Diophantine quadratic phases and Golay–Rudin–Shapiro signs. Its discussion on p. 8 cites Nassif, Littlewood and [Tims](https://doi.org/10.1112/plms/s2-54.3.215) for earlier work on special phases including a slowly varying zero lattice. Our elementary argument uses uniform interval correlations because the Taylor coefficients and their window both change with derivative order.
