# An eventual zero-free theorem for complete graphs

This is a proposed consequence of the least-zero theorem and the uniform Airy analysis in this folder. The threshold is **ineffective**. A separate [effective argument](complete/README.md) handles every order.

For \(n\ge2\) let
\[
 C_n(v)=\sum_{G\ \mathrm{connected\ on}\ [n]} v^{|E(G)|},
 \qquad T_n(q)=C_n(q-1)/(q-1)^{n-1}.
\]
**Theorem.** For all sufficiently large \(n\), \(T_n(q)\ne0\) throughout \(|q|\le1\). Equivalently, apart from the trivial zero at 1, every zero of the all-terminal reliability polynomial of the complete graph \(K_n\) has modulus strictly less than 1, for all sufficiently large \(n\).

Indeed, writing \(p\) for the edge failure probability, the reliability polynomial is \(p^{\binom n2} C_n(1/p-1)\) with value 1 at 0. This is the large-order case of a question of Buys and Sokal. For context, including an asymptotic description on a large arc and the distinction from the false general Brown–Colbourn conjecture, see [the November 2026 Evidence Press preprint](https://evidencepress.org/releases/complete-graph-reliability-zeros/).

The proof uses two descriptions of the transition near \(q=1\). For \(n|\log q|^{2/3}\le2\), two moments of a random tree statistic suffice. On the other side of this threshold, the first zero dominates a power sum. Airy zero spacing supplies a strict margin at the join.

## 1. Two moments

The coefficients of \(T_n\) are nonnegative, with sum \(n^{n-2}\). To see this, totally order the edges and run Kruskal's algorithm on each connected graph. For a given output tree the graphs comprise the tree plus any subset of those extra edges which are larger than every edge on their tree path. This description follows by considering the first edge where a run would deviate from the prescribed choices. Thus each tree contributes \(q^X\), where \(X\) is its number of eligible extras. Sample the tree uniformly. Define \(Y_n=X/n^{3/2}\). Then
\[
 \mathbb E Y_n\longrightarrow\sqrt{\pi/8},
 \qquad
 \mathbb E Y_n^2\longrightarrow 5/12.
 \tag{1}
\]

Here is a direct verification. Let \(c(n,j)\) count connected labelled graphs on \(n\) vertices with \(j\) edges. Expanding at \(q=1\) gives
\[
 \mathbb E X=c(n,n)/n^{n-2},\qquad
 \mathbb E[X(X-1)]=2c(n,n+1)/n^{n-2}.
\]
Write \(T=xe^T\) for the rooted labelled tree exponential generating function. After stripping off pendant trees, a unicyclic graph has a cycle as its core. A bicyclic one has either two cycles meeting at a vertex, two vertex-disjoint cycles joined by a path, or three internally disjoint paths between two vertices. This follows by summing degree minus two in the core, which gives 2. Each vertex is decorated with a rooted tree. Thus the two exponential generating functions, respectively, are
\[
 \sum_{p\ge3} T^p/(2p),\qquad
 B(T)=\frac{T^5}{8(1-T)^2}+\frac{T^6}{8(1-T)^3}
 +\frac{T^2}{12}\left[\left(\frac T{1-T}\right)^3
                         +3\left(\frac T{1-T}\right)^2\right].
\]
The first two bicyclic factors of 8 account for the two cycle orientations and their interchange. In the last term there is at most one path with no internal vertices, and we divide by \(2\cdot3!\) for the ordered endpoints and paths.

By Lagrange inversion \(n![x^n]T^p=n^{n-1}p(n)_p/n^p\), with \((n)_p\) falling. For \(p/\sqrt n\to t<\infty\), \((n)_p/n^p\to e^{-t^2/2}\), with the upper bound \(e^{-p(p-1)/(2n)}\). Hence Riemann sums, using \([T^p]B(T)=5p^2/48+O(p)\), give (1) since
\[
 \tfrac12\int_0^\infty e^{-t^2/2}\,dt=\sqrt{\pi/8},
 \qquad \tfrac{10}{48}\int_0^\infty t^3 e^{-t^2/2}\,dt=5/12.
\]

Write \(q=e^{-\epsilon}\), \(\Re\epsilon\ge0\), \(\tau=|\epsilon|\), using the logarithm near 1. Put \(s=n^{3/2}\epsilon\). A Taylor expansion about \(\mathbb E Y_n\) with integral remainder gives
\[
 |T_n(q)|/n^{n-2}
 =|\mathbb E e^{-sY_n}|
 \ge e^{-|s|\mathbb E Y_n}-\tfrac12 |s|^2\operatorname{Var}Y_n.
\]
In fact the second derivative on the nonnegative real axis is bounded by \(|s|^2\). For \(|s|\le 2^{3/2}\) the limiting lower bound is at least \(e^{-\sqrt\pi}-4(5/12-\pi/8)>0.07\).

## 2. A uniform local count at the Airy scale

We record the needed strengthening of [the saddle analysis](edge.md). Use its coordinates \(u=-e^{1+\epsilon/2}\epsilon z\) and \(\lambda=2^{1/3}(u-1)/\epsilon^{2/3}\). Write \(\rho=\tau^{2/3}\). There exist absolute \(A,\delta>0\) such that for sufficiently small \(\tau>0\) and \(0\le x\le\delta\), counting multiplicities,
\[
 \#\{j: |u_j|\le1+x\}\le A(1+x/\rho)^{3/2}.
 \tag{2}
\]

First, zeros in this range satisfy \(|1-u|\le C(x+\rho)\). Otherwise there are sequences \(x,\tau\to0\) with \(|1-u|/(x+\rho)\to\infty\). We may take \(\Re\epsilon>0\) by perturbation and Rouché, with an arbitrarily small increase of \(x\). The saddle choice in Section 2 of the edge note still works, with \(d\ge c\sqrt{|1-u|}\) near 1, and \(d\) bounded away from zero when the limit of \(u\) differs from 1. In particular \(d/\tau^{1/3}\to\infty\), and \(\sigma=\log |u|\le x=o(d^2)\). The diagonal estimate (6) is unchanged, as is the horizontal estimate for \(\cos(\arg\epsilon)\ge1/2\). In the remaining horizontal estimate (7), replace the loss \(C\tau^{2/3}h\) by \(xh\). Absorb it into half the gain \(c\min(h^3,h)\) with an additive cost \(O(x^{3/2})=o(d^3)\) by maximizing \(xh-ch^3/2\) for \(0\le h\le1\). The resulting bound for the horizontal contribution is
\[
 O(\tau^{1/3})\exp\left(\frac{-d^3/3+o(d^3)}{\tau}\right)
 =o(\sqrt{\tau/d}).
\]
Cancellation is again impossible. This proves the localization.

Second, let \(F_\epsilon(\lambda)\) be the normalized entire function on the left of (4) in the edge note. For \(|u-1|\) sufficiently small we have
\[
 |F_\epsilon(\lambda)|\le C_1\exp(C_2|\lambda|^{3/2}).
\]
Indeed, in the two-ray integral the real exponent for \(r=|t+i|\le1\) is bounded above by \((-c r^3+|u-1|r)/\tau\) by (3). After rescaling this is at most \(-c'|v|^3+C_2|\lambda|^{3/2}\). For \(r\ge1\), take \(|u-1|<c/4\) so the exponential is bounded by \(e^{-cr/(2\tau)}\). These bounds hold up to the boundary by continuity. Also \(F_\epsilon(0)\to\operatorname{Ai}(0)>0\). All zeros counted in (2) are in the disk \(|\lambda|\le C_3(1+x/\rho)\) by localization. Take \(\delta,\tau\) small enough to use the growth bound on the double disk. Jensen's formula now gives (2).

For later use the global bound \(\#\{j: |u_j|\le r\}=O(r/\tau)\) follows directly from Jensen at the origin and \(|E_q(z)|\le e^{|z|}\).

## 3. Dominance of one summand

The exponential formula for labelled components gives \(C_n(q-1)=n![z^n]\log E_q(z)\). By the Hadamard product of order at most one, for \(n\ge2\)
\[
 C_n(q-1)=-(n-1)!\sum_j z_j(q)^{-n}.
 \tag{3}
\]
This holds also on \(|q|=1\) since a possible linear exponential factor drops out. At \(q=0\) there is just one zero. On every compact part of \(|q|\le1\) away from \(q=1\), the first summand dominates all the others together in absolute value for large \(n\). Indeed the unique simple least zero has bounded modulus and a uniform multiplicative gap there by continuity and compactness. The sum of \(|z_j|^{-2}\) is uniformly bounded by Jensen's linear count and a common zero-free disk at 0.

Suppose then \(q\to1,\ n\to\infty,\ n\rho\ge2\). We will show
\[
 \limsup \sum_{j\ge2}\left|\frac{u_1}{u_j}\right|^n <1.
 \tag{4}
\]
The tail is uniformly negligible in the limit. For details, \(\log|u_1|\le C_0\rho\) for small \(\tau\). In the strips
\(1+k\rho\le|u_j|\le1+(k+1)\rho\) with \((k+1)\rho\le\delta\le1\) and \(k>2C_0\), (2) bounds the sum by
\[
 A(k+2)^{3/2}\exp[-n\rho(k/2-C_0)].
\]
The summed bound tends to zero as the starting \(k\) tends to infinity. The remaining region \(|u_j|\ge1+\delta/2\) contributes \(O(\tau^{-1}e^{-c_\delta n})=o(1)\) by the global count in dyadic annuli and \(n\rho\ge2\). For each fixed starting strip, (2) also bounds the number of zeros below it independently of \(n\).

Pass to a subsequence with \(n\rho\to b\in[2,\infty]\), \(\arg\epsilon\to\theta\). For each fixed \(j\ge2\), (1) of the edge note gives
\[
 \log|u_j/u_1|/\rho\to 2^{-1/3}(a_j-a_1)\cos(2\theta/3)>0.
\]
Thus for \(b=\infty\) the sum tends to zero. For finite \(b\), its limit is at most
\(\sum_{j\ge2} e^{-c(a_j-a_1)}\), where \(c=2^{-1/3}\), since \(\cos(2\theta/3)\ge1/2\).

Finally the Airy equation \(f''(x)+xf(x)=0\) for \(f(x)=\operatorname{Ai}(-x)\) implies that consecutive zeros up to \(a_1+t\) have gap at least \(\pi/\sqrt{a_1+t}\). Integrate against \(f\) between consecutive zeros and apply the Dirichlet Poincaré inequality. Hence \(N(t)=\#\{j\ge2:a_j-a_1\le t\}\le t\sqrt{a_1+t}/\pi\), and by concavity of the square root,
\[
 \sum_{j\ge2}e^{-c(a_j-a_1)}
 =c\int_0^\infty e^{-ct}N(t)\,dt
 \le \frac{\sqrt{a_1+2/c}}{\pi c}<1.
\]
For the strict inequality even \(a_1<3\) suffices. This proves (4). Equations (1) through (4) cover every possible sequence of exceptions with \(n\to\infty\), giving the theorem.
