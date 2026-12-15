# Counting missing common neighbors

P552 · S:deep:552 · S:gap:552:b2891211 · related P85 · 14 December 2026

Write $f(n)=R(C_4,K_{1,n})$ with **n leaves**. A coloring on $N$ vertices avoiding both graphs is exactly a four-cycle-free red graph with minimum degree at least $N-n$. The following are informal proofs for review. No conjecture status changes here.

| Parameters | Consequence | Argument |
|---|---|---|
| Even $q\ge4$ | $f(q^2+3)\le q^2+q+4$ | [Double counting and blocks of four](p552-even-q.md) |
| Odd $q=p-1$, even $p\ge36$, $(2j)^2+4\le p\le(2j+1)^2-5$ | $f(q^2+3)\le q^2+q+4$ with equality for powers of two $p$ in this band | [Induced cycles, signed trace and deletion](p552-odd-q.md) with [smaller cases](audit.md#optional-strengthening-of-the-odd-q-band) |
| $p=2^{2t+1}\ge512$ with even $\lfloor\sqrt p\rfloor$ | Four consecutive exact Ramsey numbers and five graph orders with maximum possible minimum degree $p-1$ | [Plateau and an independent proof at offset two](p552-plateau.md) |
| Even $q\ge64$, $(4j)^2+8\le q\le(4j+2)^2-14$ | $f(q^2+5)\le q^2+q+6$ | [General triangle constraint](p552-plus5.md) and [sharper left endpoint](audit.md#optional-strengthening-of-the-offset-five-band) |

The exact family is infinite. For $p=512$ it gives $f(261121),\ldots,f(261124)=261633,\ldots,261636$ in order. The upper bounds for the other families save one against the general Parsons bound where they apply. They do not yield an unbounded additive deficit, which is the central question in [Erdős #552](https://www.erdosproblems.com/552).

## The first example worth checking

For $q=6$, the even case rules out a four-cycle-free graph of order 46 with minimum degree 7. The [frozen 45-vertex witness](../../certificates/erdos-552-f39/witness.json) has minimum degree 6, so the two sides meet at $f(39)=46$. Use the old verifier only for the lower bound. This argument does not rely on historical upper-bound attributions in its directory. The equality was [already reported independently](https://github.com/zach7036/c4-star-ramsey/blob/main/R_C4_K1_39.md).

For general even $q$, [Boza's Theorem 4](https://arxiv.org/pdf/2409.12770) covers $q\equiv2$ modulo six. [Kawane's preprint, Theorem 1](https://doi.org/10.5281/zenodo.24952193) covers a density-one set with exceptions. The double count here is a way around those remaining cases. Kawane's Theorems 3 and 4 provide the approach behind the different odd-$q$ result here, with one fewer deletion and a different count of edges outside triangles. No priority claim.

## Checks

Run from this directory with standard Python 3.9 or later.

    python3 -IB check.py
    python3 -IB ../../certificates/erdos-552-f39/verify.py

[The review](audit.md) distinguishes exact tests of finite examples and constants from the general arguments. The graph tests construct the smaller polarity graphs, check every indicated choice of deletions, exercise a degree-three counterexample to extending the even result to $q=2$, and test the spectral inequalities at their boundaries. They do not build the 261635-vertex witness. The general construction supplies it by a formula.
