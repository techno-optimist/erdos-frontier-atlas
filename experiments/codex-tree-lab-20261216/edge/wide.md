# Extending the ternary range to activity 78

We enlarge the fraction interval in [the sharp unrestricted result](defect.md) and [its bounded-degree version](glue.md). The new intervals include a range for **each maximum degree bound from four onwards**. See [the binary proof](binary.md) for degree three.

Write $\alpha$ for the independence number of a forest, $i_j$ for its number of independent sets of size $j$, and $\mu_\lambda$ for the mean size when a set of size $j$ has weight $\lambda^j$. For a fixed graph class let $R_c(n)$ be the largest number of consecutive ranks $j\le c\alpha$ satisfying $i_j^2<i_{j-1}i_{j+1}$ in an $n$-vertex member.

**Proposed theorem.** Each row applies both to forests and to connected trees, with an optional fixed maximum degree bound $\Delta$ as indicated.

| Maximum degree bound | Fractions $c$ covered, endpoints included |
|---|---|
| None, or any fixed $\Delta\ge7$ | $[0.882748,0.8892]$ |
| $\Delta=6$ | $[0.885503,0.8892]$ |
| $\Delta=5$ | $[0.888580,0.8892]$ |
| $\Delta=4$ | $[0.896025,0.8967]$ |

Let $A(\lambda)$ be the infimum of $\mu_\lambda/\alpha$ over nonempty finite forests with the indicated bound. In the case of **connected trees with a degree bound**, use instead the lower limit of the minimum ratio at order $n$ as $n\to\infty$, as in [bounded.md](bounded.md). For the chosen class and any fixed listed $c$, let $A(L)=c$, $L=p/(1-p)^4$, $0<p<1$, and $\beta=\log_3(3p)$. Then
$$
              R_c(n)\asymp_c(n/\log n)^\beta ,
                  \qquad 0.63368<\beta<0.6662 .                 \tag{1}
$$
Constants may also depend on the degree bound. The upper estimate allows weak log-convexity and the lower one gives strict breaks at every sufficiently large order.

## 1. Trapping the activity

Write $\lambda_0=55.50118236\ldots$ for the [shifted ternary calibration](../curvature/shift.md). In every row,
$$
                         \lambda_0<L\le78 .                      \tag{2}
$$
The unique inverse exists by [defect.md](defect.md) and [glue.md](glue.md), with the positive lower slope from the [variance argument](martingale.md).

**Lower endpoint.** At $\lambda_0$ the decorated path from the original calibration works for $\Delta\ge7$. For smaller degree bounds, attach one copy of a rooted tree $R$ to each vertex of a long path by an edge to its root. With $m=E X(R)$, root probability $t$ and conditional mean difference $D$, put $x=tD$. Given the path states the contribution per path vertex including its copy of $R$ has mean either $m$ or $m+1-x$. By avoiding the path vertices the independence number is at least the number of copies times $\alpha(R)$. This proves an upper bound of $\max(m,m+1-x)/\alpha(R)$ on the mean ratio, uniformly in the path length.

The new trees are specified in the DECO lists of [wide.py](wide.py). A tuple at index $i$ lists the indices of disjoint child copies joined at a fresh root. The empty tuple makes a single vertex. Use the last tree in each list. These came from a search among rooted trees, retaining low values of $m-c\alpha-Xx$ for several possible occupation probabilities $X$ of a parent. The degree-six example uses equal child trees at each step. The finite proof reevaluates only the displayed lists, with the [dyadic arithmetic](../curvature/bounds.md) of [shift.py](../curvature/shift.py).

| $\Delta$ | $|R|$ | $\alpha(R)$ | Strict upper bound on the ratio |
|---|---:|---:|---:|
| 4 | 66,676 | 35,184 | 0.896024276 |
| 5 | 33,109 | 17,604 | 0.888579075 |
| 6 | 34,331 | 18,276 | 0.885502257 |

Every tuple length is at most $\Delta-1$. This proves the strict lower bound in (2).

**Upper endpoint.** Two new tables in [wide.py](wide.py) give
$$
 \mu_{78}\ge
    \begin{cases}
      0.8892\,\alpha &\text{for all forests},\\
      0.8967\,\alpha &\text{for forests of maximum degree at most four}.
    \end{cases}
$$
The first uses the [periodic comparison](period.md) and [rational chord estimates](annuli.md) with new rows, tested by the same routine as in [fraction.py](fraction.py). The 33 parent knots and two gains require 1,970 intervals with maximum depth 14.

For degree four use the [affine-height potential](binary.md) with $\lambda=78$, $\ell=\log(1+\lambda/(1+\lambda)^3)$ and $r=\log(1+\lambda)$. Root at a leaf so every nonroot has $k\le3$ children. Use TABLE4 as the four rows with denominator $10^7$ at 13 knots. The chord formula in §1 there holds unchanged for any number of children.

Here is why the lists in the checker exhaust the new possibilities. For equal gains take all child heights equal to $H/k$. For mixed gains the parent gain is zero and at fixed sum $H$ the expression is affine in the child heights. Its minimum on the slice of $[\ell,r]^k$ occurs with all but one coordinate at endpoints. Indeed if two are interior, move them in opposite directions until one reaches an endpoint, choosing the direction that does not increase the expression. Place $j$ of the first $k-1$ heights at $r$ and the others at $\ell$. Vary the last to fill the sum. The checker tries every $0\le j<k$ and every nonconstant assignment of the two gains to those $k$ positions. The root omits its outgoing potential and has a single child. The checker verifies 3,053 nonroot intervals and 11 root intervals at maximum depth ten, as well as the leaf and singleton tests.

Together these bounds give (2) and put $p$ in $[0.66869,0.693]$.

## 2. Uniform variance powers

Use the cubic functions and coefficient $c$ of [powers.md, §3](powers.md), where $c$ denotes the tangency coefficient in this section only. Replace the two quadratic coefficients in the cubics by
$$
                              D=0.14,\qquad E=0.108.
$$
The verification covers 49 parameter intervals of width at most $0.0005$ from $0.66869$ to $0.693$. Write $h_*=-\log(1-p)$, $H_*=3h_*$, $s=\log3/(-\log p)$, and
$$
      Q(x)=1+3c(x-h_*)-E(x-h_*)^2,\qquad
      g(y)=1+c(y-H_*)+D(y-H_*)^2 .
$$
The comparison uses $P(x)=xQ(x)$ and $f(y)=yg(y)$. We verify $|c|<0.02$, $3<H_*<4$, $2<s<3$ and strict positivity of $f'$ by the discriminant test.

For a list of parts the [pair reduction](cutoff.md) requires $g(mx)\ge Q(x)$ for integers $m\ge1$. At $m=3$ the comparison is immediate. The **negative** discriminant of the quadratic difference at the other values is
$$
 (4DE h_*^2-c^2)(m-3)^2+4ch_*(m-3)(3mD+E).
$$
The checker verifies positivity at $m=1,2,4$. This suffices. For $m\ge4$ the two terms are positive or zero when $c\ge0$, with the first strictly positive. When $c<0$, divide by $(m-3)^2$ and use that $(3mD+E)/(m-3)$ decreases.

For the scalar comparison set $h=-\log(1-t)$, $H=\log(\lambda(1-t)/t)$ with reference $\lambda=p/(1-p)^4$. As before use the tangent bound
$$
     t^s\le W(t)=U t^2+V t^3,\qquad
     U=(3-s)/(3p^2),\quad V=(s-2)/(3p^3).
$$
For $0<t\le0.01$ take $Y=\log(79/t)>8$. Then $W(t)\le0.25 t^2$, $P(h)\ge0.70 t$ by the checked ranges, and $f(H)\le f(Y)\le0.16 Y^3$. Since $tY^3$ increases up to $0.01$ with final value less than $0.01\cdot9^3$, we have $P(h)>W(t)f(H)$ there.

On $[0.58,0.82]$ use the second derivative test of [powers.md](powers.md) with tangency at $p$. On the other two intervals from $0.01$ to $\lambda/(1+\lambda)$ use its outer test. The upper cut uses the **activity upper bound of the current parameter interval**. In order the three tests need 2,583, 911 and 2,104 scalar intervals in total. This proves the transfer estimate with $s$ as above and exponent $1-1/s=\log_3(3p)$, including at smaller activities for the same weights. The [clipping](powers.md) gives weights comparable to $\sqrt t$ as required by [defect.md](defect.md).

## 3. A longer parameter interval for curvature

Use the same ternary law, point $y=-73/500$, transform integrals on $[0,8]$ and finite approximations $A_{j,N}$ as in [arc.md](arc.md). The initial remainder bounds there apply throughout the longer parameter interval since $p/(1+p)<0.41$, $p-p/(1+p)<0.41$ and $3p>2$. The uniform convergence argument still applies since $3p^2$ stays above one by a fixed margin.

For the same 49 parameter intervals use the derivative evaluator from [arc.py](arc.py) on each frequency cell of width $1/64$. The 25,088 rectangles give
$$
       |\dot A_{0,N}|\le3.2,\qquad |\dot A_{1,N}|\le2.2,\qquad
                           \dot A_{2,N}\ge0.4
$$
for every $N\ge64$. They also bound the conditional moduli by $0.205$ on $[246/64,8]$. Since $a=3p<2.08$ and $(246/64)\cdot2.08<8$, the same shell proof with $w=0.205^{12}$ bounds the total tail of each integral by $2(8\cdot2.08)^3w/3<0.00002$.

Let $\delta=p-p_0\in[0,0.02431]$ where $p_0$ is the shifted ternary parameter. Integrating the finite derivative inequalities, passing to the uniform limit, and charging for the tails at both endpoints gives
$$
 \begin{aligned}
       \pi f_p(y)&>0.54106-0.00004-3.2\delta>0.46,\\
       |\pi f_p'(y)|&<0.01091+2.2\delta,\\
       \pi f_p''(y)&>0.000312+0.4\delta .
 \end{aligned}
$$
Here the initial bounds are those checked by [shift.py](../curvature/shift.py). The concave quadratic $0.46(0.000312+0.4\delta)-(0.01091+2.2\delta)^2$ is positive at both endpoints. Thus the limiting density has strictly positive log-curvature at $y$ throughout the activity interval in (2).

## 4. Deducing the order of the run

For the upper bound apply [defect.md, §6](defect.md) or [glue.md, §4](glue.md) with the comparisons of §2. All steps use only the transfer estimate over this interval, the strictly smaller exponent for the lower activity cutoff, and the Lipschitz and absolute-error bounds already proved.

For the lower bound repeat [fraction.md, §§3–4](fraction.md) and [bounded.md, §3](bounded.md), now using $m=\lceil(\log n)^4\rceil$ and the uniform variance exponent $b=0.667$ for the auxiliary pieces. Then $4(1-b)>1$, so the mean-ratio error $O(m^{b-1})$ and the joining cost per vertex have the required order $o(1/\log n)$. The core uses branching number three and has maximum degree four. Its uniform convergence applies throughout the new compact interval by the same bracketing and initial-level estimates, and §3 gives the required sign at the limiting activity. The [lattice transfer](profiles.md) is unchanged. This proves (1).

## Replay

Use Python 3.9 or later in this directory.

~~~
python3 -IB wide.py
python3 -IB degree.py
python3 -IB ../curvature/shift.py
~~~

[wide.py](wide.py) uses the previous rational and dyadic routines with new inputs. The finite comparisons are independent of the searches that supplied the rows and the three new trees. The asymptotic deductions require separate mathematical review.
