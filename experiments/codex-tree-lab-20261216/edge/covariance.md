# How many pairs of vertices have large covariance?

Give each independent set $I$ in a finite forest weight $\lambda^{|I|}$, with $\lambda>0$. Let $\xi_v$ be the indicator that $v\in I$. Fix $0<a<1/4$. Draw an edge between distinct vertices $v,w$ when
$$
                      |\operatorname{Cov}(\xi_v,\xi_w)|\ge a.
$$
This **covariance graph** can be dense even on a tree of maximum degree three. Which activity makes a positive fraction of all pairs possible?

Here are three proposed results.

* **Structure.** For every forest and every positive activity the covariance graph is chordal. In fact it has a representation by equal-radius balls in a tree.
* **Sharp counts.** Put
  $$
   R=\lambda^{1/3},\qquad \lambda=\frac{p}{(1-p)^3},\qquad
   k=-\log p,\quad s=\frac{\log2}{k},\quad
   r=\tfrac12\log\frac1{4a},\quad M=\sqrt R\,e^{sr},
  $$
  where $0<p<1$. As $n,\lambda\to\infty$, the maximum clique size and maximum edge count at order $n$ satisfy
  $$
       \max\omega=\Theta(\min(n,M)),\qquad
       \max e=\Theta(n\min(n,M)).                                  \tag{1}
  $$
  Upper bounds allow all forests. Connected subcubic trees attain both orders simultaneously. The constants are uniform even when $a$ varies arbitrarily in $0<a\le a_0$ for any fixed $a_0<1/4$. If $M/n\to\infty$, trees can have a clique on $(1-o(1))n$ vertices.
* **Threshold.** For fixed $a$, write
  $$
                 R=\frac{\log n-\tfrac12\log\log n+x_n}
                            {(\log2)r}.                           \tag{2}
  $$
  If $x_n\to-\infty$, the maximum fraction of pairs tends to zero. If $x_n\to+\infty$, it tends to one. For bounded $x_n$ the fraction is bounded away from zero. We do not give the limiting fraction in this last case.

For example, if $\lambda_n\sim c(\log n)^3$ with fixed $0<c<\infty$, put $C=1/(c^{1/3}\log 2)$ and $a_c=e^{-2C}/4$. For every fixed $q>0$,
$$
       \max\frac1{n^2}\sum_{v,w}|\operatorname{Cov}(\xi_v,\xi_w)|^q
                              \ \longrightarrow\ a_c^q.           \tag{3}
$$
In particular, the maximum variance of the **difference** between counts in the two color classes is asymptotic to $a_c n^2$. For comparison the [variance of the total count](diameter.md) is at most of order $n^2/(\log\log n)^2$ here. Alternation of signs matters.

The proof uses the [binary transfer inequality](high.md) and a small [integer construction for odds](phase.md). It does not rely on the classification of limiting distributions.

## 1. A tree metric for absolute covariance

Work in a single component. Root it at $x$. Let $t_v$ be the occupancy probability of $v$ in its own descendant subtree, so
$$
                     \frac{t_v}{1-t_v}
                         =\lambda\prod_{w\text{ child of }v}(1-t_w).
$$
A vacant parent gives child probability $t_v$, an occupied one forces vacancy. Thus the absolute change in occupancy at $v$ on switching $x$ is
$$
 P_{xv}=\prod_{u\in(x,v]}t_u,\qquad
 \operatorname{Cov}(\xi_x,\xi_v)=
        (-1)^{\#\text{ edges from }x\text{ to }v}\operatorname{Var}(\xi_x)P_{xv}.
                                                                    \tag{4}
$$
The empty product is one. Here and below node variances refer to the full graph. Correlations multiply along paths, by conditioning at any separating vertex and using that a function of one indicator is affine. Vertices in different components are independent.

Give each original edge length minus the natural logarithm of the absolute correlation across it. These lengths are finite and positive, since both endpoints can be vacant with positive probability and both have positive occupancy probability. At each $v$ attach a new leaf $\hat v$ by an edge of length
$$
                      -\log(2\sqrt{\operatorname{Var}(\xi_v)}).
$$
Allow length zero. Write $d$ for path distance on this enlarged tree, including points along edges. Then for $v\ne w$ and any original vertex $x$,
$$
 \begin{aligned}
   e^{-d(\hat v,\hat w)}&=4|\operatorname{Cov}(\xi_v,\xi_w)|,\\
   e^{-d(x,\hat v)}&=2\sqrt{\operatorname{Var}(\xi_x)}P_{xv}.
 \end{aligned}                                                     \tag{5}
$$
In particular the covariance graph is the intersection graph of the closed balls of radius $r$ centered at the new leaves. Across components use disjoint trees.

Order the new leaves by increasing depth from any original root, breaking ties arbitrarily. Each leaf and all its earlier neighbors fit in a ball of radius $r$. Indeed take the point $r$ above that leaf or the root if nearer. For an earlier neighbor let $a',b'$ be the two path lengths from their last common ancestor to the current and earlier leaf. Then $a'\ge b'$ and $a'+b'\le2r$. When the root is at least $r$ away, the distance to the earlier neighbor from the chosen point is $|a'-r|+b'\le r$. Otherwise every earlier leaf is within $r$ of the root.

Thus earlier neighbors form a clique. Any induced cycle of length at least four is impossible by considering its last vertex. Every clique lies in a ball of radius $r$ by the same reasoning, and the edge count is at most $n(\omega-1)$. This proves the structure assertion and reduces both upper estimates to counting new leaves in one ball.

## 2. An antichain inequality with the exact exponent

We need a sharpening of [the high-activity antichain argument](diameter.md) from exponent $s+1$ to $s$. This is useful for uniformity at small $a$. Let $H(t)=-\log(1-t)$. At a vertex of probability $t$ write $t_i$ for its child probabilities. Then
$$
               \sum_i H(t_i)=\log\lambda-\log\frac{t}{1-t}.       \tag{6}
$$
For large $\lambda$, $s\sim R\log 2$. Use [the comparison from §§1–2](high.md) with reference activity exactly $\lambda$ and write
$$
 \begin{gathered}
  \kappa=(1-p)/p,\qquad A=\frac{5\log2}{2(3+\kappa)},\qquad
  z(t)=\log\frac{k}{-\log t},\\
  P(t)=(1+\tanh(Az(t)))(1-\tanh(Az(t))/5).
 \end{gathered}
$$
That comparison gives $8t^s/5\le P(t)\le8/5$ and $t^s\sum_iP(t_i)\le P(t)$ when there are at most two children satisfying (6).

Call $t$ high when $1-t\le\lambda^{-3/10}$. Set $W(t)=P(t)$ there, and $W(t)=\lambda t^{s/2}$ otherwise. Then, uniformly,
$$
      t^s\le W(t),\qquad W(t)\le O\big(H(t)/\log\lambda\big),
      \qquad W(t)/H(t)\le e^{-\Omega(\lambda^{1/30})}
                             \ \text{for low }t .                  \tag{7}
$$
For the last bound use $H(t)\ge t$ and $t^{s/2-1}\le\exp(-\Omega(R\lambda^{-3/10}))$. We claim for any number of children that
$$
                     t^s\sum_i W(t_i)\le W(t).                    \tag{8}
$$
If $t$ is low, $t^{s/2}\sum_i W(t_i)\le O(t^{s/2}(\log\lambda-\log t))\le\lambda$ for large $\lambda$. If $t$ is high, (6) has right side at most $(7/10)\log\lambda+o(1)$. Hence there are at most two high children. If none are high then $\sum_i W(t_i)=o(1)$ and (7) suffices.

Otherwise set $L=\sum_{\rm low}H(t_i)$ and remove the low children, increasing $H$ of **one high child** by exactly $L$. This preserves (6). During the increase we have $(3/10)\log\lambda\le H\le\log\lambda$, hence $|z|\le\log\lambda$ for large $\lambda$ by $k\sim1/R$. As $dz/dH=(e^u-1)/u\ge1$ for $u=-\log t$ and $1/2<A<0.58$, throughout this range
$$
       \frac{dP}{dH}\ \ge\ \frac{2A}{5}\big(1-\tanh^2(Az)\big)
                                      \ \ge\ \lambda^{-2}.
$$
Thus the increase in that child's $P$ dominates the entire removed weight by (7), including zero loss when $L=0$. Apply the binary comparison to these modified probabilities. Its proof only needs (6), since it is a scalar inequality. This proves (8).

In a descendant subtree, for any antichain of vertices, the sum of $s$th powers of the products from the subtree root down to those vertices, **including** the subtree root, is at most $W(t_{\rm root})$. This follows by induction using (7) at a marked root and (8) otherwise. Re-root the whole component at $x$, recomputing (6) so $t_x$ is now the full occupancy probability. Put $B_x=2\sqrt{t_x(1-t_x)}$. For any antichain $\mathcal A$ of original vertices,
$$
                  \sum_{v\in\mathcal A}(B_x P_{xv})^s=O(1).       \tag{9}
$$
Indeed if the antichain omits $x$, sum over its child subtrees to get at most
$$
 B_x^s\sum_i W(t_i)
       \le O\left(B_x^s\frac{\log\lambda-\log t_x}{\log\lambda}\right)=O(1),
$$
since $B_x\le1$, $s\ge1$ and $B_x|\log t_x|$ is bounded. If it contains $x$ the claim is immediate. Including $B_x$ here covers roots of arbitrarily large degree.

## 3. Why the extra factor is a square root

By (5), condition $d(x,\hat v)\le r$ means $-\log(B_xP_{xv})\le r$. Split the nonnegative values of $-\log(B_xP_{xv})$ into half-open intervals of length $1/s$. In the interval $[j/s,(j+1)/s)$ each antichain has size $O(e^{j+1})$ by (9).

Every chain in this interval has at most $O(\sqrt R)$ vertices. For a parent $v$ and child $w$,
$$
       (1-t_v)(1-t_w)\ge t_v/\lambda,\qquad
                         (1-t_v)+(1-t_w)\ge\lambda^{-1/2}.
$$
The second inequality for large $\lambda$ follows by separating $t_v\ge1/2$ and $t_v<1/2$. Thus every two steps along a downward path add at least $\lambda^{-1/2}$ to $-\log P_{xv}$, using $-\log t\ge1-t$. A chain in one interval has length $O(1+\sqrt\lambda/s)=O(\sqrt R)$. Grouping vertices by the number of their ancestors in the interval partitions them into that many antichains. Summing $O(\sqrt R\,e^{j+1})$ through $j=\lfloor sr\rfloor$ gives $O(M)$ new leaves.

For a ball centered on an original edge, each side is covered by a ball of the same radius at the corresponding endpoint. On a pendant edge to a new leaf, that one leaf and the ball at the original endpoint suffice. This finishes both upper bounds.

## 4. A long path at each terminal

We describe a building block for the converse. Write $B>0$ for the solution of $\lambda=B(1+B)^2$, so $p=B/(1+B)$, $B=R+O(1)$. Put $L=\lfloor\sqrt R\rfloor$. Choose any integer $\ell$ from $L$ through $2L$. An arm will consist of a path of $\ell$ vertices followed by a small tree, to make the occupancy probability of each path vertex given a vacant parent very close to one.

We recall a convenient fact about **odds**, the ratio of occupied to vacant weight. By [the integer terminal construction, §2](phase.md), for every positive integer $m=O(\sqrt\lambda)$ we can use a tree $T_m$ with at most two children per vertex, $O(1+\log m)$ vertices and root odds
$$
                          m+O(m^2/\lambda).
$$
Only its updates with multipliers one and two are used. Those updates and their error estimate hold for every large $\lambda$ without a relation to $n$. Each tree retains a degree-two mark $z$ inside its seven-vertex base. By [the base calculation, §1](../curvature/runs-lower.md), even conditional on either base-root state its occupation probability is at most $3/\lambda$. One extra exterior edge at that mark changes the base-root log odds by $O(1/\lambda)$, since summing out the exterior multiplies the weight on occupation of the mark by a number in $[0,1]$. This error does not increase along a path upward. The log odds update is $\log\lambda-\sum_i\log(1+v_i)$ for child odds $v_i$, and each derivative with respect to $\log v_i$ has absolute value $v_i/(1+v_i)\le1$.

End the arm with $T_{\lfloor\sqrt\lambda\rfloor}$ beneath the $\ell$ path vertices. Its odds differ by $O(1)$ from the unary fixed point $U_*(1+U_*)=\lambda$. By the same nonexpansion all arm odds are $U_*(1+O(1/\sqrt\lambda))$. Denote the first vertex's odds by $U$.

Above the arm put a new vertex with a second child whose target odds are
$$
                        D=\frac{\lambda}{B(1+U)}-1\asymp R^{1/2}.
$$
This makes the new vertex's target odds exactly $B$. For the second child use a parent over two copies of $T_m$, choosing integers on either side of $\sqrt{\lambda/D}-1$ by rounding down then adding or subtracting two. Both are of order $R^{5/4}$, so their odds errors are $O(R^{-1/2})$. They bracket the target for every large $\lambda$ and attain a relative ratio $1+O(R^{-5/4})$. Thus we have two terminal options bracketing $B$ with log ratio $O(1/R)$. Every terminal has $\ell+O(\log R)$ vertices and one marked vertex available at the far end of its arm.

## 5. A clique of order $M$ and joining many copies

Give a center three identical complete binary branch shapes of height $h\ge0$ edges. At their $3\cdot2^h$ leaves use the preceding terminals, identifying each leaf with its terminal root. Bracket $B$ all the way up. When choosing the two parent options, start both children at low odds and switch them one at a time to high odds. The two consecutive results containing $B$ between them have log ratio at most the preceding ratio times $1-c_1/R$ for an absolute $c_1>0$. Indeed a single child was changed and its log derivative has absolute value at most $1-c_1/R$ since its odds are $B\exp(O(1/R))$. Exact equality permits the same choice twice. This also proves the claimed range of child odds inductively. Use either option at the top of each branch.

At level $j$ measured upward from the terminal roots, all log odds differ from $\log B$ by at most
$$
                         O(R^{-1})(1-c_1/R)^j .                  \tag{10}
$$
Importantly this bound is uniform in the height. Up to two exterior edges per block may be added at marks of distinct arms. Their log odds errors are $O(1/\lambda)$ at the affected terminals by §4. At each affected ancestor they are bounded by the sum of at most two source errors, each times the same geometric contraction per level, decreasing $c_1$ if necessary. This follows by the mean value theorem applied up the paths and inductively keeps all affected odds in $B\exp(O(1/R))$. Thus (10) still holds under these attachments.

The center odds are $p\exp(O(1/R))$, so $B_x$ of §2 is $1-O(1/R^2)$ at the center $x$. Along an arm the contribution to $-\log P_{xv}$ is $O(\ell/\sqrt\lambda)=O(1/R)$. At a branching vertex or terminal root the derivative of minus the log occupancy probability in its own subtree with respect to log odds is $-1/(1+v_i)=O(1/R)$ in magnitude. Hence by summing (10), for **every** arm vertex $v$,
$$
                  d(x,\hat v)\le(h+1)k+D_0/R                     \tag{11}
$$
with an absolute constant $D_0$. The use of the contracted errors in (10) avoids any term growing with $h$ in this remainder.

Since $k\sim1/R$, there is an absolute integer $d_0$ such that for
$$
                            h\le r/k-d_0                         \tag{12}
$$
all arm vertices form a clique by the triangle inequality and (5). Count only the $\ell$ path vertices in each arm. The block has $3\cdot2^h(\ell+O(\log R))$ vertices, of which $3\cdot2^h\ell$ are counted.

Suppose first $n\ge12L$. Take $\ell=L$ and
$$
                 h=\left\lfloor
                   \min\big(\log_2(n/(12L)),\ r/k-d_0\big)
                    \right\rfloor .
$$
This is nonnegative for large $\lambda$ since $a\le a_0<1/4$. One such block has size $m\le n/2$, and $m=\Theta(\min(n,M))$ since $2^{r/k}=e^{sr}$. Use $\lfloor n/m\rfloor$ equal blocks joined by single edges between their unused marks, in a chain, with each mark used at most once. Attach a path of the remaining vertices at an unused mark of the last block. This is a connected subcubic tree. Each block contributes a clique of size $(1-o(1))m$ by the robustness under exterior edges. Summing its internal pairs across the blocks proves (1) in this case.

If $M/n\to\infty$, one block suffices to get a clique on $(1-o(1))n$ vertices. For clarity take a constant $D_1$ large enough that the size bound is at most $3\cdot 2^h(\ell+D_1\log R)$. Choose the largest $h\ge0$ with $3\cdot2^h(L+D_1\log R)\le n$. Then (12) holds eventually since $2^h/2^{r/k}\to0$. Choose
$$
          \ell=\min\big(2L,\lfloor n/(3\cdot2^h)-D_1\log R\rfloor\big).
$$
By maximality of $h$, this leaves only $O(2^h\log R)=o(n)$ vertices outside the arm paths. Again append a path for the unused order.

## 6. Very high activity compared to the order

For $n<12L$ one has $\lambda\ge c_2 n^6$ for some fixed $c_2>0$. We give a clique of size $(1-o(1))n$ here as well.

Take a path on $2m=n-O(\log n)$ vertices with a copy of $T_{m^2}$ attached at each endpoint. Choose $m$ by reserving a sufficiently large multiple of $\log n$ vertices for these copies, and append any unused order as a path at one mark. The two endpoint trees have root odds $(1+o(1))m^2$, including the possible exterior edge. Summing out each tree multiplies a path configuration's weight by one plus the corresponding odds when that endpoint is vacant, and by one otherwise, up to a common factor.

Among independent sets of size $m$ on the path, just two alternate along its entire length. Each avoids one endpoint, and all the others contain both. Thus the two alternating sets have asymptotically equal weights and the other $m-1$ maxima together have negligible weight. For size $m-j$ there are $\binom{m+j+1}{2j+1}\le(2m+1)^{2j+1}$ choices, by shifting the successive selected positions to remove the required gaps. Each receives a multiplier at most $O(m^4)$ from the endpoint trees. The total weight at $j\ge1$ relative to the alternating sets is therefore
$$
         O\left(m^2\sum_{j\ge1}(2m+1)^{2j+1}\lambda^{-j}\right)
                            =O(m^5/\lambda)=o(1).
$$
Every pair on this path has absolute covariance $1/4-o(1)$ uniformly. This proves the remaining claims in (1).

## 7. Limits of the pair count and moments

The identity $1-p=p^{1/3}/R$ gives
$$
                  k=R^{-1}+\tfrac16 R^{-2}+O(R^{-3}),\qquad
                  s=(\log2)(R-\tfrac16+O(1/R)).
$$
For fixed $a$, $\log(M/n)=\frac12\log R+sr-\log n$. Substituting (2) for $R\asymp\log n$ gives $\log(M/n)=x_n+O(1)$. Outside that range the corresponding divergence follows by monotonicity in $R$, comparing to sequences with $R\asymp\log n$. This proves the threshold as $n,\lambda\to\infty$.

At $\lambda_n\sim c(\log n)^3$, a fixed $a>a_c$ gives $M/n\to0$ and $a<a_c$ gives $M/n\to\infty$. For the upper bound in (3), only $o(n^2)$ ordered pairs can exceed $a_c+\epsilon$ in absolute covariance and all are bounded by $1/4$. For the lower bound, a single clique has $(1-o(1))n$ vertices at $a_c-\epsilon$. Send $\epsilon$ to zero. At $q=1$, give the two color classes opposite signs. By (4) the variance of the signed sum is exactly the sum of absolute covariances, proving the variance claim.

## Replay

Run the finite checks with Python 3.9 or later.

~~~
python3 -IB covariance.py
~~~

The [checker](covariance.py) enumerates independent sets for 873 increasing parent arrays at two activities and checks (4), multiplicativity of squared correlations, and the earlier-neighbor clique condition for 384,204 triples. Reversing the order fails 115,052 times. It also recomputes exact vacant and occupied weights in 192 choices of calibrated branches, including branches with a mark forced vacant. In these examples it tests (11) in the equivalent product form with lower bound $p^{h+1}(1-4/B)$. Finally it checks the counts at 44 path ranks. These controls do not establish the asymptotic estimates.
