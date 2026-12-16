# The high-activity sequence under a degree cap

Give independent sets of size $k$ weight $\lambda^k$ and minimize the mean size $\mu_\lambda$ divided by the independence number. Use the [vacancy notation](slots.md). For a maximum degree $\Delta\ge3$ let $G_t$ be the breadth-first tree of order $t$, $S_t$ its number of nonempty subtrees, and $D(G_t)$ its subdivision. We allow $\Delta=\infty$, giving stars before subdivision. All constants and asymptotic estimates below are uniform in $\Delta$.

## Results

**No order bound.** Over all nonempty finite forests subject to the degree cap,
$$
 \inf_F\frac{\mu_\lambda(F)}{\alpha(F)}
 =1-\frac{\log\gamma_\Delta}{\log\lambda}
       +O\left(\frac{\log\log\lambda}{(\log\lambda)^2}\right)
                    \qquad (\lambda\to\infty).
$$
Here $\gamma_\Delta=\lim S_t^{1/t}$, computed below, and $\gamma_\infty=2$. The same holds over trees. This estimate makes no claim that an infimum is attained.

**Order at most $2m-1$ or $2m$.** There is an absolute $K$ such that throughout
$$
                         \lambda\ge K m\sqrt{S_m}                    \tag{1}
$$
every minimizing tree is $D(G_t)$ for some $t\le m$. For large $m$ the optimal indices increase through successive integers as activity increases in this range. Only neighboring indices tie, each at a single activity. For all sufficiently large $t$ the adjacent switch from $t-1$ to $t$ has location
$$
     \Lambda_t=\frac{S_t}{(t-1) S_t/S_{t-1}-t}+O(t^3).                \tag{2}
$$
More precisely $\Lambda_t$ is the unique tie of those two candidates above $K t\sqrt{S_t}$. Every such switch lying in (1) occurs for the order bound $2m-1$ or $2m$ when $t\le m$. This includes all
$$
                  m/2+4\log_2 m+C\le t\le m                         \tag{3}
$$
for an absolute $C$. In particular the final switch is always from $D(G_{m-1})$ to $D(G_m)$ for large $m$, and its location is of order $S_m/m$. The same minimizers work for forests in (1) for large $m$, since two optimal components do not fit. At degree two the [path transitions](path_mean.md) have a different scale.

## 1. Subtree growth

We first show that there are absolute positive constants bounding $S_t/\gamma_\Delta^t$ above and below, with $\sqrt2\le\gamma_\Delta\le2$. The upper limit on $\gamma_\Delta$ follows from $S_t\le 2^t$. For $\Delta=\infty$ use $S_t=2^{t-1}+t-1$. For a finite cap write $b=\Delta-1\ge2$. At a vertex let $h$ be the number of connected vertex sets in its descendant tree containing that vertex. The recursion is $h=\prod_{\rm children}(1+h_{\rm child})$.

For the full $b$-ary tree of height $l$, set $a_l=1+h$ at the root. Its order is $u_l=(b^{l+1}-1)/(b-1)$, and
$$
 a_0=2,\qquad a_{l+1}=1+a_l^b,\qquad
 L_b=\log 2+\sum_{j\ge1} b^{-j}\log(1+a_{j-1}^{-b}),
 \qquad g=\log\gamma_\Delta=(1-1/b)L_b .
$$
In particular $g\ge(\log 2)/2$. From $a_j\ge2^{b^j}$ we obtain
$$
 0\le (u_l+1/(b-1))g-\log a_l
       =\sum_{j>l} b^{l-j}\log(1+a_{j-1}^{-b})
       \le 2^{-b^{l+1}}/(b-1).                                    \tag{4}
$$

For a vertex below the top root of $G_t$ let $n$ be its descendant-tree order, including itself. Uniformly,
$$
                         \log(1+h)=(n+1/(b-1))g+O(1).               \tag{5}
$$
Here are details to keep the error independent of height and $b$. A branch is filled level by level, from one side. If it is not full and has height $l\ge2$, it has $b$ child branches. All but at most one are full, of height $l-1$ or $l-2$. The possible exception is itself filled in the same way, of height $l-1$. At a full-degree vertex the main term in (5) is the sum of the children's main terms, since $b/(b-1)=1+1/(b-1)$. Thus the full children contribute combined error at most $2\cdot 2^{-b^{l-1}}$ by (4). Replacing $\log h$ by $\log(1+h)$ costs at most $1/h\le 2^{-b^{l-1}}$ by the filled levels through $l-1$. Summing these bounds down the one exceptional chain costs an absolute constant. At height one, with $k\le b$ children, $h=2^k$ and $L_b=\log 2+O(2^{-b}/b)$ by (4), so the error is bounded there as well.

The top root, of capacity $b+1$, has the same full-child description at height at least two. Summing (4) and at most one instance of (5) gives
$$
                 \log h_{\rm top}=(t+2/(b-1))g+O(1)=tg+O(1).
$$
At height zero or one the last equality follows directly as above. Finally $S_t/h_{\rm top}=1+o(1)$ uniformly. For height one this follows from the star count. At height $l\ge2$ each root child has $1+h\ge 2^{b^{l-2}}$, by choosing a subset of the bottom level of a full height-$(l-2)$ branch while keeping its preceding levels. The top product is at least $2^{b^{l-1}}$ times the largest child $h$. All subtrees missing the root together number at most $t$ times that largest $h$, by summing $h$ over their top vertices. Since $t\le 1+3b^l\le1+3(b^{l-1})^2$, the claim follows. This proves the uniform growth estimate and justifies the formula for $\gamma_\Delta$.

## 2. Unrestricted orders

For a forest with $a=\alpha(F)$ write
$$
 Q_F(x)=\sum_{j=0}^a c_j x^j,\qquad c_j=i_{a-j}/i_a,\qquad
 D_F(x)=\frac{xQ_F'(x)}{Q_F(x)}.
$$
Here $D_F(1/\lambda)=a-\mu_\lambda$ is the expected number of vacancies. Since $|V(F)|\le2a$, the [several-vacancy bound](slots.md) with $m=a$ gives
$$
 Q_F(x)\le S_a(1+8x)^a\le C_0\gamma_\Delta^a(1+8x)^a\qquad(x>0).
$$
Apply this to $k$ disjoint copies. The left side becomes $Q_F^k$, so taking $k$th roots and passing to the limit removes $C_0$. For $\Delta=\infty$ one can directly use $S_a\le 2^a$.

The derivative of $\log Q_F(x)$ in $\log x$ is $D_F(x)$ and its second derivative is the vacancy variance. For $L=\log\lambda$ large, the secant from $1/\lambda$ to $1/L$ therefore gives
$$
             \frac{D_F(1/\lambda)}a
       \le\frac{\log\gamma_\Delta+\log(1+8/L)}{L-\log L}.
$$
Conversely take $t=\lceil(L+\log L)/\log\gamma_\Delta\rceil$. For $D(G_t)$ the first two coefficients are $1,S_t$, with $S_t/\lambda\gg L$. Higher vacancies only raise the mean vacancy count above $(S_t/\lambda)/(1+S_t/\lambda)$. Dividing by $t$ gives the matching leading term. A forest's normalized mean is the weighted average of its components' normalized means, proving the assertion for trees as well.

## 3. Why only greedy subdivisions survive

Assume (1). In a forest on at most $2m$ vertices, for $k=0,1,2$ the tail satisfies
$$
    \sum_{j\ge2} j^k c_j\lambda^{-j}\ll m^2 S_m/\lambda^2 .           \tag{6}
$$
Indeed $c_j\le \binom aj 8^j S_m$, $a\le2m$ and $16m/\lambda$ is bounded. Similarly one can replace $m$ by $t$ in (6) for any component with $t\le m$ slots, since its order is at most $2t$.

Take $K$ sufficiently large so that $\sum_{j\ge2}(j-1)c_j\lambda^{-j}<1$ throughout. Thus $D_F(1/\lambda)<1$. In this regime increasing any positive-degree coefficients of $Q_F$ can only increase $D_F$, strictly if at least one increases. Indeed each added term has vacancy number at least one.

Delete the edges allowed in [the slot construction](slots.md). This preserves $i_a$ and weakly increases the other counts. Any actual deletion increases the number of independent pairs, so the comparison is strict in that case. Here $a\ge3$ if there is a deletion, since the full count is unchanged. It remains to compare the retained components separately, using the weighted average. Each has $t\le m$ slots.

* A forced component is a subdivision $D(T)$ with $|T|=t$. The [reflection comparison](polarize.md) makes $D(G_t)$ strictly preferable unless the two are isomorphic.
* For every unforced component there is an absolute $\theta<1$ with $c_1\le\theta S_t$. For large $t$ this follows from the one-vacancy bound $c_1<t H_{\lceil t/2\rceil}\le t S_{\lceil t/2\rceil}$ and the uniform growth estimate. For bounded $t$ use $c_1\le S_t-1$ for $t\ge2$ and $c_1=1/2$ for $t=1$. Let $z=S_t/\lambda$ and $E=\sum_{j\ge2} j c_j\lambda^{-j}$. By (6),
$$
 E(1+z)/z\ll t^2/\lambda+t^2 S_t/\lambda^2
        \ll 1/K+1/K^2 .
$$
Here $m/\sqrt{S_m}$ is bounded. Choose $K$ large enough that this is strictly below $1-\theta$. Then the component has
$$
  D_F(1/\lambda)\le\frac{\theta z+E}{1+\theta z}
                   <\frac{z}{1+z}\le D_{D(G_t)}(1/\lambda).
$$
The first inequality uses $E<1$. This proves the reduction.

## 4. A separation between successive growth rates

Put $r_t=S_t/S_{t-1}$, $f_t=t/S_t$ and $d_t=f_{t-1}-f_t$ for $t\ge2$. We already have $d_t>0$ by the comparison across sizes in [the vacancy argument](slots.md). We need, uniformly for large $t$,
$$
           d_t\asymp t/S_t,\qquad d_{t-1}\ge(1+\eta)d_t              \tag{7}
$$
with some absolute $\eta>0$.

The step from $G_i$ to $G_{i+1}$ adds a leaf at a parent $y$. Let $p_i$ be the fraction of all subtrees containing $y$. Then $r_{i+1}=1+p_i+1/S_i$. We have $p_i\ge3/8$ for all sufficiently large $i$. In fact, conditioned on containing the top root, the probability of containing $y$ is the product of $h(v)/(1+h(v))$ over the root-to-$y$ path excluding the root. This follows by independent choices down the branches. At the vertex $y$ and then moving upward along the path, the successive lower bounds on $h$ are $1,4,25,676,\ldots$, by the filled levels through the depth of $y$ and $b\ge2$. Subsequent bounds at least double. The product is therefore at least
$$
           \frac12\cdot\frac45\cdot\frac{25}{26}\,(1-2/676)>3/8.
$$
If $y$ is the root the product is one. Section 1 lets us remove the conditioning. These estimates already give $d_t=((t-1)r_t-t)/S_t\asymp t/S_t$.

If the next leaf goes to the same parent, then $p_{i+1}=2p_i/(1+p_i+1/S_i)$. Otherwise its parent is a leaf of $G_{i+1}$. Removing that vertex from a subtree containing it, apart from the singleton, injects into the subtrees avoiding it. Hence $p_{i+1}\le1/2+1/S_{i+1}$. In the first case, writing $p=p_i$, we have
$$
  r_{i+1}+1/r_{i+2}-2
       =p+\frac{1+p}{1+3p}-1+o(1)
       =\frac{p(3p-1)}{1+3p}+o(1),
$$
bounded below by a positive constant. In the second case the same expression is at least $3/8+2/3-1+o(1)>0$ with a uniform margin. Consequently
$$
 d_{t-1}-d_t
 =\frac{(t-2)r_{t-1}-2(t-1)+t/r_t}{S_{t-1}}
 \gg t/S_{t-1},
$$
which proves (7).

## 5. Locating the ties

For the candidate $D(G_t)$ minimize the reciprocal normalized deficit $V_t(\lambda)=t/D_{D(G_t)}(1/\lambda)$. Write $z=S_t/\lambda$, $E_k=\sum_{j\ge2}j^k c_j\lambda^{-j}$ for that candidate. We have
$$
 V_t=t+\lambda f_t+
      t\,\frac{z E_0-(1+z)E_1}{z(z+E_1)} .
$$
For $\lambda\ge Kt\sqrt{S_t}$ the last term and its derivative in $\log\lambda$ are both
$$
                         O(t^3/S_t+t^3/\lambda).                     \tag{8}
$$
Indeed $E_k\ll t^2 z^2/S_t$ for $k\le2$ by (6), and logarithmic differentiation takes $E_k$ to $-E_{k+1}$. The denominator is at least $z^2$ and its own logarithmic derivative is bounded, since $E_2/z\ll t^2/\lambda$ is bounded.

Thus, uniformly as $t$ grows on this same interval,
$$
 V_{t-1}-V_t=\lambda d_t-1+o(1),\qquad
 \frac{d}{d\log\lambda}(V_{t-1}-V_t)=\lambda d_t+o(1).
$$
The difference is strictly negative for $\lambda d_t\le1/2$, strictly increasing thereafter, and positive for $\lambda d_t\ge2$. The interval contains both cut points by (7) and exponential growth. At the unique zero, (8) gives $|\lambda d_t-1|\ll t^4/S_t$, proving (2).

By (7) the $\Lambda_t$ increase geometrically from some absolute index onward. For the finitely many earlier indices, $d_t>0$ ensures $V_{t-1}-V_t>0$ throughout (1) once $m$ is sufficiently large, uniformly since there are only finitely many trees at those sizes. Hence the successive differences determine the global winner, with at most one adjacent tie. For $t\le m/2+1$ in the geometric range we have $\Lambda_t\ll \sqrt{S_m}$ by Section 1, so the winning indices exceed $\lfloor m/2\rfloor+1$ and two winning components cannot fit. Finally $\Lambda_t\gg\gamma_\Delta^t/t$ and $\sqrt{S_m}\ll\gamma_\Delta^{m/2}$. Using $\gamma_\Delta\ge\sqrt2$ yields (3).

## Check and limitation

Run `python3 -IB polarize.py` with [the checker](polarize.py) and [slots.py](slots.py) together. Exact polynomial comparisons give opposite signs at $99\%$ and $101\%$ of the main term in (2) for $40\le t\le65$ and caps $3,4,5,8,20,65$. The 26 brackets are disjoint at each cap. This checks sample locations only. Small indices really can behave differently. At degree cap three and activity $56$, the candidate with $t=11$ has strictly larger normalized mean than each of its two neighbors.
