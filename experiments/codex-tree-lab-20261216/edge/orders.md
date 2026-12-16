# A guide to long runs in forest independence sequences

Research drafts for review · 16 December 2026 · [Erdős 993](https://www.erdosproblems.com/993)

Write $i_j$ for the number of independent sets of size $j$ and $\alpha$ for the largest size. A **break** at rank $j$ means $i_j^2<i_{j-1}i_{j+1}$. In other words the ratio $i_{j+1}/i_j$ increases. This can happen even if the counts are decreasing. The research here concerns these local inequalities. See the [context and related work](../curvature/README.md) for the separate question of unimodality.

## Which question is being asked?

Let $n$ count vertices. Every row concerns the longest interval of consecutive breaks under its stated restriction. Each order of growth is proposed for **every sufficiently large $n$**.

| Permitted ranks | Graphs | Order of the longest run |
|---|---|---|
| [Anywhere](../curvature/runs.md) | All forests, all trees, or even just subcubic trees | $\Theta(n/\log\log n)$ |
| [Up to $\mu_L$ at fixed activity](powers.md) | All forests at the ternary calibration, subcubic forests and trees from the [binary calibration onward](high.md) | $\Theta(n^\beta)$ |
| [Up to $c\alpha$, $0.882748\le c\le0.8892$](wide.md) | All forests or all trees | $\Theta((n/\log n)^\beta)$ |
| [Degree-specific fractions](wide.md) | Forests or trees under each fixed maximum degree bound $\Delta\ge4$ | $\Theta((n/\log n)^\beta)$ |
| [Up to $c\alpha$, $0.911942\le c<1$](high.md) | Subcubic forests or subcubic trees | $\Theta((n/\log n)^\beta)$ |

For example, a subcubic tree can have a much longer run if its position is unrestricted than if it must end by $91.2\%$ of $\alpha$. The longest-run construction approaches the last ranks in relative position.

## What determines the power?

Give each independent set of size $j$ weight $\lambda^j$ and let $\mu_\lambda$ be its mean size after normalization. Varying $\lambda$ moves that mean without changing any break inequality.

* For a **mean cutoff** use the stated activity $L$ itself. The two [calibrations](../curvature/shift.md) have $L$ about $55.50118$ and $72.94011$ respectively.
* For a **fraction cutoff** solve $A(L)=c$. Without a degree limit, $A$ is the infimum of $\mu_\lambda/\alpha$ over finite nonempty forests, equivalently trees. For a degree limit take the restricted infimum for forests. For connected trees with a degree limit take the lower limit of the minimum at each order as the order grows. The [connected comparison](glue.md) keeps these last two definitions separate.

Use $d=3$ in the ternary range and $d=2$ in the subcubic range. Then
$$
                 L=\frac{p}{(1-p)^{d+1}},\qquad
                 \beta=\log_d(dp),\qquad 0<p<1 .
$$
For fixed fractions the ternary power is between $0.63368$ and $0.6662$. The binary power is between $0.641$ and $0.704$ through $c=0.9125$, then approaches one as $c$ approaches one. The [high-activity estimate](entropy.md) gives a more precise rate in the subcubic case,
$$
     \lim_{c\uparrow1}(1-c)\log\frac1{1-\beta(c)}=\frac{h_2}{3},
     \qquad h_2=0.407354522739\ldots.
$$
Evaluating the exact powers requires the inverse mean functions. The estimates for fixed $c$ do not assert uniformity as $c$ tends to one with $n$.

The extra logarithm at a fixed fraction comes from a tradeoff. Putting the middle of a run at the mean requires fluctuations comparable to the length of the run. Near $L$, staying below $c\alpha$ forces the mean close to its minimum. The [variance bound using that difference](defect.md) then constrains how much of the tree can produce large fluctuations. Moving further below $L$ lowers the available exponent. The matching lower constructions use activity $L\exp(-1/\log n)$ and put about $n/\log n$ vertices in the branching part of the tree.

## How the arguments fit together

1. For **unrestricted positions**, the [upper](../curvature/runs-upper.md) and [lower](../curvature/runs-lower.md) proofs stand on their own. A [later refinement](../curvature/constant.md) improves the lower constant. An [entropy calculation](entropy.md) gives the upper constant $h_{\Delta-1}/6$ for each degree cap $\Delta\ge3$, with $h_\infty=\log 2$ for unrestricted degree. The [ordered signs](ordered.md) attain this constant at every sufficiently large order up to a factor tending to one. They can also approximate every probability law on the resulting interval of scaled shortfalls from $\alpha$.
2. For **fixed fractions**, the [power estimates](powers.md) control variance. The [degree construction](degree.md) supplies a branching tree with a chosen limiting distribution. The [profile theorem](profiles.md) transfers strict positive log-curvature of the limiting density to consecutive lattice ranks. The [off-center calculation](../curvature/shift.md) gives the starting signs, extended across intervals by the [ternary](wide.md) and [binary](binary.md) derivative bounds.
3. The [first fixed-fraction proof](fraction.md) and its [bounded-degree version](bounded.md) give the matching lower constructions. Their original upper bounds leave a logarithmic gap. The [absolute difference argument](defect.md) and [connected comparison](glue.md) close that gap. The latter also shows that on any compact activity interval one sufficiently large finite degree bound realizes the unrestricted infimum throughout.
4. The [wider ternary interval](wide.md) reuses these arguments with new tables and extends the degree coverage to four, five and six. The [subcubic case](binary.md) uses a different branching law and its own numerical comparisons. A [twelve-moment test and a new transfer inequality](high.md) extend the subcubic result to every fixed fraction from $0.911942$ up to one, excluding one itself.
5. At a fixed activity, [the central window](near.md) has a sharp transition in relative rank. Within one standard deviation of the mean, the earliest break lies at $A(\lambda)+\Theta(n^{1/(2\beta)-1})$ in the calibrated intervals. Near-minimizers have a Gaussian limit if the difference between their mean and $A(\lambda)\alpha$ is sufficiently small.
6. When [the activity is prescribed](phase.md) as $\lambda_n=(\log n)^{u+o(1)}$, the scaled shortfall $(\alpha-X)\log\log n/n$ has only constant limits for $u<3$. For $u>3$ any probability law supported on $[0,h_{\Delta-1}/(2u)]$ is possible. At $\lambda_n\sim c(\log n)^3$ the [largest possible support diameter](diameter.md) is exactly $h_{\Delta-1}\exp(-1/(c^{1/3}\log2))/6$ for $c>0$.
7. At that critical scale the [location estimate](skew.md) singles out the unique widest interval. The [alternating construction](control.md) and its extension to [finite patterns](pattern.md) give a larger collection of shorter intervals. A [variational description](support.md) proposes the exact feasible set. It implies [limits on endpoint ratios](ratios.md), a [strict change at degree four](separation.md) even after scaling, and a [finite approximation](finite.md) for the optimization. The [midpoint formula](geometry.md) gives the width at each location and a common rescaled profile for all sufficiently small $c$. The [large cost comparison](asymmetric.md) gives a [single threshold for endpoint ratios](common.md).
8. For **where the first break can occur**, see the [endpoint bounds](README.md). In particular the [Gaussian threshold](critical.md) and the [endpoint for guaranteed log-concavity](beyond.md) are distinct. The fixed-fraction results cover specific intervals and leave the exact first-break threshold open.

The linked checkers verify finite inequalities and examples. The limiting arguments require mathematical review. For an explicit large tree with a certified run, the [finite witness](../witness/README.md) is independent of all the limits above.
