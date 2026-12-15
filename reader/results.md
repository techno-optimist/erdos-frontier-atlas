# Results at a glance

Every result here is a proposal for independent review. An exact answer for a fixed parameter and a proof of a related question have different scopes. The links lead to the arguments, their dependencies and prior work.

## Four starting points

**1. Rich unit circles, #104.** A circle counts if it has radius one and contains at least three given points. With ten points the [exact maximum is 25](../certificates/erdos-104-ten/README.md), under either the “at least three” or “exactly three” rule. The [two incidence patterns](../certificates/erdos-104-ten/classification/README.md) have different degree sequences. With eleven points [the maximum is at most 32](../certificates/erdos-104-ten/eleven/README.md). No asymptotic conclusion follows.

**2. Two distances, #502 and #503.** A Euclidean set in dimension $n$ with exactly two distances has at most $(n+1)(n+2)/2$ points. The [equality proof](../experiments/codex-502-equality-20261214/README.md) leaves only the equally spaced triple in dimension 1 and Lisoněk’s 45-point configuration in dimension 8, up to similarities. A [second result](../experiments/codex-502-equality-20261214/pyramids.md) handles the pyramid question and two concentric layers one point below the bound. See [Yi, Problems 11.1 and 11.2](https://arxiv.org/pdf/2611.05421v2#page=30).

A different argument gives [the exact maximum 277 in dimension 23](../experiments/codex-502-equality-20261214/parity/README.md). The construction was known. The new claim here concerns the upper bound. With Yi’s results, [an extension](../experiments/codex-502-equality-20261214/parity/parity_three.md) gives $n(n+1)/2+1$ for the isosceles maximum in every odd dimension from 25 through 45.

A [packing theorem](../experiments/codex-502-equality-20261214/packing/README.md) answers a different version in sufficiently high dimensions. Fix a squared distance ratio $(m-1)/m$. All maximizers are then incidence drawings of maximum pair packings. We also get a periodic correction for the [largest sets on no common sphere](../experiments/codex-502-equality-20261214/packing/nonspherical.md). A [sampled center](../experiments/codex-502-equality-20261214/packing/sample.md) rules out $3\le m=o(n^{100/443})$ as competitors to the Johnson construction. A [refinement](../experiments/codex-502-equality-20261214/packing/layers.md) gives the sharp leading term $(n+1)^2/(m(m-1))$ and forces near-maximal sets to be packings within an explicit deficit from the Johnson bound whenever $n+1\ge C m^{6.54}$ for a sufficiently large constant $C$. Larger ratios remain.

**3. Two leading zeros and complete graphs.** For
$$
 E_q(z)=\sum_{k\ge0}q^{k(k-1)/2}z^k/k!,
$$
the [first and second zeros](../experiments/codex-906-zeros-20261214/sokal/README.md), ordered by modulus, are separated from the rest for $0<|q|\le1$, $q\ne1$. The [ratio](../experiments/codex-906-zeros-20261214/sokal/ratio/README.md) has strictly positive Taylor coefficients in all positive degrees. [Three inequalities](../experiments/codex-906-zeros-20261214/sokal/extension/cone.md) decide coefficientwise nonnegativity for arbitrary joint real powers of the two normalized branches. These claims require both interval certificates and analysis on the boundary.

The [complete-graph argument](../experiments/codex-906-zeros-20261214/sokal/complete/README.md) puts every nontrivial reliability zero strictly inside the unit circle in the failure variable. See [Buys, Question 4.1](https://arxiv.org/pdf/2604.07541#page=7) and [Sokal, Big Conjectures 3–7](https://lipn.fr/~cb/Seminaires/Slides/Sokal_May_24_11_talk1.pdf#page=8). The [stronger graph coefficient signs](../experiments/codex-906-zeros-20261214/sokal/graph_sign.md) and [single crossing](../experiments/codex-906-zeros-20261214/sokal/saddle.md) apply at sufficiently large orders, without a numerical threshold. The [comparison of consecutive orders](../experiments/codex-906-zeros-20261214/sokal/extension/adjacent/README.md) gives a sign test for weighted products, a single crossing of adjacent laws and distinct limiting exponents for two quotients. The general questions about all zero branches remain outside these claims.

**4. Finite cover obstructions, #276.** Vsemirnov’s 17 primes attain the proposed [minimum number and product](../experiments/codex-276-covers-20261214/README.md). There are [22 minimal-size sets](../experiments/codex-276-covers-20261214/optimal.md). A single pair can admit nine. The different objective of [minimizing the largest prime](../experiments/codex-276-covers-20261214/ceiling.md) forces 30 primes, the largest 541. For [a varying family](../experiments/codex-276-covers-20261214/escape.md) [the strongest estimate](../experiments/codex-276-covers-20261214/average.md) gives at least a constant times $H^{0.11045}/(\log H)^2$ necessary primes for at least a constant times $H$ starting pairs of height at most $H$. Every term is composite. A single ordinary integer pair escaping every finite set remains elusive.

## The cubic question, #699

For $4\le j\le n/2$, call $(n,j)$ bad if $\binom n3$ and $\binom nj$ have no common odd prime divisor. This is one slice of the full question. The practical [fifth-root reduction](../experiments/codex-699-cubic-20261214/README.md) predates this sprint. A [separate implementation](../experiments/codex-699-determinants-20261214/review.md) checked the arithmetic.

The main change is [a faster theoretical listing algorithm](../experiments/codex-699-surfaces-20261214/README.md). The expected bit complexity to list every bad pair through $X$ is $X^{199/1199+o(1)}$. The exponent falls below $1/6$ by $5/7194$. The [deterministic row shortlist](../experiments/codex-699-surfaces-20261214/listing/batch.md) costs $O(X^{101/601}(\log X)^{O(1)})$. The consequences concern asymptotic complexity and counting. We have neither a practical implementation of those new exponents nor a new numerical exclusion limit. [Restrictions from quadratic orders](../experiments/codex-699-norms-20261214/README.md) provide a second route.

## Analysis and geometry

**Lemniscate paths, #1041.** The original counterexample belongs to [ani](https://www.erdosproblems.com/forum/thread/1041#post-8861). In a degree-16 example, the [infimum path length](../experiments/codex-1041-paths-20261214/corridor.md) lies in $[2.0007657729450,2.0007657734343]$. [The construction](../experiments/codex-1041-paths-20261214/README.md) includes every degree from 11 through 23 and all but $O((\log X)^4)$ of the 23-smooth degrees up to $X$. The smooth integers themselves have density zero.

**Disk covers, #509.** For the closed unit lemniscate of a monic degree-$n$ polynomial, the [universal bound](../experiments/codex-509-capacity-20261214/README.md) uses at most $n$ disks of total radius below 2.1395. For [two disjoint continua](../experiments/codex-509-capacity-20261214/two.md) the optimal universal factor against logarithmic capacity is 2. Several three-component limits can be excluded. The universal target 2 is unresolved.

**Derivative zeros, #906.** An [explicit quadratic phase](../experiments/codex-906-zeros-20261214/fock.md) illustrates the difference between a fixed disk and the whole plane. The [growth tests](../experiments/codex-906-zeros-20261214/README.md) cover prescribed rates. For growth $\log M(r)\sim r^p/p$ and $p>2$, the optimal normalized lower limit comes from [a triangular lattice](../experiments/codex-906-zeros-20261214/attainment.md). The optimal upper limit is strictly larger. A [modulation](../experiments/codex-906-zeros-20261214/better.md) improves on locally quadratic phases. Its [period search](../experiments/codex-906-zeros-20261214/periods.md) suggested the excursion into #276.

## Arithmetic and combinatorics

**Coprime neighbors, #1100.** For squarefree integers with $k$ prime factors, the maximal count of adjacent coprime divisors has a [limiting exponential base](../experiments/codex-1100-shift-20261214/README.md) strictly between 1.6382603484 and 1.84586. The bound by divisor count has exponent 0.8842925 for arbitrary integers, up to logarithms. With $r$ consecutive pairwise coprime divisors the log of the corresponding base is asymptotic to $(\log r)/r$. The [transition when $k/r\to2$](../experiments/codex-1100-shift-20261214/mates.md) requires remembering partners. The exact base for pairs is open.

**Inverse divisor sums, #1060.** Every exact multiplicity through 300 occurs infinitely often for $k\mapsto k\sigma(k)$. The [growth bounds](../experiments/codex-1060-fibers-20261214/README.md) give coefficients 0.257791 in general and 0.141526 for odd targets on the $\log n/\log\log n$ scale. The [least common multiple problem](../experiments/codex-1060-fibers-20261214/mersenne/staircase.md) has an exact answer in every integer base. The [sixth and seventh minima](../certificates/erdos-1060-minima/README.md) independently reproduce earlier announcements.

**Reciprocal tails, #243.** If $a_n^2/a_{n+1}=1+\lambda/n+o(n^{-\lambda})$ for increasing positive integers and $\lambda>1$, then [the reciprocal sum is irrational](../experiments/codex-243-tails-20261214/README.md). The extension concerns integer $\lambda$. Mere convergence of that ratio to one remains open here.

**Sidon sumsets, #153.** The [lower limit 30.062](../experiments/codex-153-sidon-20261214/triangle.md) for the normalized sum of squared gaps uses three shifts. A [random model](../experiments/codex-153-sidon-20261214/model.md) reveals why the two-point constraints alone fall short of proving divergence.

**Stars versus four-cycles, #552 and #85.** A [count of missing common neighbors](../experiments/codex-552-cycles-20261214/README.md) removes the exceptions to one even-parameter estimate. There is also an infinite family of four consecutive exact Ramsey numbers. The general deficit question is open.

**Johnson colorings, #835.** Any [17-coloring at $k=16$](../experiments/codex-835-symmetry-20261214/README.md) would have restricted symmetry even allowing color relabeling. No construction or general impossibility is claimed.

**Plateau, #962.** The [201 equal values](../certificates/erdos-962-plateau/README.md) belong to the pre-sprint baseline. This certificate is included to record the starting point of the branch.
