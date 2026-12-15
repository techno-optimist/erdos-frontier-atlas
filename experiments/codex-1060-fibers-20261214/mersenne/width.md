# An infinite star would already imply infinitely many Mersenne primes

Erdős #1060, structural note for review. Put \(h(k)=k\sigma(k)\) and \(M_b=2^b-1\).

Make a graph on the positive integers. Join distinct a and b when there exist odd squarefree u and v with
\[
 h(2^{a-1}u)=h(2^{b-1}v).
\]
The odd parts may be **different at every edge**, and different edges need not produce the same value.

**Theorem.** Some vertex has infinitely many neighbors if and only if infinitely many Mersenne primes exist.

One direction is immediate. Two distinct exponents a and b of Mersenne primes are neighbors by taking \(u=M_b\) and \(v=M_a\), since \(h(M_j)=2h(2^{j-1})\) when \(M_j\) is prime. The converse follows from the quantitative statement below. Thus even an infinite list of pairwise substitutions at a fixed starting exponent, much weaker than a single simultaneous construction, would already settle the Mersenne infinitude question.

This does not exclude arbitrarily large **finite** cliques moving to larger starting exponents. Every finite clique does produce a single value with at least that many inputs, by [coordinatewise maxima](cliques.md). An infinite clique produces arbitrarily large finite fibers in this restricted class. The general exact multiplicity and growth problems remain open in the work here.

## Fixed-ratio version with nonsquarefree inputs

Write \(\eta(z)=\sum_p\lfloor v_p(z)/2\rfloor\), the number of prime factors with multiplicity of the square root of the largest square dividing z. Fix any positive rational \(\lambda=2^\ell A/B\) with A and B odd and coprime. Put \(D=2^{\max(1-\ell,0)}AB\).

Suppose x and y are odd, coprime and positive, \(b\ge2\), and
\[
 h(x)=\lambda h(2^{b-1})h(y).
\]
Let m count the distinct Mersenne primes dividing xy, and r all other distinct primes dividing xy. If \(M_b\) is composite, then
\[
 \boxed{\quad b\le 2^{m+\eta(x)}12^{\eta(y)}D(r+2)
             \log_2\!\big(D(r+2)^2\big),\qquad
 r\le 6\eta(y)+2\log_2 D+4.\quad} \tag{1}
\]
In particular
\[
 m+\eta(x)+(\log_2 12)\eta(y)
 \ge \log_2 b-O_{\lambda}(\log(2+\eta(y))).
\]
No assumption on the number of Mersenne primes is used in this bound.

For the graph theorem divide out any common prime factors of u and v. This preserves the equality because u and v are squarefree. Use (1) with \(x=u, y=v\) after cancellation, and \(\lambda=1/h(2^{a-1})\). If there are only finitely many Mersenne primes, then m is bounded and (1) puts a bound depending on a and those primes on every non-Mersenne neighbor b. All Mersenne neighbors form a finite set as well.

For fixed a, at **every sufficiently large non-Mersenne neighbor b** at least \(\log_2 b-O_a(1)\) distinct Mersenne primes already occur in the two odd parts. Their exponents are less than b. To see the latter, the largest prime divisor of the two coprime squarefree odd parts cannot divide any of their prime successors. It must therefore divide \(M_aM_b\).

## Proof of (1)

Write \(\alpha(z)=\sigma(z)/z\), \(\sigma_o(z)\) for the odd part of \(\sigma(z)\), and \(\Omega(z)\) for the number of prime factors with multiplicity. Put \(s=v_2(\sigma(y))\) and \(M=M_b\). Comparing odd parts in the given relation and using coprimality gives
\[
 d=B\sigma_o(x)/y=AM\sigma_o(y)/x\in\mathbb Z_{>0}.
\]
Comparing powers of two then gives
\[
 \alpha(xy)=F\left(1+\frac1M\right),\qquad
 F=\frac{2^{\max(\ell-1,0)}4^s d^2}{D}. \tag{2}
\]

### How many non-Mersenne primes can occur?

Let \(t=\Omega(d)\). Each distinct non-Mersenne prime of x contributes an odd prime factor, counted with multiplicity, to \(\sigma_o(x)\). Indeed if the exponent is even the divisor sum is odd, and otherwise the successor of the prime divides the sum. Each prime of odd exponent in y contributes a factor of two to \(\sigma(y)\). Hence
\[
 r\le\Omega(\sigma_o(x))+\omega(y)
 \le \Omega(y)+t+\omega(y)
 \le 3\eta(y)+2s+t .
\]
The total contribution of the Mersenne prime powers to \(\alpha(xy)\) is less than 2, since \(\alpha(p^e)<p/(p-1)\) and
\[
 \prod_{j=2}^{L}\frac{2^j-1}{2^j-2}=2(1-2^{-L}).
\]
The i-th other prime is at least \(i+2\), so the remaining factors contribute at most \((r+2)/2\). Thus
\[
 2^{2s+t}\le 4^s d^2\le DF < D(r+2).
 \tag{3}
\]
The bound for r in (1) now follows using \(\log_2(r+2)\le r/2+2\).

### A bound from the first partial product crossing F

Order the primes dividing xy increasingly as \(p_1,\ldots,p_{m+r}\). Write \(e_i=v_{p_i}(xy)\) and \(P_j=\prod_{i\le j} p_i^{e_i}\), beginning at \(P_0=1\). No partial product has \(\alpha(P_j)=F\). If equality held, multiplicativity would give \(\alpha(xy/P_j)=(M+1)/M\). Any integer z with this abundancy is a multiple \(z=kM\) by reduced denominators. Since \(\sigma(z)=kM+k\) and k is a proper divisor, no other proper divisor is possible. This forces k = 1 and M prime, contrary to assumption.

By (2) there is a first index J with \(\alpha(P_J)>F\). Whenever \(j<J\), the lower bound for the difference of distinct rationals gives
\[
 \frac1{DP_j}\le F-\alpha(P_j)
 <\alpha(xy)-\alpha(P_j)
 \le \alpha(xy)\sum_{i>j}\frac1{p_i}
 \le\frac{(r+2)^2}{p_{j+1}}.
\]
Indeed \(1/\alpha(p^e)>1-1/p\). The non-Mersenne tail contributes at most \(r/p_{j+1}\). For the other terms, if \(2^L-1\ge p_{j+1}\) is the first number of this form that large, then \(2^{L+k}-1\ge2^k(2^L-1)\), so even including all exponents at least L adds at most \(2/p_{j+1}\).

Set \(C=D(r+2)^2\). Thus \(p_{j+1}\le CP_j\), implying \(CP_{j+1}\le(CP_j)^{e_{j+1}+1}\). At the crossing itself,
\[
 \frac1{DP_J}\le\alpha(P_J)-F\le F/M,
 \qquad M< CP_J\le C^{\tau(xy)},
\]
where \(\tau\) counts divisors. The right side is an integer, so \(b\le\tau(xy)\log_2 C\).

Lastly, \(e+1\le2^{1+\lfloor e/2\rfloor}\) gives
\[
 \tau(x)\le 2^{\eta(x)+m+2\eta(y)+s+t}
\]
by the bound on the number of non-Mersenne primes of x. For y use \(2j+1\le3^j\) and \(2j+2\le2\cdot3^j\), giving \(\tau(y)\le3^{\eta(y)}2^s\). Multiply and apply (3) to obtain (1).

## Relation to the triangular basis

For odd squarefree x and y, (1) applies in particular to the [fixed coordinate problem](binary.md) with \(\lambda=2^{-c}\). A fixed c by itself cannot produce infinitely many such substitutions without proving infinitude of Mersenne primes along the way. A similar assertion holds with finitely many prescribed powerful odd parts by taking ratios of their images into the constant \(\lambda\), then canceling common squarefree factors.

The argument is elementary. The [Mąkowski construction and inverse problem discussed by Noppakaew and Pongsriiam, pp. 18–19](https://cs.uwaterloo.ca/journals/JIS/VOL26/Pongsriiam/pong43.pdf#page=19) motivate this restriction. No general resolution or priority claim is intended.

## A stronger obstruction outside the Mersenne component

Here is a distinction between infinitude and the density required for an infinite star at a **non-Mersenne** vertex. Write \(p_i\) for the exponents of all Mersenne primes, in increasing order. If a vertex outside their [component](cliques.md) has infinitely many neighbors, there is an infinite subset T of those exponents such that
\[
 Q=\prod_{p\in T}(1-2^{-p})\in\mathbb Q,\quad 0<Q<1,\qquad
 p_{i+1}\le \sum_{j\le i}p_j+O(1).
 \tag{4}
\]
In fact the gap restriction also holds for T itself and T is uniquely recoverable from Q, even among subsets of all integers at least two. This gives an additional necessary condition. No assertion of irrationality is needed.

For a sequence of distinct neighbors b, use (1)–(3) above with squarefree x,y. By the component result the \(M_b\) are composite, ignoring \(b=1\). The parameters s, d and r are bounded, so pass to a subsequence with fixed F and r. Each of the r non-Mersenne prime positions can be made constant or divergent. Write w for the product of the constant ones. By diagonal selection the presence or absence of each Mersenne prime stabilizes. The contribution from exponents above N is uniformly \(1+O(2^{-N})\), so
\[
 F=\alpha(w)\prod_{p\in T}(1-2^{-p})^{-1}
\]
for the set T of eventually present exponents. If T were finite, the fixed primes would account for F exactly, and all eventually occur at once. The complementary part would then have abundancy \(1+1/M_b\), impossible by the crossing argument. This proves infinitude and rationality in (4).

At position j in an expansion of Q, the product over all later positions is strictly greater than \(1-\sum_{h>j}2^{-h}=1-2^{-j}\). Thus a remaining product at most \(1-2^{-j}\) requires including j, and a larger product excludes j. This proves the greedy assertion. If the first l terms of T sum to S and the next is t, the partial product has denominator \(2^S\). Its distance above Q is at least \(1/(\operatorname{den}(Q)2^S)\) and at most \(2^{1-t}\). Hence \(t\le S+1+\log_2\operatorname{den}(Q)\). Applying this with the first term of T greater than \(p_i\) gives (4) also for the full list.

In particular, even assuming infinitely many Mersenne primes, unbounded positive values of \(p_{i+1}-\sum_{j\le i}p_j\) would rule out every further infinite star. An infinite star outside that component forces at least \(\log_2 X-O(1)\) Mersenne exponents up to X for all large X, by iterating the bound for the partial sums. The count is a consequence of the gap bound, and is weaker than it.
