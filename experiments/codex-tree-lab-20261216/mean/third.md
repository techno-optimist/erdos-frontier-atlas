# A periodic term in the high-activity mean

Give independent sets $I$ of an $n$-vertex forest weights $\lambda^{|I|}$. Put $L=\log\lambda$, $b=\log2$, $a$ for the independence number and $\mu=E|I|$. Logarithms are natural. Let $D_\Delta$ denote the supremum of $1-\mu/a$ over all finite nonempty forests with degree cap $\Delta=d+1$, allowing no cap with $d=\infty$.

**Unrestricted result.** Write
$$
       T=\log(L/b),\qquad u=(L-T)/b,\qquad
       \phi(u)=\min_{j\in\mathbb Z}\big\{b(u-j)+e^{-b(u-j)}\big\}.
$$
Then as $\lambda\to\infty$,
$$
                D_\infty
      =\frac b{L+b+(b/L)(T+\phi(u))}
                 +O\left(\frac{(\log L)^2}{L^4}\right).               \tag{1}
$$
The periodic function $\phi$ has period one, minimum one and maximum $b-\log b$. Thus a nonconstant oscillation remains at order $L^{-3}$, after the term involving $\log L$. It comes from rounding the number of arms of a subdivided star.

**Near the crossover.** Fix any positive constant $C$. Uniformly for $db\ge L-C\log L$, the same formula holds with $\phi$ replaced by
$$
               \phi_d(u)=\min_{j\in\mathbb Z,\ j\le d}
                            \big\{b(u-j)+e^{-b(u-j)}\big\}.          \tag{2}
$$
The estimates hold also for the upper or lower limit of the maximal deficit over connected trees as order tends to infinity at fixed activity and cap. This refines the [degree-dependent transition](rotate.md).

## 1. The integer correction

Put $f(t)=\log(1+e^t)$, $G(t)=f(-t)+(b/L)f(t)$, and
$$
                   \epsilon=\min_{m\in\mathbb Z,\ m\le d}G(L-mb).
$$
The function $G$ decreases up to $T$ and then increases, since $G'(t)=(b e^t/L-1)/(1+e^t)$. Thus the minimizer is among the two integers adjacent to $u$ if the cap permits them, or is the nearest feasible one on the left. In particular a minimizing $t=L-mb$ lies between $T-b$ and $\max(T+b,C\log L)$. On this whole interval
$$
         G(t)=\frac bL\big(T+(t-T)+e^{-(t-T)}\big)+O(L^{-2}).
$$
The approximating function has the same monotonicities. Hence $\epsilon=(b/L)(T+\phi_d(u))+O(L^{-2})$ and $\epsilon\asymp_C(\log L)/L$. To check the range of $\phi$, on $[0,1]$ the two neighboring expressions meet when $e^{-bu}=b$, giving height $b-\log b$.

For $y\ge0$ define
$$
    r(y)=\max\left\{\frac{10}L\,\operatorname{dist}(y,b\mathbb Z),
                         \ \frac bL(y-b)_+\right\}.
$$
For any list of at most $d$ nonnegative numbers $y_i$ with sum $s$,
$$
                        G(L-s)+\sum_i r(y_i)\ge\epsilon .           \tag{3}
$$
Indeed if $s>db$, then $G'\le b/L$ and the second entry of $r$ covers the distance to $db$ at that rate. Otherwise first ignore the cap. Only the interval between neighboring lattice values of $L-mb$ bracketing $T$ can have values below the unrestricted lattice minimum. On that interval $|G'|\le 2b/L$. The sum of the distances of $y_i$ to $b\mathbb Z$ is at least the distance of $s$ itself. This proves (3) if both neighbors are allowed. If the cap prevents the right-hand integer neighbor of $u$, monotonicity alone gives $G(L-s)\ge G(L-db)$ for $s\le db$.

## 2. A strengthened two-state estimate

We prove, uniformly for large $L$ in this cap range,
$$
                 (L+b+\epsilon)(a-\mu)\le b a+2nL e^{-L/2} .        \tag{4}
$$
Use the [two-state argument, §3](field.md), now with $h=b$ and $M=L+b+\epsilon$. Root each tree at a leaf or its only vertex. In each descendant tree use $a^0$ for the maximum with root vacant, $\delta=a-a^0$, and $k$ for the number of children with $\delta_i=1$. Then $\delta=1$ exactly when $k=0$. Call these vertices required and the others optional. If $R$ is the root odds, $p=R/(1+R)$ and $\mu^0,\mu^1$ are the means given vacancy and occupation, the budgets
$$
 U=ba-M(a-\mu),\qquad V=ba-M(a^0-\mu^0),\qquad W=ba-M(a-\mu^1)
$$
satisfy
$$
       V=b\delta+\sum_i U_i,\qquad
       W=b\delta+\sum_i V_i-(k+\delta-1)M,\qquad
       U=(1-p)(V-M\delta)+pW .                                     \tag{5}
$$

Set $\tau=1/100$ and $c_0=1/25$. We prove these estimates, allowing a loss $2Le^{-L/2}$ per vertex in the descendant tree.

* At an optional vertex put $v=\log R$ and $y=f(v)$. Then
$$
            U\ge y+r(y),\qquad V\ge\min(y,\tau(L-y)_+).             \tag{6}
$$
* At a required vertex all children are optional. Put $s=\sum_i y_i$, $t=L-s$, $z=f(t)$ and $l=\max(0,L-z)$. Then
$$
          V\ge b+s+\sum_i r(y_i),\qquad
          U\ge\max\{c_0,\min(f(l),\tau z)\}.                       \tag{7}
$$
We suppress inherited errors. Adding their allowed corrections to all child budgets increases each entry of (5) by precisely their sum.

### Required vertices

The bound on $V$ is immediate. Thus $V-M\ge-t-\epsilon$ and $W\ge b$, whence $U\ge pb-(1-p)(t+\epsilon)$ with $p=1/(1+e^{-t})$. For $t\le0$ this is at least $b/2-\epsilon$ by $p\ge1/2+t/4$ and $1-p\ge1/2$. It exceeds both required bounds. For $t>0$, $t/(1+e^t)<3/10$ by minimizing $3(1+e^t)-10t$, so $U\ge b/2-3/10-\epsilon>c_0$ for large $L$.

When $t>0$ and $W\ge b+\tau t$ we have
$$
        U-\tau z\ge b/2-(1+\tau)\frac{t}{1+e^t}-\epsilon-\tau b>0 .
$$
Otherwise all children must contribute at least $y_i$ to $W-b$ by (6), since $\tau(L-y_i)\ge\tau t$. Then $W\ge b+s$, forcing $s<\tau t$ and $t>L/2$. As $f(l)\le b+l\le b+s$, (5) gives $U\ge f(l)-2Le^{-L/2}$. This proves (7).

### Optional vertices

Write $x$ for the sum of $y_i$ over optional children and let sums over $i$ in this paragraph refer to required children. Then $v=L-x-\sum_i z_i$ by the odds recursion. At each required child,
$$
       V_i\ge b+L-z_i+f(-t_i)+\sum_{j\ {\rm child\ of}\ i}r(y_j)
                 \ge b+L-z_i+\epsilon-\frac bL z_i
$$
by (3). Using also the simpler bound $V_i\ge b+L-z_i$ yields
$$
          W\ge(1+b/L)(v+x)+\epsilon,\qquad
          W\ge v+x+b-(k-1)\epsilon .                               \tag{8}
$$
If $v\ge 2\log L$, drop the nonnegative contribution from $V$. Since $f(v)-v\le e^{-v}$ and $1-p\le e^{-v}$,
$$
          U\ge p((1+b/L)v+\epsilon)
                \ge y+(b/L)y+\epsilon-O((1+v)e^{-v})\ge y+r(y).
$$
Here $\epsilon\gg(\log L)/L$.

Consider the lower bound on $V$. If the first entry $f(l_i)$ of the minimum in (7) applies at any required child $i$, then $V\ge f(l_i)\ge y$ because $v\le l_i$. Otherwise $V\ge\tau\sum_i z_i+x\ge\tau(L-v)$, which gives (6) for $V$ as well.

For $v\le2\log L$ we dispatch two cases together. If no such child $i$ exists, or if $k>b/(2\epsilon)$, then $V\gg_C L/\log L$ from the preceding bound or from $V\ge k c_0$. For $0\le v\le 2\log L$,
$$
      U-y-(b/L)y\ge
            (1-p)\big(V-(1+b/L)y-(1+b/L)\big)+p\epsilon
            \ge\epsilon/2 .
$$
This follows by (8) and $p(y-v)\le1-p$. For $v<0$ the same calculation uses $e^v(y-v)\le b+1/e<2$ and the large first term suffices. This proves the strengthened bound for $U$ in these cases.

There remains a child $i$ with $V\ge f(l_i)+(k-1)c_0$ and $k\le b/(2\epsilon)$. For $k=1$ we have $W\ge b+s_i\ge b+\max(0,v)$. If $v\le0$, also $V\ge b$, hence $U-y\ge b-y\ge\operatorname{dist}(y,b\mathbb Z)$. If $v>0$, use
$$
          U-y\ge p(b+v-f(v))\ge\frac{\min(v,1)}{2(1+e)} .
$$
This covers $r(y)$ since $y-b\le v\le2\log L$ and the distance to the lattice is at most $\min(v,b/2)$.

For $k\ge2$ and $v\ge2$, (8) gives $W\ge v+b/2$ and $V\ge y$. Therefore $U-y$ exceeds an absolute positive constant. For $k\ge2$ and $v<2$, use $V_i\ge b+s_i\ge f(l_i)$ and $V_j-M\ge-z_j-\epsilon$ at every other required child. This gives
$$
        W\ge f(l_i)-(l_i-v)-(k-1)\epsilon.
$$
By convexity $f(l_i)-p(l_i-v)\ge f(v)$, since $p=f'(v)$. Thus
$$
          U-y\ge (k-1)\frac{c_0-e^2\epsilon}{1+e^2} .
$$
Again a positive constant suffices since $r(y)=O((1+\log L)/L)$ here. This proves (6), completing the induction and hence (4).

## 3. A chain attaining the integer correction

Take a minimizing $t=L-mb$ from §1. Put $z=f(t)$ and $\eta=f(-t)=z-t$. Thus $z=O_C(\log L)$, $\eta=O(1/L)$ and $\epsilon=\eta+bz/L$. Use as terminals stars with $m$ subdivided arms. Each arm has field $\log(2-1/(1+\lambda))=b+O(e^{-L})$ at its first vertex, so the terminal field is $z+O(Le^{-L})$. It is important to keep the correction $\eta$ in that field.

Use the path of [the growing-cap construction](rotate.md) with different terminal and internal centers. Take $B=100(C+1)\log L$ and $P=b\lfloor(L-4B)/b\rfloor$. Start with a terminal of field $U_0=z$. For $i=1,\ldots,J=\lceil L^4\rceil$, make a parent $Q_i$ over the previous center and $k_i$ fresh terminals. Put a new center above $Q_i$ and give this center $P/b$ additional subdivided arms. Choose the unique integer $k_i$ so that the affine values
$$
             U_i=U_{i-1}-P+k_i z\in[B,B+z),\qquad
             V_i=L-U_{i-1}-k_i z=L-P-U_i
$$
are assigned to the center and $Q_i$ respectively. All $k_i$ are positive, $k_i=O(L/\log L)$, and both fields exceed or equal $B$. Finish with a single root $Q_{J+1}$ above the last center, with intended field $V_*=L-U_J$. Degrees respect the cap since $m\le d$, $P/b+1\le d$ and $1+k_i\le d$ for large $L$.

There are $O(L^6)$ vertices. At each nonterminal center and $Q$ vertex, replacing a log odds input $w\ge B/2$ by $f(w)$ costs at most $e^{-B/2}$. The arm errors and these errors sum to $o(1)$ throughout, by the same induction as in [the propagation estimate](rotate.md). The terminal map $f$ is 1-Lipschitz, so at most two forced-vacant arm interiors add only a bounded amount of error. The true fields at all $Q$ vertices are at least $B/2$. Thus with probability $1-O(L^{-6})$ all $Q$ vertices are occupied and all centers vacant. The terminal fields themselves need not exceed $B/2$, since the terminals are forced vacant by their occupied parents.

Put $k=\sum_i k_i$, $S=m(1+k)+JP/b$ and $N=1+J+k$. These are the numbers of extra terminals, arms and centers. We have $a=S+N$, and on the stated event the shortfall is at least $k$. Telescoping gives
$$
         kz=JP+U_J-z,\qquad Sb=kL+V_*+(1+k)\eta .
$$
Since $k\asymp_C JL/\log L$ and $P=L-O_C(\log L)$,
$$
 \frac{ab}{k}
    =L+b+\eta+\frac{bz}{P}+O_C(L/k)
    =L+b+\epsilon+O_C\left(\frac{(\log L)^2}{L^2}\right).
$$
Consequently $(1-O(L^{-6}))k/a$ gives the asserted lower estimate on the deficit. As in [the path of stars](rotate.md), joining copies at two arm interiors and adding a leftover path gives both connected large-order statements. Together with (4), this proves (1) and (2).

## Small checks

Run `python3 -IB highmean.py` with [the checker](highmean.py) and [slots.py](slots.py) together. The last checks compare exact integer lattice minima at $L/b=2^j$ and the path identities under rational substitutions for $\eta/b$. Omitting the correction fails each of the 2,700 path identities. The asymptotic result relies on the proof above.
