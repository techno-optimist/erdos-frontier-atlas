# Connected trees, bounded degree and the logarithmic factor

This note extends the [sharp fixed-fraction result](defect.md) to the two thresholds in [bounded.md](bounded.md). We also prove that on any compact activity interval a single finite maximum degree suffices for the unrestricted mean infimum.

Use the independent-set law with weights $\lambda^{|I|}$ and write $X=|I|$, $\mu_\lambda=EX$, $\sigma_\lambda^2=\operatorname{Var} X$, $\alpha$ for the independence number. With maximum degree at most $\Delta$, let $A_{\Delta,F}$ be the infimum of $\mu_\lambda/\alpha$ over nonempty finite forests. Let $A_{\Delta,T}$ be the lower limit of the minimum ratio over connected trees of order $n$ as $n\to\infty$. For either class $G=F,T$ let $R_{\Delta,G,c}(n)$ be the longest interval of consecutive strict log-concavity failures at ranks $j\le c\alpha$ in an $n$-vertex graph in that class.

**Proposed theorem.** For every fixed $\Delta\ge7$, $G=F,T$ and $0.882748\le c\le0.882760$, let $A_{\Delta,G}(L)=c$, $L=p/(1-p)^4$, $0<p<1$, and $\beta=\log_3(3p)$. Then
$$
             R_{\Delta,G,c}(n)\asymp_{\Delta,c}(n/\log n)^\beta .       \tag{1}
$$
The lower bound for all sufficiently large orders is in [bounded.md](bounded.md). The upper bound below permits weak log-convexity.

Sections 1 to 3 work for every fixed $\Delta\ge3$ and every compact activity interval $[l,M]\subset(0,\infty)$. Constants can depend on these bounds. We use $\eta_0=M/(1+M)$.

## 1. A uniform additive error for the connected threshold

For every finite connected tree $T$ of maximum degree at most $\Delta$, we claim
$$
               \mu_\lambda(T)-A_{\Delta,T}(\lambda)\alpha(T)
                                      \ge -C .                       \tag{2}
$$
The issue with direct joining at a leaf is that conditioning its state can change the mean by an unbounded amount. Instead we will choose the direction in which we change the odds on one side of a cut.

Root $T$ at a leaf, allowing a singleton separately. In any rooted tree let $D_v$ be the difference of conditional subtree means given $v$ occupied and vacant. If each vertex in a rooted subtree has at most one child that is not a leaf, the recursion $D_v=1-\sum_w t_w D_w$, where $t_w\le\eta_0$ are subtree occupation probabilities, gives
$$
                       |D_v|\le(1+\Delta)/(1-\eta_0)
$$
throughout that subtree. This follows by descending along the single continuing child, using $D=1$ at leaves. Joining such a subtree at its root to an exterior tree changes its expected contribution by at most this constant, by conditioning on the root state.

If all of $T$ has this property, link $q$ copies to a fresh path of $q$ vertices, by a single edge from each root to a separate path vertex. This handles the singleton too. The result has degree at most $\Delta$, mean at most $q(\mu_\lambda(T)+O(1))$ and independence number at least $q\alpha(T)$.

Otherwise choose a deepest vertex $v$ with at least two nonleaf children. It is not the original root. Each child subtree has the property just proved. Cut the edge from $v$ to its parent $u$. Let $C_0$ be the component on the side of $u$, rooted at $u$. The cavity odds at a root mean the occupation odds in the rooted component by itself. They have the form $\lambda/\prod_i(1+r_i)$ in terms of the child odds.

Set
$$
 d=\Delta-1,\qquad a=\lambda/(1+\lambda)^d,\qquad b=\lambda/(1+a).
$$
Every child has cavity odds in $[a,\lambda]$, and a nonleaf child has odds at most $b$. Thus the cavity odds $R$ of $v$ satisfy
$$
     \frac{\lambda}{(1+\lambda)^{d-2}(1+b)^2}
                  \ \le\ R\ \le\ \frac{\lambda}{(1+a)^2}.        \tag{3}
$$

Here are two replacements for the side of $v$. Each has one edge to a fresh path outside $C_0$, and gives the specified bound for every message from that path.

* Make a rooted tree with root $w$ having $d-1$ leaf children and one further child $s$. Give $s$ a single child $f$, and give $f$ exactly $d-1$ leaf children and the edge to a fresh path vertex. The odds of $f$ toward $s$ are at most $(1+\lambda)a\le\lambda/(1+\lambda)<1$ since $d\ge2$. Hence $s$ has odds greater than $\lambda/2$ toward $w$, and $w$ has odds less than $2a$ toward its parent.
* For the **higher** replacement use a root $x$ with only child $w$. Its odds toward $u$ are greater than $\lambda/(1+2a)>\lambda/(1+a)^2$.
* For the **lower** replacement use a root $y$ having $d-1$ leaf children and the child $x$ just described. Its odds toward $u$ are at most
$$
              \frac{\lambda}
              {(1+\lambda)^{d-1}(1+\lambda/(1+a)^2)}
              \le \frac{\lambda}{(1+\lambda)^{d-2}(1+b)^2}
$$
by $(1+\lambda)(1+\lambda/(1+a)^2)\ge(1+\lambda/(1+a))^2$.

To choose the replacement, let $r$ be the cavity odds at $u$ in $C_0$ and let $x_0=\mu_\lambda(C_0)-E[X(C_0)\mid u\text{ vacant}]$. When the other side of this edge has odds $R'$, the expected contribution from $C_0$ is
$$
                 \mu_\lambda(C_0)-x_0\,\frac{R'}{1+r+R'} .
$$
The fraction is exactly the occupation probability of the root on the other side. Choose the higher replacement if $x_0\ge0$ and the lower one otherwise. By (3) the mean contribution from $C_0$ cannot increase.

Take $q$ copies of this arrangement with a single common fresh path. Attach each replacement by its specified edge to the path. Also attach each former child subtree of $v$ by its root to the path, using a different path vertex for every attachment and exactly one path vertex per attachment. All degrees are at most $\Delta$, including at $f$. This uses $O_\Delta(q)$ fresh vertices and discards only the old copies of $v$. The mean of the resulting tree is at most $q(\mu_\lambda(T)+O(1))$, since the former child subtrees change by a bounded amount apiece. Leaving every fresh vertex vacant shows its independence number is at least $q(\alpha(T)-1)$. Taking the lower limit along these growing orders proves (2), since for $\alpha(T)>1$
$$
           A_{\Delta,T}(\lambda)
                      \le\frac{\mu_\lambda(T)+O(1)}{\alpha(T)-1}
$$
and $A_{\Delta,T}\le1$. The case $\alpha(T)=1$ is immediate.

## 2. Variance relative to each threshold

For one of the two thresholds $A=A_{\Delta,G}$ write
$$
                       z(U)=\mu_\lambda(U)-A\alpha(U).
$$
For every connected $U$ in the degree class, $z(U)\ge-C$ by (2), with $C=0$ for the forest threshold. We show that on members $F$ of the specified class,
$$
                 \sigma_\lambda^2(F)\le C'
                         \left(n+(z(F)+C)^{2b_0}\right)          \tag{4}
$$
for every choice of transfer exponent $b_0$ from [defect.md, §4](defect.md). This includes some $b_0<1$ throughout a compact interval and the sharp ternary exponent in the calibration range.

Here are all changes to [the variance proof](defect.md). Use the notation $z_v=z(T_v)$, $x_v=t_v D_v$, $g_v=\alpha(T_v)-\sum_w\alpha(T_w)$ and $\Phi_v=z_v-q_v x_v$ from its §3, with $q_v$ the occupation probability of the parent in the whole tree or zero at a root. Put $Z_v=z_v+C\ge0$. From $z_v=\sum_w z_w+x_v-A g_v$ and at most $\Delta$ children we get
$$
               x_v^+\le Z_v+1+\Delta C .
$$
Hence for any $q_v\in[0,1]$,
$$
 \begin{aligned}
        \Phi_v&=\sum_w z_w+(1-q_v)t_v(1-\sum_w x_w)-A g_v\\
               &\ge(1-\eta_0)\sum_w Z_w-C_1 .
 \end{aligned}
$$
With $q_v=0$ we have $\sum_w Z_w\le C_2(1+Z_v)$, giving $|x_v|\le C_3(1+Z_v)$ by the identity for $z_v$. Therefore $|D_v|\le C_4(1+\sum_w Z_w)$.

For an antichain of $J$ vertices with $|D_v|>K$, choose $K$ so large that $\Phi_v\ge 2+\Delta C$ at each. Upon removing their descendant subtrees, the remainder in the connected case is connected or empty. Conditioning on the subtrees forces at most $J$ of its vertices vacant. Removing those vertices leaves at most $1+\Delta J$ components. By (2) the resulting mean in the remainder is at least $A$ times the previous independence number of the remainder minus $J+C(1+\Delta J)$. For the forest threshold there is no component penalty since $C=0$. As in [defect.md](defect.md), subadditivity of the independence number yields
$$
                             J\le z(F)+C .
$$
Now the compression and matrix argument of §4 there applies unchanged. This proves (4).

## 3. Lipschitz continuity

For the forest threshold the minimum over trees of order at most $m$ exceeds $A_{\Delta,F}$ by $O(1/m)$. Indeed delete at most $n/(m+1)$ vertices to split an arbitrary forest into components of order at most $m$, as in [fraction.md](fraction.md). Condition on their states. At most $\Delta n/(m+1)$ other vertices are forced vacant. All remaining components have the ordinary law and size at most $m$, and the cost in independence number is $O(n/m)$. This proves the bound by taking the infimum. As in [defect.md, §5](defect.md), select a minimizer and use (4) to conclude Lipschitz continuity in log-activity.

For the connected threshold and all large $m$, there is a connected tree $U$ with
$$
          c_1 m\le |U|\le m,\qquad -C\le z(U)\le C_5             \tag{5}
$$
for fixed $c_1>0$. Choose a tree $T$ of arbitrarily large order $n$ with $z(T)\le n/m$ by the lower limit definition. Apply the same deletion and conditioning as above. For every state of the deleted vertices with positive probability, at least $n/2$ vertices remain after excluding the forced vacancies for large $m$. They form at most $C_6 n/m$ components, since deleting each vertex adds at most $\Delta$ components. Their independence numbers sum to at least $\alpha(T)-O(n/m)$. For some such state the sum of their means is at most $\mu_\lambda(T)$, by averaging. Hence the component defects for that state satisfy
$$
                   \sum_U(z(U)+C)\le C_7 n/m,\qquad z(U)+C\ge0.
$$
Components smaller than $m/(4C_6)$ contain at most $n/4$ vertices in all, so at least $n/(4m)$ components have order between $m/(4C_6)$ and $m$. One has $z(U)+C\le4C_7$. This proves (5).

For a small increment $h>0$ set $m=\lceil1/h\rceil$. Choose $U$ as in (5). Its variance at $\lambda$ is $O(|U|)$ by (4). This bound persists through the change to $\lambda e^h$ by the same bounded density comparison as in [defect.md](defect.md), so the change in mean ratio is $O(h)$. Equation (2) at the new activity gives
$$
 A_{\Delta,T}(\lambda e^h)
        \le\frac{\mu_{\lambda e^h}(U)+C}{\alpha(U)}
        \le A_{\Delta,T}(\lambda)+O(h+1/m).
$$
This proves Lipschitz continuity on each compact interval. The positive lower slopes of both functions follow from the uniform variance lower bound, as in [bounded.md](bounded.md).

## 4. Optimizing the rank cutoff

For the parameters of (1), [bounded.md](bounded.md) gives the unique $L$ in $(\lambda_0,56.5]$ for the chosen class, with $\lambda_0$ the shifted ternary activity. In an $n$-vertex graph of the class, at most $O(1)$ ranks lie above $\mu_L$ but below or equal to $c\alpha$, by (2) or the forest definition. For the remaining run use the [mean-centered argument](../curvature/runs-upper.md) to choose the middle tilt $\lambda\le L$. At $\lambda\le\lambda_0$ the uniform exponent is strictly smaller than $\beta$. Otherwise with $h=\log(L/\lambda)$,
$$
                z(F)+C\le (A(L)-A(\lambda))\alpha+C
                                 \le C'(1+nh).
$$
Use (4) with $b_0=\log_3(3p(\lambda))$ from the [ternary power comparisons](fraction.md). For $nh\le1$ this gives $\sigma_\lambda=O(\sqrt n)$. Otherwise the same optimization as in [defect.md, §6](defect.md) gives $\sigma_\lambda=O((n/\log n)^\beta)$. This proves (1).

## 5. A finite degree bound suffices for the unrestricted infimum

Let $A$ now be the unrestricted infimum, and $A_m$ the minimum over trees of order at most $m$. For any compact positive activity interval there exists a finite $\Delta_*$ such that throughout the interval
$$
                       A_{\Delta,F}=A_{\Delta,T}=A
                      \qquad(\Delta\ge\Delta_*).                 \tag{6}
$$

Indeed, choose a tree $T$ attaining $A_m$. By [defect.md, §§1–2](defect.md), $A_m-A\le C/m$, while $z(T)=(A_m-A)\alpha(T)\ge\epsilon$. Thus $|T|\ge\epsilon m/C$ and $z(T)\le C$. Root it at an arbitrary vertex $v$. The first inequality of (8) there with $q_v=0$, and the absolute gap for every child subtree, give
$$
                 C\ge z(T)\ge (1-\eta_0)\epsilon\deg_T(v)-C_0 .
$$
This bounds the degree of every vertex independently of $m$, of the chosen minimizer and of activity in the interval. Passing to growing orders proves (6) since $A\le A_{\Delta,F}\le A_{\Delta,T}$. This argument does not give a small value for $\Delta_*$, and the two thresholds may require separate treatment at a specified smaller degree bound.

All numerical inputs are those of [fraction.md](fraction.md). The new arguments here are analytic.
