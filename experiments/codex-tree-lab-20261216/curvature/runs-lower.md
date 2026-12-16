# A subcubic tree with a long interval of strict log-convexity at every large order

**Proposed theorem.** For every sufficiently large integer $n$ there exists an $n$-vertex tree of maximum degree three whose independence sequence has
$$
                       \Omega(n/\log\log n)
$$
consecutive strict breaks. Their distance below the independence number is also $\Theta(n/\log\log n)$. Here $i_j$ counts independent sets of size $j$ and a strict break means $i_{j-1}i_{j+1}>i_j^2$.

Together with the [forest upper bound](runs-upper.md) this gives the order of growth for the longest run, both for subcubic trees and for all forests. The constants are far apart. The argument below is self-contained.

## Outline

Use the probability law assigning an independent set of size $X$ weight $\lambda^X$. We tune $\lambda$ to a growing height $h$. Under this law a particular binary tree, after centering and rescaling, behaves almost like a fair sign. Independent copies of successively shorter trees act as the binary digits of a uniform variable. A sum of seventeen such variables smooths the two-point law enough for a density calculation. The shift and support widths are chosen so the two translated densities overlap in their polynomial tails. The resulting density has strictly positive log-curvature near zero.

There are three further issues. We must obtain this precision at **integer** ranks, join the pieces without disturbing their laws too much, and hit every sufficiently large order. We use Fourier estimates for the first and one additional path for the other two.

## 1. The terminal tree

Use $J$ to denote a new root joined to the roots of disjoint copies of its arguments. Let $v=J()$ and let $P_j$ be the path on $j$ vertices rooted at an endpoint. Define
$$
      G_0=J(J(J(v,P_3))),\qquad
      G_j=J(J(G_{j-1},P_2))\quad(j\ge 1).
$$
In $G_0$ the root is followed by vertices $b,c$ on a path. At $c$ attach a leaf and a three-vertex path $d,z,e$ in that order. Track the distinguished vertex $z$ through all the replacements. Its degree is two. The tree $G_j$ has $4j+7$ vertices. Every vertex has at most two children.

Write $u_j$ for the occupation odds of the root of $G_j$ and set $w=1+\lambda/(1+\lambda)$. In any rooted tree the odds at a root are $\lambda$ divided by the product of one plus each child root's odds. A vacant parent leaves independent child trees with their usual laws, and an occupied parent forces the child roots vacant. Thus the odds at $c$, in its descendant subtree, are
$$
 u_c=\frac{\lambda}{(1+\lambda)(1+\lambda/w)},\qquad
 u_0=\frac{\lambda(1+u_c)}{1+\lambda+u_c},
 \qquad
 u_j=\frac{w(1+u_{j-1})}{1+w(1+u_{j-1})/\lambda}.
 \tag{1}
$$
In particular the occupation probability of $c$ is at most $2/\lambda$, even with any attachments above $G_0$. If $c$ is vacant, $z$ has occupation probability at most $1/\lambda$ on the three-vertex path. Thus $\Pr(z\text{ occupied})\le 3/\lambda$ before adding any edge at $z$.

Let $m_j=3\cdot2^j-2$, so $m_0=1$ and $m_j=2(1+m_{j-1})$. Uniformly for $\lambda\ge1$,
$$
                      u_j=m_j+O(m_j^2/\lambda).                  \tag{2}
$$
Indeed $u_0=1+O(1/\lambda)$ and $u_j\le 2(1+u_{j-1})$ give $u_j=O(m_j)$. Replacing $w$ by two and dropping the denominator in (1) changes that step by $O(m_j^2/\lambda)$. The previous error is multiplied by at most two, and $\sum_{i\le j}2^{j-i}m_i^2=O(m_j^2)$.

### Maximum sizes and conditional means

For both root states in $G_j$ the largest independent set has size $A_j=2j+4$. In $G_0$, the subtree at $c$ has maximum three when $c$ is vacant and only two when it is occupied. In the maximum case $z$ must be vacant. This forces the claimed behavior in $G_0$ by considering its two higher vertices. For the induction step write $g$ for the only child of the new root. Occupying the root forces $g$ vacant, leaving $G_{j-1}$ and $P_2$ unrestricted. Leaving the root vacant and taking $g$ forces both child roots vacant, which still permits their maxima. In either case we add two to $A_{j-1}$. In particular every maximum set avoids $z$.

In either root state the mean size in $G_j$ differs from $A_j$ by $O(m_j/\lambda)$. For $G_0$ this is immediate by comparing the terms of its two fixed partition polynomials with their highest terms. In the induction step the extra path $P_2$ falls short of one by at most $1/\lambda$ in expectation, whether unrestricted or with root forced vacant. When the new root is vacant we can lose one more unit if $g$ is also vacant. Its conditional vacancy probability is at most $w(1+u_{j-1})/\lambda$. Thus the larger of the two conditional shortfalls increases by at most $O(m_j/\lambda)$ per step. Sum the geometric bounds.

## 2. Choosing the activity

Let $h$ be a large integer and put $k=\lceil\log_2 h\rceil$, $G=G_k$. We can choose
$$
        \tfrac12m_k^3\le\lambda\le 2m_k^3,\qquad
        r=u_k,\qquad \lambda=r(1+r)^2.                            \tag{3}
$$
Indeed $u_k=m_k+O(1/m_k)$ throughout this interval by (2), so $u_k(1+u_k)^2-\lambda$ has opposite signs at the endpoints. Use the intermediate value theorem. We use the same activity and terminal tree throughout the construction for height $h$, including in the shorter trees.

Define
$$
 p=\frac{r}{1+r},\qquad q=\frac{p}{1+p},\qquad
 a=2p,\qquad B=2p^2,\qquad
 C=\Delta-\frac1{1+a},\qquad L_j=C(-a)^j ,
$$
where $\Delta$ is the conditional mean size in $G$ with root occupied minus that with root vacant. Then
$$
 \lambda=\Theta(h^3),\quad 1-p=\Theta(1/h),\quad q=\tfrac12+O(1/h),
 \quad \Delta=O(h^{-2}),\quad C\longrightarrow -\tfrac13,\quad
 |L_h|=\Theta(2^h).                                                \tag{4}
$$
The estimate for $\Delta$ uses the two conditional shortfalls from §1. The last estimate holds since $p^h$ stays bounded away from zero. We keep the sign of $L_j$ when normalizing.

## 3. From a tree to a fair sign

Write $B_0=G$, $B_{j+1}=J(B_j,B_j)$, and $T_j=J(B_j,B_j,B_j)$. Here $B$ without a subscript is the number $2p^2$. By (3), every $B_j$ has root odds $r$. The center of $T_j$ is occupied with probability $q$, since its odds are $\lambda/(1+r)^3=p$. Moving out from any vacant branching vertex, each child independently has occupation probability $p$. A selected parent forces its children vacant. This rule stops at the roots of terminal copies, which are then filled conditionally. The marginal $q$ persists at every branching level and at the terminal roots, since $p(1-q)=q$.

Let $\mu_*$ be the mean size inside one terminal copy when its root is assigned probability $q$ of being occupied, using the true conditional laws given its state. Set
$$
        M_j=2^j\mu_*+(2^j-1)q,\qquad E X(T_j)=3M_j+q.
$$

Conditional on the state $i\in\{0,1\}$ of the root in $B_j$, let $N_\ell$ count occupied vertices at level $\ell\le j$, with $N_0=i$. Then
$$
              W_\ell=\frac{N_\ell-q2^\ell}{(-a)^\ell}
$$
is a martingale. The next count is conditionally binomial with $2(2^\ell-N_\ell)$ trials and probability $p$. At step $\ell\ge1$ the increment has conditional variance at most $(1-p)B^{-\ell}$. Thus
$$
        \|W_\ell-(i-q)\|_2=O(h^{-1/2})
$$
uniformly, since $B\to 2$. Separating out the conditional means in the terminal copies gives
$$
 X(B_j)-M_j=\Delta(-a)^j W_j+\sum_{\ell=0}^{j-1}(-a)^\ell W_\ell+R_j,
 \qquad E R_j^2\le |G|^2 2^j.
$$
The last inequality is conditional independence of the terminal contributions given their root states. Dividing by $L_j$, replacing all $W_\ell$ by $i-q$ and summing the geometric coefficients proves
$$
   \left\|\frac{X(B_j)-M_j}{L_j}-(i-q)\right\|_2
               =O\left(h^{-1/2}+k B^{-j/2}\right).               \tag{5}
$$
Indeed $\Delta+\sum_{\ell<j}(-a)^{\ell-j}=C+(-a)^{-j}/(1+a)$ and the sum of absolute coefficients is bounded.

For $j\ge h/2$ it follows that
$$
 Y_j=\frac{X(T_j)-3M_j-q}{L_j}
 \quad\text{can be coupled to a fair sign }S\in\{-1,1\}
 \quad\text{with}\quad
 \|Y_j-\tfrac32 S\|_2=O(h^{-1/2}).                               \tag{6}
$$
To see this, replace the three normalized branch sizes by their initial states minus $q$, using (5). For a selected center the sum is $-3q$. For a vacant center the sum is $3(1-q)$ except with probability at most $3(1-p)$. These bounded variables give an $O(h^{-1/2})$ error in the stated norm. Replacing the sign determined by the center with a fair sign costs the same order by coupling with mismatch probability $|q-1/2|$. The center's own scaled contribution tends to zero exponentially.

## 4. Adding the shorter trees and joining everything

Start with one $T_h$. Add seventeen disjoint families, each containing one copy of every
$$
                   T_{h-\ell},\qquad 5\le\ell\le\lfloor h/2\rfloor .
$$
Call each family a tower. Write $c_h=1+17(\lfloor h/2\rfloor-4)$ for the number of trees and $n_h$ for their total order. Since $T_j$ has $(12k+24)2^j-2$ vertices, we have
$$
       n_h=(12k+24)2^h\left(1+17\sum_{\ell=5}^{\lfloor h/2\rfloor}
                                     2^{-\ell}\right)-2c_h
          \ \sim\ \frac{99}{4}\,k\,2^h.                           \tag{7}
$$

For a prescribed large order $n$, use the largest $h\ge10$ such that $n_h+c_h\le n$. Add a path on $w_n=n-n_h\ge c_h$ vertices. Choose one distinguished $z$ in one terminal copy of each tree and join it to a distinct vertex of the new path. This gives a tree of order exactly $n$ and maximum degree three. From (7) and $n<n_{h+1}+c_{h+1}$,
$$
              n=\Theta(2^h\log h),\qquad
              2^h=\Theta(n/\log\log n).                           \tag{8}
$$

Use as center $m$ the mean size on the **disjoint union** of all these trees and the extra path, before adding the joining edges. On the union the pieces are independent. The path has variance $O(w_n(1+\lambda))$. Indeed reveal states in order from one endpoint using the suffix odds. Each conditional occupation probability changes by at most $\lambda/(1+\lambda)$ between the two preceding states. Covariances at distance $j$ have absolute value at most $(\lambda/(1+\lambda))^j$, so summing the geometric bounds suffices. By (4) and (8) the centered path divided by $L_h$ tends to zero in $L^2$.

The main tree gives the limit $\tfrac32 S$ by (6). For each tower, after scaling by $L_h$ we obtain the distributional limit
$$
            \tfrac32\sum_{\ell=5}^{\infty}2^{-\ell} S_\ell
             \ \sim\ \operatorname{Uniform}[-u,u],
            \qquad u=3/32 ,
$$
where the $S_\ell$ are independent fair signs. In fact $L_{h-\ell}/L_h=(-a)^{-\ell}$, signs can be reversed without changing the law, (6) has summable geometric weights, and the displayed binary expansion is uniform by its equiprobable dyadic intervals. The limits from different pieces are independent.

Adding the edges amounts to conditioning on their admissibility, an event with failure probability at most $3c_h/\lambda=o(1)$ by §1. This preserves weak convergence. Consequently the size $X$ on the joined tree satisfies
$$
           \frac{X-m}{L_h}\ \Longrightarrow\
           Z=\tfrac32 S+\sum_{i=1}^{17} U_i,                      \tag{9}
$$
where $S$ and the seventeen uniform variables on $[-u,u]$ are independent.

## 5. A density with positive log-curvature

Let $f$ denote the density of $Z$. Near the right endpoint $17u$ the sum of seventeen uniforms has density
$$
          \frac{(17u-x)^{16}}{16!(2u)^{17}},
                    \qquad 15u\le x\le17u .
$$
This follows by integrating the constant joint density over the simplex of nonnegative shortfalls summing to at most $17u-x\le 2u$, then differentiating. The left tail follows by symmetry. The shift $3/2=16u$ places us in the overlap of two such tails, giving
$$
           f(x)=\frac{(u+x)^{16}+(u-x)^{16}}{2\cdot16!(2u)^{17}}
                                     \qquad (|x|\le u).
$$
In particular
$$
                  ff''-(f')^2>0
                            \qquad (|x|\le u/64).                 \tag{10}
$$
Indeed $g(z)=(1+z)^{16}+(1-z)^{16}$ satisfies $g\ge2$, $g''\ge360$ and $|g'|\le16$ on $|z|\le1/64$. Use $(1-|z|)^{15}\ge1-15/64>3/4$ and $(1+|z|)^{15}\le e^{1/4}<7/4$.

## 6. The Fourier estimates for changing activity

Weak convergence (9) alone does not control single lattice differences. Write $\Phi_h(t)=E\exp(\mathrm i t(X-m)/L_h)$ for the joined tree. We prove, with constants independent of the chosen order $n$,
$$
 |\Phi_h(t)|\ \le\
 \begin{cases}
  1 & |t|<1,\\
  K|t|^{-17/5} & 1\le |t|\le h^{5/4},\\
  K\exp(-c|t|^{1/5}) & h^{5/4}<|t|\le\pi|L_h|.
 \end{cases}                                                     \tag{11}
$$
Only sufficiently large $h$ matters. Condition on the states of the new path under the joined law. The other trees are then independent. Each keeps its original law or is conditioned on its chosen $z$ being vacant. All estimates below are uniform over these possibilities. The path and the deterministic centering contribute only phases.

### Intermediate frequencies

Use one tower. Put $t_0=|t|\in[1,h^{5/4}]$. Choose the least $\ell_0\ge5$ with
$$
        T=t_0 a^{-\ell_0}\le t_0^{1/5}.
$$
Then $\ell_0=O(\log h)$ and $t_0^{1/5}/32\le T\le t_0^{1/5}$, since $a\le 2$. Discard all factors of the tower with $\ell<\ell_0$ when bounding the modulus.

For the remaining factors write $j=\ell-\ell_0$ and $J=\lfloor h/2\rfloor-\ell_0$. By (6) the centered factor differs from $\cos(3 T a^{-j}/2)$ by at most $K T a^{-j}/\sqrt h$, using $|e^{ix}-e^{iy}|\le|x-y|$. Either sign of the argument works. Conditioning on the vacancy of the chosen $z$ changes any characteristic function by at most $2\Pr(z\text{ occupied})\le6/\lambda$, by the mixture formula.

The error for the product is at most the sum of the errors. Replace $a^{-j}$ by $2^{-j}$, at additional cost $O(T/h)$ because $\sum_{j\ge0}(a^{-j}-2^{-j})=O(1/h)$. Extending the product to infinity costs at most $O(T2^{-J})$. Thus the modulus is bounded by
$$
 \left|\prod_{j=0}^{\infty}\cos(3T2^{-j}/2)\right|
       + O\left(T/\sqrt h+h/\lambda+T2^{-J}\right)
      =\left|\frac{\sin(3T)}{3T}\right|
       + O\left(T/\sqrt h+h/\lambda+T2^{-J}\right).
$$
The identity follows by repeated angle doubling. This is $O(t_0^{-1/5})$, since $t_0^{2/5}\le\sqrt h$. Multiply over the seventeen independent towers and average over the path states. This proves the middle bound in (11).

### Larger frequencies

Use the main $T_h$. One of its three top branches contains the chosen $z$. Condition also on the center and discard the branch containing $z$. Each untouched branch still has its original law given the center.

Set $v=t/L_h$ and $j_*=\lceil10\log_2 h\rceil$. For $j\ge j_*$ put
$$
           F_{j,i}(v)=E[\exp(\mathrm i v X(B_j))\mid
                               \text{root state }i].
$$
Whenever $1/2\le|v L_j|\le2$, (5) gives $|F_{j,0}-F_{j,1}|\ge c_0>0$. Indeed the common phase $e^{\mathrm i v M_j}$ cancels and the two unit phases are separated by at least $2\sin(1/4)$, up to an error tending uniformly to zero since $B\ge3/2$ eventually. Therefore
$$
       |(1-p)F_{j,0}+pF_{j,1}|^2
          \le 1-p(1-p)|F_{j,0}-F_{j,1}|^2 \le 1-c_1/h .          \tag{12}
$$

Suppose first $|v L_{j_*+1}|\le1$. Choose $j_*+1\le j\le h-1$ with $1\le |v L_j|\le a$. Such a $j$ exists since $|v L_{h-1}|=|t|/a>1$. Then both $j$ and $j-1$ satisfy the range in (12). In a copy of $B_{j+1}$ with its root vacant the two children use the mixture at $j$. With its root occupied, both children are vacant, so its four grandchildren use the mixture at $j-1$. In both cases the modulus is at most $\exp(-c_2/h)$.

There are $2^{h-j-1}\ge |t|/4$ disjoint copies of $B_{j+1}$ in an untouched branch. Given their root states and everything above them, they are independent. Multiplication and averaging give at most $\exp(-c_3|t|/h)$, which suffices since $|t|\ge h^{5/4}$.

Finally suppose $|v L_{j_*+1}|>1$, so $|v|\ge c_4 h^{-10}$ and $|v|\le\pi$. In each of the $2^h$ terminal copies in an untouched branch use the two-vertex path in the last step of $G_k$. Condition on everything outside these paths. They are independent, and each contributes a Bernoulli count with success probability either $\lambda/(1+\lambda)$ or $2\lambda/(1+2\lambda)$, according as its root is forced vacant or unrestricted. A Bernoulli variable of parameter $\rho$ has squared characteristic modulus $1-2\rho(1-\rho)(1-\cos v)$. Hence on this frequency range the product has modulus at most
$$
              \exp(-c_5 2^h v^2/\lambda)
                      \le\exp(-c_6 2^h h^{-23}) .
$$
This implies the last bound in (11) because $|t|\le \pi|L_h|=O(2^h)$. The estimates survive averaging under all the stated conditionings.

## 7. Back to consecutive integer ranks

Put $P_j=|L_h|\Pr(X=j)$ and $y_j=(j-m)/L_h$. Inversion on the lattice gives
$$
     P_j=\frac1{2\pi}\int_{-\pi|L_h|}^{\pi|L_h|}
                 e^{-\mathrm i t y_j}\Phi_h(t)\,dt .
$$
By (9) and (11), the integrands without the unit phase converge in $L^1$ with weights $1,|t|,t^2$, extending by zero outside the integration range. Here $17/5>3$ is important. The same reasoning applies with factors $L_h(e^{-\mathrm i t/L_h}-1)$, $L_h(1-e^{\mathrm i t/L_h})$ or $2L_h^2(\cos(t/L_h)-1)$, bounded respectively by $|t|,|t|,t^2$ and tending to $-\mathrm i t,-\mathrm i t,-t^2$. Thus uniformly over all integers $j$, $P_j$ is approximated by $f(y_j)$, its two first differences times $L_h$ by $f'(y_j)$, and its centered second difference times $L_h^2$ by $f''(y_j)$, all with error $o(1)$. These statements follow by taking the absolute integral errors before the unit phase. The limiting transform and its weighted versions are integrable, so ordinary Fourier inversion and differentiation apply.

The product difference is the value times the second difference minus the product of the two first differences. Therefore
$$
       L_h^2(P_{j-1}P_{j+1}-P_j^2)
                  = (ff''-(f')^2)(y_j)+o(1)
$$
uniformly. By (10), all $j$ with $|y_j|\le u/64$ give strict positivity for large $h$. The common tilt and normalization factors cancel in the coefficient inequality. There are at least $2(u/64)|L_h|-1$ consecutive such integers, proving the lower bound by (4) and (8).

For a concrete asymptotic constant, let $R_3(n)$ be the maximum run over subcubic trees of order $n$. Since $m_k\ge3h-2$, (2) gives $\liminf p^h\ge e^{-1/3}$. Then (7), the maximal choice of $h$ and $\log\log n\sim k\log 2$ give
$$
       \liminf_{n\to\infty}\frac{R_3(n)\log\log n}{n}
                    \ge \frac{e^{-1/3}\log 2}{50688}.
$$
[Three changes](constant.md) improve the lower constant to $(\log 26)/240$. The smaller constant here records the choices made in this proof. No effective first order is supplied.

## 8. Where the interval lies

For a rooted tree define its gain as the independence number minus the maximum size avoiding the root. This is one when all child gains vanish, and zero otherwise, by conditioning on the root. The independence number is the sum of the child independence numbers plus the gain. The terminal tree $G$ has gain zero, so the gains above it alternate, starting with one. Uniformly for $j\ge h/2$,
$$
 \begin{aligned}
  \alpha(T_j)&=3\cdot2^j(A_k+2/3)+O(1),\\
  E X(T_j)&=3\cdot2^j(A_k+1/2+O(1/h))+O(1).
 \end{aligned}
$$
The first identity sums $2^{-\ell}$ over positive odd $\ell$ and allows a bounded error at the center. For the second use $3M_j+q$ and $\mu_*=A_k+O(h^{-2})$.

For the extra path of order $w_n$ the shortfall of its mean from $\alpha_P=\lceil w_n/2\rceil$ is $o(2^h)$. Indeed the count at size $j$ is $\binom{w_n+1-j}{j}$ by removing the mandatory single spaces between selected vertices. At $j=\alpha_P-d$ this is at most $(w_n+1)^{2d+1}/(2d)!$ by taking the complementary lower argument, $2d$ or $2d+1$. Hence under the path law, with $D=\alpha_P-X$,
$$
 E e^D \le (w_n+1)\exp((w_n+1)\sqrt{e/\lambda}) .
$$
We used the partition function lower bound $\lambda^{\alpha_P}$. Taking logarithms and applying Jensen's inequality gives the claim by (4) and (8).

A maximum set in each component tree avoids its chosen $z$, by the local argument at $c$ in §1. Thus the independence number of the joined tree equals the sum over the disjoint pieces, including the path. Since $m$ was the mean before joining, the last calculations give
$$
             \alpha-m=(33/32+o(1))\,2^h.
$$
As $|L_h|\le 2^h$ for large $h$, all the ranks in (10) have distance between $2^h$ and $2^{h+1}$ below $\alpha$ for large $h$. This proves the location assertion.

## Dependencies and replay

The argument uses the root recursion, elementary conditional variance bounds, weak convergence, Fourier inversion and dominated convergence. It does not assume a fixed-activity local limit theorem, the upper bound on run length, or any previously computed curvature sign. The branching approach was motivated by the [Evidence Press candidate on log-concavity](https://evidencepress.org/releases/tree-log-concavity-linear-gap/).

Run the standalone exact checks in [runs-lower.py](runs-lower.py) with Python 3.9 or later.

~~~
python3 -IB runs-lower.py
~~~

The replay enumerates independent sets in $G_0$ through $G_3$, checks 29 activity brackets and 102 conditional transition rows, and reconstructs the first 119 order thresholds. It checks 8,192 binary grid points, recomputes the local density polynomial by inclusion-exclusion, and certifies its log-curvature directly. Using $e$ instead of $z$ would meet every terminal maximum. Dropping one uniform gives zero density at the center. Both changes are checked as controls. The asymptotic inequalities and passage to the lattice require mathematical review.
