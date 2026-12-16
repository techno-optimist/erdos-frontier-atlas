# Long runs of strict log-convexity in tree independence sequences

For a concrete [17,568-rank run](../witness/README.md), no asymptotic theorem is needed. A [complementary lower bound](../edge/annuli.md) puts the proposed endpoint of guaranteed strict log-concavity in $[0.8410141,0.88275)$. The [peak problem](../peak/README.md) uses a different statistic.

Research draft, 16 December 2026 · [Erdős 993](https://www.erdosproblems.com/993) · `S:triage:993`

For a graph with $N$ vertices write $i_k$ for the number of independent sets of size $k$, and $\alpha$ for the largest such size. Call $k$ a **break** if $i_{k-1}i_{k+1}>i_k^2$. This means that the ratio of successive counts increases. The counts themselves may be decreasing throughout.

## The longest possible run

[How long can a tree independence sequence bend upwards?](runs.md) gives a proposed order of growth of **$n/\log\log n$** for the longest run of consecutive breaks in an $n$-vertex forest. A tree of maximum degree three suffices for the lower bound at every sufficiently large order. The two [upper](runs-upper.md) and [lower](runs-lower.md) arguments use different tools. [Three changes](constant.md) give an explicit lower constant above $0.01357$. The [ordered construction](../edge/ordered.md) goes further and matches the [entropy bound](../edge/entropy.md), giving proposed sharp constants of about $0.0678924$ for degree three and $0.115525$ for unrestricted degree.

## Proposed results at fixed activity

1. There are trees of **maximum degree three** with $\Omega(N^{0.65})$ consecutive breaks, uniformly at ranks $(0.934555628\ldots+o(1))\alpha$. They consist of three binary trees joined to one vertex, with each terminal vertex stretched into a path of eight vertices.
2. Trees of **maximum degree seven** can have $\Omega(N^{0.63})$ consecutive breaks below $0.884\alpha$. In particular the right endpoint $b_{\rm lc}$ from [Fang, Lu, Nevo, Yao and Zheng, §9](https://arxiv.org/pdf/2609.20961#page=17) is less than $0.884$, both for forests and for trees.
3. For every $\varepsilon>0$ there is a **fixed** odd $n$ such that for all sufficiently large $h$ the tree $T(2^h1^n)$ of [Galvin, Questions 3.1–3.2](https://arxiv.org/pdf/2502.10654#page=7) has $\Omega_\varepsilon(N^{1-\varepsilon})$ consecutive breaks. Their relative ranks tend to a constant strictly below one, depending on $n$. The exponent statement uses no numerical certificate.

An [off-center test](shift.md) improves the degree-seven bound to $\Omega(N^{0.633})$ consecutive breaks below $0.88275\alpha$. With maximum degree three it gives $\Omega(N^{0.64})$ consecutive breaks below $0.91195\alpha$.

Here $N$ runs through the orders of the constructed trees. There is no effective first height in these statements. All three conclusions concern log-concavity. None contradicts unimodality.

A [second integration method](cross.md) checks why both displaced examples work. Moving the test to zero or reversing the displacement flips the sign in each case. For a cutoff at a [fixed fraction of the maximum rank](../edge/fraction.md) this leads to a proposed growth exponent, even when that fraction is fixed before choosing the tree.

## Why the size distribution matters

Give a set of size $k$ weight $\lambda^k$. This rescales each side of the log-concavity inequality by the same factor. The right $\lambda$ makes a child of any vacant branching vertex occupied with one fixed probability $p$. A choice near the top then changes the expected count on the $h$th level by order $(dp)^h$, where $d$ is the branching number. That signal can exceed the square-root scale of the tree.

This mechanism comes from the anonymous 1 December [Evidence Press candidate](https://evidencepress.org/releases/tree-log-concavity-linear-gap/), which reports a break near $0.94626\alpha$ with maximum degree twelve. Its questions include lowering that rank and describing blocks of breaks. Our approach replaces the pendant leaf by a calibrated rooted tree and identifies the limiting density down to second lattice differences. A short interval of positive log-curvature then accounts for an entire run of consecutive failures. A second tree, chosen to have a small mean number of occupied vertices, shifts the relative rank while preserving the curvature signal.

Earlier work includes [Bautista-Ramos on spherically symmetric trees](https://arxiv.org/abs/2610.04172), [Bautista-Ramos, Guillén-Galván and Gómez-Salgado on consecutive breaks](https://doi.org/10.1007/s00373-026-03054-4), and a [dossier reporting arbitrarily long consecutive blocks](https://www.trureturing.org/research/bautista-ramos-guillen-galvan-gomez-salgado-2026-consecutive-violations/). The quantitative location, degree and length matter together here. For the distinction from Erdős's original question, see the [forest unimodality preprint of Li, Vallier and Zhang](https://arxiv.org/abs/2610.07943).

## Read and replay

- [The local limit argument](limit.md) proves the transfer from a continuous density to consecutive breaks.
- [The constructions](trees.md) give the two concrete examples and the all-exponents argument.
- [The curvature certificate](bounds.md) proves the error bounds behind [the integer checker](curvature.py) and [a second implementation](moments.py) that integrates a global power series.

Run from this folder with Python 3.9 or later. No network, compiler or third-party packages are needed.

```sh
python3 -IB curvature.py
python3 -IB moments.py
python3 -IB controls.py
python3 -IB shift.py
python3 -IB runs-upper.py
python3 -IB runs-lower.py
python3 -IB constant.py
```

The computation certifies finite inequalities. The passage to all sufficiently large heights is mathematical and needs independent review. These are AI-assisted proposals, with no priority or formal-verification claim.
