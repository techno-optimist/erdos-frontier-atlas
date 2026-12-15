# Counting possible cubic exceptions by two approximations

P699 · S:triage:699 · 14 December 2026 · informal proof for review

For $4\le j\le n/2$ call $(n,j)$ bad if $\binom n3$ and $\binom nj$ share no odd prime factor. The number of bad **pairs**, and therefore also the number of affected rows $n\le X$, is
$$
  O(X^{15/79}).
$$
This permits infinitely many exceptions. It leaves the [Erdős question](https://www.erdosproblems.com/699) open. The earlier row-listing algorithm still has exponent $1/5$ up to logarithmic factors.

## Reading order

1. The [original cubic reduction](../codex-699-cubic-20261214/README.md) turns divisibility into two positive integer quotients. It gives a rational approximation with the odd part of the row as denominator, and a fifth-root bound.
2. A [second approximation](interpolation.md) puts an integer factor near a cube root as a function of the small quotient. Fourth divided differences alone give $7/36$.
3. The [eight-column determinant](global.md) forces the points in each short interval onto a rational curve. Away from the critical scales one can use a divisor bound. The remaining [local argument](local.md) uses a second determinant after subtracting a cubic. Its $F,f$ are respectively the scale $Z$ and function $F$ in the global note.
4. An [agreement bound](pairs.md) transfers the row estimate directly to pairs because $15/79>1/6$. It counts simultaneous agreement at prime powers in two neighboring labels.

## Verification

Run the following from here. The first is a short exact check of the exponent arithmetic and polynomial identities, including four intentional failures. The second independently recomputes the finite exclusion through $10^{22}$ and the restriction $2^{56}\mid n$ on any hypothetical bad row. It takes several minutes on one core.

    python3 -IB detcheck/check.py
    python3 -IB third.py

See the [arithmetic and literature review](review.md), [captured third replay](third.txt), and [independent determinant review](detcheck/review.md). Arithmetic checks support the proofs. They do not replace the uniform estimates, and no formal verification or priority is claimed.
