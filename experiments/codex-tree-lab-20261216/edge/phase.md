# A transition at the third power of log order

Use the notation of [the ordered-sign construction](ordered.md). Give each independent set weight $\lambda_n^X$ where $X$ counts its vertices. Let $\alpha$ be the maximum size. Under a fixed maximum degree $\Delta\ge3$ or with $\Delta=\infty$, define
$$
 b_n=\frac n{\log\log n},\qquad
 Y_n=\frac{\alpha-X}{b_n},\qquad
       \Gamma=\frac{h_{\Delta-1}}{2u},
$$
where $u>0$ is fixed and $h_d$ is the [subtree growth constant](entropy.md), with $h_\infty=\log2$.

## Proposed results

First **prescribe the entire activity sequence** with $\lambda_n=(\log n)^{u+o(1)}$. All realizations below use connected trees at every sufficiently large order with $\alpha/n\to1/2$. All upper statements allow arbitrary forests.

* Every weak limit of $Y_n$ is supported on $[0,\Gamma]$. Every point mass in this interval occurs.
* If $u<3$, these point masses exhaust the possible limits.
* If $\lambda_n/(\log n)^3\to\infty$, including every $u>3$, **every** probability measure on $[0,\Gamma]$ occurs.
* Suppose $\lambda_n/(\log n)^3\to c$ with $0<c<\infty$. Set
$$
   \rho=\exp\left(-\frac1{c^{1/3}\log2}\right),\qquad
   I_\rho=\left[\frac{\Gamma}2(1-\rho),\frac{\Gamma}2(1+\rho)\right].
$$
Then every probability measure on $I_\rho$ occurs. More generally we can use any one interval
$$
          J=z I_\rho+(1-z)y,\qquad 0<z\le1,\quad 0\le y\le\Gamma .
                                                                    \tag{1}
$$
These examples give a first family at finite positive $c$. See the [extension](control.md) and the [proposed full description](support.md).

For the intervals of arbitrary laws we also obtain the [lattice approximation through any fixed derivative order](ordered.md) for densities supported in the indicated interval. This includes the preceding $c=\infty$ case with $\rho=1$ and $I_\rho=[0,\Gamma]$.

In particular if **only the exponent $u$ is prescribed** and the activity may be chosen with this exponent, the complete answer changes from all point masses to all probability measures at $u=3$, including equality on the second side. The distinction at equality is important. We can choose $\lambda_n=(\log n)^3\log\log n$ there.

## 1. Two upper bounds and a family giving point masses

By [the coefficient estimate (7)](entropy.md) the argument of [§1 of the ordered-sign note](ordered.md) gives
$$
             \Pr(Y_n\ge\Gamma+\epsilon)
                    \le\exp((-u\epsilon+o(1))n)
$$
for every fixed $\epsilon>0$. When $u<3$ the [variance estimate (3)](../curvature/runs-upper.md), at cutoff $(\log n)^{(u+3)/2}$, gives $\operatorname{Var}(X)=o(b_n^2)$. Consequently only point masses are possible in this case.

For every $u>0$, we can realize any specified $y\in[0,\Gamma]$ using the blocks of [the entropy argument, §3](entropy.md). Put $L=\log\lambda_n$ and
$$
              N=\left\lceil\frac{L+\log L}{h_{\Delta-1}}\right\rceil.
$$
A block $U_N$ is the full subdivision of the breadth-first tree there, or of a star when unrestricted. It has $2N-1$ vertices, a unique maximum of size $N$, and at least a constant times $\lambda_n L$ choices one short avoiding both marked subdivision vertices. Use
$$
               q_n=\left\lfloor\frac{y n}{\Gamma(2N-1)}\right\rfloor
                      =(y+o(1))b_n
$$
copies joined in a chain via the marks, using each mark at most once. Put all remaining vertices on a path attached at one endpoint to an unused mark of an end block, omitting the attachment if either part is empty. Maximum sizes add.

For a block let $D$ denote its shortfall from $N$. Conditional on the exterior the unique maximum and the indicated choices one short remain available. Hence $\Pr(D=0)=O(1/L)$. Also
$$
       E D\le\frac{h_{\Delta-1}(N-1)}L
                       +O\left(\frac{N\log L}{L^2}\right)=1+o(1).
$$
Indeed the entropy proof of (1) in [the entropy note](entropy.md) applies to any subfamily retaining the unique maximum, since the same encoding and partition-function lower bound apply. Thus $E|D-1|=E D-1+2\Pr(D=0)=o(1)$ uniformly. This works even under exterior conditioning. The path has expected shortfall $O(1+\log n+n/\sqrt{\lambda_n})=o(b_n)$ by [the path estimate, §8](../curvature/runs-lower.md). If forced vacant at one endpoint it merely loses at most one unit of maximum size and becomes a shorter ordinary path. Summing the absolute errors proves $Y_n\to y$ in $L^1$. The same argument applies when the blocks occupy only a fixed share of the order.

## 2. Tuning the terminal sizes for a prescribed activity

For the rest of the proof suppose $\lambda_n/(\log n)^3\to c$ with $0<c\le\infty$, so $u\ge3$. For each $n$ write
$$
       \lambda_n=R(1+R)^2,\quad p=R/(1+R),\quad q=p/(1+p),\quad a=2p.
$$
Then $R\asymp\lambda_n^{1/3}$, $\log R\sim(u/3)\log\log n$ and $R\gg\log n$. A binary branch of height $h\sim\log n/\log2$ will have
$$
                 p^h\to\rho,\qquad \rho=1\text{ if }c=\infty.        \tag{2}
$$
Our task is to approximate the odds $R$ while keeping the terminal order small. Rounding a single geometric progression would leave a constant relative error.

Fix finite $d=\Delta-1$ and $j\ge0$, using a large finite $d$ for unrestricted degree. Take $T=t_{j+1}$ and $B=2(d^{j+1}-1)/(d-1)+2$ from [the efficient terminal](entropy.md). Begin with the same seven-vertex $G_0$ with its marked $z$ and nominal odds $m=1$. Allow three updates with multiplier $Q$.

| $Q$ | Add a parent to the current tree along with the following companion, then a fresh root over that parent | Added vertices |
|---|---|---|
| $1$ | No companion | $2$ |
| $2$ | The edge $P_2$ | $4$ |
| $T$ | The fixed tree $R_j$ from the entropy argument | $B$ |

The nominal update is $m'=Q(1+m)$. Every integer $m\ge1$ can be built using the first two operations with at most $6\log_2 m+O(1)$ added vertices. Work backwards from $m$. At even $m\ge4$ replace it by $m/2-1$, at odd $m\ge5$ first subtract one, and finish from $m\le3$ by decrements. This uses at most two consecutive unit multipliers.

For $0<\theta<1/4$ fixed put
$$
   k=\lfloor(1-\theta)\log_T R\rfloor,\qquad
   x=\frac{R}{T^k}-\frac{T}{T-1}(1-T^{-k}) .
$$
Choose two starting integers $\lfloor x\rfloor-1$ and $\lfloor x\rfloor+2$, both of order $R^\theta$. Build the corresponding trees as above, then append $k$ steps with multiplier $T$. The two final nominal odds are on opposite sides of $R$, both at distance between $T^k$ and $2T^k$.

In every step the actual odds obey
$$
           v'=\frac{w(1+v)}{1+w(1+v)/\lambda_n},\qquad
                0<w\le Q,\qquad w=Q+O(1/\lambda_n).
$$
Here $w$ is one plus the companion odds, or one for an absent companion. Consequently $v=O(m)$ throughout, and $v=m+O(m^2/\lambda_n)$. Indeed a step contributes a fresh error $O((m')^2/\lambda_n)$ and multiplies the previous error by at most $Q$. From any intermediate value $m_i$ to $m$ the product of later multipliers is at most $m/m_i$, and $\sum m_i=O(m)$ since at least every third update doubles the nominal odds. This also bounds the accumulated conditional mean shortfall by $O(m/\lambda_n)$ using the [same two-state argument](../curvature/runs-lower.md). The intermediate parent, when allowed, is vacant with probability at most $w(1+v)/\lambda_n$, and each fixed companion has expected shortfall $O(1/\lambda_n)$ in either root state.

The final odds error from the nominal value is thus $O(1/R)$, so the two terminals really bracket $R$ and have odds ratio $1+O(R^{-\theta})$. In both terminals the maximum in either root state equals half the order plus $1/2$, and the conditional expected shortfall is $O(R^{-2})$. The maximum assertion follows since each step adds exactly half the number of new vertices to both conditional maxima. Every maximum avoids $z$, with $\Pr(z\text{ occupied})\le3/\lambda_n$ before adding edges at $z$. The larger terminal order $g_n$ satisfies
$$
     B k+7\le g_n\le B k+6\theta\log_2 R+O_{d,j}(1),\qquad
     \frac{g_n+1}{\log R}=\frac{B}{\log T}+O_{d,j}(\theta)+o(1).    \tag{3}
$$

## 3. Keeping the odds close on mixed binary branches

On **any** prescribed full binary branch shape with terminal leaves we may bracket $R$ all the way up, as in [the degree comparison, §3](degree.md). At a branching vertex each child has two available options bracketing $R$. Start with both lower child odds and increase them one at a time to the upper odds. The parent odds decrease from at least $R$ to at most $R$. Choose consecutive options bracketing $R$, or the same one twice if equality occurs. The ratio of larger to smaller parent odds is at most
$$
             \frac{1+v^+}{1+v^-}\le\frac{v^+}{v^-}
$$
for the single changed child. Thus all odds stay within a factor $1+O(R^{-\theta})$ of $R$. This applies also to different shapes in the two children.

Join three such branches to a center, using either choice at their tops. The center probability differs from $q$ by $O(R^{-\theta})$. Given any vacant parent, the child probability differs from $p$ by $O(R^{-1-\theta})$, since $1/(1+v)$ changes by this amount. For any path of length at most $h+4=O(R)$, coupling to the ideal process with probabilities $q,p$ by common uniforms gives disagreement probability $O(R^{-\theta})$ at each vertex. This estimate also holds on subbranches with a fixed common initial state.

Use the mixed-height trees $T_v(F')$ from [§3 of the ordered-sign note](ordered.md), with $L_v=-(-a)^v/3$. We need two changes to their estimates.

* For the two marks in each main tree use **two different** subbranches starting at depth $\lfloor\sqrt h\rfloor$ in one of its three top branches. Replace the first by a terminal and the second by a single binary vertex over two terminals. Use the root of the first terminal and one of the second pair of terminal roots as the marks. Make these changes before bracketing the shape. The distances from the center have opposite parity. The occupations alternate along both paths with probability $1-O(\sqrt h/R)=1-o(1)$. Use the parity to order the two marks as required by the sign convention in [§4](ordered.md). This modification changes only $O(2^{v-\lfloor\sqrt h\rfloor})$ terminal positions per main tree.
* For $h/2\le v\le h$, the approximation (6) of that note, centered at the actual disjoint mean, now holds with error $O_s(R^{-\theta/3})$ in $L^2$. The same error applies after coupling the center to a fair sign. For an unmodified perfect binary subtree of height $l\ge\lceil10\log_2 R\rceil$ and at most $h+2$, the analogous approximation conditional on its root state $i$ is to $i-q$ after division by $L_l$ and centering at a common reference mean independent of $i$.

Here are details for the second change. In the ideal process fill terminals using their actual conditional laws. For a shape with $O(2^v)$ terminal positions the coupling discrepancy in the total size divided by $2^v$ is $O(g_n R^{-\theta/2})$ in $L^2$ by summing the norms at the individual positions, including the internal vertices. Couple the terminal counts identically when the root states agree. Each terminal count is bounded by $g_n$. This error is $O(R^{-\theta/3})$. By (2) the same orders suffice after dividing by $|L_v|$. In the ideal process the discarded lower parts of the two shortened branches can be restored at cost $O(g_n2^{-\lfloor\sqrt h\rfloor})$ after scaling, since the states above them are unchanged.

For an ideal perfect branch of height $l$, center by the sum of terminal maxima plus $q(2^l-1)$. Replacing conditional terminal means by those maxima costs $O(R^{-2})$ on the normalized scale. The centered terminal noise has norm $O(g_n2^{-l/2})$ on that scale by conditional independence. The internal sum follows [the branching martingale calculation, §3](../curvature/runs-lower.md), with terminal mean difference zero. The martingale deviations have norm $O(\sqrt{1-p})$, and the coefficient after dividing by $(-a)^l$ is $-1/(1+a)+O(a^{-l})=-1/3+O(1/R+a^{-l})$. This proves the conditional estimate. Applying it below depth $s$ and using the [mixed-height computation](../curvature/constant.md) gives the asserted estimate around the center sign. Centering instead at the true disjoint mean changes the approximation by at most the same order, since the mean of the sign differs from zero by $O(R^{-\theta})$. All constants may depend on the fixed parameters, including $c$ when finite.

## 4. Order, smoothing and scale

Take $0<z\le1$ and $y$ as in (1). Write $y_0=(1-z)y+z\Gamma/2$, $\sigma=z\rho\Gamma/3$. For a target density $f$ supported on $J$, use $g(x)=\sigma f(y_0+\sigma x)$ on $[-3/2,3/2]$. Keep the quantile choices, rounded amplitudes, ordered signs, smoothing families and joining path from [the ordered-sign note](ordered.md), with the following adjustments.

**Smoothing.** For derivatives through order $r$ choose an integer $P$ with $P\theta/10>r+1$. In particular $P\ge r+3$. Choose $K,M,s$ after fixing $P$ as in the approximation (4) of that note. The $M$ sign components have the two shortened subbranches above. All smoothing components retain their prescribed mixed shapes. The limiting sign list is still uniform over its $M+1$ allowed patterns since the centers tend to fair coins, the marked occupations record them with vanishing error and $M$ is fixed.

**Order.** Reserve $\lfloor zn\rfloor$ vertices for the construction. Use a minimum order estimate $N^+(h,F)$ obtained by counting **every** terminal with the larger size $g_n$, before shortening any branches, and including the minimum joining path. This bounds the required order from above. With $A,A_F,e$ as in [§4 of the ordered-sign note](ordered.md),
$$
                  N^+(h,F)=(3A_F+o(1))(g_n+1)F2^h.
$$
Choose the largest $h$ with $N^+(h,1)\le\lfloor zn\rfloor$, then the largest grid point $F$ that fits, and add any leftover vertices to the path. The size $g_n$ is fixed for all the candidate heights for this $n$. Since $g_n=\Theta(\log\log n)$ by (3), we indeed have $h\sim\log n/\log2$. The next grid point or the next height gives
$$
   (3(A-e)+o(1))(g_n+1)F2^h\le zn
                       \le(3A+o(1))(g_n+1)(F+e)2^h.
$$
As $\log R\sim(u/3)\log\log n$, this gives
$$
          \frac{F2^h}{b_n}
      =\frac{z\log T}{u B}
             +O_{d,j,u}(\theta+e+P2^{-K})+o(1).                   \tag{4}
$$
Letting $j$ grow gives $\log T/B\to h_d/2$, so the desired value here is $z\Gamma$.

**Filler.** With the remaining $n-\lfloor zn\rfloor$ vertices use the point-mass construction of §1 for $y$. Specifically take the block count there with this smaller budget in the numerator and attach the chain to one endpoint of the joining path, lengthening the path by the leftover vertices. If $z=1$ no blocks are needed. Treat this path and block chain as one part in the disjoint law, before adding the edges from the main and smoothing components. Its shortfall divided by $b_n$ tends to $(1-z)y$ in $L^1$ by §1, including the original path. The path may have order $O(n)$, and its expected shortfall is still $o(b_n)$. Conditional on this entire part after joining, the smoothing components remain independent, each with only the possible vacancy condition at $z$ of its terminal. Here the letter for the terminal vertex is separate from the real parameter in (1).

**Location.** In a perfect branch the maximum and mean per terminal, including its share of the internal vertices, are the terminal maximum plus $2/3+o(1)$ and $1/2+o(1)$ respectively. Indeed the maximum gains alternate as in [the original count](../curvature/runs-lower.md). The deviations of the internal occupation probabilities from $q$ are $O(R^{-\theta})$ by the path coupling. Both conditional terminal shortfalls are $O(R^{-2})$. Thus the variation in the absolute terminal sizes cancels from the shortfall. The same argument below the fixed-depth cuts works on mixed branches, and shortening the two subbranches per main component costs $o(2^h)$ even using the crude bound on the number of changed vertices in the ideal process. At most $O(M+Ph)$ units of independence number are lost to joining edges. It follows for the disjoint mean $m$ and $D_n=F|L_h|$ that
$$
    \frac{\alpha-m}{b_n}
       =(1-z)y+\frac{A_F F2^h}{2 b_n}+o(1),\qquad
    \frac{D_n}{b_n}=(\rho+o(1))\frac{F2^h}{3 b_n}.                \tag{5}
$$
Also $\alpha/n\to1/2$ since each terminal or block contributes its own order divided by two up to bounded error, and the number of internal branching vertices is $O(2^h)=o(n)$.

## 5. Fourier estimates and conclusion

The preceding estimates give the same weak convergence on each fixed-$F$ subsequence as in [§5 of the ordered-sign note](ordered.md), for $(m-X)/D_n$ toward the smoothed rounded quantile law. The $L^1$ estimate on the filler suffices because $D_n\asymp b_n$. For the weighted lattice inversion of §§6–7 there, make the following changes.

* Use intermediate frequencies $1\le |t|\le R^{5/4}$ and take the smallest $l_0\ge K$ with $T'=|t|a^{-l_0}\le |t|^{\theta/10}$. Then $T'\ge2^{-K}|t|^{\theta/10}$, $l_0=O(\log R)=o(h)$. The error from the cosine product for one family is now
$$
        O\left(T'R^{-\theta/3}
                   +h/\lambda_n+T'2^{-\lfloor h/2\rfloor+l_0}\right).
$$
This includes the replacement of $a^{-l}$ by $2^{-l}$ after extracting $T'$, since their summed difference is $O(1/R)$. Each family gives $O(|t|^{-\theta/10})$ because $|t|^{\theta/5}\le R^{\theta/4}$ and $h=O(R)$.
* In the higher range use the same untouched branch of one smoothing component with $j_*=\lceil10\log_2 R\rceil$. In the phase separation step the two children may have different odds and sizes. Apply the conditional estimate from §3 **separately** to each child subtree at the chosen height or to each grandchild subtree one level lower. For each individual subtree the two root states have a common centering, so the conditional phases remain separated. Each mixture uses its own probability $p_i$ with $p_i(1-p_i)\asymp R^{-1}$. Thus the product estimate becomes $\exp(-c'|t|/R)$, sufficient since $|t|^{4/5}\ge R$. In the last range the physical frequency has modulus at least a constant times $R^{-10}$. Every terminal contains a bottom $P_2$ in its final multiplier-$T$ step since $k\to\infty$. Their Bernoulli estimates give a bound $\exp(-c''2^h R^{-20}/\lambda_n)$, enough for $\exp(-c'''|t|^{1/5})$ since $R$ grows only polynomially in $h$.

This proves integrable domination with all weights through order $r$. Lattice inversion is unchanged. In the final rescaling (5) the target center and scale are $y_0$ and $\sigma$. By (4) and (5) these can be approached arbitrarily closely. Choose $d$ first if unrestricted, then $j$ large and $\theta$ small. Next choose $P$ as above, $K$ large, $M$ large and $s$ large, finally taking all sufficiently large orders. The same diagonal argument as [§7](ordered.md) proves the claims for densities and then for arbitrary measures. Throughout we use the prescribed $\lambda_n$.

## Finite checks

Run the [integer checks](phase.py) with Python 3.9 or later.

~~~
python3 -IB phase.py
~~~

The replay reaches each starting integer from $1$ to $4096$ and checks the bound on the number of unit steps. At $\theta=1/5$ it uses exact two-state partition sums on $35$ pairs of actual terminals spanning seven choices of $(d,j)$ and five prescribed values of $R$. It checks both sides of the target, the nominal and realized errors and the order formula. Another $35$ binary joins include children of different heights. These verify finite examples of the bracketing rule. The passage to arbitrary laws and the asymptotic estimates require mathematical review.
