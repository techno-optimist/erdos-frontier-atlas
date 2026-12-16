# The exponent for runs below a fixed fraction of the maximum rank

In a forest let $\alpha$ be the maximum independent-set size and $i_j$ the count of independent sets of size $j$. At activity $\lambda>0$ draw a set with probability proportional to $\lambda^j$ and write $\mu_\lambda$ for the mean size. Define
$$
      A(\lambda)=\inf_{F\ne\varnothing}
                             \frac{\mu_\lambda(F)}{\alpha(F)}
$$
over finite forests. The infimum is unchanged if taken over trees, by additivity. It is a continuous strictly increasing function from $(0,\infty)$ onto $(0,1)$, as proved below.

Fix a fraction $c$. Let $R_c(n)$ be the longest interval of consecutive ranks $1\le j\le c\alpha$ satisfying $i_{j-1}i_{j+1}>i_j^2$ in some $n$-vertex forest. Define $R_c^{\rm tree}(n)$ by requiring a tree.

**Proposed theorem.** For every fixed
$$
                         0.882748\le c\le0.882760 ,
$$
let $L$ be the unique solution of $A(L)=c$, let $p/(1-p)^4=L$ with $0<p<1$, and set $\beta=\log_3(3p)$. Then for all sufficiently large orders
$$
           (n/\log n)^\beta\ \ll_c\ R_c^{\rm tree}(n)
                    \ \le\ R_c(n)\ \ll_c\ n^\beta .               \tag{1}
$$
In particular both exponents, defined by the limit of log run length divided by $\log n$, exist and are exactly $\beta$. For example, at $c=0.88275$ we have
$$
                         0.63368<\beta<0.63549 .
$$

The same numerical enclosure holds throughout the displayed fraction interval. The value of $\beta$ is implicit. The bounds in this note leave a power of a logarithm between them. The [next argument](defect.md) closes this gap. The lower construction here has unbounded degree. See the [mean-cutoff result](powers.md) for related bounded-degree examples with an explicit activity, and the [global result](../curvature/runs.md) when no fraction cutoff is imposed.

## 1. Approximating the infimum

Let $A_m(\lambda)$ be the minimum over trees of order at most $m$. Suppose on an activity interval containing $[\lambda/e,\lambda]$ we have the uniform bound $\operatorname{Var} X(H)\le K |H|^{2b}$ for every nonempty tree $H$, for some $1/2<b<1$. Then
$$
                      0\le A_m(\lambda)-A(\lambda)
                                       \le C m^{b-1}.             \tag{2}
$$
The constant depends only on $K,b$ and an upper bound for $\lambda$.

Here is a variant of the [small-tree approximation for peaks](../peak/compute.md). Delete $k\le n/(m+1)$ vertices from an arbitrary $n$-vertex forest $F$ so the remaining forest $E$ has components of order at most $m$. One may work upwards from the leaves, deleting the root of any first subtree that exceeds $m$ and setting aside all its remaining vertices. Each such operation accounts for at least $m+1$ previously uncharged vertices.

For $P_G(t)=\log\sum_{I\text{ independent in }G}e^{t|I|}$ we have
$$
 P_E(t)\le P_F(t)\le P_E(t)+k\log(1+e^t),\qquad
 P_E''(t)\le K n m^{2b-1}
$$
in the stated log-activity interval. The first comparison follows by summing possible extensions on the deleted vertices. The second follows by adding component variances. With $t=\log\lambda$ and $\tau=m^{-b}$, convexity gives
$$
 \begin{aligned}
       \mu_\lambda(F)&\ge\frac{P_F(t)-P_F(t-\tau)}{\tau}\\
              &\ge\mu_\lambda(E)-\tfrac12 K n m^{2b-1}\tau
                                        - k\log(1+\lambda)/\tau .
 \end{aligned}
$$
Since $\mu_\lambda(E)\ge A_m(\lambda)(\alpha(F)-k)$ and $\alpha(F)\ge n/2$, taking the infimum gives (2).

The [general run proof, §3](../curvature/runs-upper.md) supplies such a power $b<1$ on every compact positive activity interval. Thus $A$ is a locally uniform limit of continuous functions. It is strictly increasing with a positive lower slope in $\log\lambda$ on each such interval. Indeed the derivative of $\mu_\lambda/\alpha$ in $\log\lambda$ is $\operatorname{Var}X/\alpha$, bounded below uniformly by the [bipartition estimate](martingale.md). Integrate before taking the infimum. The singleton gives $A(\lambda)\to0$ as $\lambda\downarrow0$, and the [entropy estimate](../curvature/runs-upper.md) gives $A(\lambda)\to1$ as $\lambda\to\infty$.

## 2. Trapping the inverse activity

Denote the [shifted ternary calibration](../curvature/shift.md) by $\lambda_0=55.50118236\ldots$. At this activity its attached tree $R$ satisfies
$$
               A(\lambda_0)\le \mu_{\lambda_0}(R)/\alpha(R)
                                      <0.882748.
$$
Indeed the larger ratio $(M+1-x)/\alpha_R$ there is already below this threshold, with $x<1$.

At the other end, the [periodic lower certificate](period.md) with a fresh table gives
$$
                           A(56.5)\ge0.882760 .                    \tag{3}
$$
The [exact checker](fraction.py) supplies the four rows at activity $113/2$ and tests concavity, ordering and the root signs at all knots. It then replays the [chord inequalities](annuli.md) for both gains and all 33 parent knots, with periods $\log(1+q)$ and $\log(1+\lambda)$ for $q=\lambda/(1+\lambda)$. There are 1,945 accepted intervals and maximum depth 16. The periodic argument uses only the root recursions at the specified activity. The activity and goal are inputs to this new verification.

Thus $\lambda_0<L\le56.5$ for the stated values of $c$. In that range $p(\lambda,3)\in[0.66869,0.67001]$. On fourteen parameter subintervals [fraction.py](fraction.py) also applies the [ternary power comparison](powers.md), checking the cubic inequalities over this full range. The result at reference activity $L$ gives a uniform bound $K n^{2\beta}$ on variance at all activities up to $L$. The checker uses rational logarithm intervals to enclose $1-\log(1/p)/\log3=\beta$.

Now $c\alpha=A(L)\alpha\le\mu_L$ in **every** forest. The [mean-centered run bound](../curvature/runs-upper.md) proves the upper half of (1). At reference activity $56.5$ we also get a uniform variance bound with exponent $2b$ for $b=0.636$. We will use this in (2).

## 3. A ternary core that can vary with the activity

The lower bound requires a strict break mechanism at activities approaching $L$ from below. The [interval sign proof](arc.md) supplies positive log-curvature at $y=-73/500$ for the limiting ternary law at $L$. The [bracketing construction](degree.md) lets us realize that law while varying the activity. Here are details of the limiting argument.

Take activities $\lambda_n\to L$ in $[\lambda_0,56.5]$ and odd heights $h=h_n\to\infty$. At each activity use $d=3$, $a_n=3p_n$, $p_n=p(\lambda_n,3)$, $q_n=p_n/(1+p_n)$, and $c_n^*=1/(1+a_n)$. Construct $T_h^-$ as in [degree.md](degree.md). Join four copies at a fresh central vertex to form the core $H_n$. Its order lies between two positive constant multiples of $3^h$. Write $Y_\infty(\lambda_n)$ for the positive limit of the normalized mean differences in that construction. The signed scale
$$
          B_n=-c_n^* Y_\infty(\lambda_n)(-a_n)^h
$$
is positive and comparable to $a_n^h$.

All the convergence estimates needed from that construction are uniform here. The starting paths have bounded orders since their odds converge increasingly to the one-child fixed point, strictly above the target, uniformly on compact activity intervals by continuity and a finite subcover. The normalized mean differences have a uniform lower margin and a uniform upper bound. The proof of their convergence uses a difference recurrence with coefficient $1/a_n$ and input $O(p_n^j)$ at height $j$. Both $1/a_n$ and $p_n$ are bounded strictly below one, so the convergence to the corresponding $Y_\infty(\lambda_n)$ is uniform. No continuity of the choices of starting paths or of the later child lists is needed.

In a branch the scaled centered count converges to $W_i-(p-q)$ conditional on the initial root state $i$, where $W_i$ is the [conditional martingale limit](../curvature/limit.md) with the terminal parameter $p=p(L,3)$, and $q=p/(1+p)$. Here the centering is by the **unconditional** mean of that branch. In detail the expansion into conditional expectation increments from [degree.md, §6](degree.md) gives root term tending to $i-p$ and the successive level terms tending to the increments of $W_i$. Conditioning on $i$ preserves the same tail estimate up to a constant since both root states have probabilities bounded below. That estimate is uniform because $3p_n^2$ stays above one by a fixed margin. This gives convergence of first and second moments as well as weak convergence.

The center probability tends to $q$ by convergence of the odds of $T_h^-$ to $p/(1-p)$. Its own size is bounded. Conditional on its state the branches are independent. Thus with centering
$$
              m_n=4 E X(T_h^-)-4(p_n-q_n)B_n
$$
the normalized count $(X(H_n)-m_n)/B_n$ converges to the [ternary sum $S$](../curvature/limit.md) with convergence of the first two moments. This law has mean zero because $q=p(1-q)$, and positive finite variance.

## 4. Making the rank fraction fit

For each sufficiently large $n$ take
$$
          \lambda_n=L\exp(-1/\log n),\qquad
          m=\lceil(\log n)^3\rceil .
$$
By the positive lower slope in §1 and (2) with $b=0.636$, there is a tree $F_n$ of order at most $m$ with
$$
         \mu_{\lambda_n}(F_n)\le
                   \left(c-\frac{\epsilon}{\log n}\right)\alpha(F_n)
$$
for some fixed $\epsilon>0$. Here $m^{b-1}=o(1/\log n)$. Take the largest odd $h$ with $K 3^h\le\delta n/\log n$, where $K$ is a uniform upper bound on $|H_n|/3^h$ and $0<\delta<\epsilon/6$ is fixed. Then $|H_n|\le\delta n/\log n$ and
$$
                      B_n\asymp(n/\log n)^\beta.
$$
In fact $3^h\asymp n/\log n$ and $\log_3 a_n=\beta+O(1/\log n)$ by the smooth inverse in the equation for $p_n$.

Add as many copies of $F_n$ as possible alongside $H_n$, reserving one vertex for a hub. Take fewer than $m$ singletons for the residue. Join the hub by one edge to each piece. In each copy of $F_n$ the edge meets a leaf, or its only vertex if a singleton. This yields a tree of order exactly $n$. Given the hub vacant, all pieces are independent under their original laws. The hub has occupation probability at most $O(\exp(-c_1 n/m))$. Indeed in each $F_n$ the root odds at the chosen leaf are at least $\lambda_n/(1+\lambda_n)$ by the root recursion, and there are $\Omega(n/m)$ copies. The odds at the hub therefore have this exponential bound.

Write $b_n$ for the number of copies, and $Y$ for the total count on them and the extra singletons under the product law. Its variance is $O(nm)$ even using the trivial bound by the square of each order. This is $o(B_n^2)$ because $\beta>1/2$. The rare hub event changes neither the weak limit nor the first two moments at that scale, since every count is bounded by $n$. With $m_n$ from §3 and $z_n=m_n+E Y$, the total count on the joined tree satisfies
$$
             (X-z_n)/B_n\ \Longrightarrow\ S
$$
with convergence of the first two moments.

The [profile theorem](profiles.md) therefore gives the lattice approximation through order two at this scale. Explicitly $\sigma/B_n\to\sqrt{\operatorname{Var} S}>0$ and $(\mu_{\lambda_n}-z_n)/B_n\to0$, so its standardized formula converts to this centering and scale by a linear change of variable on each compact window. The [positive sign](arc.md) supplies a closed interval of positive length around $-73/500$ where the determinant is strictly positive. All corresponding ranks are strict breaks for large $n$. Their count is $\Omega(B_n)$.

Finally $\alpha\ge b_n\alpha(F_n)$ by leaving the hub vacant, and $b_n\alpha(F_n)\ge n/3$ for large $n$ by bipartiteness and the orders used. Uniformly over the block its ranks satisfy
$$
 \begin{aligned}
 j&\le b_n\mu_{\lambda_n}(F_n)+|H_n|+m+O(B_n)\\
  &\le c b_n\alpha(F_n)
       -\frac{\epsilon n}{3\log n}
       +\frac{\delta n}{\log n}+o(n/\log n)
       < c\alpha .
 \end{aligned}
$$
Here the core centering differs from the sum of branch means by $O(B_n)$ and $\beta<1$. This finishes (1).

## Replay and dependency order

From this directory run with Python 3.9 or later.

~~~
python3 -IB fraction.py
python3 -IB arc.py
python3 -IB degree.py
python3 -IB ../curvature/shift.py
~~~

[fraction.py](fraction.py) reuses [annuli.py](annuli.py), [powers.py](powers.py) and [cubic.py](cubic.py). The [parameter derivative proof](arc.md) extends the [initial calibration](../curvature/shift.md). The other dependencies are the [variance estimates](powers.md), the [degree construction](degree.md), and the [local limit for general profiles](profiles.md). These are mathematical arguments to review independently of the exact finite computations.
