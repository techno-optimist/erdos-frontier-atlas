# How far above the minimum mean must a break occur?

Giving every independent set of size $j$ weight $\lambda^j$ leaves the break inequalities $i_j^2<i_{j-1}i_{j+1}$ unchanged. Fixing $\lambda$ lets us ask about the ranks that carry substantial probability. Write $X$ for the size, $\mu=EX$, $\sigma^2=\operatorname{Var} X$ and $\alpha$ for the independence number.

We work with trees or forests, optionally under a fixed maximum degree bound. Write $A(\lambda)$ for the infimum of $\mu/\alpha$ over finite nonempty forests respecting that bound. Only in the case of **connected trees with a degree bound**, take the lower limit of the minimum at each order instead. The [absolute comparison](glue.md) controls finite-size errors in this last case.

## A proposed threshold inside one standard deviation

Fix a class and activity from the table. The endpoints $\lambda_0,\lambda_*$ are the [shifted ternary and binary calibrations](../curvature/shift.md), respectively.

| Maximum degree bound | Activity interval | $d$ |
|---|---|---:|
| None, or any fixed $\Delta\ge4$ | $[\lambda_0,78]$, where $\lambda_0=55.50118236\ldots$ | 3 |
| $\Delta=3$ | $[\lambda_*,127]$, where $\lambda_*=72.9401052\ldots$ | 2 |

Define
$$
    \lambda=\frac{p}{(1-p)^{d+1}},\qquad b=\log_d(dp),\qquad
                      \rho=\frac1{2b}.
$$
Here $0<p<1$ and $1/2<b<1$, so $1/2<\rho<1$.

Let $M(n,u)$ be the longest interval of consecutive breaks in an $n$-vertex member of the class, subject to **both** restrictions
$$
                       |j-\mu|\le\sigma,\qquad
                       j\le A(\lambda)\alpha+u .
$$
Allow $u$ to be real and take the length to be zero if no break qualifies.

**Proposed theorem.** There exist constants $0<c<K$ depending on the class and activity such that for all sufficiently large orders,
$$
 \begin{aligned}
       M(n,u)&=0 &&(u\le c n^\rho),\\
       M(n,u)&\asymp u^b &&(K n^\rho\le u\le n).                  \tag{1}
 \end{aligned}
$$
The upper statements allow weak breaks. The construction gives strict breaks below the mean. In particular, among breaks within one standard deviation of the mean, the **least possible relative rank** satisfies
$$
                           \min \frac j\alpha
                        = A(\lambda)+\Theta(n^{\rho-1}).          \tag{2}
$$
This is a statement about a specified activity and its central window. Breaks further from that mean need not satisfy the same lower bound. The constants delimiting the transition in (1) remain undetermined.

The proof starts with a general phenomenon. Sufficiently close to the minimum mean, the normalized size has a Gaussian limit even at activities where other trees can have very different distributions.

## 1. Normal limits near minimizers

Take activities in any fixed compact subinterval of $(0,\infty)$ and set
$$
                   z=\mu-A(\lambda)\alpha,\qquad Z=z+C_0 .
$$
Take $C_0=0$ except for connected trees with a degree bound, where [glue.md, §1](glue.md) provides a uniform constant ensuring $Z\ge0$.

Suppose we have the transfer estimate of [defect.md, §4](defect.md) for $s>2$, with $b=1-1/s$ in a compact subinterval of $(1/2,1)$. This holds with the stated $b$ in the table by [wide.md](wide.md) and [binary.md](binary.md). On any other compact activity interval some such $b<1$ works by [the general transfer](../curvature/runs-upper.md). The following conclusion allows $b$ to vary with the activity if the estimates are uniform.

Whenever $n\to\infty$ and
$$
                             Z^{2b}=o(n),                        \tag{3}
$$
we have $\sigma^2\asymp n$, and $(X-\mu)/\sigma$ tends to a standard Gaussian, including the [local limits for all fixed lattice differences](profiles.md).

### Controlling degrees

For bounded degree skip this step. Without a degree bound we use
$$
                \sum_{v:\deg(v)>D}\deg(v)\le C Z                \tag{4}
$$
for some fixed $D$. To see this, choose **any** set $S$ of vertices and condition on all its states. As in [defect.md, §2](defect.md), let $B$ be the forced-vacant neighbors outside $S$. The number of components remaining after deleting $S\cup B$ is at least
$$
                    \sum_{v\in S\cup B}\deg(v)-2(|S|+|B|).
$$
By the uniform positive gap proved in §1 there, each surviving component has mean at least $A$ times its independence number plus $\epsilon>0$. The cost in independence number is at most $|S|+|B|$. Thus
$$
         z\ge \epsilon\sum_{v\in S}\deg(v)-(1+2\epsilon)|S|
               + E\sum_{v\in B}\big(\epsilon\deg(v)-1-2\epsilon\big).
$$
The last sum has expectation bounded below by $-C'|S|$, since only bounded-degree neighbors can cost anything and the expected number forced vacant among them is $O(|S|)$, by the neighbor argument following (4) of [defect.md](defect.md). Take $S$ to be all vertices of degree above a sufficiently large fixed threshold to obtain (4).

### Controlling the increments

Use the rooted-tree notation there, with $t_v$ the subtree occupation probability, $D_v$ the conditional mean difference and $U_v=w_vD_v$ for $w_v\asymp\sqrt{t_v}$. In the degree-three case root at a leaf of each nontrivial component. The [compressed path proof](defect.md) and its [connected adaptation](glue.md) give
$$
           U_v=L_v+R_v,\qquad \max_v|L_v|\le C,\qquad
                             \sum_v R_v^2\le C Z^{2b}.            \tag{5}
$$
Indeed outside the upper forest in that proof take $L_v=U_v$. On it take $L_v$ to be the bounded contribution along the single-child path to the first mark. The remaining term is the value at that mark multiplied by a factor at most $\eta^{\text{distance}}$ in modulus, for fixed $\eta<1$. The geometric sum and the squared norm estimate on marks give (5).

Under (3), $\sum_v t_vD_v^2=O(n)$, $\max_v t_v D_v^2=o(n)$ and $\sigma^2\asymp n$ by the [martingale identity and linear lower bound](martingale.md). We need
$$
                           \sum_v t_vD_v^4=o(n^2).                \tag{6}
$$
For $H_v=\sum_{w}-\log(1-t_w)\le B$ over the children, $t_v$ is bounded below depending on $B$, so this follows on those vertices from the preceding maximum and sum bounds. For $H_v>B$ use
$$
            D_v^2\le2+2H_v\sum_w t_wD_w^2,\qquad
            t_v\le\lambda e^{-H_v}.
$$
The first is Cauchy–Schwarz in $D_v=1-\sum_w t_wD_w$. Squaring it, multiplying by $t_v$ and summing costs $O(e^{-B/2}n^2)$ since the child lists are disjoint. Let $B\to\infty$ to get (6).

### Concentration of conditional variances

In the parent-before-child martingale write $d_v=t_v(1-t_v)D_v^2$. The sum of conditional variances is
$$
       V=\sum_v d_v-\sum_v c_v\xi_v,\qquad c_v=\sum_{w}d_w ,
$$
where $\xi_v$ indicates occupation and $w$ runs over the children of $v$. It satisfies $EV=\sigma^2$ and $0\le V\le Cn$. By (5),
$$
                        c_v\le C_1\left(\deg(v)+\sum_w R_w^2\right).
$$
Take $D$ from (4) or the degree bound in the bounded case. Replacing $c_v$ by $\min(c_v,C_1 D)$ costs at most $O(Z+Z^{2b})=o(n)$ in the whole sum, deterministically.

For **any** uniformly bounded real weights $a_v$ we have
$$
                    \operatorname{Var}\sum_v a_v\xi_v=O(n^{2b}).
$$
Indeed, in the [weighted difference recurrence](martingale.md) use the same transfer matrix $P$ as for the ordinary size. The input in $(I+P)U$ is now $(w_v a_v)_v$ of norm $O(\sqrt n)$. The inverse norm is $O(n^{b-1/2})$ by the [path-product argument](defect.md), and the sum of squared output entries bounds the variance up to a constant. Applying this to the capped coefficients proves $V/\sigma^2\to1$ in $L^2$.

The fourth moments of the martingale increments sum to $o(n^2)$ by (6). Thus the [characteristic-function argument](martingale.md) gives the asserted Gaussian convergence. The [profile theorem](profiles.md) now supplies the local limits. In particular every fixed window $|j-\mu|\le B\sigma$ has strict log-concavity for all sufficiently large orders along such a sequence.

## 2. The necessary rank margin

Return to fixed activity as in the table. If there is even one weak break in $|j-\mu|\le\sigma$, §1 implies
$$
                             Z\ge c_1 n^\rho
$$
for some $c_1>0$ at all large orders. Otherwise a sequence would satisfy (3) while containing a weak break in the window. The general variance bound gives
$$
                   \sigma\le C(\sqrt n+Z^b)=o(Z)
$$
uniformly in this situation, as $\rho>1/2$ and $b<1$. Thus
$$
                  j-A\alpha\ge Z-C_0-\sigma\ge Z/2 .
$$
This proves the zero range in (1). In the other range, a single admissible rank gives $Z\le2u$, so the window contains at most $2\sigma+1=O(u^b)$ integers. This proves both upper assertions.

## 3. Matching the order of the margin

We construct examples for $u\le n$ along arbitrary sequences with $u/n^\rho\to\infty$. All implicit constants below are independent of such a sequence. The last step converts this into a statement with one fixed $K$.

**The core.** Use the branching construction from [fraction.md, §3](fraction.md) at the specified constant activity, with $d=3$ or its [binary version](binary.md) for $d=2$. Choose the largest odd height $h$ with $C_2 d^h\le u/2$, where $C_2$ bounds the order divided by $d^h$. The core has order $\Theta(u)$ at most $u/2$, scale $B_h\asymp(dp)^h\asymp u^b$, and $B_h/\sqrt n\to\infty$. Centered by its actual mean and divided by this positive scale, its count tends to the limiting sum $S$ there with convergence of the first two moments.

**The other vertices.** Take $m=\lceil\sqrt n\rceil$. Fill the remaining order with copies of a tree $U$ of order $s\le m$ and a residue of fewer than $s$ vertices, as follows.

* For forests use a minimizer up to order $m$ in the class. It has $0\le z(U)=O(s/m)$ by [defect.md](defect.md) or [glue.md](glue.md), and variance $O(s)$ by (5) or the variance estimate there. Use disjoint copies and isolated vertices. Their total defect is $O(n/m+m)=O(\sqrt n)$ and total variance $O(n)$.
* For connected trees with a degree bound, take $s\asymp m$ and $|z(U)|=O(1)$ by (5) of [glue.md](glue.md). For connected trees without a bound take the unrestricted minimizer, again with $s\asymp m$ and $z(U)=O(1)$ by §§1–2 of [defect.md](defect.md). In either case $\operatorname{Var} X(U)=O(s)$. Choose a leaf in each copy. Link these leaves in a path and use the residue as a path suffix. There are $O(\sqrt n)$ copies.

In the connected case the conditional mean difference at the chosen leaf of $U$ is $O(1)$. Root at that leaf and use (8) of [defect.md](defect.md), or [glue.md, §2](glue.md), since the root defect is bounded. Both leaf states have probabilities bounded below by the leaf odds formula. Thus after conditioning on either state, the conditional variance is $O(s)$ by total variance. Given the states along the path, the copies have independent interiors. Path covariances decay geometrically as in [bounded.md](bounded.md), so the variance of the sum of the conditional means is $O(\sqrt n)$ by bounded slopes. The full path with attached copies therefore has variance $O(n)$. Its mean differs from the sum of the ordinary copy means by $O(\sqrt n)$, including the suffix.

Join this path to one bottom leaf of the core by a single edge from the first chosen leaf. Conditioning on edge admissibility has probability bounded below by a fixed positive constant before joining, since the core leaf can be vacant. This changes the mean contribution from the path and copies by at most $O(\sqrt n)$ by Cauchy–Schwarz. Avoiding all chosen leaves still gives the sum of copy independence numbers minus at most $O(\sqrt n)$.

Consequently in either class the resulting graph has
$$
                  z\le u/2+O(\sqrt n)\le u                         \tag{7}
$$
for all large orders, since the core contributes at most its order. The degree restrictions are preserved.

**The sign in the central window.** The fluctuation contributed by all vertices outside the core is negligible in $L^2$ on scale $B_h$, also under the conditioning just described. The joining edge leaves the limiting core law unchanged by the initial-level and tail argument of [bounded.md, §3](bounded.md). Hence
$$
       (X-\mu)/B_h\ \Longrightarrow\ S,\qquad
                    \sigma/B_h\longrightarrow \sigma_S>0 .
$$
We can take a closed interval of positive length of strictly positive log-curvature inside $(-\sigma_S,0)$. Indeed the [ternary](wide.md) and [binary](binary.md) test points are respectively $-0.146$ and $-0.044$. With $q=p/(1+p)$ the two conditional means of $S$ given the center differ by $(d+1)p$, so $\sigma_S^2\ge q(1-q)((d+1)p)^2$ by total variance. Both test points lie strictly inside the stated window.

The [profile theorem](profiles.md) supplies a run on these scaled ranks of length at least $c_2 u^b$ for a fixed $c_2>0$, using the interval length and a fixed lower bound on $B_h/u^b$. All ranks are within one standard deviation and below the mean, and (7) gives the cutoff.

If no fixed $K$ in (1) worked for this lower bound, for each increasing integer $i$ there would be some $n\ge i$ and some $u\in[i n^\rho,n]$ failing it. This contradicts the sequence assertion just proved. Thus a fixed $K$ works, proving (1). Finally $n/2\le\alpha\le n$ and the bounds at $c n^\rho$ and $K n^\rho$ imply (2).

## 4. A consequence for the tilt of long runs

For a fixed fraction covered by [wide.md](wide.md) or [binary.md](binary.md) write $L$ for the corresponding inverse activity, $\beta=b(L)$. Any run below that fraction of $\alpha$ of length $\Omega((n/\log n)^\beta)$ obeys
$$
           \log(L/\lambda)\asymp1/\log n,\qquad
           \mu_\lambda-A(\lambda)\alpha\asymp n/\log n
$$
at the activity $\lambda$ making the middle rank of the run a mean. If necessary discard one last rank to obtain odd length.

Indeed the [mean-centered argument](../curvature/runs-upper.md) requires $\sigma_\lambda=\Omega((n/\log n)^\beta)$. The variance bound then forces $z(\lambda)\ge c_3 n/\log n$ since $b(\lambda)\le\beta$. Here $\lambda$ must already exceed the starting calibration or the strictly smaller power there gives a contradiction. Also $\lambda\le L$ for all large orders, since at most a bounded number of ranks under the cutoff can exceed $\mu_L$. The [optimization in the upper bound](defect.md) now forces $h\log n$ for $h=\log(L/\lambda)$ to stay in a compact subinterval of $(0,\infty)$, since $x^\beta e^{-a x/2}$ tends to zero at both ends and the run has the assumed lower bound. The upper estimate on $z$ follows by Lipschitz continuity. This also places the entire run within $O(n/\log n)$ ranks below the cutoff.

The new claims here require the cited structural proofs and the existing interval sign checks. They use no additional numerical search.

## Optional finite controls

Run the standalone [structure.py](structure.py) with Python 3.9 or later.

~~~
python3 -IB structure.py
~~~

It enumerates all rooted tree shapes through order nine at activities 1, 78 and 127, using independent-set subset sums. For 1,458 weighted trees it verifies the covariance-selected hub identity from [defect.md](defect.md), taking a separate number of copies for each test. Through order seven it also checks the component and independence accounting after conditioning, across 219,837 possible subset states. Finally it tries both [connected replacements](glue.md) at branching cuts of leaf-rooted trees with the exterior odds set to zero or the activity. It finds 402 strict tests requiring the higher odds and 22 requiring the lower odds to avoid increasing the mean contribution from the retained side. The finite controls test the formulas. Uniformity over all sizes follows from the mathematical arguments.
