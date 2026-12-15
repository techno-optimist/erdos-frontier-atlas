# When a Fibonacci-like sequence has a finite cover

Write $x_0=a,\ x_1=b,\ x_{j+2}=x_{j+1}+x_j$, with positive coprime starts. A finite prime cover is a fixed finite list of primes such that every term has a factor on the list. An equivalent condition is that some fixed integer shares a nontrivial factor with every term. This is a collection of proposed results for review, including computer-assisted proofs.

## The question that led here

[Erdős #276](https://www.erdosproblems.com/latex/276) asks for an all-composite sequence with **no** finite cover. We do not settle it. The [basic obstruction](escape.md) starts with a short initial interval. Among starts of height at most $H$, at least $cH$ different pairs generate all-composite sequences requiring at least $c'H^{1/20}/(\log H)^2$ primes in any cover. We find that many pairwise coprime terms in a specified window. This uses the even-index cover and odd-index factorization of [Ismailescu and Son (2014)](https://cs.uwaterloo.ca/journals/JIS/VOL17/Ismailescu/ism8.pdf#page=3). The parameters can depend on $H$. The analogous limiting event has positive measure in a space of profinite parameters.

**Stronger obstruction.** Moving the interval gives extra freedom. There are $\gg H$ starts of height at most $H$ for which all terms are composite and every finite prime cover needs
$$
                         \gg H^{0.11045}/(\log H)^2
$$
distinct primes. The claim is for every sufficiently large $H$, allowing the starting pairs to change. The method finds at least that many pairwise coprime terms. A single prime can hit at most one of them.

| Where the prime obstruction comes from | Example exponent in the starting height |
|---|---:|
| [Primitive parameters and an initial interval](energy276.md) | .081 |
| [An interval later in the sequence](energy276.md) | .09375 |
| [Reducing rational directions modulo one prime](projective.md) | .108 |
| [Averaging over the prime](average.md) | .11045 |

The two final arguments both start from Section 7 of [the distribution estimate](energy276.md). Neither uses a fixed prime set for the odd indices. Run `python3 -IB levels.py` to check the exponent comparisons and the modular line identities at 39 primes. This checks 196,478 products of direction ratios. The proof for all parameters also needs the sieve and lattice arguments in the notes.

## Three different minima

| Objective over finite covers | Proposed exact optimum | Proof |
|---|---:|---|
| Fewest primes | 17 | [Digit argument](minimum.md) and [second search](primefree.md) |
| Smallest product | 1821895895860356790898731230 | [Two price searches](primefree.md) |
| Smallest largest prime | 541 | [Seven slices](ceiling.md) |

[Vsemirnov's example](https://cs.uwaterloo.ca/journals/JIS/VOL7/Vsemirnov/vsem5.pdf#page=2) attains the first two together. The third forces a different sequence. Every cover by primes at most 541 contains the same 30 labels, which suffice for that very sequence. The zero classes for the primes 3 and 23 have opposite parity in this case and equal parity in every seventeen-prime cover.

There are [exactly 22 possible sets of seventeen primes](optimal.md), giving 13,271,040 labeled assignments of the vanishing residues. A single pair can admit as many as nine such sets. The smallest possible $\max(a,b)$ for a seventeen-prime cover is 106276436867. Vsemirnov's pair and its reversal with alternating signs are the only positive pairs attaining it. A smaller start with a finite cover would need at least eighteen primes. We do not minimize starts over all covers.

## Reproduction

Use Python 3.9 or later and a C++17 compiler named `c++` supporting unsigned 128-bit integers. No third-party libraries or input data are needed.

    python3 -IB replay.py --full

Omit `--full` to run the main proofs only. Both modes check the even-index construction and reject two changed inputs, enumerate the saturated ranks and verify the parity obstruction, check the largest prime optimum, search with product bounds, and compute the starts and multiplicity distribution. The full option also runs a second product search, the checks in Sections 7–10 of [the price analysis](primefree.md), and [the independent Euclidean check](slopes.md) with a separate rank enumeration that avoids saturation. All binaries and intermediate pattern files go in a temporary directory. The mathematical arguments, including the sieve, require human review.

This excursion began with [a periodic construction in the derivative zero problem](../codex-906-zeros-20261214/periods.md). The recurrence there is a way to construct examples. The prime-cover questions here are separate.
