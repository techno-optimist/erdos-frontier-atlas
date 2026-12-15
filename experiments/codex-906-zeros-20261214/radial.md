# How fast can all the holes shrink?

For a transcendental entire function $f$ put
$$
 d_n(z)=\operatorname{dist}(z,Z(f^{(n)})),\qquad
 \rho_n=\sup_{z\in\mathbb C}d_n(z).
$$
Distances to an empty set are infinite. In the [cofinite question](distribution.md) every fixed bounded region has to fill up eventually. Here we include points arbitrarily far away.

**Quadratic threshold.** Let $G(r)>0$ be any finite function.
There exists a transcendental entire function with $\log M_f(r)\le G(r)$ eventually and $\rho_n\to0$ if and only if
$$
                         G(r)/r^2\longrightarrow\infty .              \tag{1}
$$
There is an example with $\sup_n\rho_n<\infty$ under the same growth bound if and only if $\liminf G(r)/r^2>0$. The examples may be taken real on the real axis with all zeros of every derivative simple. In particular order two of finite positive type permits one fixed covering radius simultaneously for all derivatives.

**Power law.** For $p>2$ and $\log M_f(r)=O(r^p)$ the optimal rate, up to constants for all sufficiently large $n$, is
$$
                         \rho_n=O\big(n^{1/p-1/2}\big).
$$
There are examples at this rate, and every such growth bound forces $\rho_n\ge c_f n^{1/p-1/2}$ infinitely often. On an infinite subsequence one can improve this by a power of $\log n$, and Section 5 gives the precise limit.

These are special cases of a more general test. A prescribed positive number $V_n$ with $\inf_n V_n>0$, possibly unbounded and oscillating, can be attained in the bound $\rho_n\le C/V_n$ for **every** $n\ge0$ if and only if for some $a>0$ and all sufficiently large $r$,
$$
 \log\sup_{k\ge0}
 \prod_{i<k}\frac{\max_{m\le i}\{(ar V_m)^2-(i-m)\}}{i+1}
 \le G(r).                                                           \tag{2}
$$
One can vary the required distance with the radius as well.

## 1. A radial prescription

For every integer $n\ge0$ let $K_n(t)>0$ be continuous on $t>0$, with $K_n(t)/t$ nondecreasing. Suppose
$$
 K_n(2t)\le D K_n(t),\qquad \inf_n K_n(1)>0
$$
for one finite constant $D$. Thus $K_n$ is strictly increasing from zero to infinity and has a unique $r_n$ with $K_n(r_n)=1$. We seek $f$ under the growth envelope $G$ with a constant $C$ independent of $n$ and $z$ such that, writing $t=|z|$,
$$
 d_n(z)\le C
 \begin{cases}
 r_n & t<r_n,\\
 t/\sqrt{K_n(t)} & t\ge r_n.
 \end{cases}                                                         \tag{3}
$$
The quantity $K_n(t)$ has a geometric meaning. For large $K_n(t)$, covering an annulus of radius comparable to $t$ by disks of the indicated size requires at least a constant times $K_n(t)$ centers.

Put
$$
 W_i[s]=\max_{0\le m\le i}\frac{K_m(s)-(i-m)}s,\qquad
 H(s)=\log\sup_{k\ge0}\prod_{i<k}\frac{s W_i[s]}{i+1}.                 \tag{4}
$$
The empty product is one.

**Radial theorem.** The necessary and sufficient condition for (3) is $H(ar)\le G(r)$ eventually for some $a>0$. Again real coefficients and simple zeros of every derivative are possible. In particular $K_n(t)=(V_n t)^2$ gives (2), and $K_n(t)=V_n t$ gives the [linear prescription](plane.md) with a harmless constant change. The hypotheses also allow different powers at different derivative orders, such as $K_n(t)=(V_nt)^{p_n}$ for $1\le p_n\le p_*<\infty$.

## 2. Necessity

Use $B_n(R)=\sum_{j\ge0}|f^{(n+j)}(0)|R^j/j!$ and $u_n=B_{n+1}/B_n$ as in [the variance proof](drops.md). For all large $R$ the annulus $R/32\le|z|\le R/16$ is covered by disks of radius at most $CR/(16\sqrt{K_n(R/32)})$ centered at zeros in $|z|\le R/8$. Indeed $K_n(R/32)$ tends to infinity uniformly in $n$ by the hypotheses. Hence there are at least $c K_n(R/32)$ such zeros by area. The variance proof, equations (2)–(3), gives uniformly in $n$
$$
 R u_n(R)\ge d K_n(R/32),\qquad
 R u_{n+1}(R)\ge R u_n(R)-1
$$
with $0<d\le1$ and all large $R$. Take $s=dR/32$. Since $K_n(s)\le d K_n(R/32)$, iteration gives $R u_i(R)\ge s W_i[s]$. Therefore
$$
 B_k(R)\ge B_0(R)R^{-k}\prod_{i<k}s W_i[s].
$$
Now $B_k(R)\le 2k! M_f(4R)/(2R)^k$ by Cauchy, and $B_0(R)\to\infty$. Taking the supremum yields $H(d r/128)\le G(r)$ at $r=4R$ sufficiently large.

## 3. Sufficiency

Use the construction and proof in [the whole-plane note](plane.md) with $W_i[s]$ and $H$ replaced by (4). We spell out all changes. The subscripts of $K_n$ refer to derivative orders. The other note uses the constant $K=128$ for a cutoff.

* **Block construction.** $W_i[s]$ is continuous and nondecreasing in $s$, since each candidate is. Also $W_{i+1}[s]\ge W_i[s]-1/s$ and $W_i[s]\ge K_i(s)/s$. Each $s W_i[s]$ increases strictly from zero to infinity. These facts give the first-crossing construction and (3) of that note without change. The slopes $L_i$ have a common positive lower bound $l$ because $R_i\to\infty$ and $\inf_i K_i(1)>0$. We have $H(t)\ge c t$ eventually by comparison with the exponential series of rate $\inf_i K_i(1)$ at $t/2$, and $H(2t)-H(t)\to\infty$ by the same maximizing-index argument.
* **Perturbation.** Use $g+\delta e^{\eta z}$ with $0<\eta<l/2$ sufficiently small. It costs at most $e^{\eta t}$ at modulus $t$ for $|\delta|\le1$, absorbed before the final dilation by taking $\eta$ small relative to the linear lower bound for $H(2Pt)$. In the derivative comparison, $\eta^n/A_n\le1$ for every $n$. The first peak is at least $\exp(c r\lambda_s-O(1))$ with an absolute $c>0$ and $\lambda_s\ge l$. Choose $2\eta<c l/2$. This gives the requisite exponential margin in (10) there at all orders. The sequence $\cos(\pi\alpha j^2) A_j/\eta^j$ is unbounded along a subsequence by the positive mean square of the cosines. Thus $g$ cannot agree with a multiple of $e^{\eta z}$ plus a polynomial. For each $n$, a multiple zero must be a zero of $g^{(n+1)}-\eta g^{(n)}$ and determines $\delta$ uniquely. Avoid the resulting countable set. The resulting function is transcendental for the same reason.
* **First level.** In the notation of Sections 3–4 there, $s=\max(0,M-n)$ and $P R_{n+s}\ge r$. Consequently
  $$
   \lambda_s=L_{n+s}+\epsilon s/r
   \ge \tfrac12 W_{n+s}[P R_{n+s}]+\epsilon s/r
   \ge K_n(r)/(2r).
  $$
  This replaces the earlier $V_n/2$. The prefix comparison (4) there is unchanged, including the bound $r\lambda_s\ge128M/3$ when $s>0$. All estimates for the profiles, separation of their peaks, and the Fourier and Laplacian argument use only $r\lambda_s$ sufficiently large and the stated fall and reset conditions. The perturbation was dealt with above. Thus for all $n$, whenever $K_n(r)$ exceeds one fixed threshold $T\ge1$, the distance is at most $C\sqrt{r/\lambda_s}\le C' r/\sqrt{K_n(r)}$.
* **Small radii and dilation.** At radii with $K_n(r)<T$, apply the preceding result at the radius where $K_n=T$, which is at most $T r_n$. This gives distance $O(r_n)$, sufficient also for $r_n\le r$ with $K_n(r)<T$. Finally the dilation $z\mapsto b z$ with $b=a/(4P)$ preserves (3) up to a common constant. Indeed $K_n(br)\asymp_b K_n(r)$ by doubling, and if $r,br$ straddle $r_n$ then both are comparable to $r_n$ with both values of $K_n$ bounded above and below in terms of $b,D$.

This proves the radial theorem.

## 4. Proof of the thresholds

For a nondecreasing $V_n$, (2) is just
$$
 P_{V^2}(a^2 r^2)\le G(r),\qquad
 P_X(t)=\log\sup_{k\ge0}\frac{t^k}{k!}\prod_{i<k}X_i .
$$
Taking $V_n=1$ gives the fixed-radius assertion, since $P_1(t)\sim t$ by Stirling. In fact necessity for one fixed derivative is elementary. If $\rho_n<\infty$, cover $|z|\le R/16$ by disks of radius $\rho_n$ about zeros of $f^{(n)}$ in $|z|\le R/8$ for all large $R$. There are at least $R^2/(256\rho_n^2)$ such zeros. The divided-factor inequality in [the variance proof](drops.md) gives
$$
 M_{f^{(n)}}(R)\ge (7/3)^{R^2/(256\rho_n^2)}M_{f^{(n)}}(R/4).
$$
Cauchy at $2R$ and then $R\to\infty$ with $n$ fixed give $\liminf_{r\to\infty}r^{-2}\log M_f(r)\ge c/\rho_n^2$ with an absolute $c>0$. This proves the necessity of (1), even if $\rho_n\to0$ only along a subsequence.

Conversely, if (1) holds, take $X_i=L_{i+1}$ for the slowly increasing sequence of [the distribution note](distribution.md#matched-growth-and-arbitrary-envelopes), with $\Omega(t)=G(\sqrt t)/t$. Its positive majorant satisfies $\log\sum_{k\ge0} t^k\prod_{i<k}X_i/k!\le t\Omega(t)$ eventually by the same estimate (8) there with all coefficients equal to one (only the upper estimate is needed). Thus $V_n=\sqrt{X_n}\to\infty$ works in (2).

Finally $V_n=(n+1)^{1/2-1/p}$ for $p>2$ gives $P_{V^2}(t)\sim (2/p)t^{p/2}$ by Stirling. To check the converse with the claimed quantifier, suppose $\rho_n=o(n^{1/p-1/2})$ for every sufficiently late order. For any $B>0$ and all sufficiently large $n$, $\rho_n\le B^{-1}(n+1)^{1/p-1/2}$. Apply the necessity proof to the tail of derivative orders, retaining its **fixed** distance constant 1 and using $V_n=B(n+1)^{1/2-1/p}$ there. The finitely many omitted orders cause no loss in the limiting constant. Indeed start the product at the first retained order $n_0$, where $B_{n_0}(R)\ge B_{n_0}(1)>0$, and use $k!$ as before at the upper index $k$. This omits a factor of polynomial size in $R$ for fixed $B,n_0$. Since $d$ in Section 2 is absolute for distance constant 1, the result is $\liminf r^{-p}\log M_f(r)\ge c_p B^p$. Let $B\to\infty$ to contradict the growth assumption. This proves the optimal power law.

## 5. The fastest shrinkage along a subsequence

Fix $p>2$ and $\gamma=1/2-1/p$. Suppose $\log M_f(r)=O(r^p)$ and $\rho_n$ is bounded for all sufficiently large $n$. Then
$$
 \rho_n\ge c_f(n\log n)^{-\gamma}
 \qquad\text{for every sufficiently large } n.
$$
This is sharp. There is a real entire function of order $p$ and finite positive type with all zeros of all derivatives simple and $\rho_n\to0$ that attains this rate up to a constant on an infinite subsequence.

For the lower bound use the notation of [the variance proof](drops.md). Uniform packing and (3) there give
$$
 R u_m(R)\ge dR^2/\rho_m^2
$$
with absolute $d>0$ for all sufficiently large $R$ and $m$. Hence $B_n(R)\ge B_{n_0}(1)(cR)^{n-n_0}$ for fixed $c>0$ and $n_0$ sufficiently large. Put $R=(n\log n)^{1/p}$ and $T=\lfloor dR^2/\rho_n^2\rfloor$. The variance bound allows a decline of at most one per step in $R u_m(R)$, so with $j=\lfloor T/2\rfloor$,
$$
 \frac{R^{n+j}B_{n+j}(R)}{(n+j)!}
 \ge R^n B_n(R)\binom Tj\frac{j!}{(n+j)!}
 \ge \frac{2^T}{(T+1)(n+T)^n}
$$
eventually. Cauchy's inequality bounds the left side by $2 M_f(4R)$. It follows that $T=O(n\log n)$, since $n\log(n+T)\le n\log n+T/2+O(n)$ by $\log(1+x)\le x/2+O(1)$. This proves the lower bound. In fact, for this step one only needs $B_n(R)\ge \exp(-O(n\log n))$ at the indicated radii. In particular it suffices that every sufficiently late derivative has a zero in a common bounded disk, by (3) of the variance proof at a fixed sufficiently large radius (the right side is positive for a single zero). For this weaker hypothesis apply the packing bound only at the individual orders with $\rho_n\le1$. The other orders already satisfy the claimed bound.

For attainment take $N_m=2^{2^m}$ for $m\ge1$ and $\beta=2\gamma$. Let $X_i=1$ before the first block and
$$
 X_i=(N_m\log N_m)^\beta\quad(N_m\le i<N_{m+1}).
$$
We claim $P_X(t)=O(t^{p/2})$. For a product ending in the block beginning at $N=N_m$ write $Q=(N\log N)^\beta$ and fix $0<c<\beta/3$. If $tQ\ge cN\log N$ then $tQ=O(t^{p/2})$, so the whole product is bounded by $\exp(tQ)$. Otherwise the first $N$ factors have product at most
$$
 (etX_{N-1}/N)^N\le \exp(-\tfrac\beta3N\log N)
$$
for large $N$, since $X_{N-1}\le(\sqrt N\log N)^\beta$ and $t<c(N\log N)^{1-\beta}$. The remaining factors cost at most $\exp(tQ)$, which is absorbed. The finitely many initial blocks do not affect the estimate. Taking $V_i=\sqrt{X_i}$ in [the radial theorem](radial.md) gives an example under $\log M_f(r)\le r^p$ eventually, with $\rho_{N_m}\le C(N_m\log N_m)^{-\gamma}$.

To see positive type, the same lower-bound argument applies at $n=N_m$ with $R=A(n\log n)^{1/p}$, where $A$ is a large fixed constant. Then $T\ge c'A^2 n\log n-1$. Taking $A$ sufficiently large makes $\log M_f(4R)\gtrsim n\log n$, as claimed.
