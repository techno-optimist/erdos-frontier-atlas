# A sharp bound on the diameter at the transition

Use the notation of [the transition construction](phase.md). Let $\lambda=\lambda_n=(\log n)^{u+o(1)}$ with $0<u\le 3$, working with arbitrary forests of order $n$ under a fixed degree cap $\Delta\ge3$ or without a cap. Write
$$
 b_n=\frac{n}{\log\log n},\qquad Y_n=\frac{\alpha-X}{b_n},\qquad
 \Gamma=\frac{h_{\Delta-1}}{2u},\qquad
 \rho_n=\exp\left(-\frac{\log n}{\lambda^{1/3}\log 2}\right).
$$

**Claim.** There is a deterministic interval $J_n$ of length at most $\Gamma\rho_n+o(1)$ such that the distance from $Y_n$ to $J_n$ tends to zero in $L^2$.

In particular if $\lambda_n/(\log n)^3\to c\in(0,\infty)$ then the support of any weak limit has diameter at most
$$
          \Gamma\exp\left(-\frac{1}{c^{1/3}\log 2}\right).
$$
This is attained by the [laws on the central interval](phase.md). The bound also gives the sharp limiting upper variance $\Gamma^2\exp(-2/(c^{1/3}\log 2))/4$, attained with equal masses at the two endpoints. Indeed the approximating interval gives the upper bound about its midpoint, and weak convergence gives the matching lower variance by applying the lower semicontinuity bound to half the squared difference of two independent samples.

When $\lambda_n/(\log n)^3\to0$, only point masses are possible even when $u=3$. For the support assertions, the [entropy estimate](entropy.md) localizes every limit to $[0,\Gamma]$ and gives tightness. Pass to a further subsequence of convergent endpoints for the approximating intervals. The diameter argument alone does not determine the possible locations of an interval of a given length.

## 1. A transfer at large activities, independent of degree

Root each tree arbitrarily. Let $t_v$ be the probability that vertex $v$ is occupied in its own descendant subtree, with no condition from above. For a parent probability $t$ and child probabilities $t_i$, put $H(t)=-\log(1-t)$. The odds recursion gives
$$
              \sum_i H(t_i)=\log\lambda-\log\frac{t}{1-t}.
$$
In particular $t\le q=\lambda/(1+\lambda)$.

Take the binary parameters from [the sigmoid comparison, §§1–2](high.md),
$$
           \lambda=\frac{p}{(1-p)^3},\qquad
           s=\frac{\log 2}{-\log p},\qquad S=s+1
                   \sim (\log 2)\lambda^{1/3}.
$$
For brevity write $P(t)$ for the function of $z(t)$ there. It satisfies
$$
             \frac85 t^s\le P(t)\le\frac85,\qquad
             t^s\sum_i P(t_i)\le P(t)
$$
for at most two children, including when the activity at the parent is reduced.

Call $t$ high when $1-t\le\lambda^{-3/10}$. Set
$$
 W(t)=
 \begin{cases}
    P(t) & t\text{ high},\\
    \lambda\,t^{S/2} & \text{otherwise}.
 \end{cases}
$$
For large $\lambda$ we have $W(t)\le\min(8/5,2H(t))$ and $t^S\le(5/8)W(t)$. In fact on the low range
$$
       W(t)/H(t)\le\lambda t^{S/2-1}
                       \le\exp(-\Omega(\lambda^{1/30})).
$$

We claim that **at every degree**
$$
                       t^S\sum_i W(t_i)\le W(t).                   \tag{1}
$$
For low $t$ use
$$
      t^{S/2}\sum_i W(t_i)
              \le 2t^{S/2}(\log\lambda-\log t)\le\lambda
$$
for large $\lambda$, since $t^{S/2}|\log t|$ is bounded. For high $t$ the child sum of $H$ is at most $(7/10)\log\lambda+o(1)$. Hence at most two children are high. Retain only these, multiplying the parent activity by $\prod_{\rm low}(1-t_i)$ to preserve its probability. The binary comparison gives $t^S\sum_{\rm high}W(t_i)\le t W(t)$. The low children have total weight $o(1/\lambda)$, so $t^S\le(5/8)W(t)$ and $1-t\ge1/(1+\lambda)$ pay for the remainder. This proves (1).

In any rooted piece let $P_v$ be the product of the probabilities along the path from its root to $v$, **including both endpoints**, counting the root once. For every antichain $A$ of vertices,
$$
                        \sum_{v\in A} P_v^S\le1 .                  \tag{2}
$$
Indeed induction gives at most $(5/8)W(t_{\rm root})$ by (1) and the single-vertex bound.

## 2. How much can one parent change the mean?

Write $D_v$ for the mean difference of the descendant count conditional on $v$ being occupied versus vacant. Then
$$
                         D_v=1-\sum_{i}t_i D_i ,
$$
with the sum over children. The change from a vacant to an occupied external parent has magnitude $t_v|D_v|$.

We will use a uniform estimate in descendant pieces of order $a\ge B_0=(\log n)^3$. If $t_v\ge1/(1+\lambda)$ then
$$
                      |D_v|\le (\Gamma+o(1))a/\log\log n.          \tag{3}
$$
Indeed both states have probability at least $1/(1+\lambda)$. For either conditional law the shortfall $K$ from the **unconditional maximum** satisfies, by [the coefficient bound (7)](entropy.md),
$$
 \Pr(K=k\mid\text{state})\le
 (1+\lambda)\binom ak
   \exp\big(h_{\Delta-1}a/2+3k\log2-k\log\lambda\big).
$$
For fixed $\epsilon>0$ and $k\ge(\Gamma+\epsilon)a/\log\log n$ this is $\exp((-u\epsilon+o(1))a)$ or smaller, uniformly, using $\log\binom ak\le k\log(ea/k)$. Thus each conditional mean shortfall lies between zero and $(\Gamma+o(1))a/\log\log n$, proving (3). This avoids bounding the degree cost of forcing a root occupied.

Now take a rooted piece of order $m$ between $n/(\log n)^{14}$ and $n$. Its external influence satisfies
$$
           t_{\rm root}|D_{\rm root}|
                 \le (\Gamma\rho_n+o(1))m/\log\log n .             \tag{4}
$$
Mark as the core all vertices with descendant size greater than $B=(\log n)^{10}$. The frontier consists of the noncore children of core vertices. Expanding the recurrence gives an upper bound by the sum of $P_v$ on the core plus $\sum_w P_w|D_w|$ on the frontier.

The core splits into at most $m/B$ downward paths. Keep just one edge to a core child at every nonterminal vertex, obtaining one path per terminal core vertex, whose descendant subtrees are disjoint. Products up to but excluding the current vertex sum to at most $1+\lambda$ along any path by $t\le q$. This bounds the core sum by $(m/B)(1+\lambda)$. For frontier children of size below $B_0$ at a given core vertex $v$, the contribution after the preceding path product is factored out is at most
$$
          B_0 t_v\sum_i t_i
              \le B_0 t_v(\log\lambda-\log t_v)
              =O(B_0\log\lambda).
$$
Summing over the paths gives $O((m/B)(1+\lambda)B_0\log\lambda)=o(m/\log\log n)$.

Frontier roots with $t_w<1/(1+\lambda)$ contribute at most $m/(1+\lambda)$ in all. On the remaining pieces of sizes $a_w$ use (3). By Hölder's inequality and (2),
$$
   \sum_w a_w P_w
          \le \left(\sum_w a_w\right)^{1-1/S}
                     \left(\sum_w a_w P_w^S\right)^{1/S}
          \le m(B/m)^{1/S}=(\rho_n+o(1))m .
$$
The final estimate is uniform since $\log(m/B)=\log n+O(\log\log n)$ and $S\sim(\log 2)\lambda^{1/3}$. When the exponent diverges, both exponentials tend to zero. This proves (4).

## 3. Cutting the whole forest

Repeat the core construction with threshold $M=n/(\log n)^8$. Entire components of size at most $M$ may be counted as frontier pieces with no external parent. Conditional on the core states, all frontier pieces are independent. The conditional variance of their total is at most $nM=o(b_n^2)$, by summing squared sizes.

For frontier pieces of size at least $M_0=M/(\log n)^6$ use (4). Each conditional mean lies in a fixed interval of width at most $(\Gamma\rho_n+o(1))m/\log\log n$ for its own order $m$. The sum therefore ranges over an interval of width at most $(\Gamma\rho_n+o(1))b_n$.

The small pieces require care because their number at a single vertex can be large. Together, their conditional means and the core count have the form of a constant plus $\sum_v w_v \xi_v$, where $\xi_v$ indicates occupation of a core vertex. Each attached small piece changes its mean by at most its size times its root probability when the parent changes state. Thus
$$
    \sum_v |w_v|\le n,\qquad
    |w_v|\le 1+M_0\sum_i H(t_i)
          \le 1+M_0(\log\lambda-\log t_v).
$$
In particular $|w_v|\sqrt{\Pr(\xi_v=1)}=O(M_0\log\lambda)$ since the full marginal is at most $t_v$.

On one downward path the absolute covariance of $\xi_v,\xi_w$ is at most both $\Pr(\xi_v=1)$ and $q^{\operatorname{dist}(v,w)}$. The second bound follows by multiplying the one-edge changes of conditional probabilities, whose magnitudes are the child probabilities. Taking the geometric mean of these bounds, then summing first over $v$ for each $w$, bounds the variance on a path by
$$
           O\left(M_0(1+\lambda)\log\lambda
                           \sum_{w\text{ on path}}|w_w|\right).
$$
There are at most $n/M$ core paths. Cauchy–Schwarz therefore bounds the full variance by
$$
               O\left((n/M) M_0(1+\lambda)\log\lambda\, n\right)
                           =o(b_n^2).
$$

Replace this last random part by its expectation and the frontier counts by their conditional means. The total $L^2$ cost is $o(b_n)$, and the only remaining variation lies in the preceding deterministic interval for the large pieces. Subtracting from $\alpha$ and dividing by $b_n$ proves the claim.
