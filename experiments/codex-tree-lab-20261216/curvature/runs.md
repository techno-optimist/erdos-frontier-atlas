# How long can a tree independence sequence bend upwards?

**Research draft for review · 16 December 2026 · [Erdős 993](https://www.erdosproblems.com/993)**

Write $i_j$ for the number of independent sets of size $j$. A strict break of log-concavity at $j$ means
$$
                     i_{j-1} i_{j+1} > i_j^2.
$$
Equivalently, the ratio of successive counts increases. Let $R_3(n)$ and $R(n)$ denote the maximum possible number of consecutive strict breaks in an $n$-vertex tree of maximum degree at most three and in an $n$-vertex forest, respectively. All logarithms with no indicated base are natural.

**Proposed answer.** As $n\to\infty$,
$$
       R_3(n)=\Theta(n/\log\log n),\qquad
       R(n)=\Theta(n/\log\log n).
$$
The same order follows for unrestricted trees. The lower bound applies at every sufficiently large order. The ranks it uses are themselves at distance $\Theta(n/\log\log n)$ below the independence number.

| Direction | Bound after multiplying by $\log\log n/n$ | Scope |
|---|---|---|
| [Lower construction](runs-lower.md) and [sharper constant](constant.md) | $\liminf\ge(\log 26)/240$ | Subcubic trees |
| [Upper estimate](runs-upper.md) | $\limsup\le(\log 2)/6$ | All forests, even for weak breaks |

A later [entropy bound](../edge/entropy.md) and [ordered construction](../edge/ordered.md) propose matching leading constants for all fixed degree caps of at least three, including unrestricted degree. These arguments give no effective first order for the construction.

## Why two logarithms?

Weight a size-$j$ independent set by $\lambda^j$. This leaves the break inequalities invariant and moves the probability mass to larger ranks as $\lambda$ increases.

For the lower bound, a binary tree of height $h$ has $2^h$ terminals. At activity of order $h^3$, an occupied or vacant center can change the typical size by order $2^h$. Each terminal needs only order $\log h$ vertices in our construction. Thus the tree's order is proportional to $2^h\log h$, while the interval of breaks is proportional to $2^h$. To turn that separation into consecutive strict inequalities, we combine seventeen independent sums of progressively shorter trees and then join all the pieces by a path. Their limiting density is explicit near the interval of interest. Uniform estimates for the characteristic functions transfer its curvature to neighboring lattice probabilities.

For the upper bound, a long log-convex run cannot straddle the mean of a highly concentrated distribution. A weighted sum over downward paths gives concentration uniformly up to an activity just below $(\log n)^3$. Beyond the corresponding mean, entropy limits how many ranks are left. The logarithm of this activity is of order $\log\log n$.

## How to audit

Each proof can be read separately. Neither assumes a previous Atlas theorem or a numerical curvature certificate.

1. [The upper argument](runs-upper.md) uses conditional expectations, an antichain estimate for path products, and an entropy bound from a matching in a forest. The key uniformity is the dependence of the variance estimate on the activity cutoff.
2. [The lower argument](runs-lower.md) uses conditional tree recursions, a variance calculation for a branching martingale, and Fourier inversion. In particular §6 treats both the frequency range where the binary expansions supply smoothing and the higher lattice frequencies. The activity, terminal tree and number of components vary with the height.
3. The finite controls [runs-upper.py](runs-upper.py) and [runs-lower.py](runs-lower.py) use the Python 3.9+ standard library. They test identities used in the proofs. They do not build a tree large enough to demonstrate the asymptotic lower bound directly.

~~~
python3 -IB runs-upper.py
python3 -IB runs-lower.py
~~~

4. [Improving the constant](constant.md) changes the widths of the uniforms, uses a more efficient terminal and lets the branch heights differ by two. The [extra checks](constant.py) test the recursions, curvature and interpolation. Read this after the first lower construction.

## Context

This is a question about local log-concavity. A run of breaks can lie entirely on a decreasing side of a unimodal sequence. Compare the [forest unimodality preprint of Li, Vallier and Zhang](https://arxiv.org/abs/2610.07943), the discussion in [Fang, Lu, Nevo, Yao and Zheng, §9](https://arxiv.org/pdf/2609.20961#page=17), [Bautista-Ramos, Guillén-Galván and Gómez-Salgado on consecutive breaks](https://doi.org/10.1007/s00373-026-03054-4), and the [Evidence Press candidate motivating the branching construction](https://evidencepress.org/releases/tree-log-concavity-linear-gap/). We make no priority claim. The infinitary arguments are proposed mathematics, pending independent review.
