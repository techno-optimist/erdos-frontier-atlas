# Arithmetic restrictions in the cubic case

P699 · S:triage:699 · 14 December 2026 · proposed results for review

The error in the [complementary approximation](../codex-699-determinants-20261214/interpolation.md) is itself a square after multiplying by the right denominator. [The proof](cube.md) takes that identity in three directions.

* An ideal in a quadratic order must have exact order three in its class group when the odd part of the first quotient is a cube. This excludes a square second quotient in that case.
* The discrepancy between a square and a cube gives an effective bound in terms of the prime factors of the quotients.
* After removing cubes from the odd part of the first quotient and squares from the second, there are only $O(Y)$ possible bad pairs with $f^2s_0\le Y$ across **all** row sizes. The gap argument and quantitative subspace theorem bound the count. They give no effective last row.

The [separate counting proof](../codex-699-surfaces-20261214/README.md) uses only the elementary first section of this note. None of these results establishes existence or nonexistence of a bad pair.

## Replay

Run `python3 -IB controls.py` from here, with Python 3.9 or newer. It checks two examples of the **isolated** norm equation $N^3=d l_0^2+s_0(zH_0)^2$, outside the full row conditions.

| $d$ | $N$ | $l_0$ | $s_0$ | $z$ | $H_0$ | ideal index |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 601 | 163 | 23 | 3 | 1024 | 601 |
| 3 | 43 | 7 | 310 | 1 | 16 | 129 |

The script compares the two-dimensional integer lattices of the cubed ideal and the claimed principal ideal in each case. It excludes a generator of the original norm by enumeration, rejects two incorrect generators, checks 588 cubic discriminants and checks the allocation in the quantitative argument. These examples illustrate how the ideal obstruction works. They do not test the full implication for an actual bad pair. No formal verification or priority is claimed.
