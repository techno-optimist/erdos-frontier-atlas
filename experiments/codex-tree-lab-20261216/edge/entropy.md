# The cost of a vacancy at high activity

Give a size-$j$ independent set weight $\lambda^j$. For a nonempty forest on $n$ vertices write $\alpha$ for the maximum size, $i_j$ for the counts, $\mu_\lambda$ for the mean size, and $\delta=\alpha-\mu_\lambda$ for the expected shortfall. Use natural logarithms.

Fix a degree cap $\Delta\ge3$ and set $d=\Delta-1$. Define
$$
 t_0=1,\qquad t_{m+1}=1+t_m^d,\qquad
 h_d=(d-1)\lim_{m\to\infty}d^{-m}\log t_m .
$$
Without a cap take $h_\infty=\log2$. For example $h_2=0.40735\ldots$. This constant enters three questions about the last ranks.

## Proposed results

1. Uniformly over all such forests as $\lambda\to\infty$,
$$
      \delta\log\lambda
           \le h_d(n-\alpha)+O\left(\alpha
                       \frac{\log\log\lambda}{\log\lambda}\right).    \tag{1}
$$
The coefficient is sharp even for **connected trees of arbitrarily large order**. For either threshold $A$ of the [bounded-degree comparison](bounded.md) we have
$$
     1-A(\lambda)
      = \frac{h_d}{\log\lambda}
        +O\left(\frac{\log\log\lambda}{(\log\lambda)^2}\right).
                                                                    \tag{2}
$$
For forests $A$ is the infimum of $\mu_\lambda/\alpha$ over finite examples. For trees $A$ is the lower limit of the minimum at each order as the order grows.

2. In particular, for the [subcubic power law](high.md), write $\beta(c)$ for the exponent of the longest run through rank $c\alpha$ or earlier. As $c\uparrow1$ in either class,
$$
          (1-c)\log\frac{1}{1-\beta(c)}\longrightarrow \frac{h_2}3 .
                                                                    \tag{3}
$$
Here we first take the precisely defined exponent at **fixed** $c$. Indeed $A(L)=c$ and $L=p/(1-p)^3$ give $1-\beta=-\log p/\log2\sim L^{-1/3}/\log2$. This proves (3) from (2). It gives no uniformity as $c$ varies with the order.

3. Write $R_\Delta(n)$ for the longest run of consecutive ranks $1\le j<\alpha$ with $i_j^2<i_{j-1}i_{j+1}$, maximizing over $n$-vertex trees or forests under the cap. Then
$$
   \frac{h_d}{30}
       \le\liminf_{n\to\infty}\frac{R_\Delta(n)\log\log n}{n}
       \le\limsup_{n\to\infty}\frac{R_\Delta(n)\log\log n}{n}
       \le\frac{h_d}{6}.                                           \tag{4}
$$
The upper bound also permits weak inequalities. The construction here gives one fifth of the upper constant. A subsequent [construction with ordered signs](ordered.md) reaches the full constant, using the bound here for the converse.

## 1. A bound for root-containing subtrees

Let $B$ have at most $d$ children per vertex and let $\tau(B)$ count the connected vertex sets containing the root. The empty tree has $\tau=0$. We will use
$$
    \log(1+\tau(B))\le h_d|B|+\frac{h_d}{d-1}.                     \tag{5}
$$
For background on maximizing subtree counts see [Kirk and Wang](https://doi.org/10.1137/070687736). The binary growth constant $\exp h_2$ occurs for example in [Székely and Wang, §5](https://web.archive.org/web/20240423002924/https://people.math.sc.edu/laszlo/adv14.pdf#page=9). We give a direct proof with no extremal classification.

Set $g(x)=\log(1+\exp(dx))$ on $x\ge0$ and
$$
               \Phi(x)=\lim_{m\to\infty} d^{-m}g^{\circ m}(x).
$$
The successive increments are nonnegative and bounded by $d^{-m-1}\log2$ since $0\le g(x)-dx\le\log2$. Thus $\Phi(x)\ge x$ is finite, increasing and convex by composition and passage to the limit. Also $\Phi(g(x))=d\Phi(x)$ and $\Phi(0)=h_d/(d-1)$. More explicitly, since $g^{\circ m}(0)=\log t_m$,
$$
    0\le h_d-(d-1)d^{-m}\log t_m\le d^{-m} t_m^{-d}.                \tag{6}
$$
Indeed the unscaled errors $\log(1+t_i^{-d})$ for $i\ge m$ are at most $t_m^{-d}$. In particular $h_d\le\log2$ and $h_d\to\log2$ as $d\to\infty$ by using $m=1$.

Put $Y=\log(1+\tau(B))$ and pad the child list by empty trees with $Y_i=0$. For a nonempty tree $\tau(B)=\prod_i(1+\tau(B_i))$, hence
$$
       \Phi(Y)= d\,\Phi\left(d^{-1}\sum_i Y_i\right)
                    \le\sum_i\Phi(Y_i)
$$
by Jensen's inequality. Expanding to all $(d-1)|B|+1$ empty child positions proves (5). A complete $d$-ary tree with $m$ levels has $1+\tau=t_m$ and order $(d^m-1)/(d-1)$, so the exponential rate is sharp.

## 2. Repairing an independent set

Fix a matching with $\nu=n-\alpha$ edges, which exists by the [leaf induction](../curvature/runs-upper.md). Contract the matched pairs, leaving unmatched vertices as singletons. This gives a forest of $\alpha$ slots. Each independent set uses at most one vertex per slot. A maximum set fills every slot.

For an arbitrary independent set $J$, let $H$ be its set of vacant slots. Choose a maximum set $I$ minimizing the number of disagreements with $J$ on filled slots, resolving ties deterministically. Write $D$ for the set of disagreeing slots, necessarily pairs. For each edge between slots, put an arrow out of a slot if its endpoint of the edge was chosen by $I$. This gives at most one arrow per edge. Delete edges without arrows.

Every $v\in D$ has a predecessor. Otherwise we could switch just $v$ in $I$ to the choice in $J$ and reduce the number of disagreements. Moreover **all** its predecessors are in $D\cup H$. Indeed the incoming edges lead to the other endpoint of the pair, chosen in $J$, so their tails cannot agree with $J$. Following predecessors backwards must reach $H$ by acyclicity.

Given only $I,H$, take all slots reachable by directed paths from $H$. At each reachable slot outside $H$ keep a single incoming edge along a shortest such path, resolving ties deterministically. This gives disjoint rooted trees with roots $H$, each with at most $\Delta$ children at its root. Each nonroot is a pair, since no arrow can enter a singleton. Its outgoing degree is at most $d$ since the chosen endpoint also meets its partner. The previous paragraph shows that $D\cup H$ in each tree is a connected set containing its root.

The number of possibilities on a tree with child branches $B_i$ is therefore at most $\prod_i(1+\tau(B_i))$. Across the trees the branches together have at most $\nu$ vertices. Using (5), the number of choices given $I,H$ is at most
$$
             \exp(h_d\nu + C_d|H|),\qquad
             C_d=\Delta h_d/(d-1)\le3\log2 .
$$
The data $I,H,D$ recover $J$. In particular
$$
       \frac{i_{\alpha-k}}{i_\alpha}
              \le \binom{\alpha}{k}\exp(h_d\nu+C_d k).             \tag{7}
$$
Without the degree cap use the $\nu$ pair choices directly, with $C_\infty=0$.

Take $J$ with its weighted law. Its entropy satisfies
$$
 \log i_\alpha+\delta\log\lambda
     \le\mathcal H(J)
     \le\log i_\alpha+\alpha H_2(\delta/\alpha)+h_d\nu+C_d\delta ,
$$
where $H_2(x)=-x\log x-(1-x)\log(1-x)$ with the usual endpoint values. The first inequality uses the partition function lower bound $i_\alpha\lambda^\alpha$. The second encodes $I,H,D$ in that order, using entropy subadditivity and concavity on the vacancy indicators. Since $\mathcal H(J)\le n\log2$ and $n\le2\alpha$, we have $\delta/\alpha\le2\log2/\log\lambda$ for $\lambda>1$. This proves (1).

## 3. Reaching the coefficient with connected examples

For each $N$ use the tree $B_N$ with at most $d$ children per vertex, filled in breadth-first order, one parent at a time. We first check
$$
                  \log(1+\tau(B_N))=h_d N+O(1) .                  \tag{8}
$$
The constant here can be taken absolute. Measure the error as the right side of (5) minus the left. For a nonempty tree it is bounded above by the sum of the child errors, including empty children, since $Y=\log(1+\exp(\sum Y_i))\ge\sum Y_i$. For complete trees with $m$ levels the error is at most $t_m^{-d}/(d-1)$ by (6), valid also at $m=0$. In a tree of height $l\ge1$ counted in edges, all but at most one child tree are complete with $l-1$ or $l$ levels. The possible exceptional child has height $l-1$ and is filled the same way. Thus the total error is bounded by the error at a single vertex plus
$$
                 \sum_{l\ge1}\frac{d}{d-1}t_{l-1}^{-d}=O(1),
$$
using $t_m\ge2^{d^{m-1}}$ for $m\ge1$. This proves (8).

Subdivide every edge of $B_N$ once to form $U_N$. Its unique maximum consists of the $N$ originals. Indeed using $j>0$ subdivision vertices precludes at least $j+1$ originals by acyclicity. Every nonempty connected set $A$ of originals yields an independent set of size $N-1$ by taking all originals outside $A$ and the subdivision vertices on the edges internal to $A$. Distinct sets give distinct choices.

Mark the two subdivision vertices on two distinct leaf edges of $B_N$ for $N\ge3$, using leaves other than the root. There are at least $\tau(B_N)/4$ choices one short avoiding both marks. From each root-containing set remove the two leaves if present. The result is still connected and contains the root, and this map has at most four preimages.

Put $L=\log\lambda$ and $N=\lceil(L+\log L)/h_d\rceil$. Join any number of copies of $U_N$ in a path by edges between the marks, using each mark at most once. Degrees stay at most $\Delta$. The maximum size is additive since all original vertices may be used. Conditional on the exterior of any copy, its maximum and the indicated choices one short are all still available. The conditional probability of its maximum is therefore at most
$$
             \frac{\lambda}{\lambda+\tau(B_N)/4}=O(1/L).
$$
Each copy contributes at least $1-O(1/L)$ to the expected shortfall. Dividing by $N$ gives the lower estimate in (2) even on arbitrarily large connected trees. The upper estimate follows from (1) and $\nu\le\alpha$. Without a degree cap use stars in place of $B_N$, with $\tau=2^{N-1}$ at the center. The same proof applies.

## 4. Consecutive breaks anywhere

In [the global upper bound, §§1–3 and 5](../curvature/runs-upper.md), the part of any run up to the mean at activity $(\log n)^{3-\epsilon}$ has length $o(n/\log\log n)$ for each fixed $0<\epsilon<3$. The part beyond has length at most $\delta$. Apply (1) with $\nu\le n/2$, then send $\epsilon$ down to zero. This proves the upper bound in (4).

For the lower bound we change just the terminal tree in [the three-uniform construction](../curvature/constant.md). We use its notation and that of [the original construction](../curvature/runs-lower.md). Fix $d$ and an integer $j\ge0$. Let $R_0=P_2$ and let $R_{i+1}$ be made by adding a common parent to $d$ copies of $R_i$, then one further root above the parent. This stays within the degree cap even when attached above the root. Both root states allow the same maximum size $|R_i|/2$ in $R_i$. This follows inductively by taking one of the two added vertices and attaining all copy maxima, possible even when all copy roots must stay vacant. The finite-activity odds obey
$$
      r_0=\frac{\lambda}{1+\lambda},\qquad
      r_{i+1}=\frac{(1+r_i)^d}{1+(1+r_i)^d/\lambda}.
$$
Thus $w=1+r_j\le T=t_{j+1}$ and $w=T+O(1/\lambda)$. Both conditional mean shortfalls are $O(1/\lambda)$ by leading terms of fixed partition polynomials.

In each step $i\ge1$ of the terminal $G_i$ use $R_j$ in place of $R_2$ from that construction. Write
$$
    B=|R_j|+2=2\frac{d^{j+1}-1}{d-1}+2,\quad
    m_0=1,\quad m_i=T(1+m_{i-1}),\quad k=\lceil\log_T h\rceil+D .
$$
Here $B$ denotes cost per step, separately from the martingale parameter $2p^2$ of the original construction. Then $|G_k|=Bk+7$ and $\alpha(G_k)=Bk/2+4$ in both root states. Every maximum still avoids the path joining vertex $z$ inside $G_0$. The terminal odds satisfy $u_i=m_i+O(m_i^2/\lambda)$ because the step errors sum to $O(\sum_{l\le i}T^{i-l}m_l^2/\lambda)=O(m_i^2/\lambda)$ as before. Each conditional shortfall accumulates at most $O(m_i/\lambda)$ per step, giving $O(m_k/\lambda)$ in total.

Consequently the same activity bracket gives $\lambda=\Theta(h^3)$ and $\liminf p^h\ge\exp(-T^{-D})$. The estimates through inversion on the lattice are unchanged, using one bottom $P_2$ in the last $R_j$ per terminal at the highest frequencies. All constants may depend on $j,d$ held fixed. The order of a modified component at height $l$ and multiplier $F$ is $3(Bk+8)F2^l-2$, so the minimum order is now
$$
        N(h,F)=(3B A_K+o(1))k F2^h,\qquad
        A_K=5/2+28\cdot2^{-K},\qquad \log\log n\sim k\log T.
$$
The same interpolation over $F$ and the interval with $u=3/4$ in that construction give, on sending its fixed parameters $K,s,D$ to infinity after the order limit,
$$
       \liminf_{n\to\infty}\frac{R_\Delta(n)\log\log n}{n}
             \ge \frac{2u\log T}{3\cdot3B\cdot(5/2)}
             =\frac{\log T}{15 B} .
$$
Let $j\to\infty$ in this bound to obtain $h_d/30$. For unrestricted degree, finally let $d\to\infty$. This completes (4).

## Finite checks

Run the [independent checks](entropy.py) from this folder with Python 3.9 or later.

~~~
python3 -IB entropy.py
~~~

The script encodes and recovers all 272,261 independent sets over 5,913 increasing parent arrays through order seven, with repeats among isomorphic forests. It tests the shortest-path rule, including 20,811 choices with multiple possible predecessors at the same distance, and checks why an arbitrary maximum assignment can fail on a four-vertex path. It also checks two marked subdivision edges on 49 small examples, compares 30 terminal recursions with exact maximum counts, and certifies $0.4073545227394<h_2<0.4073545227396$ by (6) and the geometric remainder for the logarithm series. These tests cover finite identities only.
