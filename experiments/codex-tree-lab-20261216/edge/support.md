# A variational description of the possible limiting laws

Fix $0<c<\infty$ and prescribe $\lambda_n\sim c(\log n)^3$. A size-$j$ independent set has weight $\lambda_n^j$. Write $X$ for the resulting random size and $\alpha$ for the maximum size. Let the degree cap be $\Delta\ge3$, including $\infty$, and use the [subtree growth constant](entropy.md) $h_{\Delta-1}$. Write
$$
 b_n=\frac n{\log\log n},\qquad \Gamma=\frac{h_{\Delta-1}}6,\qquad
 C=\frac1{c^{1/3}\log2},\qquad \rho=e^{-C}.
$$
Logarithms are natural unless marked with base two. We give an implicit exact classification by an optimization over finite rooted trees and a scalar integral. We do not evaluate this optimization in closed form.

## 1. Statement and the finite optimization

Use the [finite patterns](pattern.md) described here. Take any finite rooted tree with one or two children at each nonleaf and at least two leaves. Give every vertex $v$ a positive real number $a_v$. At **binary vertices** with children $w,z$ require
$$
               a_v a_w a_z\ge1
                   \quad\text{with equality required if }\Delta=3.
$$
There is no condition at unary vertices. Number positions down each root-to-leaf path starting with one at the root, including both the root and leaf. For a leaf $i$, let $A_i$ be the sum of $a_v$ at odd positions on its path, and $B_i$ the sum at even positions. Give the leaves probabilities $p_i$ with positive entropy in bits,
$$
                     H=-\sum_i p_i\log_2 p_i>0 .
$$
A rate pair is
$$
                    A=\frac{\sum_i p_i A_i}{H},\qquad
                    B=\frac{\sum_i p_i B_i}{H}.
$$
The closure of the rate pairs is symmetric under swapping coordinates. Prepend one unary vertex with arbitrarily small cost.

For any $\theta\ge0$ set
$$
     F_\theta(x)=\inf_{A,B}\big((x+\theta)A+xB\big)
                                       \qquad(x>0) ,                \tag{1}
$$
using all these finite patterns. Define
$$
           X_\theta(C)=
              \inf\left\{v\in(0,1]:\ \int_v^1
                          \frac{dx}{F_\theta(x)}\le C\right\}.       \tag{2}
$$
This convention allows $X_\theta(C)=0$.

**Proposed theorem.** For a probability measure with compact support let $\Gamma l,\Gamma u$ be its support endpoints. The measure is a possible weak limit of
$$
                              Y_n=(\alpha-X)/b_n
$$
over $n$-vertex forests if and only if $0\le l\le u\le1$ and, for every $\theta\ge0$,
$$
 \begin{aligned}
          u-(1+\theta)l&\le X_\theta(C),\\
          (1-l)-(1+\theta)(1-u)&\le X_\theta(C).
 \end{aligned}                                                     \tag{3}
$$
There are no limits with unbounded support. Trees of the stated degree suffice for every realization. For a density of class $C^r(\mathbb R)$ with admissible support the [lattice approximation through $r$ differences](ordered.md) is possible as well.

The necessity proof is below. Attainability uses [the construction with finite patterns](pattern.md). Equation (1) is independent of the order and activity. The change in its feasible set at degree four is due to the possibility of one extra child at a binary vertex. For $\theta=0$ we will get $X_0(C)=\rho$, giving [the diameter bound](diameter.md). The [strict location estimate](skew.md) corresponds to the first short interval of positive $\theta$.

### Consequences and checks

The [shape of the feasible region](geometry.md) has an explicit description in terms of the scalar integral. The [ratio of endpoints](ratios.md) has a finite supremum at each fixed multiplier. The [two degree regimes](separation.md) give different sets of laws for every multiplier despite a [range of equal costs](asymmetric.md) and a [common endpoint ratio](common.md) above a threshold. A [shifted split](shifted.md) gives the next term in the large-ratio expansion. The [finite recursion](finite.md) approximates the variational cost with a relative error bound.

## 2. Entropy turns the optimization into a path inequality

For any real path costs $D_i$ and any $F>0$ one has
$$
     \sum_i2^{-D_i/F}\le1
        \quad\Longleftrightarrow\quad
      \sum_i p_i D_i\ge F H\quad\text{for all laws on the leaves}.
                                                                    \tag{4}
$$
Indeed Jensen's inequality applied to $2^{-D_i/F}/p_i$ proves one direction. For the reverse take $p_i$ proportional to $2^{-D_i/F}$.

Every rate pair has $A+B\ge1$. In fact (2) in [the perturbed transfer proof](skew.md) at $\delta=0$ gives
$$
                        \sum_i 2^{-(A_i+B_i)}\le1 .
$$
Induct from the leaves, bounding the sum starting at $v$ by the weight $w(a_v)\le1$ there. The single-vertex inequality handles leaves and unary steps, the two-child inequality handles binary steps. Apply (4). Conversely the complete binary trees of increasing height, all $a_v=1$ and uniform leaves, have rates tending to $(1/2,1/2)$. Hence
$$
                      x\le F_\theta(x)\le x+\theta/2 .
$$
Also $F_\theta$ is increasing and concave as an infimum of affine functions, hence continuous on $(0,\infty)$. Taking $D_i=(x+\theta)A_i+xB_i$ in (4) gives the uniform inequality
$$
        \sum_i 2^{-((x+\theta)A_i+x B_i)/F_\theta(x)}\le1.           \tag{5}
$$
It holds with the parities exchanged as well by symmetry of the closure. It holds trivially for a tree with only one leaf. These observations also show $F_0(x)=x$ and $X_0(C)=e^{-C}$.

For the connection with [the location estimate](skew.md), if $\theta/(2x+\theta)\le\delta_0$ there, use its two perturbed weights alternately, starting with the plus sign. This gives (5) even with denominator $x+\theta/2$. Applying (4) shows $F_\theta(x)=x+\theta/2$ throughout that range. For sufficiently small fixed $\theta$ the solution in (2) therefore has value $(1+\theta/2)\rho-\theta/2$.

## 3. How many paths can transmit an asymmetric signal?

Use $R=\lambda_n^{1/3}$, so $\log n/(R\log2)\to C$. Root trees at leaves, so every vertex has at most $\Delta-1$ children when the cap is finite. Consider any rooted descendant piece, introducing an external parent above it. For a path numbered from one as before put $t_i$ equal to the probability of occupation in the descendant subtree at its $i$th vertex under the free law there, and $q_i=1-t_i$. Each step takes an occupied parent to a vacant child, and a vacant parent to an occupied child with probability $t_i$.

Fix $\theta\ge0$. Give one initial external-parent state coefficient $1$, the other coefficient $-(1+\theta)$. Propagate this signed law down the path by the preceding transition rules. Its total mass stays $-\theta$. Let $x_i$ be the sum of the positive coefficients at step $i$, so $x_0=1$. While positive, the location of the positive coefficient alternates. Indeed if it is at the occupied parent, the new coefficient at the vacant child is $x_{i-1}-(x_{i-1}+\theta)q_i$ and the occupied-child coefficient is nonpositive. If it is at the vacant parent, the positive coefficient at the occupied child is $t_i x_{i-1}$. Once both coefficients are nonpositive they remain so. Thus on any path ending with positive $x_j$ we have
$$
         x_{i-1}-x_i=q_i(x_{i-1}+\theta e_i),\qquad 1\le i\le j,    \tag{6}
$$
with $e_i=0,1$ alternately according to the starting state.

We claim that for any $v$ with $X_\theta(C)<v<1$, at most $n^{1-\gamma}$ vertices in the piece have $x_j>v$ at their path endpoint, for some fixed $\gamma>0$. The estimate is uniform in the piece and applies to either starting orientation.

Indeed $x_i\le t_i x_{i-1}$, so along these paths
$$
 \prod_i t_i>v,\quad
 \sum_i q_i\le-\log v,\quad
 t_i\ge v,\quad j\le (1+\lambda_n)(-\log v).
$$
The last bound uses $q_i\ge1/(1+\lambda_n)$. There are only $O_v(\log\lambda_n)$ possible continuations at each step since
$$
        \sum_{w\text{ child}}-\log(1-t_w)
                       =\log\lambda_n-\log\frac{t_i}{1-t_i}
$$
and an eligible next vertex has probability at least $v$.

As in [the location proof, §2](skew.md), call a position good when $q_i\le R^{-9/10}$. All but $O_v(R^{9/10})$ positions are good. A good vertex has at most two good children, by the odds identity $t_i=\lambda_n q_i\prod_{w\text{ child}}(1-t_w)$. For a good vertex and two good children the three values $R q$ have product at least $1-R^{-9/10}$, with product exactly $t_i$ in the subcubic case.

Round $x_{i-1}$ down to $y_i$ on a fixed mesh of maximum gap $\tau$ on $[v,1]$ including $v$. The $y_i$ are nonincreasing. The two continuous functions $(y+\theta e)/F_\theta(y)$ for $e=0,1$ have a common modulus of continuity $\omega$ on that interval. Hence
$$
 \begin{aligned}
 \sum_{i\text{ good}}q_i \frac{y_i+\theta e_i}{F_\theta(y_i)}
 &\le\sum_i\frac{x_{i-1}-x_i}{F_\theta(x_{i-1})}
                                  +(-\log v)\omega(\tau)\\
 &\le\int_v^1\frac{dx}{F_\theta(x)}+(-\log v)\omega(\tau).
 \end{aligned}                                                     \tag{7}
$$
The integral is strictly less than $C$ by (2), so choose the mesh sufficiently fine to retain a strict margin.

Consider one string of consecutive good positions with constant $y_i$, a fixed starting vertex and fixed length. Keep paths of that length through good vertices. Their union, stopping at the specified depth, is a unary or binary tree if nonempty. It can be assigned legitimate pattern values with
$$
                             a_i=(1+O(R^{-9/10}))R q_i
$$
uniformly. At degree at least four or without a cap simply multiply each $R q_i$ by $(1-R^{-9/10})^{-1/3}$. For the subcubic case use $a_i=R q_i\exp(d_i)$ with $d=0$ at the string root. At a binary vertex $i$ give both children the adjustment $(-\log t_i-d_i)/2$. At a unary vertex reset the child's adjustment to zero. This enforces the product equality precisely, with $|d_i|=O(R^{-9/10})$ by the geometric contraction. Here it matters that any two retained children are all the children in the subcubic case.

By (5) the sum over paths in the string of the weights
$$
                       2^{-\sum_i a_i (y_i+\theta e_i)/F_\theta(y_i)}
$$
is at most one. Split paths at nongood positions and changes of mesh value, giving $O_{v,\tau}(1+R^{9/10})$ strings. The length, split positions and mesh values have at most $\exp(o(R))$ choices since lengths are $O_v(R^3)$. The same bound covers all choices of a next vertex at string boundaries and exceptional positions, by the child-count bound above. For fixed splitting data the string weights multiply, summing over continuations by taking a supremum at each string end. Their total sum over the paths under consideration is therefore at most $\exp(o(R))$, including all splits. We can ignore restrictions on the values of $x_i$ within a string for that upper bound.

For each such path the negative base-two logarithm of its weight is, by (7), at most $(C-\epsilon)R$ for some fixed $\epsilon>0$ and large $n$. This gives the count
$$
                      \exp(o(R))2^{(C-\epsilon)R}\le n^{1-\gamma}
$$
for some $\gamma>0$, proving the claim.

## 4. Necessary inequalities on the endpoints

We detail how to substitute the path estimate into [the two-cut proof of the location bound, §3](skew.md). Put $G=\Gamma/\log\log n$. For two expected shortfalls $r_0,r_1$ on $m$ vertices use the functional
$$
 B_m(r_0,r_1)=
 \max_{i\ne j\in\{0,1\}}
      \left\{r_i-(1+\theta)r_j,\quad
                   (Gm-r_i)-(1+\theta)(Gm-r_j)\right\}.
$$
It is subadditive when adding sizes and pairs, invariant under exchanging the two starting states, and nonpositive on constant pairs in $[0,Gm]$. All substitutions below are for fixed $\theta$, so uniform $o(Gm)$ errors in the arguments change the functional by $o(Gm)$.

For each rooted piece with $m\ge n/(\log n)^{14}$ and two external-parent states we have
$$
                      B_m(r_0,r_1)\le X_\theta(C)Gm+o(Gm).          \tag{8}
$$
Indeed, cut off the frontier subtrees of order $a$ between $(\log n)^3$ and $(\log n)^{10}$ exactly as in the location proof. On the remainder that proof gives a difference of means $o(Gm)$ and each shortfall between zero and $G$ times the remaining size up to $o(Gm)$. Thus its contribution is at most $o(Gm)$. The cost of the difference between the full and disjoint maxima is also $o(Gm)$.

On a separated subtree whose root has $t_j\ge1/(1+\lambda_n)$, its two root-state shortfalls divided by $Ga$ are in $[0,1]$ up to $o(1)$, by [the conditional entropy bound](diameter.md). The two external-parent laws average this same pair of values with the two endpoint laws on the path to that root. Therefore each signed combination in $B_a/(Ga)$ is bounded by $x_j+o(1)$ for the corresponding initial signs of §3, since integrating any function with values in $[0,1]$ against a signed measure gives at most its positive mass. This includes the complementary shortfall. For both starting orientations the paths with $x_j>v$ have total attached order at most $2n^{1-\gamma}(\log n)^{10}=o(Gm)$. For roots with $t_j<1/(1+\lambda_n)$ use the vacant shortfall, with total error at most $m/(1+\lambda_n)$ as in the location proof. Sum and let $v$ decrease to $X_\theta(C)$. This proves (8).

Apply the [top cut at $n/(\log n)^8$](diameter.md) as in the location proof. The large pieces contribute intervals with endpoints satisfying (8). A whole component can be represented by a constant pair. The remainder can be replaced by its expectation at total $L^2$ cost $o(b_n)$, and the constant pair for its own shortfall costs at most $o(b_n)$ in the functional. The correction for the number of cut edges is $o(b_n)$. Thus up to $L^2$ error $o(1)$, the variable $Y_n$ lies in a deterministic interval whose endpoints divided by $\Gamma$ satisfy (3) up to $o(1)$. Every subinterval satisfies the same inequalities. Passing to a further subsequence of convergent endpoints gives (3) for every weak limit, for this arbitrary fixed $\theta$. The [entropy bound](phase.md) already gives $0\le l\le u\le1$ and compact support.

## 5. Why those inequalities suffice

Use the attainable endpoint pairs from [the finite-pattern construction](pattern.md). In units of $\Gamma$ start two coordinates at $l(0)=0$, $u(0)=1$ and evolve each by
$$
                 v'=A(1-v)-Bv
$$
on $[0,C]$, with any finite succession of constant rate pairs from §1. Take the closed convex hull $\mathcal K$ of all resulting pairs and all diagonal pairs in the unit square. The construction realizes every law on the interval for every pair in $\mathcal K$, including the local approximation for smooth enough densities.

For these controls the quantity $x=u-(1+\theta)l$ starts at one and satisfies
$$
                         x'=-((x+\theta)A+xB).
$$
While positive it decreases at least at speed $F_\theta(x)$. Once nonpositive it cannot become positive. Hence the maximum of this linear functional over $\mathcal K$ is at most $X_\theta(C)$ by (2). If the latter is zero, the pair $(0,0)$ gives equality.

When $X_\theta(C)>0$, take any $0<v<X_\theta(C)$. The integral in (2) from $v$ to one is greater than $C$. On $[v,1]$ we can choose finitely many successive controls making the time to descend from one to $v$ arbitrarily close to that integral. In detail, for each $x$ choose a rate pair with cost at most $F_\theta(x)+\epsilon$. These pairs have $A+B\le(1+\theta/2+\epsilon)/v$. Use a fine partition of $[v,1]$, selecting a pair at one endpoint of each subinterval. By the uniform slope bound and continuity of $F_\theta$, the chosen cost is within $2\epsilon$ of the infimum throughout its subinterval for a sufficiently fine partition. The travel time is the integral of the reciprocal cost along this partition, with all denominators at least $v$. Thus the time exceeds $C$ for appropriate choices. Run these successive controls only to time $C$. This attains a value greater than $v$, as needed. Symmetry gives the same support value for the reflected functional in (3).

These functionals and the triangle $0\le l\le u\le1$ characterize the whole closed convex hull. Indeed for a linear functional $a l+b u$, if $a\ge0$ or $b\le0$ the maximum on the triangle occurs at $(0,0)$ or $(1,1)$, both already in $\mathcal K$. In the remaining case $a<0<b$, the functional is a positive multiple of the first one in (3) when $-a\ge b$, and a positive multiple of the second plus a constant otherwise. The separating hyperplane theorem now proves the characterization. This proves sufficiency and completes the argument.
