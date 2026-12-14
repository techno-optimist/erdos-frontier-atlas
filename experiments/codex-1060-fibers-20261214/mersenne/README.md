# Every multiplicity from one to 101 for k σ(k)

Erdős #1060 · P1060 · A327153 and A212490 · research note for review, 14 December 2026

Put $h(k)=k\sigma(k)$ for positive integers $k$, where $\sigma$ sums the positive divisors. Write $f(n)$ for the number of preimages of $n$ and $g(n)$ for the number of **odd preimages**. The parity restriction in $g$ is on $k$, not on $n$.

**Result.** For every $1\le j\le101$ there are infinitely many $n>1$ with $f(n)=j$, using 52 primes in the [GIMPS Mersenne table](https://www.mersenne.org/primes/). In general, $m\ge3$ distinct Mersenne primes including $3,7,31$ suffice to realize every multiplicity up to $2m-3$. If Mersenne primes are infinite, all positive multiplicities occur. No infinitude of Mersenne primes is assumed for the numerical result.

The [six-seed construction](method.md) extends the interval through **300**, using two independent exact inversions. The present note gives the smaller examples and the recurrence argument used there.

This bears on [Noppakaew and Pongsriiam (2023), Questions 27–28, pp. 18–19](https://cs.uwaterloo.ca/journals/JIS/VOL26/Pongsriiam/pong43.pdf#page=19). Their exact-multiplicity question for arbitrary $j$ stays open here. The construction gives no asymptotic resolution of [Erdős #1060](https://www.erdosproblems.com/1060).

## 1. A short exactness argument

Let $M_p=2^p-1$ be prime. Necessarily $p$ is prime, and $h(M_p)=2^p M_p$. For any nonempty finite set $T$ of such exponents put
$$
  n=\tfrac12\prod_{p\in T} h(M_p).
$$
The classical Mąkowski construction gives $\lvert T\rvert$ solutions. Here is why these are all the solutions.

Any preimage divides $n$, so it equals $2^{b-1}\prod_{p\in T\setminus U}M_p$ with $b\ge1$ and $U\subseteq T$. Comparing powers of two and odd parts gives
$$
 b=\sum_{p\in U}p,\qquad 2^b-1=\prod_{p\in U}(2^p-1).
$$
The first equation rules out the empty set. Two or more factors are impossible since $(2^a-1)(2^c-1)<2^{a+c}-1$ for $a,c\ge1$. Every singleton works.

Thus for any $j$ distinct even perfect numbers $P_i=2^{p_i-1}M_{p_i}$, the number $2^{j-1}\prod_i P_i$ has exactly $j$ preimages. This gives the upper bound proposed by Daniel Suteu in [OEIS A212490](https://oeis.org/A212490) whenever the first $j$ perfect numbers are even. [A000396](https://oeis.org/A000396) includes all perfect numbers, so we specify this qualification.

## 2. Two odd choices per Mersenne prime

Here are two base values $C$. In each row $T$ may be **any** finite set of Mersenne exponents at least $p_0$, including the empty set.

| $C$ | $p_0$ | $f(C)$ | $g(2C)$ | $f(C\prod_{p\in T} h(M_p))$ |
|---:|---:|---:|---:|---:|
| 98,280 | 5 | 1 | 2 | $1+2\lvert T\rvert$ |
| 9,474,992,194,187,520 | 7 | 2 | 2 | $2+2\lvert T\rvert$ |

The two seeds come from factoring known example targets for seven and eight solutions. The first is Suteu's example recorded in A212490. For the second see [Scott Kominers's update of September 7, 2026, post 8877](https://www.erdosproblems.com/forum/discuss/1060#post-8877). The general formulas are the point of this note. No priority claim is made.

**Small input checks.** The two factorizations are
$$
 C_1=2^3 3^3\cdot5\cdot7\cdot13,\quad
 C_2=2^8 3^5\cdot5\cdot7^2\cdot11^3\cdot13\cdot19\cdot31\cdot61.
$$
The full preimages of $C_1,C_2$ are respectively $\{180\}$ and $\{46957680,53698788\}$. The odd preimages of $2C_1,2C_2$ are respectively $\{315,351\}$ and $\{90980505,93972879\}$. These finite facts follow by running over divisors, as in [check.py](check.py). For any odd divisor $u$ of the chosen $C$, all prime factors of $h(u)$ are smaller than $2^{p_0}-1$. To check this last point it suffices to inspect each allowed odd prime power in the displayed factorizations. The largest primes in the two rows are 13 and 61.

**Proof of the table.** Put $a=v_2(C)$ and $N=C\prod_{p\in T}h(M_p)$. A preimage must have the form
$$
 k=2^{b-1} u\prod_{p\in T\setminus U} M_p,
 \qquad b\ge1,\quad u\mid C\text{ odd},\quad U\subseteq T.
$$
Here the new odd primes occur with exponent one. By multiplicativity the remaining equation is
$$
  2^{b-1}(2^b-1) h(u)=C\prod_{p\in U} 2^pM_p. \tag{1}
$$
For every $p\in U$, the small input check forces $M_p\mid 2^b-1$. The order of 2 modulo $M_p$ is $p$, so $p\mid b$. Comparing powers of two gives
$$
  \prod_{p\in U}p\mid b, \qquad b\le a+1+\sum_{p\in U}p .
$$
If $|U|\ge2$, the smallest possible pair is bounded below by 5 and 7. Their product minus their sum is 23, exceeding $a+1\le9$, and adding factors only increases this excess. This is impossible.

For a singleton $U=\{p\}$ we have $p\mid b$ and $b\le p+a+1$. This forces $b=p$, except possibly for the second row with $p=7$, $b=14$. Then $43\mid 2^{14}-1$, whereas 43 is absent from $C_2 M_7$, contradicting (1). Consequently the singleton case is exactly $h(u)=2C$, with $u$ odd. Every such $u$ divides $C$ and gives one solution per omitted prime. In the empty case, $h(2^{b-1}u)=C$ gives precisely $f(C)$ possibilities. This proves the formulas.

With 52 Mersenne primes the first row permits $0\le \lvert T\rvert\le50$ and the second $0\le \lvert T\rvert\le49$. Their odd and even multiplicities interlace. The largest witness may be kept in this factored form. No large integer file, primality rerun or assumption about undiscovered primes is required.

## 3. Why each multiplicity recurs infinitely often

**Prime extension lemma.** For any fixed $n\ge1$ and prime $r>\max(3,n^2+2n)$,
$$
  f(nr(r+1))=f(n)+\mathbf 1_{r\ \mathrm{Mersenne}}\,g(2n).
$$
The preimages divisible by $r$ are exactly $rk$ with $h(k)=n$, since $v_r(nr(r+1))=1$. A preimage avoiding $r$ must contain an exact component $q^e$ supplying $r\mid\sigma(q^e)$, with $q^e\mid n(r+1)$. If $q$ is odd and does not divide $n$, then $q^e\le(r+1)/2$ and $\sigma(q^e)<3(r+1)/4<r$. Hence $q=2$ or $q\mid n$. Put $d=n(r+1)/q^e$. Because $r\le\sigma(q^e)<2q^e$, we have $d<2n(1+1/r)$. Moreover,
$$
  r\mid d(q^{e+1}-1)=qn(r+1)-d.
$$
Both $qn$ and $d$ lie strictly between 0 and $r$, so $d=qn$. Thus $r+1=q^{e+1}$, forcing $q=2$ and $r$ Mersenne. The residual odd part must then solve $h(u)=2n$, and every such $u$ works. This proves the lemma.

There are infinitely many primes congruent to 1 modulo 4. For instance, every prime divisor of $(2P)^2+1$ is 1 modulo 4 and avoids the primes dividing $P$. Such primes are never Mersenne. Taking them arbitrarily large in the lemma proves the recurrence assertion.

## Replay and limits

Run `python3 -IB check.py`. It enumerates both seeds, checks the isolated prime-power restrictions, tests the prime extension and table against small complete inversions, and rejects damaged hypotheses. The proof of the formulas is informal. A finite list of large Mersenne primes is a cited input. None of these exact multiplicities alone determines the *least* target achieving it.
