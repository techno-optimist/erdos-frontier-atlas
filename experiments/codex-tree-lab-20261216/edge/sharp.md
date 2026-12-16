# Trees attaining the critical variance bound

**Proposed theorem.** At the activity
$$
 p=1/\sqrt5,\qquad \lambda=\lambda_5=p/(1-p)^6,
$$
the largest possible variance of the size $X$ of an independent set on an $n$-vertex forest, with each set weighted by $\lambda^X$, is $\Theta(n\log n)$. Trees of maximum degree six suffice for the lower bound at every sufficiently large order.

The upper bound is [the local limit argument, §§1–2](local.md). The lower bound uses two small rooted trees. At each height, their replacements will have occupation odds on either side of the target. Choosing how many copies of each to join makes the gap shrink. This keeps almost all branching levels close to the critical transition without adding longer and longer paths at the bottom.

## 1. Two starting trees

Write $u$ for the odds of root occupation in a rooted tree, $t=u/(1+u)$, and $D$ for the difference of mean sizes given root occupied and vacant, respectively. The target odds and the amplification factor are
$$
             r=\frac{p}{1-p}=\frac{1+\sqrt5}{4},
 \qquad a=5p=\sqrt5,\qquad \lambda=r(1+r)^5 .
$$
Use the [terminal path operation](window.md) with $s=1+\lambda/(1+\lambda)$ and $\tau=\lambda/((1+2\lambda)(1+\lambda))$. Start with a two-vertex path rooted at an endpoint, with $u=s-1$, $D=1/(1+\lambda)$. At step $k$ join a fresh root to the current root and to the roots of $k$ additional two-vertex paths. Then
$$
            u'=\frac{\lambda}{s^k(1+u)},\qquad
            D'=1-k\tau-\frac{uD}{1+u}.
$$
Apply the entries of each row in order, starting afresh for each row. All finite decimals in these enclosures are rationals.

| Tree | Steps | Order | Final odds $u$ | Final difference $D$ |
|---|---|---:|---|---|
| $T_0^-$ | $1,0,0,1,3$ | 17 | $(0.80879,0.80882)$ | $(0.7136,0.7137)$ |
| $T_0^+$ | $0,0,2,2,3$ | 21 | $(0.81074,0.81076)$ | $(0.6485,0.6486)$ |

Here are details for checking the short table. Use $l=15.6736<\lambda<15.6737=L$ from [the threshold brackets](window.md), and bound $s$ by its values $s_l,s_L$ at these endpoints. Use
$$
   \tau_-=\frac{l}{(1+2L)(1+L)},\qquad
   \tau_+=\frac{L}{(1+2l)(1+l)}.
$$
Initialize $(u_-,u_+)=(s_l-1,s_L-1)$ and $(D_-,D_+)=(1/(1+L),1/(1+l))$. At each entry replace the bounds simultaneously by
$$
 \begin{aligned}
 (u'_-,u'_+)&=\left(\frac{l}{s_L^k(1+u_+)},\frac{L}{s_l^k(1+u_-)}\right),\\
 (D'_-,D'_+)&=\left(1-k\tau_+-\frac{u_+D_+}{1+u_+},
                    1-k\tau_- -\frac{u_-D_-}{1+u_-}\right).
 \end{aligned}
$$
All intermediate $D_-$ exceed $0.13$ after the first step. The order increases by $1+2k$ at each entry.

## 2. Shrinking the gap

Write $x=\log(u/r)$ for a root's deviation. The starting pair satisfies $x_0^-<0<x_0^+$ and $w_0=x_0^+-x_0^-<0.004$, since $0.809<r<0.8091$ and $\log(0.811/0.808)<0.004$.

Given $T_h^-,T_h^+$, take a fresh root with five children, $k$ copies of the plus tree and $5-k$ copies of the minus tree. The six possible deviations of the new root are
$$
     -(5-k)g(x_h^-)-k g(x_h^+),\qquad
     g(x)=\log\frac{1+r e^x}{1+r},\qquad 0\le k\le5 .
$$
This follows from the product recursion for occupation odds. As $g$ is increasing with $g(0)=0$, the values decrease from nonnegative to nonpositive. Choose two consecutive values bracketing zero as the next pair, ordered so $x_{h+1}^-\le0\le x_{h+1}^+$. If zero occurs one may use that tree for both.

On $|x|\le0.004$ the derivative $g'(x)=r e^x/(1+r e^x)$ is below $1/2$, since $r e^{0.004}<1$. Thus
$$
 w_{h+1}\le g(x_h^+)-g(x_h^-)\le w_h/2,\qquad
 |x_h^\pm|\le w_h\le 0.004\cdot2^{-h}.
$$
The derivative of $g'$ is at most $1/4$. Since $g'(0)=p$, both trees at height $h$ have root occupation probability within $0.001\cdot2^{-h}$ of $p$.

## 3. The differences of conditional means grow

Put $d_*=1/(1+a)$ and $Y_h^\pm=(D_h^\pm-d_*)/(-a)^h$. For either new tree let $t_i,Y_{h,i}$ refer to its five children. The recurrence $D_{h+1}=1-\sum_i t_iD_{h,i}$ gives
$$
 Y_{h+1}=\sum_i\frac{t_i}{a}Y_{h,i}
           +\frac{d_*}{(-a)^h}\left(\sum_i\frac{t_i}{a}-1\right),
 \qquad
 \left|\sum_i\frac{t_i}{a}-1\right|\le\delta_h=0.003\cdot 2^{-h}.
$$
Set $Z_h=1+\max_\pm |Y_h^\pm|$. Then $Z_0<2$ and $Z_{h+1}\le(1+\delta_h)Z_h$, so $Z_h\le 2e^{0.006}<3$. The minimum of the two $Y$ values can decrease by at most $\delta_h Z_h$ per step, by normalizing the five weights to sum to one. That minimum starts above $0.3$ and hence stays above $0.28$. In particular for either tree and every $h\ge1$,
$$
                 |D_h^\pm|\ge 0.1\,a^h ,
$$
since $d_*/a<0.14$.

## 4. Every order

In either height-$h$ tree, for each $1\le j\le h$ there are $5^{h-j}$ disjoint copies of height-$j$ trees. At their roots $t_v(1-t_v)$ is bounded below by a positive constant. In the [martingale variance formula](martingale.md) each such vertex contributes
$$
 \Pr(\text{parent vacant})\,t_v(1-t_v)D_v^2\ge c\,a^{2j},
$$
with the first probability taken as one at a root and otherwise at least $1/(1+\lambda)$. These roots are distinct across the different heights. Each height therefore contributes at least $c5^h$, because $a^2=5$.

The order lies between $17\cdot5^h$ and $22\cdot5^h$, counting the $5^h$ starting trees and $(5^h-1)/4$ branching vertices. Given large $n$, choose $h$ so that $22\cdot5^h\le n<110\cdot5^h$. Attach a path of the required remaining order to the root and root the resulting tree at the far end of the path. All original descendant subtrees are unchanged. The maximum degree is six, and the same lower bound $ch5^h=\Omega(n\log n)$ applies.

Thus the critical normal limit in [critical.md](critical.md) includes trees whose standard deviation exceeds the square-root scale by a factor of order $\sqrt{\log n}$.
