# Coprime neighbors among the divisors of an integer

**P1100** · `S:gap:1100:3028b7c3` · Local research notes, 14 December 2026.
These are proposed results for review. The original ledger and its bounds
are untouched.

For positive divisors $1=d_1<\cdots<d_{\tau(n)}=n$, let
$f(n)=\tau_\perp(n)$ count the indices with $\gcd(d_i,d_{i+1})=1$.
[Erdős problem 1100](https://www.erdosproblems.com/1100) asks about both the
size of the integer and its number of prime factors. We separate those
questions. Natural logarithms are used throughout.

## What the arguments give

* **Bound the integer by $x$.** For $M(x)=\max_{n\le x}f(n)$,
  $$
     .16222<\liminf_{x\to\infty}\frac{\log M(x)\log\log x}{\log x}
      \le\limsup_{x\to\infty}\frac{\log M(x)\log\log x}{\log x}<.612945.
  $$
  The lower bound already holds with squarefree integers. Choose ordinary
  primes in several size ranges. Isolate most products in a prescribed
  family, then use two larger primes to put disjoint products next to
  each other. See [the proof and constants](tall.md).
* **Fix the number of primes.** If $g(k)$ is the largest $f(n)$ for
  squarefree $n$ with $k$ distinct prime factors, then
  $$
    1.6382603484<\lambda^{1/6}\le
     \gamma:=\lim_{k\to\infty}g(k)^{1/k}\le2^{.8842925}<1.84586,
  $$
  where $\lambda$ is the largest real root of
  $X^3-20X^2+13X-2$. For the lower bound use six bits to write a
  base-48 digit. Some numbers now have several representations.
  The secondary order, which alternates signs, determines which
  representations become neighbors. [The overlap construction](overlap.md)
  is [optimal in a restricted class](chains.md) with changing radices.
* **Allow arbitrary prime powers.** The uniform estimate
  $f(n)\ll (1+\log\tau(n))^2\tau(n)^{.8842925}$ gives the upper
  bounds above. To count pairs, [mark some unused primes](mark.md)
  and choose a second pair knowing only these marks. This also gives
  an exponent of $.8842926$ for the sum of $1/(d_j-d_i)$ over
  *all* $i<j$ by [the divisor argument](regular.md).
* **Require $r$ consecutive divisors to be pairwise coprime.** With
  $r\ge2$ fixed, the logarithm of the maximum for $n\le x$ still has
  order $\log x/\log\log x$. [The proof](runs.md) includes the
  asymptotically best coefficient within our finite optimization
  criterion. For the separate squarefree question with $k$ primes,
  [the rate $\gamma_r$ exists](longlimit.md), and
  [its logarithm is asymptotic to $(\log r)/r$](strings.md) as
  $r\to\infty$. The [two smallest columns](twocolumns.md) save
  $(1/2+o(1))/r^2$ in the elementary upper bound on the logarithm.
* **Let the length grow.** For $k/r\to2$, the maximum number of
  pairwise coprime runs has order $k(1+\max(0,k-2r))$. The proof
  [tracks partners of earlier singletons](mates.md). The
  [other regimes](regime.md) include exact answers for $k<3r/2$
  and matching powers at every fixed nonintegral ratio above one.
  [Higher integer ratios](integer.md) remain only partially resolved.

Neither the exact unrestricted $\gamma$ nor the precise limiting
behavior of the size-constrained maximum is determined here. The
methods for the two lower bounds have different costs in prime size.
We make no claim of priority or formal verification.

## Reading order

1. [The growth rate exists](limit.md). Rounding a class of comparable
   gaps gives a common translation with polynomial loss. Taking products
   recovers the exponential rate. [Four atoms](audit.md) already give
   $7^{1/4}$, greater than the golden ratio. [Six atoms](lower.md)
   allow carries. [Overlapping positions](overlap.md) give the
   strongest lower bound. [An invariant convex set](chains.md)
   gives the matching upper bound for binary and ternary chains.
2. [The marked-copy proof](mark.md) and [prime powers](nearest.md)
   contain the strongest upper bound. For the short supporting-line
   calculation see [the chain rule](chain.md), Section 2, and
   [two entropy experiments](sides.md), Section 4.
   [Consequences](regular.md) includes the mean, maximal order and
   reciprocal differences, and recovers the **known** sharp exponent
   for regular injections.
3. [The size-constrained construction](tall.md) and
   [its extension and optimization](runs.md) are self-contained apart
   from standard theorems on primes. [Repeating a run](longlimit.md)
   and [counting runs](strings.md) use only elementary subset orders
   and the prime realization in [limit.md](limit.md).
4. [The limit of mixed radices](ceiling.md) explains why adding a
   bounded number of layers with carries need not improve the rate
   to second order for long runs. [An incidence argument](twocolumns.md)
   gives a general upper bound for both versions of the question.
5. Earlier estimates and alternate checks are retained. See
   [the two-copy count](count.md), [its entropy version](upper.md),
   [the extension to all integers](mixed.md),
   [a second entropy proof](powers.md), [squarefree optimization](tighter.md)
   and [the earlier prime-power tables](combined.md).

## Checks

Run `python3 -IB replay.py` from this directory using Python 3.9 or
later. This runs the separate checks in one process with no network
or external dependencies. The arguments valid for infinitely many
parameters are in the notes. The programs check their finite inputs,
illustrations and deliberately damaged alternatives. There is no
need to generate the large primes used in the existence proofs.

* `overlap.py` enumerates all ordinary subsets through 18 bits.
  `chains.py` verifies 3,872 inequalities for 242 vectors under 16
  generators by integer arithmetic.
* `mark.py` and `nearest.py` bound the binary and nonbinary entropy
  costs, including the tail for arbitrary exponents. `tall.py` and
  `tall_check.py` check the 512 prime ranges and 131,328 local costs.
* `longlimit.py` and `strings.py` sort actual subset sums and check
  the promised blocks and labels on small instances.
* `regime.py`, `mates.py` and `integer.py` check growing-length
  examples, including exact counts, overlap spacing, the role of the
  smallest weight, and carry windows crossing between blocks.
* `verify.py`, `upper.py`, `power_check.py`, `powers.py`, `tighter.py`,
  `combined.py` and `chain.py` replay the intermediate bounds, including
  7,070 dyadic rounding instances and 5,708 ordered pairs of copies.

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
* [The report on Korsky's 2026 manuscript](https://erdosproblems.ai/wiki/problems/divisors/E1100/claims/2026_07_31_korsky)
  gives the coefficient $.03648\ldots$ in the lower bound for
  the size-constrained maximum. Our one-range calculation doubles
  the stated variational lower constant. Multiple ranges and
  [Baker, Harman and Pintz's prime interval theorem](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=1)
  give the displayed result. We used the public report for this comparison.
* [Erdős and Tenenbaum, Theorems 5 and 6](https://www.renyi.hu/~p_erdos/1989-37.pdf#page=5)
  treat longer runs. We compare with the lower bound in Theorem 6.
  We do not address the almost-all assertions here.

The literature search was bounded. The claims above are comparisons
with these references and are subject to outside mathematical review.
