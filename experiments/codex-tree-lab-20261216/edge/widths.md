# When the fourth neighbor helps at every off-center midpoint

Give a forest's independent sets weights $\lambda_n^X$, where $X$ is the number of chosen vertices and $\lambda_n\sim c(\log n)^3$. The [support theorem](support.md) describes the possible limiting distributions of the shortfall from the largest set, in units that account for the degree cap. The [midpoint formula](geometry.md) asks how wide the support can be at a given midpoint. Every cap gives the same largest width at the center. Away from the center, a fourth neighbor can help even after rescaling.

There are two ways to see the difference. The [grid comparison](separation.md) gives one strict inequality for the cost of transmitting a signal down a branching tree. The [subcubic coefficient](coefficient.md) and [degree-four calculation](twice.md) find where the cost first falls below the symmetric formula, and [the alternating calculation](alternating.md) follows its next change. At the other extreme, [very unequal prices](asymmetric.md) give identical costs. The [endpoint ratio](ratios.md) therefore becomes [common to both caps](common.md) at high enough $c$. Here we use the full cost curves to distinguish a gain at some midpoints from a gain at **every** noncentral interior midpoint.

## Widths in normalized units

For $j=3,4$ let $l,u$ be the support endpoints of a weak limit of
$$
     \frac{(\alpha-X)\log\log n}{\Gamma_j n},\qquad
        \Gamma_j=h_{j-1}/6
$$
under degree cap $j$, with $\alpha$ the maximum independent-set size. Put
$$
      C=\frac1{c^{1/3}\log2},\quad \rho=e^{-C},\quad
      m=(l+u)/2,\quad y=\min(m,1-m).
$$
Write $W_j(y)$ for the largest possible $(u-l)/\rho$ at this midpoint. The support theorem allows any law in a feasible interval and connected trees suffice. All caps above four use the degree-four answer with their own normalization.

**In particular, for every $0<c\le1/4$ we have**
$$
                       W_3(y)<W_4(y)\qquad (0<y<1/2).
$$
The excluded values $y=0,1/2$ always give equality, with scaled widths zero and one respectively.

## A criterion for any multiplier

Write $f_j(t)=F_{j,1}(t)$ for the finite-pattern optimum at prices $t+1,t$, with $f_j(0)=0$, and let $I_j(t)=\int_0^t ds/f_j(s)$. The first contact with the line $t+1/2$ occurs at $t_*^{(4)}=1$ and $a=t_*^{(3)}\le647/706$, by [the degree-four result](twice.md) and [the subcubic bound](coefficient.md). Thus
$$
        f_3\ge f_4,\qquad f_3(t)>f_4(t)\quad (a\le t<1).
$$
Let $E=\{t\in[0,a]:f_3(t)=f_4(t)\}$.

**Equality test.** For $0<y<1/2$, $W_3(y)=W_4(y)$ if and only if there is an entire interval $[t,T]\subset E$, $0<t<T$, satisfying
$$
     I_4(T)-I_4(t)=C,\qquad
              (T+1/2)\frac{f_4(t)}{f_4(T)}-t=y .                  \tag{1}
$$

Indeed put $T_j(t)=I_j^{-1}(C+I_j(t))$. The [midpoint calculation](geometry.md) gives
$$
             W_j(y)=\frac1{\rho}\min_{t\ge0}
                              \frac{y+t}{T_j(t)+1/2}.
$$
For an interior $y$, a minimizer is positive, is strictly below $t_*^{(j)}$, and is characterized by the second equation of (1) with subscript $j$ and $T=T_j(t)$. Integrating $1/f_3\le1/f_4$ from $t$ shows $T_3(t)\ge T_4(t)$. Take a minimizing $t$ for degree four. Unless these two values of $T$ agree, the same trial gives a strictly smaller width bound at degree three. If they agree, continuity forces $f_3=f_4$ throughout $[t,T]$, so $T<a$ because $t<1$. Conversely any interval satisfying (1) gives identical values $T_j(t)$ and satisfies both minimizing conditions. This proves the test.

## A single threshold for simultaneous strictness

Define
$$
 L=\max_{[t,T]\subset E}\big(I_4(T)-I_4(t)\big),\qquad
                 c_{\rm all}=\big((\log2)L\big)^{-3}.
$$
Allow $t=0$ in this maximum. It exists by compactness and is positive since $[0,1/31]\subset E$ by the [large price comparison](asymmetric.md). Then

* if $c<c_{\rm all}$, the degree-four width is strictly larger for every $0<y<1/2$,
* if $c>c_{\rm all}$, at least one such midpoint gives equal widths,
* at equality of the multipliers, some such midpoint gives equal widths exactly when a maximizing interval has $t>0$.

In fact $C>L$ precludes (1). When $C<L$, choose a subinterval of a maximizing interval with $t>0$ and integral length $C$. The second expression of (1) then gives an interior $y$. To see this, $0<t<T<a$ implies $f_4(T)/T\le f_4(t)/t$ by concavity, giving positivity. Also $f_4(s)/(s+1/2)$ is strictly increasing on $(0,1)$ since $f_4(s)-s$ increases to $1/2$ there. This gives $y<1/2$. The same reasoning covers $C=L$ if a maximizing interval begins above zero.

Finally, with $\tau$ from [the ratio comparison](common.md), one has
$$
               I_4(\tau)\le L<I_4(a)<I_4(25/27).
$$
The first inequality uses the initial common interval. The second uses $a\notin E$. The [bounds on the integrals](common.md) now give
$$
                 1/4<c_{\rm all}\le c_{\rm eq}<24.
$$
This proves the simultaneous strictness claimed above. Whether $c_{\rm all}=c_{\rm eq}$ is left open here.
