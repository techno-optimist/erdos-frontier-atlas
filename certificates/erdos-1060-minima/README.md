# A212490 at multiplicities six and seven

**P1060 · `S:gap:1060:14634be7` · independent computational replication, 14 December 2026.** The [public discussion of Erdős #1060](https://www.erdosproblems.com/forum/discuss/1060) includes prior announcements by Scott Kominers, posts 7895 and 8841. The inputs here are the [OEIS sequence](https://oeis.org/A212490) definition and the two target values also recorded in [§4.2 of the July working report](https://www.erdosproblemaday.com/report/1060).

Put $h(k)=k\sigma(k)$ and $f(n)=\#\{k\ge1:h(k)=n\}$. The computation and reduction below give **exactly two** values with $f(n)\ge6$ up to and including $N=7089671638182002688000$.

| Target $n$ | $f(n)$ | Complete set of preimages |
|---:|---:|---|
| 106345074572730040320 | 7 | 5079674880, 5119047360, 5242895280, 5660209152, 5704081344, 5804634060, 5842083312 |
| 7089671638182002688000 | 6 | 42330624000, 42658728000, 43690794000, 48371950500, 53261158400, 56433942250 |

Thus these are the first sevenfold and sixfold targets respectively. There is no eightfold target up to $N$. This finite result leaves the asymptotic questions open.

## Why the search is exhaustive

Call $r\mid n$ an actually supplied prime if $r\mid\sigma(k)$ for some $k$ with $h(k)=n$. Equivalently $r$ divides $\sigma(p^e)$ for an exact prime-power component of such a $k$. Necessarily $p\ne r$.

**Reduction.** If $f(n)>0$ and $r$ is unsupplied, every preimage contains precisely $r^a$ for $a=v_r(n)$. Write $m=n/h(r^a)$. Then $(m,r)=1$ and dividing each preimage by $r^a$ gives a bijection onto the preimages of $m$. The inverse multiplies by $r^a$ because every preimage of $m$ divides $m$. Thus $f(n)=f(m)$. Iterating gives a target with the same multiplicity in which every prime is actually supplied.

**Largest prime.** For such a target with largest prime $r>3$, some exact component $p^e$ of a preimage has $r\mid\sigma(p^e)$. Since $p\mid n$, we have $p<r$. Also $e\ge2$, as $r\mid p+1$ would force $r=p+1$ and the only consecutive primes are $2,3$. Necessarily $r$ is the largest prime factor of $\sigma(p^e)$.

**Enumeration.** Put $K=\lfloor\sqrt N\rfloor=84200187874$. Each preimage $k$ satisfies $k\le K$. Enumerate all the preceding choices of $p^e$ with $h(p^e)\le N$, and then $k=p^e t$ with $(t,p)=1$. Every prime $q\mid t$ is at most
\[
 \min\{r,K/p^e\}\le\min\{2p^e,K/p^e\}\le\sqrt{2K},
\]
since $\sigma(p^e)<2p^e$. Thus the bases of all exact components in a visit are at most $R=\lfloor\sqrt{2K}\rfloor=410366$, including $p\le\sqrt K$. Each $t$ is enumerated by choosing strictly decreasing base primes and one positive exponent per chosen prime. Every intermediate product, including $t=1$, is visited. Products exceeding $N$ and components with a divisor-sum prime factor above $r$ are excluded. For $r\le3$ the program directly enumerates components on bases $2,3$. Apart from $1$, these give precisely $6,12,72$.

**Potential suppliers and exact inversion.** Every visited target is supported on the primes up to $R$ and the larger prime factors of enumerated divisor sums. Factorization of those sums by trial division up to $R$ suffices since they are below $2K$. To invert the target, include *all* its prime factors as possible bases, including those above $R$. A base above $R$ can only have exponent one in a preimage. An option with an outside prime in its divisor sum cannot contribute. For each prime $q\mid n$, list every $d\ge1$ with $h(q^d)\mid n$. Reject a target only if a prime of $n$ divides none of the listed divisor sums. This is a necessary condition for actual supply.

For each survivor, recurse over its prime bases in descending order. Choose either zero or one of the listed exponents, subtracting the entire exponent vector of $h(q^d)$ from that of the residual target. Reject negative coordinates and positive coordinates absent from all remaining options. At residual $1$ there is exactly one continuation, the all-zero choice. Unique factorization makes the leaves bijective to all preimages, including preimages never used to generate this target.

**Lifting back.** Only the two displayed targets survive with multiplicity at least six. The larger one cannot lift below the cutoff. For the smaller one $N_7$, a first lift would require $h(r^a)\le N/N_7<67$ with $r\nmid N_7$. This forces $r\in\{2,3,5,7\}$, all of which divide $N_7$. Hence the displayed list covers all targets up to $N$.

## Replay and controls

Use C++17 with unsigned 128-bit arithmetic, as provided by Apple Clang or GCC. From this directory run

```sh
c++ -std=c++17 -O3 minimum.cpp -o minimum
./minimum --full > replay.json && cmp replay.json receipt.json
```

The full run checks 19,839 powers and 114,371,161 visits with largest prime above three. Including the three small targets, 113,898,401 visits fail the supplier test and 472,763 proceed to exact inversion. Visits can repeat targets. In particular $N_7$ appears twice and $N$ once.

`./minimum --quick` limits the run to controls. A direct sum-of-divisors sieve for all $k\le10^6$ checks every visit and inversion through $n\le10^{12}$. There are 810,303 preimages, 785,890 distinct targets above one, and 448 for which every prime is actually supplied. The latter check uses $n/\gcd\{k:h(k)=n\}$, whose prime factors are exactly those dividing at least one divisor sum. A separate direct traversal of divisors checks the two displayed fibers.

`./minimum --planted-failure` increments the last claimed sixfold preimage by one and must exit with status 1. Standard output for the full and quick runs is JSON. Peak memory, where available, is written to standard error. The proof relies on reproducible enumeration and ordinary integer arithmetic. No formal proof or external submission is implied.


## Two implementations

**A212490(6) = 7089671638182002688000 and A212490(7) = 106345074572730040320.** These results reproduce [Kominers's census, Proposition 5.1](https://scottkom.com/assets/articles/Kominers_ksigmak.pdf) for the seventh term and [his subsequent announcement](https://www.erdosproblems.com/forum/discuss/1060#post-8841) for the sixth. The paper linked as of December 14 did not yet include the latter minimum.

The other implementation, [anchors.cpp](anchors.cpp), enumerates the primes of the cofactor in *ascending* order. If several components of the same input supply the largest prime, it selects the supplier of smallest base. For small targets it just runs over 2 and 3. It precomputes prime powers at bases through 420000, and builds a possible exponent-one option separately for any larger prime that occurs in a target. There is at most one such prime. The generating input has all bases below the cutoff. No one divisor sum can supply two primes above it because each local sum is below $2K<420000^2$. If two different prime-power components $x,y$ each supplied a prime above it, then
$$
 h(k)\ge h(x)h(y)>\sigma(x)^2\sigma(y)^2/4>420000^4/4>N,
$$
using $\sigma(z)<2z$ for prime powers. This also rules out a second large factor when building the option for the largest prime.

It inverts by a different decomposition. Choose the part of the input consisting of all positive exponents at least two, debiting the entire factorization of $h(p^e)$ for each chosen component. On the residual squarefree part, its largest target prime $p\ge5$ has to divide the input itself, since no smaller prime plus one can supply it. Peel off $h(p)=p(p+1)$ and continue, enforcing coprimality with the chosen powers. With no prime above three left, only $1,2,3,6$ can be inputs and their images $1,6,12,72$ are distinct. Thus every remaining branch has at most one squarefree completion. The implementation checks that it recovers its generating input on every retained visit.

This order and the supplier tie rule give 114,280,720 visits including the small cases, 465,682 after filtering. See [the full transcript](anchors.txt). Its two checksums are sums of visited targets modulo $2^{64}$, useful for detecting replay errors. Only the full hits, rather than visit totals, must agree across the two differently ordered searches. Both implementations share the largest-prime reduction and C++ integer arithmetic.

**Combined replay.** Use Python 3.9+ and a C++17 compiler with unsigned 128-bit integers. The launcher compiles into temporary storage.

- Run `python3 -I verify.py` for the independent divisor tests, small direct comparison and planted rejection.
- Run `python3 -I verify.py --full` for both exhaustive searches, comparison with archived outputs and a damaged-transcript test. Only this mode verifies minimality.

The computation imposes no primality conjectures. The exact-multiplicity formulas for larger targets are separate research in [the companion note](../../experiments/codex-1060-fibers-20261214/mersenne/README.md).

## Next entry

The resulting bracket is
$$
7089671638182002688000 < A212490(8) \le 177556248389044339284600895827534151680 .
$$
The [upper witness is due to Kominers](https://www.erdosproblems.com/forum/discuss/1060#post-8877). Both replay modes factor it and count exactly eight preimages by selecting the exponent of each possible prime in the input, requiring the corresponding local image to divide the residual target. Every input divides the target and the sum-of-divisors function is multiplicative on coprime factors. This proves completeness of the inversion at that one target. Minimality at eight remains open here.
