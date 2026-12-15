# How many inputs have the same k σ(k)?

P1060 · research notes for review · 14 December 2026

Write $f(n)=\#\{k:k\sigma(k)=n\}$. [Erdős #1060](https://www.erdosproblems.com/1060) asks about its growth. [A212490](https://oeis.org/A212490) asks instead for the least $n>1$ attaining each exact multiplicity.

- [Six larger examples](mersenne/method.md) realize every exact multiplicity through 300, each at infinitely many targets. This uses 52 published Mersenne primes. Two exact inversion methods check all six examples.
- [Exact multiplicities](mersenne/README.md) uses two small examples where an even target has two odd preimages. Omitting any one of a set of Mersenne primes contributes two solutions. A valuation bound excludes extra solutions.
- [Shifted exponents](P1060.md) give an upper bound by selecting chains under divisibility, and a family of counterexamples to one proposed sufficient estimate. A [refinement](refinement.md) improves the general coefficient to $0.260511$. A [forest of prime successors](forest.md) gives $0.259778$ by accounting jointly for sites that consume the same prime. The corresponding odd-target bound from the original chain proof is $0.153584$.
- [Summing in the two opposite orders](reverse1060.md) gives a shorter proof with $0.258945$ in general and $0.145485$ on odd targets. Averaging over orders and then [paying for a bias](tilt1060.md) improves these to **$0.257791$ and $0.141526$**. These bound the coefficient of $\log n / \log\log n$ in $\log(1+f(n))$. The original growth questions remain open. A [separate determinant estimate](oddpoly.md) handles the exceptional square factors uniformly in the polynomial degree.
- [The substitution graph](mersenne/cliques.md) yields an upper bound $(1.046608+o(1))\sqrt{\log_2 n}$ for inputs with any one fixed powerful odd part. The [exact minimization behind the bound](mersenne/staircase.md) works in all integer bases and counts unions of sets of roots of unity.
- [Small substitutions](mersenne/binary.md) and the [infinite star criterion](mersenne/width.md) restrict how odd squarefree factors can mimic the Mersenne construction. Every finite clique has a common target. The Mersenne prime exponents constitute a complete component.
- [A separate finite certificate](../../certificates/erdos-1060-minima/README.md) reproduces the previously announced sixth and seventh terms by two different inversions, with a common reduction to possible sources of the largest prime. The seventh target is smaller.

Run the small checks here with standard Python 3.9+.

    python3 -IB verify.py
    python3 -IB forest.py
    python3 -IB reverse1060.py
    python3 -IB tilt1060.py
    python3 -IB tiltcheck.py
    python3 -IB mersenne/staircase.py
    python3 -IB mersenne/cliques.py
    python3 -IB mersenne/packets.py
    python3 -IB mersenne/check.py
    python3 -IB mersenne/seeds.py

The analytic arguments are informal. The finite minimum search has its own full replay. No priority claim.
