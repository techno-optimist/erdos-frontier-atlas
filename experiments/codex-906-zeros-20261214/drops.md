# A necessary growth bound for schedules that can fall

Let $V_n>0$ tend to infinity, with no monotonicity assumption. For $A>0$ write
$$
 W_j(A)=\max_{0\le m\le j}\big(V_m-A(j-m)\big).
$$
This is the least majorant of $V$ satisfying $W_{j+1}\ge W_j-A$. For any positive sequence $X$ put
$$
 D_N(X)=\prod_{j<N}X_j,\qquad
 P_X(s)=\log\sup_{N\ge0}\frac{s^N D_N(X)}{N!}.
$$
Use $D_0=1$. Let $f$ be transcendental entire and suppose $\log M_f(r)\le G(r)$ eventually, where $G$ is any finite positive function.

* If every sufficiently late $f^{(n)}$ has at least $cV_n$ zeros in one fixed disk, counted with multiplicity, then $P_{W(A)}(br)\le G(r)$ eventually for some $A,b>0$.
* If every $z\in\mathbb C$ lies within $C\sqrt{1+V_n|z|}/V_n$ of a zero of $f^{(n)}$ for all large $n$, with constants and threshold uniform in $z$, then there is one $b>0$ such that
$$
                 P_{W(1/(br))}(br)\le G(r)                         \tag{1}
$$
for all large $r$. In particular $P_{W(A)}(br)\le G(r)$ eventually for every fixed $A>0$, with the same $b$.

## Variance limits the rate of decrease

For $R>0$ set
$$
 B_n(R)=\sum_{j\ge0}|f^{(n+j)}(0)|\frac{R^j}{j!},
 \qquad u_n(R)=\frac{B_{n+1}(R)}{B_n(R)} .
$$
Transcendence makes these positive. Normalize the summands of $B_n(R)$ to a probability law on $j$. Its mean is $Ru_n$, and its variance is
$$
 Ru_n+R^2u_n(u_{n+1}-u_n)\ge0.
$$
Consequently
$$
                    u_{n+1}(R)\ge u_n(R)-1/R.                       \tag{2}
$$

Suppose $g=f^{(n)}$ has $m$ zeros in $|z|\le R/8$. Divide by their monic linear factors and apply the maximum principle at radius $R$. Then
$$
 B_n(R/8)\le 2 M_g(R/4)\le 2(3/7)^m M_g(R)\le 2(3/7)^m B_n(R).
$$
The first estimate is Cauchy's coefficient bound. Since $\log B_n(e^t)$ is convex with derivative $Ru_n(R)$ at $t=\log R$ (its second derivative is the variance above), we have
$$
 R u_n(R)\log 8\ \ge\ m\log(7/3)-\log 2.                          \tag{3}
$$

For a fixed disk choose $R$ large enough to contain that disk in $|z|\le R/8$. This gives $u_n(R)\ge dV_n$ eventually for some $d>0$. For the whole-plane hypothesis take any $R\ge1$. For all sufficiently large $n$, uniformly in $R$, the disk $|z|\le R/16$ is covered by disks of radius $C\sqrt{R/V_n}\le R/16$ about zeros in $|z|\le R/8$. Comparing areas gives $m\ge RV_n/(256C^2)$, so (3) gives $u_n(R)\ge dV_n$ uniformly for $R\ge1$ and all large $n$, with one $d>0$.

In either case (2) gives
$$
               u_j(R)\ge d\,W_j(1/(dR))
$$
for all sufficiently large $j$ in the indicated range of $R$. Indeed the maximizing $m$ must eventually lie beyond any fixed prefix since $W_j\ge V_j\to\infty$. Hence
$$
             B_N(R)\ge c_0 d^N D_N\big(W(1/(dR))\big)
                   \qquad(N\ge0) .                                \tag{4}
$$
Here $c_0>0$ can be chosen uniformly also in the whole-plane case. For the finite prefix the $B_N(R)$ are bounded below by $B_N(1)>0$ and each $W_j$ is bounded above by $\max_{m\le j}V_m$.

For $r\ge4R$ Cauchy's bounds give
$$
 B_N(R)\le 2 M_{f^{(N)}}(2R)\le 2N!(2/r)^N M_f(r).
$$
Apply (4) with $R$ fixed in the first case, or $R=r/4$ in the second. Put $b=d/4$. For all sufficiently large $r$ the index maximizing the expression for $P_X(br)$ with $X=W(1/(dR))$ exists, since the expression at $2br$ is bounded. It tends uniformly to infinity since the ratio of consecutive terms is at least $br\inf_j V_j/(N+1)$. Thus changing $2br$ to $br$ absorbs $2/c_0$. This proves both conclusions.

One consequence even with no growth limit is $V_n=o(n\log n)$ under the fixed-disk condition. Indeed (4) at fixed $R$ gives $B_n(R)\ge c_0(d\inf V_j)^n$. If $V_n\ge\varepsilon n\log n$ along a subsequence, take $q=\lfloor dRV_n/2\rfloor$ and $N=n+q$. By (2), $B_N(R)\ge B_n(R)(dV_n/2)^q$. Here $N\asymp_{d,R}V_n$ and $n\log N=O(N)$, the latter since $(\log t)/t$ decreases eventually and $N\gtrsim n\log n$. Thus $\log(B_N(R)/N!)\ge-O(N)$. But $B_N(R)\le2N! M_f(2R+s)s^{-N}$ for every fixed $s>0$, a contradiction as $s$ may be arbitrarily large.

## Three counterexamples

We use the elementary consequence of Stirling's formula that
$\log D_N(X)\le\beta\log(N!)+O(N)$, $0<\beta<1$, implies
$P_X(r)=O(1+r^{1/(1-\beta)})$. The reversed product bound gives the corresponding lower growth rate. Indeed compare the supremum with the maximum of $(Cr)^N/(N!)^{1-\beta}$, whose maximizing index is within one of $(Cr)^{1/(1-\beta)}$. The existence assertions below use [the sparse sufficiency proof](gaps.md) for the fixed-disk condition.

**The unmodified product can underestimate even the price of a fixed-disk count.** Take $V_n=\sqrt{n+1}$ except at the positive perfect squares, where $V_n=(n+1)^{3/4}$. The excess in $\log D_N(V)$ over $\tfrac12\log(N!)$ is $O(\sqrt N\log N)$, so $P_V(br)\le r^2$ eventually for a small fixed $b$. Yet every $j$ follows a square by at most $2\sqrt j$ positions. For any fixed $A$, $W_j(A)\gtrsim j^{3/4}$ eventually. Thus even fixed-disk counts force $\log M_f(r)\gtrsim r^4$.

**A fixed-disk count can be feasible while a whole-plane mesh is impossible at any growth.** Take $V_n=\sqrt{n+1}$ except at $m=2^k$ for integers $k\ge1$, where $V_m=m$. With $A=4$ a spike affects only $m\le j<m+m/4$. The number of such indices below $N$ is at most $\sum_{2^k<N}(2^k/4+1)\le N/2+O(\log N)$. At affected indices $W_j(4)\le j+1$, and elsewhere $W_j(4)=\sqrt{j+1}$. Thus
$$
 \log D_N(W(4))\le \tfrac12\log(N!)+\tfrac12(N/2+O(\log N))\log N
 \le \tfrac34\log(N!)+O(N).
$$
The fixed count is possible with $G(r)=r^4$. But $W_j(1/2)\ge j/4$ eventually by considering the previous power of two. Then $P_{W(1/2)}(s)$ is infinite for all sufficiently large $s$, precluding the whole-plane mesh even if one takes $G(r)=1+\max(0,\log M_f(r))$.

**The costs can differ even when $V_n=o(n)$.** Take $V_n=\sqrt{n+1}$ except at $m=k^4$, $k\ge2$, where $V_m=k^3$. With $A=1$ the affected intervals have length at most $k^3$. Their total length below $N$ is at most $N/4+O(N^{3/4})$ by the sum of cubes, and $W_j(1)\le(j+1)^{3/4}$. This gives
$$
 \log D_N(W(1))\le \tfrac12\log(N!)+\tfrac14(N/4+O(N^{3/4}))\log N
 \le \tfrac9{16}\log(N!)+O(N).
$$
Hence fixed counts are possible at $G(r)=r^{16/7}$. For $A=1/10$ the gap $(k+1)^4-k^4\le5k^3$ for large $k$ gives $W_j(1/10)\gtrsim j^{3/4}$. Thus whole-plane mesh forces $\log M_f(r)\gtrsim r^4$, attained in order of magnitude by the nondecreasing majorant $(j+1)^{3/4}$.
