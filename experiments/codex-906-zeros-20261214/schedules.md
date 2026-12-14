# The growth price of a prescribed zero count

We ask a quantitative version of [Erdős #906](https://www.erdosproblems.com/906). How fast must a function grow if, from some point on, each derivative is to have as many zeros in one fixed disk as we prescribe? Surprisingly the same test suffices for simple zeros that fill **the whole plane** at a specified rate. No smoothness of the prescription is required.

For an entire function $g$ write $M_g(r)=\max_{|z|=r}|g(z)|$. Let $0<V_0\le V_1\le\cdots$ tend to infinity, and let $G$ be any finite positive function on the positive axis. Set
$$
 D_0=1,\qquad D_k=\prod_{j=0}^{k-1}V_j,\qquad
 P(r)=\log\sup_{k\ge0}\frac{D_k r^k}{k!}.
$$
The value $+\infty$ is allowed. In each existence statement require a transcendental entire $f$ with $\log M_f(r)\le G(r)$ for all sufficiently large $r$.

**Theorem.** The following are equivalent.

1. There is such an $f$ for which $f^{(n)}$ has at least $cV_n$ zeros counted with multiplicity in $|z|\le K$ for all sufficiently large $n$, for some constants $c,K>0$.
2. There is such an $f$ for which, for every sufficiently large $n$ and every $z\in\mathbb C$, there is a simple zero $\zeta$ of $f^{(n)}$ with
   $$
   |z-\zeta|\le C\frac{\sqrt{1+V_n |z|}}{V_n}.                         \tag{1}
   $$
   Here $C$ is independent of $z,n$.
3. There exists $a>0$ such that $P(ar)\le G(r)$ for all sufficiently large $r$.

Moreover in part 2 we can take $f$ real on the real axis with **all** zeros of **all** derivatives simple. For an explicit complex construction the generic perturbation used for that strengthening is unnecessary.

## 1. The cost of zeros in one disk

Part 2 implies part 1 by area. The unit disk is covered by disks of radius $O(1/\sqrt{V_n})$ about zeros in $|z|\le2$, for large $n$.

Suppose part 1 holds and let $g=f^{(n)}$ have $N$ zeros in $|z|\le K$. Divide by the product of the corresponding monic linear factors. This product has modulus at least $(3K)^N$ on $|z|=4K$ and at most $(2K)^N$ on $|z|=K$. The maximum principle gives
$$
 M_g(K)\le (2/3)^N M_g(4K).
$$
By the three-circles theorem, the right derivative of $\log M_g(e^t)$ at $t=\log(4K)$ is at least $N\log(3/2)/\log 4$. Integrating $g'$ along radial segments bounds this derivative above by $4K M_{g'}(4K)/M_g(4K)$. Hence for some $d>0$,
$$
 M_{f^{(n+1)}}(4K)\ge d V_n M_{f^{(n)}}(4K)\quad(n\ge0).
$$
Decrease $d$ for the finite prefix, using transcendence. For $r\ge8K$, iteration followed by Cauchy's derivative estimate gives
$$
 M_f(r)\ge M_f(4K)\frac{D_k(d r/2)^k}{k!}\qquad(k\ge0).              \tag{2}
$$
In particular $P$ is finite everywhere. For any $s>0$ the supremum at $s$ is attained, by comparison with $2s$, and the maximizing index tends to infinity with $s$ since every fixed prefix is eventually beaten. Thus $P(2s)-P(s)\to\infty$. Taking $a=d/4$ absorbs the constant in (2) and proves part 3.

## 2. A collection of exponential series

Assume part 3. The same finiteness and doubling observations apply. Fix $b=a/8$ and put
$$
 L_{j+1}=b\,2^{\lceil\log_2 V_j\rceil},\qquad A_0=1,\qquad
 A_k=\prod_{j=1}^k L_j.
$$
For any $|\xi_k|\le1$ consider
$$
 f_0(z)=\sum_{k\ge0}\xi_k A_k\,\frac{z^k}{k!}.
$$
The absolute majorant at $r$ is bounded by
$$
 \sum_k \frac{D_k(2br)^k}{k!}\le 2e^{P(4br)}.
$$
The series is entire, and the bound is $o(e^{G(r)})$ as $r\to\infty$. Also $P(r)/r\to\infty$, since for every $B>0$ one has $D_k\ge c_B B^k$ and the maximum at $r$ is at least half the sum at $r/2$.

Fix a derivative order $n$. Write $B_j=A_{n+j}/A_n$, and let $\mathcal L$ be the set of distinct values of $L_{n+1},L_{n+2},\ldots$. Its minimum is $\lambda_0=L_{n+1}\ge bV_n$, and consecutive values have ratio at least two. For each $\lambda\in\mathcal L$ put
$$
 c_\lambda=\inf_{j\ge0}B_j/\lambda^j,\qquad H_\lambda(t)=\log c_\lambda+\lambda t.
$$
The nondecreasing ratios $B_{j+1}/B_j$ imply that this infimum is a positive minimum, attained at any $j$ with $B_{j+1}/B_j=\lambda$. Therefore
$$
 B_j=\max_{\lambda\in\mathcal L} c_\lambda\lambda^j,\qquad
 c_{\lambda_0}=1.                                                     \tag{3}
$$
This identity works even for a slope that occurs just once.

The upper envelope of the lines $H_\lambda$ is locally a finite maximum on $[0,\infty)$. Indeed
$c_\lambda e^{\lambda(T+1)}\le\sum_j B_j(T+1)^j/j!<\infty$ with a bound independent of $\lambda$, using the differentiated majorant. On $[0,T]$ the lines thus tend uniformly to $-\infty$ as $\lambda\to\infty$. Each line wins on a closed interval $I_\lambda$, possibly empty or a singleton.

## 3. Near any radius there is a single dominant line

Fix a constant $A>1$, to be chosen large but independent of $r,n$. Suppose $r\lambda_0$ exceeds a sufficiently large constant depending on $A$. There is a radius
$$
 r\le t_0\le r+8A\sqrt{r/\lambda_0}\le2r
$$
and a $\lambda\in\mathcal L$ with
$$
 [t_0-A\sqrt{r/\lambda},t_0+A\sqrt{r/\lambda}]\subset I_\lambda .
$$
Indeed the parts of the winning intervals within $A\sqrt{r/\lambda}$ of either endpoint have total length at most
$$
 2A\sum_{\lambda\in\mathcal L}\sqrt{r/\lambda}
 \le \frac{2A}{1-2^{-1/2}}\sqrt{r/\lambda_0}<8A\sqrt{r/\lambda_0}.
$$
At any remaining point the assertion follows. In the smaller interval $|t-t_0|\le(A/2)\sqrt{r/\lambda}$, comparison at the appropriate endpoint now gives for every $\mu\ne\lambda$ in $\mathcal L$
$$
 H_\mu(t)-H_\lambda(t)\le-\tfrac{A}{4}\max(\lambda,\mu)\sqrt{r/\lambda}.
$$
There are at most $\log_2(\lambda/\lambda_0)\le\log_2(\lambda r)$ smaller slopes and the larger ones grow at least geometrically. Thus
$$
 \sum_{\mu\ne\lambda} e^{H_\mu(t)}
 \le C_A e^{H_\lambda(t)-c_A\sqrt{\lambda r}}.                         \tag{4}
$$

Let $F_n(w)=\sum_{j\ge0}\xi_{n+j}w^j/j!$. A key advantage of (3) is that the error from replacing the coefficient maximum by any one member is bounded by the **sum of the others**, term by term. Summing absolute values and using (4), we obtain throughout this smaller annulus
$$
 \left|\frac{f_0^{(n)}(z)}{A_n c_\lambda}-F_n(\lambda z)\right|
 \le C_A e^{\lambda |z|-c_A\sqrt{\lambda r}} .                         \tag{5}
$$
Here and below $C_A,c_A>0$ may change from line to line.

## 4. Filling the plane

Take $\alpha=(\sqrt5-1)/2$, $\xi_j=\exp(\pi i\alpha j^2)$. Then
$$
 F_n(w)=e^{\pi i\alpha n^2}F(e^{2\pi i\alpha n}w),\quad
 F(w)=\sum_{j\ge0}e^{\pi i\alpha j^2} w^j/j!.
$$
By [the spiral estimate, Sections 2–5](spiral.md), there is a fixed $B$ with the following property. Around any $w_0$ with $R=|w_0|$ large, an analytic perturbation of $F_n$ by $o(e^{|w|}|w|^{-1/4})$ uniformly on $|w-w_0|\le B\sqrt R$ has a simple zero there. Indeed the bounded cell diameter gives a model zero in a fixed logarithmic chart. A small fixed circle about it is separated from all other model zeros, and the normalized modulus there is bounded below uniformly. Take $B$ large enough to contain the entire circle after mapping back. The assertion follows by Rouché, uniformly in rotations and constant unit factors.

Now start at $z=re^{i\theta}$ and take $w_0=\lambda t_0 e^{i\theta}$. Choose $A>4B$ once and for all. The disk just described lies in the annulus of (5) in $w=\lambda z$ coordinates, since $t_0\le2r$. The error there is exponentially small on the required scale. Thus the original point is within
$$
 8A\sqrt{r/\lambda_0}+ B\sqrt{2r/\lambda}
 \le C\sqrt{r/V_n}
$$
of a simple zero of $f_0^{(n)}$ whenever $r\lambda_0$ exceeds a fixed threshold. Otherwise apply this conclusion at radius a fixed sufficiently large multiple of $1/\lambda_0$ and use the triangle inequality, at cost $O(1/V_n)$. This proves (1).

## 5. Real coefficients and simple zeros everywhere

For the real version take $\xi_j=\cos(\pi\alpha j^2)$. The needed local statement is that $F_n$ with an analytic perturbation of size $o(e^{|w|}|w|^{-1/4})$ on $|w-w_0|\le B\sqrt R$ has **a** zero there, for fixed sufficiently large $B$ and all large $R=|w_0|$, uniformly in $n$.

Here are details from the [Fourier estimate (11)–(14)](fourier.md). At modulus $t$ use $W_j=t^j/j!$, $k=\lfloor t\rfloor$, $Q=\sqrt{k}$. The proof of (13) applies directly with constant slopes and no $1/n$ term in the ratio estimates, so the normalized weights $W_{k+m}/W_k$ can be replaced by $e^{-m^2/(2k)}$ at cost $O(Q^{-1/2})$ in the sum by (11). The proof of (14) uses $N=n+k$ only in linear phases and unit factors. With $W_k\sqrt Q\asymp e^t t^{-1/4}$, it bounds $|F_n|$ above by $C e^t t^{-1/4}$ and below by $c e^t t^{-1/4}$ at some point within angular distance $C/\sqrt t$ of any angle. Both conclusions survive the perturbation wherever the requisite arc is inside the disk.

For clarity, write $g$ for the perturbed function and $U(w)=|w|-\frac14\log|w|$. On each disk of radius $\sqrt R$ in the region $|w-w_0|\le B\sqrt R/2$, with $B$ sufficiently large and $R$ large depending on $B$, we have
$$
 \int_{\rm disk}|\log|g|-U|\,dA\le C R .
$$
Indeed choose a nearby lower witness above, within $C'\sqrt R$ of the disk center. On a disk centered at this witness of radius $(C'+1)\sqrt R$, the affine tangent to $U$ at the witness differs from $U$ by $O(1)$ since the Hessian is $O(1/R)$. The submean inequality applied at the witness and the upper bound prove the estimate with $C$ independent of $B$. Cover the half-sized region by $O(B^2)$ such disks. Test $\Delta\log|g|$ there against a nonnegative smooth cutoff equal to one on the quarter-sized region, with Laplacian bounded by $C/(B^2 R)$. Replacing $\log|g|$ by $U$ costs $O(1)$ independently of $B$, while $\Delta U=1/|w|$ contributes at least $cB^2$. Hence for large fixed $B$ there is a zero.

Finally we may replace $f_0$ by $f=f_0+\delta e^z$ for any fixed $|\delta|\le1$ in either construction. Growth is preserved by Section 2. For large $n$, $A_n\ge1$ and $\lambda_0\ge2$. On the annulus of (5), if $\lambda=\lambda_0$, then $H_\lambda(t)-t\ge\lambda t/2$. Otherwise comparison with $\lambda_0$ in Section 3 gives $H_\lambda(t)-t\ge c_A\sqrt{\lambda r}$. Thus (5) persists with adjusted constants.

There are only countably many forbidden values of $\delta$ for simplicity. For each $n\ge0$ a multiple zero must be a zero of $f_0^{(n+1)}-f_0^{(n)}$ and determines $\delta$ uniquely. None of these differences vanishes identically, since the coefficients $\xi_j A_j$ are unbounded along a subsequence (for cosine use the lag-zero average in [the distribution note](distribution.md)). This also proves transcendence after the perturbation. Choose a real $\delta$ outside the countable union. This completes the proof.

## Consequences and boundaries

* The numerical size of $V_n/n$ at a single index does not decide feasibility. With no restriction on growth the exact condition is $(D_k/k!)^{1/k}\to0$. Equivalently the geometric mean of $V_0,\ldots,V_{k-1}$ is $o(k)$.
* For $V_n=(n+1)^\beta$, $0<\beta<1$, Stirling gives $P(r)\sim (1-\beta)r^{1/(1-\beta)}$. Thus (1) has the optimal exponent for power growth, even if one only asks for large counts with multiplicity in a single disk.
* The theorem controls rates up to constants and a fixed dilation of the growth envelope. It does not optimize a leading constant, prescribe the locations of individual zeros, or supply a matching upper bound on counts for irregular schedules. For precise densities in a regular regime see [the distribution theorem](distribution.md).
