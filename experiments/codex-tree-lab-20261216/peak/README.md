# Where can the first peak of a forest occur?

An independent [calculation on edges](../edge/README.md) strengthens the lower bound below to $0.4728$. We keep the first argument because it works directly with how vertices block one another.

Research draft · 16 December 2026 · [Erdős 993](https://www.erdosproblems.com/993) · S:triage:993

Let $i_k$ count independent sets of size $k$ and let $\alpha$ be the independence number. A peak is a rank $0\le k\le\alpha$ with $i_{k-1}\le i_k\ge i_{k+1}$. Use zero outside the support. Among forests of order $n$, take the smallest possible $k/\alpha$ at a peak, and then let $n$ tend to infinity. [Fang, Lu, Nevo, Yao and Zheng, §9](https://arxiv.org/pdf/2609.20961#page=16) call this endpoint $a_p$. They ask whether restricting to trees changes the answer, and how to determine the value.

**Proposed theorem.** Both limits exist and agree. With $\mu(T)$ the expected size of a uniformly random independent set, their common value is

$$
 0.4715\ \le\ a_p
 =\inf_{T\text{ finite nonempty tree}}\frac{\mu(T)}{\alpha(T)}
 <0.473308 .
$$

No finite tree attains the infimum. There is an algorithm to compute this real number to additive error $\varepsilon$ in time polynomial in $1/\varepsilon$. The degree of that polynomial is large. The numerical bracket here comes from a different, short calculation. A closed form remains open.

A useful way to picture the answer is to join many copies of a small tree to a single new vertex. The new vertex can only be chosen when all its neighbors have been left out. Its influence becomes exponentially small. This turns the **mean** for the small tree into the location of the **peak** in a large connected example.

## From peaks to means

First we prove an elementary uniform variance estimate at every activity $0<\lambda\le1$, where a set of size $j$ has probability proportional to $\lambda^j$. Root each tree and let $p_v$ be the probability of occupying $v$ in its descendant subtree. Write $\Delta_v$ for the difference of the mean sizes there with $v$ occupied and with $v$ vacant. For children $w$ of $v$,

$$
 r_v=\frac{p_v}{1-p_v}=\lambda\prod_w(1-p_w),\qquad
 \Delta_v=1-\sum_w p_w\Delta_w.
$$

Reveal the states in parent-before-child order. If the parent was selected the next state is forced. Otherwise the two possible conditional expectations differ by $\Delta_v$ and their probabilities are $p_v,1-p_v$. The descendant subtrees are independent given their parent states. By orthogonality of the increments of the conditional expectation of the total size $X$,

$$
 \operatorname{Var}(X)\le S=\sum_v p_v\Delta_v^2 .
$$

Since $p_v\sum_w p_w\le r_v\log(1/r_v)\le1/e$, the inequality $(1-y)^2\le2+2y^2$ and weighted Cauchy–Schwarz imply

$$
 S\le 2\sum_v p_v+(2/e) S\le n+(2/e)S,\qquad S<4n .
$$

Return to $\lambda=1$. The distribution with masses proportional to $i_k$ therefore puts at least $3/4$ of its probability within $4\sqrt n$ of $\mu=E X$. Some rank there has probability at least $3/(4(8\sqrt n+1))$. By unimodality every global maximizer is within $O(\sqrt n)$ of that rank, since all intervening probabilities are at least as large.

Here we use [Fang et al., Theorem 1.2 and the proof of Proposition 8.2](https://arxiv.org/pdf/2609.20961#page=16) only for sufficiently large forests. This also handles the weak local definition of peak. They give strict log-concavity on $[n/5,17\alpha/25]$ and the outer bounds

$$
 n-3k\le (k+1)i_{k+1}/i_k\le 2(\alpha-k).
$$

At integer $k$ below that interval the counts are strictly increasing, and beyond it strictly decreasing for large $n$. In the middle, strict log-concavity makes the ratios strictly decreasing. The ranges overlap, so every weak local peak is global. Since $\alpha\ge n/2$, every peak satisfies $k/\alpha=\mu/\alpha+O(n^{-1/2})$ uniformly. This step uses the cited large-order result, without needing the full all-orders unimodality theorem.

## Why trees and forests agree

Let $A$ be the infimum in the theorem. For a forest, additivity of $\mu$ and $\alpha$ makes their ratio a weighted average of the component ratios, hence at least $A$. The peak estimate gives the lower limit.

Fix any rooted nonempty tree $T$. For every sufficiently large $n$ take $m=\lfloor(n-1)/|T|\rfloor$ disjoint copies, add one center adjacent to all the roots, and attach the fewer than $|T|$ remaining vertices as leaves to the center. Write $p>0$ for the root occupancy in $T$. The center has occupation odds at most $(1-p)^m$. Given that it is vacant the mean size is $m\mu(T)+O_T(1)$. The unconditional mean differs from this by at most $n(1-p)^m$. The independence number is $m\alpha(T)+O_T(1)$. Thus this sequence of trees has all peak ratios tending to $\mu(T)/\alpha(T)$. Taking the infimum proves the matching upper limit for every order sequence.

In fact each finite example can be improved. In $T$ choose a vertex $v$ whose occupancy indicator has positive covariance with $X$. One exists since the sum of the covariances is $\operatorname{Var}(X)>0$. Root there. Then $\Delta_v>0$ because the covariance is $p(1-p)\Delta_v$. Join $m$ copies to a new center as above with no extra leaves. The difference in the two mean sizes conditional on the center is $1-mp\Delta_v<0$ for sufficiently large $m$. The mean is strictly below $m\mu(T)$, and the independence number is at least $m\alpha(T)$. This proves nonattainment.

## Numerical bracket and effective computation

- [Counting who blocks a vertex](lower.md) proves $\mu(F)\ge943\alpha(F)/2000$ for **every** forest by a local redistribution argument. [gate.py](gate.py) checks the finite rational inequalities.
- [An explicit 7,800-vertex example and a polynomial approximation scheme](compute.md) give the upper bound and an effective interpretation of the infimum.

Run from this folder with Python 3.9 or later.

~~~
python3 -IB gate.py
python3 -IB groups.py
python3 -IB replay.py
~~~

[groups.py](groups.py) checks 98,293 conditional group sums directly from the vertex sets of small trees. [replay.py](replay.py) reconstructs the upper example in two ways and compares exact with compressed enumeration up to 12 vertices. The deductions about all forests and limits require mathematical review. No formal verification or priority is claimed.
