# Earlier breaks by testing away from the center

The maximum of the log-curvature in the [branching construction](limit.md) can occur away from its nominal center. Testing at a displaced point and changing the terminal and attached trees gives these stronger proposed bounds for infinitely many orders $N$.

| Maximum degree | Consecutive strict breaks | All those ranks eventually below |
|---|---|---|
| 3 | $\Omega(N^{0.64})$ | $0.91195\alpha$ |
| 7 | $\Omega(N^{0.633})$ | $0.88275\alpha$ |

In particular $b_{\rm lc}<0.88275$ for trees and for forests, in the notation of [Fang et al., §9](https://arxiv.org/pdf/2609.20961#page=17). The subcubic construction trades a little of the [earlier example's](trees.md) exponent for a shift in rank. The starting height is ineffective.

## A small change in the Fourier test

Use the notation of [the limit proof](limit.md), including $D=d+1$ and $s=q$. In each terminal tree $G$, vertex zero is the root. The entries in a list are the parents of vertices 1 through 14 in order.

| $d$ | Parent list for $G$ | Test point $y$ |
|---|---|---|
| 2 | 0, 1, 2, 2, 4, 1, 6, 7, 8, 8, 7, 11, 11, 13 | $-11/250$ |
| 3 | 0, 1, 2, 3, 4, 4, 6, 7, 6, 9, 10, 11, 12, 13 | $-73/500$ |

The checker [shift.py](shift.py) enumerates the subsets of $G$ to get the root-vacant and root-occupied partition polynomials $P,Q$. Both have positive coefficients at degrees one and two. For $r=Q/P$ it bisects $r(1+r)^d-\lambda$ in $\lambda$, checking the signs at both endpoints by multiplying through by the positive denominator. At least one zero exists in the final interval. We use any such zero. The difference $\Delta$ of the two conditional means is $\lambda(Q'/Q-P'/P)$. The results include

| $d$ | $\lambda$ | $a$ | $C=\Delta-1/(1+a)$ |
|---|---|---|---|
| 2 | $(72.9401052,72.9401053)$ | $(1.5594254,1.5594255)$ | $(-0.335,-0.334)$ |
| 3 | $(55.5011823,55.5011824)$ | $(2.0060779,2.0060780)$ | $(-0.329,-0.327)$ |

For $b=dp^2$ we have $b-1>0.215$ and $b-1>0.341$, respectively. The code tests $a^{1000}>d^{640}$ or $a^{1000}>d^{633}$ using the lower interval endpoint.

We need the density of $S$ at $y$. Take the degree-800 [moment series](bounds.md) of $8S$ from [moments.py](moments.py), multiply it by $\exp(-8yz)$ and integrate exactly as there. This is the moment series of $8(S-y)$, so the inversion gives the derivatives at the desired point. All enclosures use the same dyadic arithmetic as in the original moment calculation.

Here are the modified error bounds. For $Z=W_i$ or $S-y$,

$$
 E e^{12|Z|}
 \le 2\exp\left((d+1)\left(12+\frac{18}{b-1}\right)+12|y|\right)
 <2e^{290}.
$$

This uses the conditional Hoeffding estimate and independence of branches given the center. Thus the discarded terms on $|t|\le8$ in the transform of $Z$ are bounded by $2(11/4)^{290}(2/3)^{801}<10^{-12}$. Each conditional characteristic function has Lipschitz constant at most two by the martingale variance sum, since $E W_i^2\le1+1/(4(b-1))<4$.

For the transform tail put $M(t)=\max_i|E\exp(\mathrm i t W_i)|$. At each mesh point of spacing $1/32$ in $[u,8]$ test that both degree-800 series have modulus below $0.13$. Including the truncation and nearest-point errors gives $M<0.17$ throughout this interval.

| $d$ | $u$ | $a_+$ | $k$ |
|---|---|---|---|
| 2 | $104/32$ | $1.56$ | 2 |
| 3 | $120/32$ | $2.01$ | 1 |

Since $a<a_+$ and $u a_+^k<8$, repeated use of $M(t)\le M(t/a)^d$ bounds the transform of $S-y$ by $w^{d^j}$ on $[8a^j,8a^{j+1}]$, with $w=0.17^{(d+1)d^k}$. The phase shift leaves the modulus unchanged. Integrating with weights $1,t,t^2$ costs at most $2(8a_+)^3w/3$ beyond 8, by bounding each weight there by $t^2$ and using $a_+^3w<1/2$. Including $8^3\cdot10^{-12}$ for the series truncation, each total error is below $1/300000$.

The resulting bounds give $f(y)>0$ and strict positive log-curvature. The last column encloses $\pi^2(ff''-(f')^2)$.

| $d$ | $\pi f(y)$ | $\pi f'(y)$ | $\pi f''(y)$ | Determinant |
|---|---|---|---|---|
| 2 | $(0.60928,0.60929)$ | $(0.00322,0.00323)$ | $(0.000235,0.000237)$ | $(0.000132,0.000135)$ |
| 3 | $(0.54106,0.54107)$ | $(0.01086,0.01087)$ | $(0.000352,0.000356)$ | $(0.000072,0.000075)$ |

Continuity supplies a closed interval of positive length around each point on which the sign persists. The [lattice limit](limit.md) now gives $\Omega(a^h)$ consecutive breaks. We next shift their relative ranks.

## Keeping the degree small

As in [the earlier examples](trees.md), $J$ joins a new vertex to the roots of disjoint copies of the arguments. Repeated labels always indicate fresh copies. For $d=2$ let $R=R_{17}$ be given by the following table, with each entry listing the arguments of $J$.

| $i$ | Children of $R_i$ | $i$ | Children of $R_i$ |
|---|---|---|---|
| 0 | none | 9 | 8, 6 |
| 1 | 0 | 10 | 9, 5 |
| 2 | 1, 1 | 11 | 6, 10 |
| 3 | 2 | 12 | 11, 11 |
| 4 | 3, 3 | 13 | 12, 12 |
| 5 | 4, 4 | 14 | 13, 13 |
| 6 | 5, 5 | 15 | 14, 2 |
| 7 | 6 | 16 | 14, 14 |
| 8 | 7, 5 | 17 | 15, 16 |

For $d=3$ build $R$ from a single vertex by repeatedly applying $J$ to the given number of copies, bottom first,

$$
 1,\ 6,\ 4,\ 3,\ 4,\ 2,\ 6,\ 2,\ 6,\ 4.
$$

Write $M$ for the mean size in $R$, $t$ for its root occupation probability, and $x=t\Delta_R$. Recursing by the [root identities](bounds.md) gives

| $d$ | Order of $R$ | $\alpha_R$ | $x$ | $(M+1-x)/\alpha_R$ |
|---|---|---|---|---|
| 2 | 5,405 | 2,827 | $(0.329,0.330)$ | $(0.91194,0.911942)$ |
| 3 | 369,581 | 196,153 | $(0.026,0.027)$ | $(0.882747,0.882748)$ |

Take a path of $m=h d^h$ fresh vertices, each with one copy of $R$ attached by an edge to its root. Join the first path vertex by another edge to a specified leaf of a terminal tree of $T_h$. These new vertices keep the maximum degree at three or seven, respectively. Leaving the path vacant proves $\alpha\ge m\alpha_R$. Both examples have root gain one in $R$, so even taking a path vertex cannot improve its combined contribution beyond $\alpha_R$.

Before adding the joining edge, the total $Y$ on the path with its copies has mean at most $m(M+1-x)$. Indeed conditional on each path state, the corresponding combined mean is $M$ when vacant or $1+M-x$ when occupied, and $0<x<1$. Conditional on the states the copies are independent. Integrating them out leaves an ordinary path with constant activity $\lambda(1-t)$. The [path covariance argument](trees.md) gives $\operatorname{Var}Y=O(m)$.

Since $m/a^{2h}=h/b^h\to0$, the same conditioning argument as in [the path construction](trees.md) applies. More explicitly the joining edge is imposed by an event of probability at least $1/(1+\lambda)$. The path fluctuations around the original mean remain negligible after conditioning. The influence of any fixed initial levels on the specified leaf's occupancy is $O(p^{h-j})$ for fixed depth $j$, by the transition recursion. Thus conditioning preserves the limiting law of the main tree by approximation with those levels. The [one omitted copy estimate](limit.md) preserves the Fourier bound. Use centering $D m_h+E Y$ with $E Y$ taken before joining.

The resulting block has all its ranks at most $m(M+1-x)+O(d^h)$, since $a<d$. Dividing by $\alpha\ge m\alpha_R$ gives a limiting upper bound strictly below the claimed fractions. Finally $N=\Theta(h d^h)$, so the strict exponent inequalities above absorb the factor $h$.

## Replay

Run from this folder with Python 3.9 or later.

~~~
python3 -IB shift.py
~~~

The output includes the order of $R$ and outward-rounded integer endpoints scaled by $10^8$. The numerical proof depends on the adjacent [moments.py](moments.py). As elsewhere, the asymptotic deductions require mathematical review.
