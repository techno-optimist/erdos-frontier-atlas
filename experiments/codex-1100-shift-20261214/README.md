# Coprime neighbors among the divisors of an integer

**P1100** · `S:gap:1100:3028b7c3` · Local research notes, 14 December 2026.
These are proposed results for review. The original ledger and its bounds
are untouched.

For positive divisors \(1=d_1<\cdots<d_{\tau(n)}=n\), let
\(f(n)=\tau_\perp(n)\) count the indices with \(\gcd(d_i,d_{i+1})=1\).
Let \(g(k)\) be the largest \(f(n)\) for squarefree \(n\) with exactly
\(k\) prime factors. We address the third part of
[Erdős problem 1100](https://www.erdosproblems.com/1100).
The proposed bounds are
\[
 \left(\frac{19+\sqrt{329}}{2}\right)^{1/6}
 =1.62729184785\ldots
 \ \le\ \gamma:=\lim_{k\to\infty}g(k)^{1/k}\ <\ 1.850326 .
\]
We also obtain \(f(n)\ll\tau(n)^{0.8877794}\) for **all** \(n\),
including arbitrary prime powers. The same saving applies to the sum
of reciprocal differences over all unordered pairs of distinct divisors.

The exact value of \(\gamma\) remains open in these notes. We do not
give finite maxima, claim priority, or give a formal proof. No
assertion about the almost-all problem depends on the results here.

## Two ideas to try by hand

* **Organize ties on purpose.** The six weights \(1,2,4,8,16,22\)
  cover the digits 0 through 53. Ten values have two representations.
  Alternate which representation comes first. A single additional
  weight gives a repeated translation. Carries through the digits
  count the successful disjoint neighbors. The smaller four-weight
  example already grows faster than the golden ratio.
* **Split the unused primes.** A pair of coprime divisors has two
  disjoint supports. The remaining set \(C\) identifies the pair.
  Split $C$ in two by looking at another pair. Append the two pieces
  separately to the first divisor. The resulting divisors have a
  product controlled by the original gap. Two ways of sampling the
  second pair give complementary entropy bounds. We combine them
  on a family with a fixed number of unused single primes.

## Reading order

1. [The growth rate exists](limit.md). Rounding a class of comparable
   gaps produces a common translation with polynomial loss. Taking
   products recovers the exponential rate.
2. [The small example](audit.md) gives the four-atom version independently
   checked by sorting every subset through 17 atoms.
   [The six-atom example](lower.md) gives the stated lower bound.
3. [Two experiments](sides.md) prove the sharper squarefree bound.
   [Repeated primes](combined.md) completes it for arbitrary integers
   and includes the probability tables for the finite cases.
4. [Regular injections and consequences](regular.md) recovers the
   **known** sharp exponent for Tenenbaum's abstract class and explains
   what the adjacency condition buys. It includes bounds on maximal
   order, the mean, and reciprocal differences.
5. Earlier routes give a slightly larger base, 1.852641. See
   [the two-copy count](count.md), [its entropy version](upper.md),
   [the extension to all integers](mixed.md), and
   [a second entropy proof](powers.md). The [separate squarefree
   optimization](tighter.md) also gives 1.850326.

## Checks

Run from this directory with a standard-library Python 3 interpreter.

```sh
python3 -IB verify.py
python3 -IB upper.py
python3 -IB power_check.py
python3 -IB powers.py
python3 -IB tighter.py
python3 -IB combined.py
```

The first checks both transfer matrices, the four-atom example,
the root enclosure, the exact comparisons for the two counting
bounds, 7,070 dyadic rounding instances and 5,708 ordered pairs in the
two-copy check. The second independently encloses the five entropy
margins by rational series. The third checks [the integer tables](laws.py),
including the charge for two different digits giving the same absolute
difference, and the fourth verifies separate entropy weights for
exponents one through eight. The last two check the sharper bound, including
the supporting line and every digit table through exponent 16.
The six scripts reject fifteen planted failures in total. They do not search for optimal weights or prove the infinite
arguments in the text. The prime realization uses Bertrand's postulate.
There is no need to construct the resulting enormous primes.

## Prior work and scope

* [Erdős and Tenenbaum (1989), Theorem 1 and (1.6)](https://www.renyi.hu/~p_erdos/1989-37.pdf#page=3)
  give the squarefree base \(3/2^{2/3}=1.88988\ldots\).
  [Tenenbaum (1991)](https://tenenb.perso.math.cnrs.fr/PPP/Hilbert.pdf)
  and [de la Bretèche (2000)](https://doi.org/10.1016/S0019-3577(00)80008-7)
  treat the broader class of regular injections. De la Bretèche's
  sharp exponent for that class is \(\log_2 3-2/3\). See also the
  [bibliographic review](https://portal.mardi4nfdi.de/wiki/On_a_class_of_arithmetic_functions_related_to_the_divisors_of_an_integer).
* [Chevyrev, Searles and Slinko](https://arxiv.org/abs/1103.3938)
  obtain a Fibonacci lower bound for facets of comparative probability
  orders. The [problem discussion](https://www.erdosproblems.com/forum/thread/1100#post-8219)
  points out its implication here. Flippable pairs are disjoint and
  adjacent and can be realized by prime logarithms. Our construction
  counts a larger class of adjacencies. It gives no counterexample
  to a conjecture about the number of facets.
* [Ross's reduction](https://zenodo.org/records/20769000) raises the
  question whether the exponential base exceeds the golden ratio.
  His [later paper](https://zenodo.org/records/21790847) approaches
  the golden-ratio lower bound via a random layer. The strict
  inequality here comes from deterministic repeated digits.
* A maximum with \(n\le x\) and no restriction on the number of
  prime factors is a different problem. See the
  [report on Korsky's 2026 manuscript](https://erdosproblems.ai/wiki/problems/divisors/E1100/claims/2026_07_31_korsky).
  The construction in these notes for the lower bound spends primes far
  too large to give the corresponding lower bound as a function of \(x\).
  The pointwise **upper** estimate does apply to that question.

The literature search was bounded. The claims above are comparisons
with these references and are subject to outside mathematical review.
