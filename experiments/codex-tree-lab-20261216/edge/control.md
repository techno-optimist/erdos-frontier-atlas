# Moving the ends of the limiting interval

In [the transition construction](phase.md) a central interval realizes the [largest possible support diameter](diameter.md). That construction also gives shorter intervals by spending part of the order on a nearly deterministic count. Here we show that **even at degree three, those intervals do not exhaust the attainable laws**. We alter the transitions near the bottom of a branching tree, which moves the two ends by different amounts.

Fix $0<c<\infty$ and prescribe $\lambda=\lambda_n\sim c(\log n)^3$. Let $X$ be the number of vertices in an independent set sampled with weight $\lambda^X$, $\alpha$ the maximum, $\Delta\ge3$ a fixed degree bound or $\infty$, and
$$
 b_n=\frac n{\log\log n},\qquad \Gamma=\frac{h_{\Delta-1}}6,\qquad
 C=\frac{1}{c^{1/3}\log 2},\qquad \rho=e^{-C}.
$$
The constants $h_d$ come from [the entropy bound](entropy.md). We give the attainable intervals in units of $\Gamma$.

## 1. Choosing the endpoints

On the time interval $[0,C]$ make a finite number of constant choices of $A,B>0$ and two child counts $k_O,k_E\in\{1,2\}$. At least one count must be two. Use these rules.

| Binary level | Condition for $\Delta\ge4$ or unrestricted | Condition for $\Delta=3$ |
|---|---|---|
| $k_O=2$ | $AB^2\ge1$ | $AB^2=1$ |
| $k_E=2$ | $BA^2\ge1$ | $BA^2=1$ |

Put $k=k_O+k_E-2$, the number of binary levels in the pair. On each constant piece evolve two numbers $v_-,v_+$ by the same equation
$$
               \frac{dv}{dt}=\frac{A(1-v)-Bv}{k},\qquad
               v_-(0)=0,\quad v_+(0)=1.                            \tag{1}
$$
Thus over length $\tau$ the map is
$$
              v\ \longmapsto\ u+(v-u)e^{-(A+B)\tau/k},
                         \qquad u=\frac A{A+B}.
$$
For example $A=B=1$ with both levels binary gives the [central interval](phase.md). For later comparison $x=v_+-(1+\theta)v_-$ satisfies $x'=-((x+\theta)A+xB)/k$. Exchanging $A,B$ and the two counts reflects the interval across $1/2$.

**Attainability theorem.** Take the closed convex hull of the pairs $(v_-(C),v_+(C))$ and the diagonal pairs $(y,y)$ for $0\le y\le1$. For every pair $(a,b)$ in this hull, all probability laws on $[\Gamma a,\Gamma b]$ occur as weak limits of $(\alpha-X)/b_n$ along connected trees of every sufficiently large order, with $\alpha/n\to1/2$. The activities stay as prescribed.

For any $C^r$ probability density on the line supported there, the construction also gives [the uniform local approximation through $r$ lattice differences](ordered.md), including one sequence for all finite orders of difference for a smooth density.

### An explicit separation

Use the ordinary binary choice up to time $C-\tau$. For the last $\tau$ choose $A=2$, $B=1/4$, $k_O=1$, $k_E=2$. This is allowed already at degree three. It gives midpoint and width
$$
             m=\frac12+\frac7{18}(1-e^{-9\tau/4}),\qquad
             w=\rho e^{-5\tau/4}.
$$
Each earlier interval from (1) of [the transition construction](phase.md), in units of $\Gamma$, has width $z\rho$ and right endpoint at most $1-z(1-\rho)/2$ for some $0<z\le1$. To contain both new endpoints would require $w\le 2\rho(1-m)$. But $w>2\rho(1-m)$ is equivalent to
$$
                        9(e^\tau-1)>2(e^{9\tau/4}-1).
$$
The derivatives at zero prove this for all sufficiently small positive $\tau<C$. Thus an equal mixture of the new endpoints is an example outside that earlier class.

## 2. Realizing a constant piece

The construction uses the odds recursion and the calibrated terminals in [§§2–3 of the transition proof](phase.md). Write $R=\lambda^{1/3}$, and let $R_*$ solve $\lambda=R_*(1+R_*)^2$, so $R_*=R+O(1)$. A vertex with child odds $u_i$ has odds $\lambda/\prod_i(1+u_i)$ in its own descendant tree. Given a vacant parent, it is occupied with probability equal to its odds divided by one plus its odds. Given an occupied parent, it is vacant.

The main part of a constant piece consists of pairs of steps $E\to O\to E$ directed away from the root. Each vertex of type $E$ has $k_E$ main children of type $O$, and conversely. We aim for odds
$$
                   U_E=R/B+O(1),\qquad U_O=R/A+O(1).
$$
A vertex may also have one side child, subject to the degree cap.

For $\Delta\ge4$ first use strict inequalities at the binary levels. Take $U_E=R/B,\ U_O=R/A$. Use side odds at an $O$ vertex equal to
$$
                   \frac{\lambda}{U_O(1+U_E)^{k_O}}-1,
$$
and interchange the two letters at an $E$ vertex. At a binary $O$ level the side odds tend to $AB^2-1>0$, and at a unary level they are asymptotic to $RAB$. These are exactly the target odds by the recursion. Equality cases follow later by approximating $A,B$ by slightly larger values.

For $\Delta=3$ a binary vertex has no side child. With two binary levels, both rates are one and we take both odds equal to $R_*$. With one binary level take the stated leading value of the odds at the unary level exactly and define the binary odds by the recursion without a side child. The equality in the table gives the required $O(1)$ accuracy. The side child at the unary level again requires odds asymptotic to $RAB$.

### Joining pieces with different odds

To join a subtree of target odds $U$ where the preceding piece calls for odds $V$, both positive constant multiples of $R$ asymptotically, use two extra vertices over the subtree. At the upper vertex give a side child fixed target odds $d>0$ large enough that $(1+d)V/U$ has limit greater than one. At the lower one use target odds $r$ determined by
$$
                1+r=\frac{\lambda}{(1+U)(\lambda/((1+d)V)-1)} .
$$
Then $r$ tends to a finite positive constant. These two vertices have exactly the target effect by the recursion. Their main odds have orders $R$ and $R^2$. Inserting them preserves parity and changes the propagated probability of occupancy by $O(1/R)$, since each step complements the preceding state except with probability $O(1/R)$.

### Finite trees for all target odds

Every side child above can be provided with two possible trees bracketing its required odds at relative ratio $1+O(R^{-\eta})$, for the same fixed $0<\eta<1/4$ used below. Their orders are $O(\log R)$ and they have at most two children per vertex. In fact for target $D\asymp R$ use nominal integers $\lfloor D\pm\sqrt D\rfloor$ with the multiplier-one and multiplier-two terminal operations. The actual errors from the integers are $O(D^2/\lambda)=o(\sqrt D)$ by [§2 of the transition proof](phase.md). For a target $r$ tending to a finite positive constant take a new root over two trees with target odds $D=\sqrt{\lambda/r}-1$. The same rounding at this $D$ works since $D\asymp R^{3/2}$ and $D^2/\lambda=O(1)$.

All interior targets satisfy the exact recursion. At each vertex increase its child odds one child at a time from their lower to upper options. Retain two consecutive resulting parent values bracketing its target, repeating one value for exact equality. Their relative ratio is no larger than that of the changed child. This works with one, two or three children. Once the terminal brackets are in place, every main odds ratio to its target is therefore $1+O(R^{-\eta})$. The resulting child probabilities on main edges differ from their ideal values by $O(R^{-1-\eta})$. On any path of length $O(R)$ the discrepancies of probabilities are $O(R^{-\eta})$ by coupling at each step with the same uniform variable, from a common initial state.

### Why the two ends follow (1)

If the parent of type $E$ is occupied with probability $v$, the next type-$E$ probability after the two steps is
$$
               p_E(1-p_O(1-v))
             = v+\frac{A(1-v)-Bv}{R}+O(R^{-2})
$$
for the ideal probabilities $p_E=U_E/(1+U_E),\ p_O=U_O/(1+U_O)$. Over $L$ pairs with $kL/R\to\tau$ this converges to the map in §1, by summing a geometric progression. The accumulated error in the actual probabilities tends to zero by the coupling. Only finitely many changes between pieces are used.

## 3. A component carrying one sign

Fix the efficient-terminal parameters $d,j,\eta$ of [the transition proof](phase.md), with $d=\Delta-1$ for finite caps and $d$ arbitrarily large otherwise. We use $\eta$ for its parameter $\theta$. Keep that proof's ordinary terminals bracketing $R_*$ at the bottom. Write $g_n$ for their larger order. Thus
$$
       \frac{g_n+1}{\log R}
              = B_{\rm cost}/\log T+O_{d,j}(\eta)+o(1),\qquad
       T=t_{j+1},\quad B_{\rm cost}=2(d^{j+1}-1)/(d-1)+2.           \tag{2}
$$
Both terminal root states have the same maximum, half the terminal order plus $1/2$, and conditional mean shortfall $O(R^{-2})$.

Take a center over three main branches. Count only binary levels for the nominal height $h'\sim CR$. Every main vertex's children occupy the same remaining main shape. For a large common height parameter $h$ with $h'=h-O(1)$ use an even integer $J\sim\sqrt h$. At the bottom keep $J$ ordinary binary steps. For each constant piece of duration $\tau_i$, use
$$
                 L_i=\left\lfloor\frac{(h'-2J)\tau_i}{C k_i}
                       \right\rfloor
$$
pairs, in the order specified from the top down. Use the remaining $J+O(1)$ binary steps at the top as ordinary steps. The interfaces of §2, where needed, are extra. In particular the top and bottom have targets $R_*$. This gives $k_i L_i/R\to\tau_i$. At the top allow [the usual interpolation](../curvature/constant.md) by adding two ordinary steps under $b$ of the $2^s$ positions at depth $s$ in each branch, $s$ fixed. With $F'=1+3b/2^s$ the nominal terminal count is
$$
                              N=3F'2^{h'} .
$$
The sides and interfaces in the controlled part cost $O(N2^{-J}\log R)=o(N)$ vertices. Indeed before the bottom $J$ binary levels there are at most $N2^{-J}$ terminal positions for the preceding part, and the number of main vertices above those positions is of the same order. Unary levels occur at most once per pair, and there are only finitely many interfaces along a path.

### Reading the center

The center probability tends to $1/2$. Condition on the center state. The top ordinary steps alternate states with error probability $O(J/R)=o(1)$ along each path. Paths through interpolated parts have the same parity. The $J$ steps at the bottom also alternate with error $o(1)$, preserving the probability at the exit from the last controlled pair because $J$ is even. By §2 the conditional probability of occupancy at every terminal is therefore $v_-(C)+o(1)$ or $v_+(C)+o(1)$ according to the center, with the sign assignment determined by the top parity.

Let $v$ denote the endpoint for that center state. The conditional shortfall from the unconditional maximum, divided by $N$, is
$$
                               v/3+o(1)                             \tag{3}
$$
in mean and in probability. To check the mean, the upper part above the last $J$ levels has only $o(N)$ vertices including its side trees. The terminals cost $o(N)$ in expected shortfall. The maximum gains above them alternate starting at one since both root states permit a terminal maximum. Thus the maximum contribution per terminal from the ordinary branching vertices tends to $2/3$ by summing $2^{-l}$ over odd $l\ge1$, as in [the original count](../curvature/runs-lower.md). At any fixed distance $l$ above the terminals the states alternate from the terminal with error $O_l(1/R)$ in probability. The mean per terminal contributed by those levels tends to $(2/3)(1-v)+(1/3)v$, giving (3).

For concentration expose the first $\lfloor J/3\rfloor$ levels, including their final states. Below the cut the subtrees are conditionally independent. Their orders sum to $O(N\log R)$ and the largest is $O(N2^{-\lfloor J/3\rfloor}\log R)$. Summing squared orders gives conditional variance $o(N^2)$. Each cut state differs from the perfectly alternating state predicted by the center with probability $O(J/R)$. Replacing the conditional mean of each lower subtree by the mean at that predicted state therefore costs $O(N\log R\,J/R)=o(N)$ in expected absolute value. The exposed vertices number $o(N)$. This proves concentration.

For the two sign marks, shorten two distinct ordinary subbranches at depth $\lfloor J/2\rfloor$ in one branch, using a terminal at the first and a single binary vertex over two terminals at the second. Make these changes before bracketing, using target $R_*$ as before. The two marked terminal roots have paths of opposite parity to the center. Their occupations record its two possible signs with error $O(J/R)$. The shortened parts cost $O(N2^{-\lfloor J/2\rfloor}\log R)=o(N)$ in all counts. All path estimates on the remaining positions still hold by bracketing, and the concentration estimate is unchanged. We continue to use $N$ for the nominal count.

## 4. Combining different choices

Take finitely many controls indexed by $i$, using order shares $z_i>0$ with $z=\sum z_i\le1$. Denote the endpoints for control $i$ by $l_i,r_i$, with midpoint $m_i$ and width $w_i=r_i-l_i>0$. Use the remaining order fraction $1-z$ for the [point-mass construction](phase.md) at $\Gamma y$ with $y\in[0,1]$. If $z=0$ that construction suffices. Our target interval has midpoint and width
$$
       y_0=\Gamma\left((1-z)y+\sum_i z_i m_i\right),\qquad
       \Gamma\sum_i z_i w_i .
$$

For a $C^r$ probability density $f$ supported there, use target density $g(x)=\sigma f(y_0+\sigma x)$ with $\sigma=z\Gamma$. Its support is in $[-W/2,W/2]$ with $W=\sum_i z_i w_i/z$. Work in these centered coordinates. Partition this interval consecutively into pieces of lengths $z_i w_i/z$. Take the quantile list of [the ordered-sign construction](ordered.md), now including $-W/2,W/2$. Insert any missing partition endpoints into the list. This adds a bounded number of points independent of the initial number $M+1$ of quantiles. The uniform measure on the new list still approaches the density in mean transport distance, with error $O(1/M)$ by the original quantile estimate and the bounded support.

For a consecutive gap of length $\delta$ in piece $i$, use a single sign component of control $i$ with amplitude $a=\delta/w_i$. The amplitudes add to $z_i/z$ for that piece and to one overall. The sign changes the centered outcome by exactly $\delta$ on passing from the lower to upper state. Thus uniformly choosing a number of initial upper states realizes the enlarged quantile list with equal weights.

Use the same rounding and ordering as [§4 of the ordered-sign construction](ordered.md). For the common multiplier $F$ in its grid between one and two, choose $\ell$ so $1\le2^\ell a<2$. Use $h'=h-\ell$ with $F'$ obtained by rounding $F2^\ell a$ down to the grid through four. This realizes relative amplitude $\widehat a=F'2^{-\ell}/F$ in $[(1-e)a,a]$, $e=3/2^s$. Join the minus mark of each component to the plus mark of its successor. The sign list converges to the uniform choice of the number of initial upper states by exactly the same conditioning argument, since the number of components is fixed before sending the order to infinity. Equation (3) gives the required contributions to shortfall on the scale $D_n=F2^h$. Rounding changes their total location by at most $e$ in these coordinates.

## 5. Smoothing and exact order

Use the **ordinary** smoothing families, joining path and filler from [§§4–5 of the transition proof](phase.md), reserving $\lfloor zn\rfloor$ vertices for the sign components, smoothing and their part of the path. In particular take $P$ families with $P\eta/10>r+1$, each with one ordinary component of every nominal height $h-l$ for $K\le l\le\lfloor h/2\rfloor$ and multiplier $F$. No changes to these components are required. Here are the order and scale details.

* For the order budget count all terminals at cost $g_n+1$ as there, adding a fixed extra constant per terminal for the controlled components. This covers the $o(N)$ vertices above their final ordinary levels, and shortening only saves vertices for large $n$. Use the largest height then the largest common grid point fitting the budget, filling the remaining space with the path. The extra constant does not change the asymptotics from (2). The next grid point or next height gives, as in (4) of that proof,
$$
       \frac{D_n}{b_n}
          =\frac{z\log T}{3B_{\rm cost}}
             +O_{d,j}(\eta+e+P2^{-K})+o(1).
$$
Indeed the main nominal count is $3F2^h\sum \widehat a$ with $1-e\le\sum\widehat a\le1$, and the smoothing count is at most $3F2^h\,2P2^{-K}$. This gives $h\sim CR$. Since $\log T/B_{\rm cost}\to h_d/2$, the ratio can approach $\sigma$. As before $\alpha/n\to1/2$.
* The path and filler shortfall divided by $b_n$ tends in $L^1$ to $(1-z)\Gamma y$. Their edges to the components are admissible with probability $1-o(1)$ by the terminal mark bound. All added edges change the maximum by at most their number, $o(b_n)$. The degrees are as in the transition construction, with a possible fourth incident edge at main binary vertices only when the cap allows it.
* Each smoothing family gives an independent uniform on $[-\rho 2^{-K},\rho 2^{-K}]$ in centered shortfall coordinates at scale $D_n$, before path conditioning. This follows from [the binary expansion](ordered.md), changing scales by the factor $p^h/3\to\rho/3$, where $p=R_*/(1+R_*)$. The total mean shift from the smoothing is $O(P2^{-K})$ in these coordinates. The resulting limiting centered density is a sum of translations of the convolution of those uniforms. As in (4) of [the ordered-sign note](ordered.md), it approximates $g$ through $r$ derivatives by taking $K$ large, then $M$ large, then $e$ small. Here the quantile error $O(1/M)$ and the rounding error $O(e)$ are multiplied by a fixed bound on derivatives of the smoothing kernel through order $r+1$.
* After conditioning on the path and filler, the smoothing components are independent of the sign chain. Hence the entire [Fourier domination argument](phase.md) still applies using just the smoothing components. The two frequency scales differ by $p^h/3$, bounded above and away from zero. Thus the integrable domination with all weights through $r$ persists. The same lattice inversion yields uniform convergence of the scaled differences to the derivatives of the smoothed rounded density on each fixed-grid subsequence. The location in the final units tends arbitrarily close to $y_0$, since (3) contributes $\sum\widehat a m_i$ in units $D_n$, with each gap using its own $m_i$. The scale tends arbitrarily close to $\sigma$. These estimates suffice by the [uniform rescaling argument](ordered.md).

Fix $d$ first if needed, then $j$ large, $\eta$ small, $P$ as above, $K$ large, $M$ large and $s$ large. For successively better accuracy use increasing order thresholds as in [the diagonal argument](ordered.md), including higher derivative orders for smooth densities. This gives the local assertion. Weak convergence to arbitrary laws follows by smooth approximation.

Finally all weak limits obtained this way are closed under taking limits of target laws, by another diagonal choice of order thresholds. For the local assertion on a limiting nondegenerate interval, transport the desired density affinely to each approximating interval. The derivatives through order $r$ converge uniformly by compact support and convergence of the affine parameters. These arguments justify the closed convex hull and the equality cases deferred in §2. No approximation changes the prescribed activities.
