# Which Mersenne substitutions can squarefree odd factors simulate?

Exploratory partial result about the inverse problem for \(h(k)=k\sigma(k)\) in Erdős #1060. The aim was to bypass the need for new Mersenne primes. A restriction emerged on a natural way of doing so. It does not bound general fiber sizes.

For \(b\ge2\) write \(M_b=2^b-1\). Given an integer c, call \((b,x,y)\) a completion at c if x,y are relatively prime odd squarefree positive integers and
\[
 h(x)=2^{-c} h(2^{b-1})h(y)=2^{b-1-c}M_b h(y). \tag{1}
\]
In the triangular basis \(B_2=2, B_p=p(p+1)\) at odd primes, this says the coordinate of \(h(2^{b-1})\) at 2 is c and every other coordinate lies in \(\{-1,0,1\}\). The positive odd coordinates specify x and the negative ones y. This follows from largest-prime elimination, since each prime factor of \(p+1\) is smaller than the odd prime p. Requiring coprimality removes common squarefree factors.

**Results.**

* For \(c\le2\) the entire list is as follows.

| c | b | x | y |
|---:|---:|---:|---:|
| −1 | any b with \(M_b\) prime | \(M_b\) | 1 |
| 2 | 4 | 5 | 1 |
| 2 | 9 | 29127 | 185 |
| 2 | 10 | 341 | 1 |

* Infinitely many completions at any one fixed c would imply infinitely many Mersenne primes. This applies even when c exceeds 2.
* At \(c=-1\), even allowing higher odd powers in x and y, every completion other than the prime substitution requires \(\sum_p\lfloor v_p(y)/2\rfloor\ge6\), provided x and y are still coprime.

The b = 4 and 9 rows require opposite signs in the 5-coordinate, so cannot directly coexist as alternatives with purely squarefree odd parts at one target. The statements above concern individual substitutions. They do not preclude a growing c, different powerful odd parts, or other constructions.

## 1. Abundancy and the odd part

Let \(\alpha(n)=\sigma(n)/n\), let \(\sigma_o\) denote the odd part of \(\sigma\), put \(s=v_2(\sigma(y))\), and let \(\omega,\Omega\) count prime factors without and with repetition. Even without squarefreeness, taking odd parts of (1) and using coprimality gives
\[
 d=\sigma_o(x)/y=M_b\sigma_o(y)/x\in\mathbb Z_{>0}.
\]
Put \(t=\Omega(d)\). Taking powers of two in (1) and using the two equalities for d gives
\[
 \alpha(xy)=\frac{4^s d^2}{2^{1+c}}\frac{M_b+1}{M_b}. \tag{2}
\]

For squarefree x,y each non-Mersenne prime dividing x consumes at least one odd prime factor, with multiplicity, of \(\sigma_o(x)=yd\). Also \(\omega(y)\le s\). Thus xy has at most \(2s+t\) distinct non-Mersenne primes. The product of all possible squarefree Mersenne contributions is bounded by
\[
 W=\prod_{j\in\{2,3,5,7,13\}}(1-2^{-j})^{-1}\,(1-2^{-13})^{-1}<1.586 .
\]
Indeed the exponent of any Mersenne prime is prime, \(2^{11}-1=23\cdot89\), and the product of \((1-2^{-j})\) over \(j\ge14\) is at least \(1-2^{-13}\). Since all non-Mersenne odd primes are at least 5,
\[
 \frac{4^s 9^t}{2^{1+c}} < \alpha(xy) < 1.586 (6/5)^{2s+t}. \tag{3}
\]

### Arbitrary fixed c

Inequality (3) bounds both s and t, and (2) then bounds d. If there are only finitely many Mersenne primes, \(\omega(xy)\) is bounded as well. Suppose there are infinitely many completions at c. For a fixed b the triangular representation is unique, so b tends to infinity on a subsequence. Further pass to a subsequence with common s,d and common number of primes of xy. Each prime position in increasing order can be made either constant or divergent. Write w for the product of the constant primes. Then
\[
 \alpha(w)=\lim\alpha(xy)=4^s d^2/2^{1+c}.
\]
This is dyadic and its reduced denominator divides the odd integer w, so it is an integer. For \(w>1\) the largest prime dividing the odd squarefree w cannot divide \(\sigma(w)\), a contradiction. Therefore \(w=1\) and \(\alpha(xy)=(M_b+1)/M_b\) exactly. This forces \(xy=M_b\) prime. Indeed \(xy=kM_b\) by the denominator, while \(\sigma(kM_b)=kM_b+k\) leaves room for the divisor k but no other proper positive divisor. This contradicts finiteness of Mersenne primes.

### Allowing higher powers at c = −1

Let \(\eta=\sum_p\lfloor v_p(y)/2\rfloor\). We have \(\Omega(y)\le2\eta+s\), \(\omega(y)\le\eta+s\). A prime power \(p^e\) with odd prime p has \(\sigma_o(p^e)>1\) unless e = 1 and p is Mersenne. For even e the sum is odd. For odd e > 1, if \(e+1\) has an odd divisor \(k>1\), use the odd factor \(\sigma(p^{k-1})\), and otherwise use \(p^2+1\), which is 2 modulo 8. Thus xy has at most \(3\eta+2s+t\) distinct non-Mersenne prime divisors.

The contribution of all possible Mersenne prime powers to \(\alpha\) is at most
\[
 W'=2\prod_{\substack{2\le j\le19\\j\ \mathrm{composite}\ \text{or}\ j=11}}
 \frac{2^j-2}{2^j-1}.
\]
This uses \(\alpha(p^e)<p/(p-1)\) and the telescoping product of \((2^j-1)/(2^j-2)\) over \(j\ge2\). Multiplying \(W'\) by \(p/(p-1)\) for each of the first 17 non-Mersenne odd primes, 5 through 73, gives a rational strictly less than 4. Each further such prime adds a factor at most 5/4. If \(\eta\le5\) and \(s\ge1\), the resulting upper bound is \(4(5/4)^{2s-2+t}\), at most \(4^s9^t\), contradicting (2). If \(s=0,t\ge1\) the upper bound \(4(5/4)^t\) also contradicts (2). If both vanish, \(\alpha(xy)=(M_b+1)/M_b\) forces xy prime as above, and \(x=M_b\sigma(y)\) then gives y = 1.

## 2. Exhausting the small values of c

Return to squarefree x,y. For \(c\le2\), (3) leaves only
\[
 (s,d)=(0,1),(0,3),(1,1),(2,1).
\]
To see this, first rule out \(s\ge3\), \(t\ge2\), and \(s,t\ge1\) separately by (3). For s = 0 and t = 1, d ≥ 5 is too large by (2).

**Case (0,1).** Here y = 1 and \(x=M_b\). Equation (2) and \(1\le\alpha(x)<1.586\) force c = −1. As above \(M_b\) is prime.

**Case (0,3).** Here y = 1, c = 2 and \(x=M_b/3\), with \(\sigma_o(x)=3\). The exponent b is even, and b = 2 fails (1). For \(b\ge4\), \(\alpha(x)=9(M_b+1)/(8M_b)<4/3\), so \(3\nmid x\) and \(6\nmid b\). There is just one non-Mersenne prime of x. Call it \(p=3\cdot2^u-1\). The prime 7 cannot occur since that would give \(3\mid b\). Thus \(p\le11\), as otherwise \(p\ge23\) and
\[
 \alpha(x)<1.586(3/4)(7/8)(24/23)<9/8.
\]
If \(p=5\), then \(\alpha(x)\ge6/5\) forces \(b=4\). If \(p=11\), then \(10\mid b\) by the order of 2 modulo 11. Thus \(31\mid x\) also, and \(\alpha(x)\ge(12/11)(32/31)=(9/8)(1+1/1023)\) forces \(b=10\). Both work.

**Case (1,1).** Here y is a prime at least 5 congruent to 1 modulo 4. The case c = 2 gives \(\alpha(xy)<1\), and c = 1 forces xy prime although \(x=M_b\sigma_o(y)>1\). Negative c is too small by (3). For c = 0 we have \(\alpha(xy)=2(M_b+1)/M_b\). The only non-Mersenne prime of x is \(p=2^u y-1\). If \(y\ge13\), then \(p\ge25\), so \(\alpha(xy)<1.586(14/13)(26/25)<2\). Thus y = 5, p ≥ 19 and \(x=3M_b\). If p exceeds 19 then \(p\ge79\), also giving \(\alpha(xy)<2\). If p = 19 then 3,7,31,127 must all divide x, as otherwise the bound \(1.586(6/5)(20/19)(127/128)<2\) applies. But the six primes 3,5,7,19,31,127 alone give \(\alpha>2048/1023\), forcing \(b\le9\). This contradicts their required presence in \(15M_b\).

**Case (2,1).** Here (3) requires c = 2, so again \(\alpha(xy)=2(M_b+1)/M_b\). If y is a single prime, it is 3 modulo 8. For \(y\ge11\), the single non-Mersenne prime of x is at least 21 and \(\alpha(xy)<1.586(12/11)(22/21)<2\). For y = 3 the product is bounded by \(1.586(6/5)<2\), counting 3 in the Mersenne contribution.

Otherwise y is a product of two primes both 1 modulo 4. If both are at least 13, they are at least 13 and 17, and the non-Mersenne factors of x must supply these primes in their odd divisor sums. Hence \(\alpha(xy)<1.586(14/13)(18/17)(26/25)(34/33)<2\). This estimate is valid also when a single prime supplies both. Thus
\[
 y=5q,\quad q\ge13\text{ prime},\ q\equiv1\pmod4,\quad x=3(q+1)M_b/2.
\]
Since x is squarefree and divisible by 3, b is odd. The factor q of \(\sigma_o(x)\) must come from a prime of \(M_b\), since \(3(q+1)/2\) has no prime factor as large as q. Hence \(M_b\ge2q-1\).

If q ≥ 301 and one of 3,7,19,31,127 is absent from x, then
\[
 \alpha(xy) < 1.586(6/5)(20/19)(127/128)(302/301)(602/601)<2.
\]
Indeed if 19 is absent, the prime supplying 5 alone is at least 79, with \(80/79 < (20/19)(127/128)\). If one prime supplies both 5 and q, bound it by the factor for q and omit the factor for 5. If all five primes are present, as in the preceding case \(b\le9\), contradicting \(M_b\ge2q-1\). This proves q ≤ 300.

## 3. The remaining case by four small ratios

Put \(M=M_b\) and \(B=(q+1)/2\), so \(x=3BM\). The odd part of \(\sigma(B)\) divides 5 because it cannot contain q. A prime divisor of B must therefore be Mersenne or of the form \(5\cdot2^u-1\). Since B ≤ 150, squarefree and prime to 3, its only possible prime factors are 7, 19, 31, 79 and 127. The only composite product within range is 133. Neither 127 nor 133 yields a prime \(q=2B-1\). The other four possibilities give this table, where \(U(M)=\sigma(M)/(M+1)\). The last two columns follow from \(\sigma_o(x)=5q\) and \(U(M)=2/\alpha(3By)\).

| B | q | \(\sigma_o(M)\) | \(U(M)\) |
|---:|---:|---:|---:|
| 7 | 13 | 65 | 65/64 |
| 19 | 37 | 37 | 37/32 |
| 31 | 61 | 305 | 305/256 |
| 79 | 157 | 157 | 157/128 |

The function \(U(M)=\alpha(M)/(1+1/M)\) strictly increases on passing to a proper squarefree multiple. Since b is odd, 19 cannot divide M, as \(2^9\equiv-1\pmod{19}\). Thus any prime of M supplying 5 alone in its odd successor part must be at least 79.

* For q = 157 the non-Mersenne prime is at least 313, so \(\alpha(M)<1.586(3/4)(314/313)<157/128\).
* For q = 61, the primes 3 and 31 are absent from M. We get \(\alpha(M)<1.586(3/4)(31/32)(80/79)(122/121)<305/256\) even allowing separate prime factors to supply 5 and 61.
* For q = 37 there is exactly one non-Mersenne prime r, and it equals 73 or is at least 591, because 147 and 295 are composite. The prime 7 must divide M, since \(1.586(3/4)(7/8)(74/73)<37/32\). The prime 31 cannot divide M, since \(U(7\cdot31)>37/32\). Now \(1.586(3/4)(31/32)(592/591)<37/32\), so r = 73. But \(U(7\cdot73)=37/32\) exactly, forcing \(M=511\) and \(b=9\).
* For q = 13 the primes 3 and 7 are absent from M, as is 31. Indeed M must be composite to supply q. If 31 divides M, then \(M\ge93\) and \(\alpha(M)\ge32/31>(65/64)(1+1/93)\). Put \(V=1.586(3/4)(7/8)(31/32)\) for the remaining Mersenne contribution. A single prime supplying 65 is at least 259 since 129 is composite, and \(V(260/259)<65/64\). For separate primes supplying 5 and 13, the possibilities are respectively 79 or at least 639, and 103 or at least 831. This uses compositeness of 159, 319, 25, 51, 207 and 415, and the exclusion of 19. At most one of 79, 103 and 127 divides M, since even the two largest give \(U(103\cdot127)>65/64\), and \(U(pr)=(p+1)(r+1)/(pr+1)\) decreases in each prime separately. If 127 is present, \(\alpha(M)<V(640/639)^2<65/64\). If absent, \(\alpha(M)<V(127/128)(80/79)(640/639)<65/64\). Both alternatives fail.

This is an elementary exclusion. Run `python3 -IB packets.py` to check the rational estimates, verify all three c = 2 witnesses and replay the last case by a different finite enumeration.

## 4. Optional second check of the last case

For the last row of the argument in §2 we can also bound b using the [Bang–Zsigmondy primitive divisor theorem](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/770F320F7419E0E8494A7D109AC2D9C9/S1446788715000269a.pdf/primitive_prime_divisors_and_the_mathbfnth_cyclotomic_polynomial.pdf#page=2). For each odd \(j>1\) there is a prime of order exactly j for 2. If j is composite the prime is non-Mersenne, since the order of 2 at a Mersenne prime is its prime exponent.

Here \(M=M_b\) is squarefree and \(\sigma_o(M)\mid5q\). Thus M contains at most two non-Mersenne primes. Every pair of distinct prime factors of b gives a different composite divisor, for which there must be a distinct non-Mersenne primitive divisor of M. Thus \(\omega(b)\le2\), and M has at most two Mersenne prime factors. In total \(\omega(M)\le4\).

Take the primes of M in increasing order. Let P be the product of the first j, \(R=M/P>1\), and p the smallest prime of R. Put \(d'=\sigma_o(R)\), \(D=v_2(\sigma(R))\). Then \(D\le b-1\) by (1), because \(v_2(\sigma(x))=b-1\) and \(M\mid x\) with x squarefree. Hence
\[
 0<P\sigma(R)-2^b=P(\sigma(R)-R)-1
\]
is an integer multiple of \(2^D\). Positivity follows immediately for P > 1 and for P = 1 follows since M is composite. Consequently
\[
 1\le \frac{P(\sigma(R)-R)-1}{2^D}
 < P d'\left(1-\frac R{\sigma(R)}\right)
 \le P(5q)\frac4{p+1}.
\]
The last inequality expands the complement of \(\prod_{l\mid R,\ l\text{ prime}}(1-1/(l+1))\). At each step \(p<4(5q)P\), so iterating at most four times gives \(M<(4\cdot5\cdot300)^{15}<2^{195}\), hence \(b\le195\).

The program tries possible Mersenne factors from prime divisors of b, with no primality assumption about those candidates. One residual non-Mersenne prime has odd successor part 5, q or 5q. With two such primes their odd successor parts are 5 and q. The only surviving case even with relaxed primality checks is \(b=9,x=29127=3\cdot7\cdot19\cdot73,y=185\). This is an informal argument, with no claim of formal verification or priority.
