# The optimal density for fixed forward rows

The [golden-ratio construction](EXCHANGE.md) uses a fixed list of disjoint parent and tip rows with all positive differences distinct. The list can be used in every column, as long as ordinary-star deletions are not required. Here is a generalization to the two levels of branching in [the fixed-table result](fan.md). The density argument is asymptotic and probabilistic. The exchange rule itself is online.

**Theorem.** Fix an integer $f\ge1$. Form disjoint groups of positive integers, each consisting of a parent $b$ and $f$ distinct tips $i<b$. Require all differences $b-i$ to be distinct across the entire list. Write $A(v)$ for the number of groups with $b\le v$. The largest possible value of $\liminf_{v\to\infty} A(v)/v$ is
$$
 d=\frac{2f+1-\sqrt{4f^2+1}}{2f}.
$$
There is a list with $A(v)=dv+o(v)$. When $f=1$ the explicit Wythoff pairs already give this density with bounded error. For $f=2$ it is about $0.21922$.

Use the same list in each column. Each parent row can support one child of the root with up to $f$ tips. Only use groups with $b\le u(t)$, taking $u(t)=t$ in the absence of a strict attachment. Unused rows in the projected tree correspond to other children of the root. Parent rows are never targets. Each tip row has a fixed gap, so any target slot determines its unique possible source column. The gaps are distinct. These are exactly the three exchange conditions. For every sufficiently large $t$, the number of groups available with $u(t)=t$ is at least $(d-\varepsilon)t$ for any fixed $\varepsilon>0$.

## Upper bound

Take $0<c<\liminf A(v)/v$. Order the parents increasingly. The $m$th parent is at most $m/c+O(1)$, and the $k$th integer outside the parent list is at least $k/(1-c)-O(1)$. Among the first $m$ groups the tips are $fm$ different integers outside that list, and the gaps are $fm$ different positive integers. Sum $b=i+(b-i)$ over these groups to get
$$
 \frac{fm^2}{2c}+O(m)
 \ge\frac{(fm)^2}{2(1-c)}+\frac{(fm)^2}{2}.
$$
The largest possible $c$ in the limit satisfies $1/c\ge f/(1-c)+f$, yielding the upper bound $d$.

## A matching lemma

We give the short random selection argument to specify exactly the version needed. In a sequence of 3-uniform hypergraphs on $n\to\infty$ vertices let $D\to\infty$. Suppose every degree is $O(D)$, all but $o(n)$ vertices have degree $(1+o(1))D$, and each pair of distinct vertices occurs in $O(1)$ common edges. Then a matching covers all but $o(n)$ vertices.

Fix $0<\rho<1$. Select edges independently with probability $\rho/D$, delete all vertices they hit and keep as a matching only the selected edges that meet no other selected edge. A typical vertex survives with probability $e^{-\rho}+o(1)$. The covariance of two survival indicators is $O(1/D)$ since their tests share only boundedly many random choices. Thus with probability tending to one the new vertex count is $(e^{-\rho}+o(1))n$.

For each vertex $v$ count the edges through it whose other two vertices were untouched by selections **outside** the edges at $v$. For surviving $v$ this random variable is its new degree. For all but $o(n)$ choices of $v$, all but $o(D)$ incident edges have both other endpoints of typical degree, since the atypical vertices together meet only $o(nD)$ edges. On these edges the probability of being counted is $e^{-2\rho}+o(1)$ by the common-edge bound. The variance of the count is $O(D)$. Indeed only $O(D)$ pairs of incident edges share a second vertex, and for the rest the tests overlap in boundedly many random choices, giving covariance $O(1/D)$. By Chebyshev and Markov, with probability tending to one all but $o(n)$ counts differ from their means by $o(D)$. The surviving hypergraph therefore satisfies the same hypotheses with parameter $D'=e^{-2\rho}D$.

The number of deleted vertices missed by the matching is at most six times the number of intersecting pairs of selected edges. Its expectation is at most
$$
 6(\rho/D)^2\sum_v\binom{\deg(v)}2\le(3+o(1))\rho^2n.
$$
Choose a realization satisfying the two high-probability conclusions and missing at most $6\rho^2 n$ deleted vertices. Repeat for a fixed number $k$ of steps. The union of the matchings leaves at most a proportion
$$
 e^{-k\rho}+6\rho^2/(1-e^{-\rho})+o(1).
$$
Taking $\rho$ small and then $k$ large proves the lemma.

## Construction in short intervals

Put
$$
 \alpha=\frac{fd}{1-d},\qquad \beta=fd.
$$
The defining equation for $d$ gives $\alpha+\beta=1$. Mark each positive integer independently with probability $d$. Use only marked parents and unmarked tips.

For each positive integer $s$ let $I=[s^5,(s+1)^5)$ and $L=|I|$, its length. Construct a separate tripartite hypergraph in this block.

1. For each marked integer $b\in I$, take $f$ copies of $b$.
2. Take the unmarked positive integers $i\in\alpha I$.
3. Take all positive integers $g\in\beta I$ as gap vertices, in a separate part even when the underlying numbers coincide with labels in another part.

An edge uses one copy of $b$, one tip $i$ and one gap $g$, subject to
$$
 b=i+g,\qquad |i-\alpha b|\le w=s^3 .
$$
Every pair occurs in at most $f$ edges. The number of vertices is $\Theta_f(L)$ just from the gap count and the three interval lengths. All degrees are $O_f(w)$.

Except within $O_f(w)$ of the six interval endpoints, the expected degrees conditional on the vertex being present are
$$
\begin{array}{c|c}
\text{parent copy}&2w(1-d)+O_f(1)\\
\text{tip}&(2w/\alpha)fd+O_f(1)\\
\text{gap}&(2w/\beta)fd(1-d)+O_f(1).
\end{array}
$$
For a tip the allowed interval is $|i-\alpha b|\le w$, and for a gap it is $|\beta b-g|\le w$. The three leading terms coincide. The variances are $O_f(w)$. In the gap calculation, for example, candidate pairs $(b,b-g)$ are mutually disjoint for large $s$, since $g$ has order $s^5$ while the candidate interval has length $O_f(s^3)$. The parent and tip labels in the block also lie in disjoint intervals for large $s$.

For clarity, the same markings can be used for all blocks. By Chebyshev, the chance that an interior vertex is present and differs from its conditional mean by more than $w s^{-1/4}$ is $O_f(s^{-5/2})$. By Markov the chance of more than $L s^{-1/2}$ such exceptions is $O_f(s^{-2})$. Also the chance that the marked count in $I$ differs from $dL$ by more than $L s^{-1/2}$ is $O_f(s/L)$. These probabilities are summable, so fix markings for which both conclusions hold for every sufficiently large $s$.

The lemma supplies matchings missing $o(L)$ vertices per block. Keep a parent only when all $f$ copies are matched. This yields $dL+o(L)$ complete groups. Tip intervals of different blocks are disjoint, as are gap intervals. Marks forbid any parent from doubling as a tip even across blocks. Thus the union is a legal list. The length of the last incomplete block is negligible compared with its starting point, proving $A(v)=dv+o(v)$.

## Simultaneous capacities

An exact tradeoff follows by the same method. Allow groups of sizes $1,\ldots,F$ in one list, where size counts tips. Given desired nonnegative lower densities $d_1,\ldots,d_F$, put
$$
 D_0=\sum_{u=1}^F d_u,\qquad W=\sum_{u=1}^F u d_u .
$$
A list with at least these lower limiting densities for each size exists **if and only if**
$$
 D_0<1,\qquad W\left(1+\frac1{1-D_0}\right)\le1.
$$
In fact one can obtain each $d_u$ as a limit. This lets different kinds of branching coexist in each request. A group of size $u$ can still serve any parent needing up to $u$ tips.

For necessity, disjointness already gives $2D_0\le1$. Take $0<c<1$ and select the first $\lfloor c d_u t\rfloor$ groups of each positive-density size $u$. The $k$th such parent has position at most $k/(c d_u)+O(1)$. Thus the sum of the parent positions weighted by group size is at most $cWt^2/2+O(t)$. There are $cWt+O(1)$ tips and gaps, and tips avoid all parents. The $k$th integer available for a tip is at least $k/(1-cD_0)-O(1)$. The same sum is therefore at least
$$
 \frac{(cWt)^2}{2}\left(1+\frac1{1-cD_0}\right)-O(t).
$$
Divide out and let $c$ increase to 1. The zero vector is immediate.

For sufficiency first assume equality. Independently give each positive integer a capacity $u$ with probability $d_u$, and zero capacity with the remaining probability. Put $\alpha=W/(1-D_0)$ and $\beta=W$. In the interval construction give each positive-capacity label its indicated number of parent copies. Use only zero-capacity tips. The three expected degrees now have leading terms
$$
 2w(1-D_0),\qquad (2w/\alpha)W,\qquad (2w/\beta)W(1-D_0).
$$
These agree. The same variance and common-edge bounds hold with constants depending on $F$ and the chosen densities, since copies per label are bounded. Apply the block count estimate to each capacity separately. Discarding incomplete groups costs $o(L)$ groups in total. This gives $d_u L+o(L)$ groups of each size.

In case of strict inequality and $W>0$, first multiply every desired density by one common factor $\lambda>1$ until equality holds. Continuity and divergence as $\lambda D_0$ approaches 1 give such a factor. Thin each size separately in order of increasing parent, keeping group number $k$ exactly when $\lfloor k/\lambda\rfloor>\lfloor(k-1)/\lambda\rfloor$. This preserves disjointness and gives the required densities.

### Infinitely many allowed sizes

Even for an infinite sequence $(d_u)_{u\ge1}$ the same criterion holds, with the assertion interpreted separately for each fixed $u$. Necessity follows by restricting to the first $F$ sizes and taking a limit. Assume equality for sufficiency, since thinning works without change.

Draw the capacities independently from the full distribution. For each integer $K$, leave every capacity at most $K$ untouched, and replace capacities above $K$ by a random choice between the two nearest integers to their conditional mean, rounding up with the probability that preserves that mean. Ignore this step for an empty tail. Each replacement is still above $K$. Use independent auxiliary random choices across labels. The resulting bounded distribution has the original $D_0,W$ and most importantly the **same set of positive-capacity labels**. For each fixed $K$, the finite proof therefore supplies the block matchings almost surely. Fix one realization good for all $K$, using countable intersection.

For each $K$ choose an increasing sequence of thresholds $s_K$ such that for every block $s\ge s_K$, the construction with cutoff $K$ gives counts within $L/K$ of $d_u L$ for all $u\le K$. Use that construction in the blocks $s_K\le s<s_{K+1}$. Across different blocks the tip intervals and gap intervals stay disjoint, and a parent still cannot double as a tip since positivity never changed. This proves the asserted densities. It does not claim uniform estimates for sizes growing with the block index.
