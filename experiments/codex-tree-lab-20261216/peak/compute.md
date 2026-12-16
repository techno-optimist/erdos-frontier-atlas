# From 7,800 vertices to a computable endpoint

Use the uniform distribution throughout except where a tilt parameter is displayed. We work with the [mean characterization](README.md) of the endpoint $a_p$.

## An explicit upper bound

Start with a singleton. For each of

$$
             2,\quad 1,\quad 3,\quad 9,\quad 6,\quad 11
$$

in that order, form a **new** tree by joining a fresh root to the roots of that many copies of the current tree. The final order is 7,800.

Keep the root occupation odds $r$, the difference $\Delta$ of mean sizes given root present versus vacant, the overall mean $\mu$, the independence number $\alpha$, and the gain $b=\alpha(T)-\alpha(T-\mathrm{root})\in\{0,1\}$. Start from $(1,1,1/2,1,1)$. For a step with $t$ copies, pass to

$$
 R=(1+r)^{-t},\qquad D=1-t\Delta\frac{r}{1+r},\qquad
 t\mu+D\frac{R}{1+R},\qquad t\alpha+1-b,\qquad 1-b .
$$

These follow by conditioning on the new root. In particular choosing it changes the largest size from $t\alpha$ to $1+t(\alpha-b)$, so the gain from allowing it is $\max(0,1-tb)=1-b$.

The result has $\alpha=5413$ and

$$
        0.47330776383246<\mu/\alpha<0.47330776383247.
$$

[replay.py](replay.py) also calculates this using counts and total sizes with the two possible root states. These are integers throughout. No asymptotic assumption is needed to verify the finite example.

## Approximating by small trees

For an integer $m\ge1$ let $A_m$ be the minimum mean-to-independence ratio over trees with at most $m$ vertices. We claim

$$
              0\le A_m-a_p\le \frac{8}{\sqrt{m+1}}.
$$

In any nonempty forest $F$ of order $n$ one may delete $k\le n/(m+1)$ vertices to leave a forest $E$ of component sizes at most $m$. Work up from the leaves. Whenever a current rooted subtree contains more than $m$ vertices, mark its root for deletion and put the whole current subtree aside. Each mark costs at least $m+1$ distinct vertices and leaves only small components below it. The vertices of $E$ include these components.

Write

$$
 P_H(t)=\log\sum_{I\text{ independent in }H}\exp(t|I|).
$$

For $t\le0$ we have $P_E(t)\le P_F(t)\le P_E(t)+k\log 2$ because every independent set in $E$ has at most $2^k$ extensions, each at most as heavy. The first derivative is the tilted mean and the second is the tilted variance. Thus $P_F$ is convex and $P_E''(t)\le4n$ by the [uniform variance bound](README.md) with $\lambda=e^t$. For $\tau>0$,

$$
 \mu(F)\ge\frac{P_F(0)-P_F(-\tau)}{\tau}
 \ge\mu(E)-2n\tau-\frac{k\log 2}{\tau}.
$$

Now $\mu(E)\ge A_m\alpha(E)\ge A_m(\alpha(F)-k)$ by additivity. Take $\tau=1/\sqrt{m+1}$, divide by $\alpha(F)\ge n/2$ and use $A_m\le1$. The error is at most $2(2+\log 2)/\sqrt{m+1}+2/(m+1)$. Taking the infimum proves the claim.

## Avoiding exhaustive enumeration

Construct rooted trees by adding an edge between the roots of two smaller rooted trees, retaining the first root. Write this join as $T\circ U$. Removing one branch at a time shows that every rooted tree has such a binary expression. Keep the following exact data for a tree.

- Its size $n$, independence number $\alpha$ and gain $b$.
- Counts $z_0,z_1$ of independent sets with the root vacant and occupied, and sums $w_0,w_1$ of their sizes in the respective classes.

For the join, write primes for the new values. Then

$$
\begin{aligned}
 b'&=b_T(1-b_U), &\alpha'&=\alpha_T-b_T+\alpha_U+b',\\
 z_0'&=z_{0,T}(z_{0,U}+z_{1,U}),&
 z_1'&=z_{1,T}z_{0,U}.
\end{aligned}
$$

The formulas for $w'$ follow by the product rule, replacing one $z$ factor at a time with its matching $w$ and summing. The gain formula holds because if the first root cannot increase the maximum size, imposing a new constraint when it is selected cannot create any gain. Otherwise the increase of one is available precisely if the second root can be left vacant at no cost.

Process sizes $1,\dots,m$ in order. Start with the singleton, then generate all joins from previously kept trees for each new size. Keep one actual tree per key

$$
 (n,\alpha,b,\lfloor m^2 z_1/z_0\rfloor,
  \lfloor m^2 w_0/z_0\rfloor,\lfloor m^2 w_1/z_1\rfloor).
$$

Let $B_m$ be the smallest ratio over all kept trees. We claim $A_m\le B_m\le A_m+2/m$.

Indeed consider an expression for an optimal tree of size $n\le m$. Replace subexpressions by representatives from the bottom up. All exterior edges incident to a subexpression meet its root. Replacing a tree by one with the same key preserves the global independence number. For any exterior choice, either the root must be vacant or it is unrestricted, so the optimum inside is respectively $\alpha-b$ or $\alpha$.

The occupation odds at the subexpression’s root in the whole tree are $\rho z_1/z_0$, where $\rho\in[0,1]$ is the fraction of exterior independent sets leaving every exterior neighbor of the root vacant. For fixed exterior, the occupancy probability $\rho r/(1+\rho r)$ changes by at most the change of $r=z_1/z_0$, hence at most $1/m^2$. Given either root state, the exterior mean stays fixed and the interior mean changes by at most $1/m^2$. Since the two conditional total means differ by at most $n$, the whole mean changes by at most $(n+1)/m^2$ per replacement. The $n-1$ binary operations therefore cost at most $(n-1)(n+1)/m^2$ in the mean, and at most $2/m$ after division by $\alpha\ge n/2$. The final representative is among those tested. The other inequality follows because every representative is an actual tree.

There are $O(m^{10})$ keys. Indeed $r\le1$ by deleting an occupied root and both conditional means are at most $m$. A direct implementation thus tests $O(m^{20})$ pairs, with counts and size sums of $O(m+\log m)$ bits. It suffices to use $m=\lceil(10/\varepsilon)^2\rceil$ for $0<\varepsilon\le1$ to ensure $a_p\le B_m\le a_p+\varepsilon$. This is a theoretical polynomial bound in $1/\varepsilon$. For a short numerical interval the [local inequalities](lower.md) are much faster.
