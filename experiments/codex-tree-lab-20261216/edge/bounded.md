# Fixed rank fractions with bounded degree

The [fixed-fraction theorem](fraction.md) uses one high-degree vertex to attach many trees. Here we obtain its analogue for **every fixed maximum degree bound $\Delta\ge7$**. We distinguish the two variational thresholds needed for connected trees and for forests.

Write $\mu_\lambda$ for the expected size of an independent set under weights $\lambda^{|I|}$ and $\alpha$ for the independence number. Define
$$
 \begin{aligned}
 A_{\Delta,F}(\lambda)&=\inf_{G}
                 \frac{\mu_\lambda(G)}{\alpha(G)},\\
 A_{\Delta,T}(\lambda)&=\liminf_{n\to\infty}
          \ \min_{|T|=n}\frac{\mu_\lambda(T)}{\alpha(T)} .
 \end{aligned}                                                   \tag{1}
$$
The first line uses all finite nonempty forests of maximum degree at most $\Delta$, or equivalently all finite nonempty trees under that bound. The second line uses connected trees of maximum degree at most $\Delta$. We do not need equality of the two thresholds.

Let $R_{\Delta,G,c}(n)$ be the largest number of consecutive ranks $j\le c\alpha$ with $i_j^2<i_{j-1}i_{j+1}$ for the counts $i_j$ of independent sets of size $j$, among $n$-vertex graphs in the indicated class $G=F$ or $T$.

**Proposed theorem.** For each fixed $\Delta\ge7$, each $G=F,T$ and each fixed $0.882748\le c\le0.882760$, there is exactly one positive $L$ with $A_{\Delta,G}(L)=c$. Let $p/(1-p)^4=L$ with $0<p<1$ and put $\beta=\log_3(3p)$. Then
$$
            (n/\log n)^\beta\ \ll_{\Delta,c}\
             R_{\Delta,G,c}(n)\ \ll_{\Delta,c}\ n^\beta .
                                                                  \tag{2}
$$
In particular the exponent exists and lies in $(0.63368,0.63549)$. The lower bound holds for every sufficiently large order.

## 1. A connected approximation

On a compact interval of positive activities, suppose $\operatorname{Var} X\le C n^{2b}$ in the class under consideration with $1/2<b<1$, also for activities smaller by a factor up to $e$. We can always do this by the [general variance estimate](../curvature/runs-upper.md). For $A_{\Delta,F}$ the small-tree approximation from [fraction.md, §1](fraction.md) applies unchanged, since deleting vertices preserves the degree bound.

For the connected class let $B_m$ denote the least mean ratio over trees of maximum degree at most $\Delta$ and order from $m$ to $\Delta m$. We claim
$$
                      |A_{\Delta,T}-B_m|\le C' m^{b-1}             \tag{3}
$$
uniformly on the interval. The constants can depend on $\Delta$.

First, for any tree $U$ of order $s\ge2$ choose a leaf $z$. Its occupancy probability $t$ is bounded away from zero and one, since the occupation odds at the leaf are between $\lambda/(1+\lambda)$ and $\lambda$. The difference $D$ of conditional means given $z$ occupied and vacant satisfies
$$
                  t(1-t) D^2\le\operatorname{Var} X(U),
                     \qquad |D|\le C'' s^b .
$$
Join any number $q$ of copies in a path using the chosen leaves as the path vertices. Their degrees become at most three. Conditional on their states, the interior laws are unchanged and independent. Thus the total mean differs from $q\mu_\lambda(U)$ by at most $C''q s^b$. Avoiding all those vertices gives an independent set of size at least $q(\alpha(U)-1)$. Taking $q\to\infty$ and using $\alpha(U)\ge s/2$ gives, for $s$ large,
$$
                 A_{\Delta,T}(\lambda)
                \le \frac{\mu_\lambda(U)}{\alpha(U)}+C_1 s^{b-1}. \tag{4}
$$
This proves one direction of (3) by minimizing over $U$.

For the other, root a large tree $T$ of order $n$ and cut off each first descendant subtree reaching at least $m$ vertices in a bottom-up traversal. It has at most $1+\Delta(m-1)$ vertices, since each uncut child subtree was smaller than $m$. Continue on the remainder. Cutting at most $n/m$ edges gives a forest $E$ of components in the desired range, with at most one component smaller than $m$.

Write $P_G(t)=\log\sum_I e^{t|I|}$ over independent sets. For $t$ in the relevant log-activity interval,
$$
       0\le P_E(t)-P_T(t)\le (n/m)\log(1+e^t).
$$
Indeed discard one endpoint of each cut edge. All independent sets on the remaining vertices are permitted in $T$, and extending them to $E$ costs at most a factor $1+e^t$ per discarded vertex. Also $P_E''(t)\le C n(\Delta m)^{2b-1}$. Use the backward secant inequality for $P_T$ at $t=\log\lambda$ with step $m^{-b}$ as in [fraction.md](fraction.md). We get
$$
    \mu_\lambda(T)\ge\mu_\lambda(E)-C_2 n m^{b-1}
          \ge B_m(\lambda)(\alpha(T)-m)-C_2 n m^{b-1}.
$$
Take the lower limit in $n$ to finish (3).

Both thresholds in (1) are now continuous by uniform approximation on compact intervals. Both increase with a positive lower slope in $\log\lambda$ on each such interval by the uniform linear variance lower bound. They tend to zero and one at the respective ends by $\mu_\lambda/\alpha\le2\lambda$ and the entropy estimate.

## 2. Upper power at the connected threshold

Let $\lambda_0$ denote the [shifted ternary activity](../curvature/shift.md). Use the path with copies of $R$ there, **without** attaching it to a branching core. These are connected trees of maximum degree seven of increasing orders, with ratios bounded by $(M+1-x)/\alpha_R<0.882748$. Thus
$$
      A_{\Delta,F}(\lambda_0)\le A_{\Delta,T}(\lambda_0)<0.882748.
$$
At $56.5$ both thresholds are at least the [unrestricted bound](fraction.md) $0.882760$. Hence the $L$ for the chosen class lies in $(\lambda_0,56.5]$ and the [power and curvature comparisons](fraction.md) throughout that interval apply.

At $L$ we can take $b=\beta$ in (4) since the [variance comparison](powers.md) holds for all lower activities as well. Thus every connected tree under consideration has
$$
                         c\alpha\le\mu_L+C_3 n^\beta .
$$
For the forest threshold the corresponding estimate holds without the error. The portion of a run below $\mu_L$ has length $O(n^\beta)$ by the [mean-centered estimate](../curvature/runs-upper.md), and the remaining portion has that order at most. This gives the upper bound in (2).

## 3. The lower construction without a hub

Proceed as in [fraction.md, §§3–4](fraction.md). Use $\lambda_n=L\exp(-1/\log n)$, $m=\lceil(\log n)^3\rceil$ and the same odd-height ternary core $H_n$ with
$$
           |H_n|\le\delta n/\log n,\qquad
           B_n\asymp(n/\log n)^\beta
$$
for its signed positive normalization. Its maximum degree is at most four. The positive lower slope and (3) with $b=0.636$ provide a tree $U$ of order $s\in[m,\Delta m]$ for the connected case with
$$
          \mu_{\lambda_n}(U)\le(c-\epsilon/\log n)\alpha(U)
$$
for some fixed $\epsilon>0$. Here $m^{b-1}=o(1/\log n)$, and we take $\delta<\epsilon/6$ as in the other construction.

Take $q=\lfloor(n-|H_n|)/s\rfloor$ copies of $U$ joined along their chosen leaves as in §1. Put the remaining fewer than $s$ vertices in a path continuing from the last chosen leaf. Attach the first chosen leaf by one edge to a specified leaf in a starting tree at the bottom of a terminal branch of $H_n$. No degree exceeds $\Delta$. Avoiding the chosen leaves gives $\alpha\ge q(\alpha(U)-1)$.

Before imposing the joining edge the extra path with all its copies contributes a random count $Y$ with
$$
                E Y\le q\mu_{\lambda_n}(U)+O(qs^b+s),\qquad
                \operatorname{Var} Y=O(ns).
$$
Indeed the mean bound is the same conditional estimate as in §1. For the variance, the chosen leaves and path suffix alone have the law of a path with activities given by the fixed root odds in $U$ and by $\lambda_n$, respectively. These activities are bounded above. Covariances between path states at distance $j$ are bounded by $\rho^j$ with $\rho<1$ by propagation along the path. Conditional on the states, the copies are independent and each contributes a variable bounded by $s$ whose conditional mean is affine in its path state, of slope at most $s$ in absolute value. Summing conditional variances and the covariance bounds gives $O((q+s)s^2)=O(ns)$ since $s=O((\log n)^3)$.

We verify that joining the core preserves its limiting law. Before joining, the admissibility event has probability at least $1/(1+\lambda_n)$ because the selected core leaf has vacancy probability at least this large. Conditional on the center and the first $j$ levels of the four branches of the core, for fixed $j$, the influence on this leaf's occupancy is at most $\rho^{h-j}$ in absolute value for some $\rho<1$. Every step on its path multiplies the difference between preceding states by a conditional occupancy probability at most $\lambda_n/(1+\lambda_n)$. The other piece is independent before joining. Thus the conditioning changes probabilities on these initial levels by $O(\rho^{h-j})$. The scaled core count can be approximated in $L^2$ by the initial levels with limiting error tending to zero as $j\to\infty$, by the tail estimate in [degree.md, §6](degree.md) used in [fraction.md](fraction.md). Conditioning multiplies the squared errors by at most $1+\lambda_n$. Taking the height limit for each fixed $j$ and then increasing $j$ proves the same weak limit and convergence of the first two moments. The same variance calculation makes $(Y-EY)/B_n$ negligible in $L^2$ before and after conditioning.

The [general local limit](profiles.md) and the [interval sign proof](arc.md) now give $\Omega(B_n)$ consecutive strict breaks. Their ranks are at most
$$
    q\mu_{\lambda_n}(U)+|H_n|+O(qs^b+s+B_n).
$$
The error and the rank cost of avoiding the $q$ leaves are $o(n/\log n)$, whereas $q\alpha(U)\ge n/3$ for large $n$. The margin $\epsilon q\alpha(U)/\log n$ therefore covers all costs, giving ranks below $c\alpha$ as required.

For the forest version take a near-minimizer of order at most $m$ via [fraction.md, §1](fraction.md) with the degree restriction. Use disjoint copies and isolated vertices for the residue, omitting all connecting edges. The variance is at most $O(nm)$ by independence, the independence numbers add, and the same comparison proves the result.

## Scope

This proof uses the [fixed-fraction calculation and its exact checks](fraction.md) and the two structural estimates (3) and (4). It requires no new numerical parameter search. The bounded-degree lower construction does not resolve whether the two variational thresholds in (1) coincide.
