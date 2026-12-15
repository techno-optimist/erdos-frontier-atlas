# The squarefree part of an inverse fiber

Let \(h(k)=k\sigma(k)\), \(M_b=2^b-1\). Here **squarefree** refers to the odd part of the input, with arbitrary power of two. Write \(s(n)\) for the number of such inputs giving n. This is an informal note for [Erdős #1060](https://www.erdosproblems.com/1060). It restricts one part of the fiber.

**Results.**

* The shifted exponents \(b=1+v_2(k)\) in such a fiber form a primitive set, with no repetitions. In particular
\[
 s(n)\le(\sqrt{2H}+o(1))\sqrt{\log_2 n},
 \qquad 1.04660756<\sqrt{2H}<1.04660757 .
\]
The [exact LCM theorem](staircase.md) gives the best coefficient from the primitive-set LCM constraint alone. Sharpness for actual fibers is unknown.
* The exponents of Mersenne primes form a complete connected component of the graph below. Thus their substitutions cannot mix with any composite \(M_b\) in this class.
* Every finite clique gives a single target supporting all its vertices. In particular, an infinite clique would give arbitrarily large fibers in this class. The same conclusion follows already from a single vertex of infinite degree. The [star theorem](width.md) shows that the latter condition is equivalent to infinitude of Mersenne primes.

The same square-root bound applies separately to the inputs with **any one fixed powerful odd part**, obtained by taking the full odd prime powers with exponents at least two. Factor out its image under h and apply the bound to the remaining inputs. If the remaining target stays bounded the bound is automatic as n grows. This gives no estimate here on how many different powerful parts occur.

## A graph of substitutions

Join two distinct positive integers a and b if \(h(2^{a-1}u)=h(2^{b-1}v)\) for odd squarefree u and v. For each b expand \(h(2^{b-1})\) in the multiplicative basis \(B_2=2,\ B_p=p(p+1)\) at odd primes. The coordinates \(c_b(p)\) are unique integers. Eliminate the largest prime successively, allowing negative powers. Every prime divisor of \(p+1\) for odd p is smaller than p.

As u varies, \(h(2^{b-1}u)\) has fixed coordinate \(c_b(2)\), and each odd coordinate independently takes \(c_b(p)\) or \(c_b(p)+1\), with finite support. This proves the no-repetition assertion. Adjacency means exactly equality at 2 and differences at most one in every other coordinate. For a finite clique, take the maximum at each coordinate. Those coordinates have finite support and represent a target attained at every vertex. There may be extra inputs.

As a check, 4 and 9 each join 10, but do not join each other. At prime 5 their coordinates are respectively 1 and −1. Thus compatibility along a path does not suffice.

## Divisibility is impossible

Suppose \(a\mid b,\ b>a\). Cancel common odd primes from a witnessing pair of inputs to get
\[
 h(x)=2^{b-a}R h(y),\qquad R=M_b/M_a\in\mathbb Z,
\]
where x,y are coprime, odd and squarefree. If \(a=1\) this is the case \(c=0\) excluded in [the small-coordinate classification](binary.md). Assume \(a\ge2\). Put \(s=v_2(\sigma(y))\), let \(\sigma_o\) denote the odd part of the divisor sum, and put
\[
 d=\sigma_o(x)/y=R\sigma_o(y)/x\in\mathbb Z_{>0},\qquad t=\Omega(d).
\]
Here \(\Omega\) counts prime factors with multiplicity. Integrality follows by coprimality. Comparing powers of two gives
\[
 \alpha(xy)=\frac{\sigma(xy)}{xy}
  =4^s d^2 \frac{1-2^{-a}}{1-2^{-b}}.
\]
As in the classification, non-Mersenne primes in x each cost one factor of \(yd\), and y has at most s primes. Hence
\[
 \tfrac34\,4^s9^t < \alpha(xy)<1.586(6/5)^{2s+t}.
\]
Already \(s=1,t=0\) and \(s=0,t=1\) are impossible, and each increase only worsens the comparison. But \(s=t=0\) gives \(\alpha(xy)<1\), also impossible.

Since each \(M_b\) divides the target n, the square-root bound now follows from the [minimum LCM of a primitive set](staircase.md). At finite size k there is the stronger necessary condition \(2^{\max b-1}\operatorname{lcm}_{b}M_b\mid n\).

## The Mersenne component

If \(M_a\) is prime then \(h(2^{a-1})=B_{M_a}/2\). Thus these vertices are pairwise adjacent. Suppose b is adjacent to one of them. Its coordinate at 2 is −1, and all odd coordinates lie in \(\{-1,0,1\}\) except that a second copy of \(M_a\) is allowed on the positive side. Write X and Y for the multisets of positive and negative coordinates, with disjoint supports. For a multiset Z write \(P(Z)=\prod_{p\in Z}p,\ S(Z)=\prod_{p\in Z}(p+1)\), with repetitions included. Then
\[
 P(X)S(X)=2^b M_b P(Y)S(Y).
\]
Here \(b=1\) is impossible by the coordinate at 2. As above, put \(s=v_2(S(Y)), d=S_o(X)/P(Y)=M_bS_o(Y)/P(X),\ t=\Omega(d)\), using the odd part \(S_o\). The same factor count works, allowing the extra Mersenne factor to multiply the bound by at most \(4/3\). Consequently
\[
 4^s9^t
 <4^s d^2(1+1/M_b)
 =\frac{S(X)S(Y)}{P(X)P(Y)}
 <\tfrac43\,1.586(6/5)^{2s+t}.
\]
Again only \(s=t=0\) survives. Then Y is empty, \(P(X)=M_b\) and \(S(X)=M_b+1\). Expanding the product shows X has just one member. Thus \(M_b\) is prime.

A consequence is a stronger unconditional bound within this component. For a fiber containing k of these vertices the target is divisible by \(2^{\sum b-1}\prod M_b\). Indeed the odd coordinates are at least 1 at each of these primes, and all other odd coordinates are nonnegative. The b's are distinct primes. By the prime number theorem their sum is at least \((1/2+o(1))k^2\log k\), and \(\sum\log_2 M_b=\sum b+O(1)\). Thus
\[
 k\le(\sqrt2+o(1))\sqrt{\log_2 n/\log\log_2 n}
\]
with natural outer log in the denominator. No estimate for the density of Mersenne primes is used.

Run `python3 -IB cliques.py` for finite checks. The general exact multiplicity question remains open in this work.
