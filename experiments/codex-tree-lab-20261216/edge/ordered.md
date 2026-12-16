# Every probability law on the last interval

Research proposal · 16 December 2026

Take a forest with $n$ vertices. Let $i_j$ count the independent sets of size $j$ and $\alpha$ be the maximum size. Choose an independent set with weight $\lambda^j$ and write $X$ for its size. Fix a maximum degree $\Delta\ge3$ or allow $\Delta=\infty$. Write
$$
  b_n=\frac{n}{\log\log n},\qquad
  H=\frac{h_{\Delta-1}}6,\qquad
  h_d=(d-1)\lim_{j\to\infty}d^{-j}\log t_j,\qquad
  t_0=1,\quad t_{j+1}=1+t_j^d,\qquad h_\infty=\log2 .
$$
Logarithms with no base indicated are natural. In particular $H$ is about $0.0678924$ at degree three and $0.115525$ with no degree restriction.

## Proposed results

**Which limiting laws are possible?** Allow both the forest and the activity
$$
                     \lambda_n=(\log n)^{3+o(1)}
$$
to vary with $n$. Then the possible weak limits of $(\alpha-X)/b_n$ are **all probability measures supported on $[0,H]$**. Connected trees suffice, with $\alpha/n\to1/2$. We choose the activities in the realization. We do not claim the freedom to prescribe them.

**Local form.** Let $f$ be any probability density of class $C^r(\mathbb R)$ supported on $[0,H]$, with $r$ a nonnegative integer. We can choose such a sequence of trees and activities, at every sufficiently large order, with
$$
 \sup_{k\in\mathbb Z}\left|b_n^l \nabla^l P_n(k)-f^{(l)}(k/b_n)\right|\to0
                    \qquad(0\le l\le r),                            \tag{1}
$$
where $P_n(k)=b_n\Pr(\alpha-X=k)$ and $\nabla P(k)=P(k+1)-P(k)$. If $f$ is smooth, one sequence works for every fixed $l$.

**Longest run.** For either trees or forests with the stated degree restriction let $R_\Delta(n)$ be the maximum number of consecutive ranks $1\le j<\alpha$ with $i_j^2<i_{j-1}i_{j+1}$. Then
$$
                     \lim_{n\to\infty}\frac{R_\Delta(n)}{b_n}=H .   \tag{2}
$$
The same limit holds for weak inequalities. More precisely, for each fixed $0<\epsilon<H/2$, at every sufficiently large order a **single tree** has strict breaks at every rank with
$$
               \epsilon b_n\le\alpha-j\le (H-\epsilon)b_n.          \tag{3}
$$

The upper estimates follow from [the entropy bounds](entropy.md) and [the global upper argument](../curvature/runs-upper.md). For the lower bound we reuse the [binary trees and Fourier estimates](../curvature/runs-lower.md), their [interpolation between heights](../curvature/constant.md) and the [degree-dependent terminal](entropy.md). We give the changes explicitly.

## 1. Why the interval is sharp

By (7) of [the entropy argument](entropy.md),
$$
   \Pr(\alpha-X=k)
      \le \lambda_n^{-k}\binom{\alpha}{k}
                \exp(h_{\Delta-1}(n-\alpha)+3k\log2).
$$
For $k\ge(H+\epsilon)b_n$ we have $\log\binom{\alpha}{k}\le k\log(en/k)=o(k\log\log n)$ uniformly. Since $n-\alpha\le n/2$, the bound is at most $\exp((-3\epsilon+o(1))n)$. Summing proves the support assertion.

The upper bound in (2) was proved for weak breaks in [the same note, §4](entropy.md). To see how (1) implies (3), choose a smooth probability density supported in $(0,H)$ proportional to $\exp(y^2)$ on a neighborhood of $[\epsilon,H-\epsilon]$. A smooth cutoff and normalization suffice. Then $ff''-(f')^2=2 f^2$ on the interval, bounded away from zero. With $k=\alpha-j$,
$$
 b_n^2\big(P_n(k-1)P_n(k+1)-P_n(k)^2\big)
   = P_n(k)b_n^2\nabla^2P_n(k-1)
         - b_n\nabla P_n(k-1)\cdot b_n\nabla P_n(k).
$$
By (1) the expression is strictly positive throughout the interval for large $n$. The tilt cancels in this comparison. This gives (3), and letting $\epsilon$ decrease to zero proves (2).

The same reasoning realizes **any prescribed signs** of strict log-concavity or strict log-convexity on finitely many pairwise disjoint closed subintervals inside $(0,H)$. On disjoint neighborhoods use densities proportional to $\exp(-y^2)$ or $\exp(y^2)$, with separate smooth cutoffs, then normalize their sum.

## 2. Choosing a continuous target

The main idea is to use many separate fair signs with prescribed positive amplitudes. An edge will forbid the pattern $(-,+)$ between each consecutive pair. The resulting sign list is a string of plus signs followed by minus signs. The number of plus signs is uniform from zero to the number of signs. By choosing the amplitudes, we can place these equally likely outcomes at the quantiles of any desired density. Small independent uniforms then smooth this discrete distribution.

Work first on $[-3/2,3/2]$, with target density
$$
                 g(x)=\frac{H}{3}f\big((x+3/2)H/3\big).
$$
Fix $P=5(r+1)+1$. For a large fixed integer $K$ let $W$ be the sum of $P$ independent uniforms on $[-u,u]$, $u=3\cdot2^{-K}$, and denote its density by $w_K$. The function $w_K$ has compact support and at least $r+1$ continuous derivatives, by repeated integration of translated interval densities. The convolution $w_K*g$ tends to $g$ uniformly with its first $r$ derivatives as $K\to\infty$, by uniform continuity and $|W|\le Pu$.

Take $M+1$ quantiles $x_i$ of $g$ at $i/M$, with $x_0=-3/2,\ x_M=3/2$. More precisely choose the usual nondecreasing inverse of the distribution function between zero and one. There are no atoms, so the quantiles are strictly increasing. Put
$$
              a_i=(x_i-x_{i-1})/3\quad(1\le i\le M).
$$
Then $\sum_i a_i=1$, and $(3/2)\sum_i a_i S_i=x_j$ when the first $j$ signs $S_i$ are positive and the rest negative.

We allow slightly rounded amplitudes $\widehat a_i$ with
$$
               (1-e)a_i\le\widehat a_i\le a_i .
$$
Let $g_*$ be the density of $(3/2)\sum_i\widehat a_i S_i+W$ for the uniform choice of $j$ just described, independent of $W$. Each outcome moves by at most $3e/2$ under rounding. Coupling the unrounded quantiles to the law of $g$ costs mean distance at most $3/(M+1)$. Indeed $i/M$ lies in $[i/(M+1),(i+1)/(M+1)]$. Sum the oscillations of the inverse over these intervals, weighted by their common length. Consequently
$$
 \|g_*^{(l)}-(w_K*g)^{(l)}\|_\infty
       \le \left(\frac3{M+1}+\frac{3e}2\right)
                      \|w_K^{(l+1)}\|_\infty,\qquad 0\le l\le r.     \tag{4}
$$
Choose $K$ large, then $M$ large, then $e$ small. This gives arbitrarily good approximation in $C^r$ uniformly in the allowed roundings. All these choices will be fixed while the tree height tends to infinity.

## 3. The tree and two vertices that record opposite signs

Use the notation of [the binary construction](../curvature/runs-lower.md) and [its interpolation](../curvature/constant.md). For now fix finite $d=\Delta-1$ and an integer $j\ge0$. In the unrestricted case $d$ will eventually be arbitrarily large. Take the terminal $G_{k_h}$ from [§4 of the entropy note](entropy.md) using
$$
      T=t_{j+1},\qquad B=2(d^{j+1}-1)/(d-1)+2.
$$
It has $Bk_h+7$ vertices, equal maximum sizes $Bk_h/2+4$ in both root states, a root with just one child and a distinguished vertex $z$ of degree two. Its root odds are
$$
 u_i=m_i+O(m_i^2/\lambda) \text{ in }G_i,\qquad
               m_0=1,\qquad m_i=T(1+m_{i-1}).
$$
Each conditional mean shortfall is $O(m_i/\lambda)$ and $\Pr(z\text{ occupied})\le3/\lambda$ even with attachments above the root. Every maximum in either root state avoids $z$.

For height $h$ change the terminal index to
$$
                  k_h=\left\lceil \log_T(h\log h)\right\rceil.
$$
This extra $\log h$ inside the logarithm lets a signal reach the terminals with error tending to zero. As in (3) of the binary construction choose $\lambda$ in $[m_{k_h}^3/2,2m_{k_h}^3]$ with $\lambda=R(1+R)^2$ and $R=u_{k_h}$, by the intermediate value theorem. Define
$$
 p=\frac{R}{1+R},\qquad q=\frac p{1+p},\qquad
 a=2p,\qquad C=D_G-\frac1{1+a},\qquad L_v=C(-a)^v ,
$$
where $D_G$ is the conditional mean size difference at the terminal root, occupied minus vacant. Thus
$$
 \lambda=\Theta((h\log h)^3),\quad
 1-p=\Theta((h\log h)^{-1}),\quad p^h\to1,\quad
 D_G=O((h\log h)^{-2}),\qquad |L_h|\sim 2^h/3 .                   \tag{5}
$$

Starting at $B_0=G_{k_h}$, form $B_v$ with a new root over two copies of $B_{v-1}$. The notation $B_v$ for a branch is separate from the cost $B$. Let $T_v$ have a center over three copies of $B_v$. Every branch has odds $R$ at its root. The center is occupied with probability $q$. Through the terminal roots each child is vacant under an occupied parent and otherwise occupied with probability $p$ independently of the other children.

Fix $s\ge2$ and use $e=3/2^s$ in (4). For any $F'=1+b e$ with integer $0\le b\le2^s$, replace exactly $b$ of the $2^s$ depth-$s$ subbranches in **each** of the three branches by copies two levels taller. Denote the result by $T_v(F')$. It has $3(Bk_h+8)F'2^v-2$ vertices. For $\lceil h/2\rceil\le v\le h$ write $X_v$ for its random size and $c_v$ for its center state. Before any external edges are added we have
$$
  \left\|\frac{X_v-E X_v}{F'L_v}
                   -\frac32(1-2c_v)\right\|_2=O_s(h^{-1/2}).       \tag{6}
$$
This is [the mixed-height estimate, §3](../curvature/constant.md). Its proof uses $2p^2\ge3/2$ eventually, $1-p=O(1/h)$, $k_h=O(\log h)$ and fixed $s$. The new $k_h$ has all these properties. We allow $F'$ up to four here. The same calculation applies since the projection multiplier
$$
           \frac{(2^s-b)+a^2b}{F'a^s}=1+O_s(1/h)
$$
holds on this whole finite grid. The sign in (6) comes from the center before coupling it to a fair coin, as in §3 of the binary construction.

In each of the $M$ main components, modify **one** terminal copy by replacing $G_{k_h}$ by $B_1$. This adds $Bk_h+8$ vertices and leaves all odds above the replacement unchanged. Under a coupling with the same states above and at the replacement root, the centered size changes by $O(k_h)$, negligible in (6). Mark one new terminal root and one unmodified terminal root in this component. Each has degree two. All unmodified terminal roots are at distances $v+1$ or $v+3$ from the center. The new one is at distance $v+2$ or $v+4$. Along both chosen paths the states alternate with probability at least
$$
                       1-2(h+4)(1-p)=1-o(1)
$$
by a union bound. Therefore the two marked occupations agree with the center state and its complement, in a known order, with probability tending to one. They can record either sign convention we choose for this component.

## 4. Joining the components and choosing an order

Use a common multiplier
$$
          F=1+be,\qquad 0\le b\le\lfloor 2^s/3\rfloor .
$$
For each amplitude $a_i$ choose the nonnegative integer $\ell_i$ with $1\le 2^{\ell_i}a_i<2$. Round $F2^{\ell_i}a_i$ down to the grid $1,1+e,\ldots,4$ of §3 to get $F_i$. Then
$$
         \widehat a_i=\frac{F_i 2^{-\ell_i}}{F}
                   \quad\text{satisfies}\quad
                  (1-e)a_i\le\widehat a_i\le a_i.
$$
Use $M$ main components $T_{h-\ell_i}(F_i)$, with the two marks from §3. All $\ell_i$ are fixed, so their heights are at least $h/2$ eventually. Order the marks in each component to signal the two values of
$$
       S_i=-\operatorname{sgn}(L_h)(-1)^{\ell_i}(1-2c_{h-\ell_i}).
$$
Concretely $C<0$ eventually, so $S_i=(-1)^{h-\ell_i}(1-2c_{h-\ell_i})$. On alternating paths the unmodified mark is occupied exactly for $S_i=+1$ and the new one exactly for $S_i=-1$. The sign convention accounts for measuring the shortfall from $\alpha$. Indeed (6) shows that the contribution of this component to $(m-X)/(F|L_h|)$, with $m$ the total disjoint mean, differs from $(3/2)\widehat a_i S_i$ by $o(1)$ in $L^2$, using $L_{h-\ell_i}/L_h=(-a)^{-\ell_i}$.

Place one edge between the minus mark in component $i$ and the plus mark in component $i+1$ for $1\le i<M$. Each mark meets at most one new edge. On the disjoint law let $E_h$ be the event that all these edges are allowed. The signs are independent before adding edges and each becomes fair in the limit. By the agreement of marked states with the signs, the probability of the symmetric difference of $E_h$ and the event of no $(-,+)$ pair tends to zero. Therefore
$$
                   \Pr(E_h)\to (M+1)2^{-M}>0 .
$$
Conditional on $E_h$, the sign list tends in law to the uniform choice of a number of initial plus signs as in §2. This conditioning preserves convergence in probability in the preceding size estimate.

For smoothing add $P$ disjoint families of components, each family containing one copy of each
$$
                    T_{h-l}(F),\qquad K\le l\le\lfloor h/2\rfloor .
$$
There are no mark modifications in these components. Finally join the main chain and all the smoothing components to a single new path. Use a distinguished $z$ in one terminal copy of the first main component, and one such $z$ in each smoothing component. Join each of these vertices to a distinct path vertex. This produces a tree of degree at most $d+1$. The minimum path length in vertices is $1+P(\lfloor h/2\rfloor-K+1)$.

Set
$$
 A=1+2P\,2^{-K},\qquad A_F=\sum_{i=1}^M\widehat a_i+2P\,2^{-K}
                  \in[A-e,A].
$$
The minimum order including the minimum path is
$$
                    N(h,F)=(3B A_F+o(1)) k_h F2^h.                   \tag{7}
$$
Indeed the extra $M$ modifications cost $M(Bk_h+8)$ vertices, and the shorter heights contribute the geometric sum $\sum_{l\ge K}2^{-l}=2^{1-K}$. Errors are uniform over the fixed finite grid for $F$.

Given a sufficiently large order $n$, choose the largest $h$ with $N(h,1)\le n$, then the largest allowed $F$ with $N(h,F)\le n$. Lengthen the path to reach exactly $n$ vertices. At the next grid point use $N(h,F+e)>n$, or at the final grid point use $N(h+1,1)>n$ and $2<F+e$. Since $k_{h+1}/k_h\to1$,
$$
     (3B(A-e)+o(1))k_h F2^h\le n
                      \le(3BA+o(1))k_h(F+e)2^h .
$$
It follows that $\log\log n\sim k_h\log T$, and the activity in (5) satisfies the claimed $\lambda_n=(\log n)^{3+o(1)}$. For the conversion from our lattice scale to $b_n$ we have
$$
     \frac{\log T}{9BA(1+e)}-o(1)
       \le \sigma_n:=\frac{F|L_h|}{b_n}
       \le\frac{\log T}{9B(A-e)}+o(1).                             \tag{8}
$$

## 5. Where the distribution sits

Let $m$ be the mean of the total size on the **disjoint union**, including the chosen path, before adding any of the intercomponent or joining edges. The law on the final tree is exactly the disjoint law conditioned on the added edges. The path edges to the components have disjoint-law failure probability $O((1+Ph)/\lambda)=o(1)$ by the vacancy bound at $z$. This still tends to zero after conditioning on $E_h$. The centered path contribution divided by $F|L_h|$ tends to zero in $L^2$ before joining, by the [path variance bound in §4](../curvature/runs-lower.md) of order $O(n(1+\lambda))$ and (5), (7).

By (6), one smoothing family in the centered shortfall contributes in the limit the law of
$$
                     \frac32\sum_{l=K}^\infty 2^{-l} S_l,
$$
with independent fair signs. This is uniform on $[-u,u]$ by the binary expansion. The summable weights $a^{-l}$ justify truncation uniformly in large $h$, and the changes of sign do not affect the fair limits. The families are independent of the main chain before the last joining edges. Thus on each subsequence with fixed $F$, for $X$ on the joined tree,
$$
                      Z_h=\frac{m-X}{F|L_h|}
                           \ \Longrightarrow\ g_*                 \tag{9}
$$
where $g_*$ denotes the density from (4) for this $F$.

We also have
$$
     \alpha/n\to1/2,\qquad z_n:=\frac{\alpha-m}{F|L_h|}
                                =\frac32 A_F+o(1).                  \tag{10}
$$
Here are the details. Each component $T_v(F')$ before the optional mark modification has shortfall $(1/2+o(1))F'2^v$ from its own maximum in expectation. Indeed [§8 of the binary construction](../curvature/runs-lower.md) gives, per terminal, $Bk_h/2+4+2/3+o(1)$ for the maximum and $Bk_h/2+4+1/2+o(1)$ for the mean. There are $3F'2^v$ terminals. Applying that count below depth $s$ and adding the bounded upper part gives the same estimates with mixed heights. The terminal marginal is still $q$, and the errors are uniform because all heights below the cut tend to infinity. The $M$ modifications change means and maxima by $O(Mk_h)$ in all. For the extra path, with length $w\le n$, the [same path estimate](../curvature/runs-lower.md) bounds the expected shortfall by $\log(w+1)+(w+1)\sqrt{e_{\rm nat}/\lambda}=o(2^h)$, where $e_{\rm nat}=\exp(1)$. The added edges decrease the independence number by at most their count $O(M+Ph)$. Summing these estimates gives $\alpha-m=(A_F/2+o(1))F2^h$. It also gives $\alpha=n/2+O(n/k_h)+O(Mk_h+Ph)$ since each component has maximum size within a bounded amount per terminal of half its order. This proves (10).

## 6. Why joining preserves the lattice estimates

Write $\Phi_h$ for the characteristic function of $Z_h$. We need a bound at all frequencies up to $\pi F|L_h|$. Condition on the states of the joining path under the final law. Each smoothing component is then independent of the main chain and of the other smoothing components. It has its original law or that law conditioned on its designated $z$ being vacant. The conditional contribution of the whole main chain can be bounded in modulus by one. This avoids any need for high-frequency estimates under the conditions on the marks.

For constants depending on the fixed parameters, uniformly over the grid for $F$,
$$
 |\Phi_h(t)|\le
 \begin{cases}
 1 & |t|<1,\\
 C_1|t|^{-P/5} & 1\le |t|\le h^{5/4},\\
 C_1\exp(-c_1|t|^{1/6}) & h^{5/4}<|t|\le\pi F|L_h|.
 \end{cases}                                                       \tag{11}
$$
We spell out the adjustments to [the Fourier argument in §6](../curvature/runs-lower.md).

* In the middle range use a full smoothing family. Take the least $l_0\ge K$ with $T'=|t|a^{-l_0}\le |t|^{1/5}$. Thus $T'\ge 2^{-K}|t|^{1/5}$ and $l_0=O(\log h)$. Keep the factors from $l_0$ onwards. By (6), coupling the center to a fair sign and using the $O(1/\lambda)$ cost of forcing $z$ vacant, their product differs in modulus from $|\sin(3T')/(3T')|$ by at most
$$
     O\left(T'/\sqrt h+h/\lambda+T'2^{-\lfloor h/2\rfloor+l_0}\right).
$$
As in the original proof this includes the replacement of $a^{-l}$ by $2^{-l}$ after extracting $T'$, using $\sum_{l\ge0}(a^{-l}-2^{-l})=O(1/h)$. The common $F$ cancels from the frequency ratios. Thus each family gives $O(|t|^{-1/5})$ since $|t|^{2/5}\le\sqrt h$. Multiply over the $P$ families.

* For the last range use only the first smoothing component $T_{h-K}(F)$ of one family. Expose its center and use a branch away from its marked $z$. Condition also on the first $s$ levels and use one lower subtree of height $U=h-K-s$ or $h-K-s+2$ with fixed root state. This subtree has unchanged conditional law. Put $v=t/(F|L_h|)$ and $j_*=\lceil10\log_2 h\rceil$. Then $|v L_U|$ is comparable to $|t|$.

  If $|v L_{j_*+1}|\le1$, choose $j_*+1\le l\le U-1$ with $1\le|v L_l|\le a$. At heights $i=l,l-1$ we have $1/2\le |v L_i|\le 2$. By (5) of the binary construction the two characteristic functions conditional on the root state differ in the complex plane by at least a fixed positive distance. Indeed the centered root states give separated unit phases and the error $O(\sqrt{1-p}+k_h(2p^2)^{-l/2})$ tends to zero uniformly. The mixture with weights $p,1-p$ consequently has modulus at most $\exp(-c/(h\log h))$, since $p(1-p)\asymp1/(h\log h)$. In each copy of $B_{l+1}$, a vacant root gives two such mixtures at its children. An occupied root forces vacant children and gives four mixtures at its grandchildren. There are $2^{U-l-1}\gg |t|$ disjoint copies since $a\le2$ and $|vL_U|\asymp |t|$. Multiplying conditionally given their root states gives at most $\exp(-c'|t|/(h\log h))$. This is sufficient because $|t|^{5/6}\ge h^{25/24}\gg h\log h$.

  If $|v L_{j_*+1}|>1$, then $c h^{-10}\le |v|\le\pi$. Use one bottom $P_2$ in the last terminal step in each of the $2^U$ copies of $G_{k_h}$. Given all vertices outside the chosen paths, their independent counts are Bernoulli with parameters $\lambda/(1+\lambda)$ or $2\lambda/(1+2\lambda)$. This gives modulus at most $\exp(-c'2^U v^2/\lambda)$, which implies the stated estimate since $|t|=O(2^h)$ and $\lambda=\Theta((h\log h)^3)$.

These bounds hold under the path conditioning uniformly, hence persist on averaging. This proves (11).

## 7. Lattice differences and passage to arbitrary accuracy

Let $D_n=F|L_h|$. By (9) and (11), lattice inversion gives, for every $0\le l\le r$,
$$
 \sup_{k\in\mathbb Z}
 \left| D_n^{l+1}\nabla^l\Pr(\alpha-X=k)
           -g_*^{(l)}(k/D_n-z_n)\right|=o(1).                      \tag{12}
$$
Indeed the lattice position for $Z_h$ is $k/D_n-z_n$. In the inversion integral each scaled forward difference multiplies the integrand by $D_n(\exp(-\mathrm i t/D_n)-1)$, bounded by $|t|$ and tending to $-\mathrm i t$. The bound (11) is integrable with weight $1+|t|^r$ since $P/5>r+1$. Extend the integral by zero outside the inversion range and use dominated convergence with the absolute integral error before the lattice phase, as in [the original transfer, §7](../curvature/runs-lower.md). This proves (12) along every fixed-$F$ subsequence and hence with the corresponding $g_*$ on the whole finite grid.

The expression $b_n^l\nabla^l P_n(k)$ therefore equals
$$
       \sigma_n^{-l-1}g_*^{(l)}
                  \left(\frac{k/b_n}{\sigma_n}-z_n\right)+o(1).    \tag{13}
$$
At $g_*=g$, $\sigma_n=H/3$ and $z_n=3/2$ the main term is precisely $f^{(l)}(k/b_n)$. The approximation can be made arbitrarily accurate in the following order.

1. Fix $d$ large enough in the unrestricted case, then $j$ large. By the definition of $T,B$,
$$
                         \frac{\log T}{9B}\to\frac{h_d}{18}.
$$
This is $H/3$ at fixed degree, and can be made as close as desired to $H/3$ without a degree restriction.
2. Choose $K$ large so that $A$ is close to one and $w_K*g$ is close to $g$ in $C^r$. Choose $M$ large, then $s$ large, so that (4) gives the same approximation for $g_*$ and $e$ is small. By (8), (10), $\sigma_n$ and $z_n$ are then close to $H/3$ and $3/2$ for large $n$. These estimates suffice uniformly on the line in (13), by compact support and uniform continuity of the derivatives of $g$.
3. With these parameters fixed, (12) and all the order estimates hold for every sufficiently large $n$. To obtain a single sequence, for each accuracy $1/m$ take the corresponding parameters, then an increasing order threshold after which the errors are below $1/m$, including the errors in $\alpha/n\to1/2$ and $\log\lambda_n/\log\log n\to3$. Use those parameters until the next threshold. For smooth $f$ use derivative orders through $m$ at stage $m$.

This proves (1). For continuous densities the case $r=0$ gives weak convergence by Riemann sums on a fixed compact interval containing the support, since the limiting mass there is one. Finally any probability measure on $[0,H]$ is a weak limit of smooth densities supported inside this interval. For example shrink the interval slightly towards its midpoint and convolve with a smooth probability density supported within the resulting margin. A further diagonal choice gives the required weak convergence, or one can apply the same Riemann sums to a growing finite list of bounded continuous tests determining weak convergence. This completes the proof.

## Finite controls

Run the [standalone checker](ordered.py) from this directory with Python 3.9 or later.

~~~
python3 -IB ordered.py
~~~

The checker builds two 3,954-vertex subcubic trees with three sign components, one extra component and a joining path. It tests degree, connectivity and order, and sums the exact integer weights for all eight center assignments. For this finite test $d=2$, $j=0$, $k_h=8$, $m_{k_h}=766$ and the activity is $766\cdot767^2$, using the nominal terminal odds. Each of the four intended patterns has probability between $23\%$ and $27\%$, and the forbidden patterns together have probability below $0.005$. Reversing the added sign edges reverses the allowed order.

A second check rounds 6,536 amplitudes and evaluates a separate limiting density example. Take $256$ signs with intended quantile positions $3(3t-t^3)/4$ at equally spaced $t\in[-1,1]$. After rounding with $F=1$, $s=14$ and smoothing with $16$ uniforms for $K=6$, inclusion-exclusion in integer coordinates gives strictly positive log-curvature at the $165$ points $i/64$ for $|i|\le82$ and strictly negative log-curvature at the next $14$ points on each side. These are sample tests. They do not certify an interval by interpolation or count actual breaks in either finite tree.
