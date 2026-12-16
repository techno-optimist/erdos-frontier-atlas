# A whole activity interval with positive ternary curvature

Use the [branching limit](../curvature/limit.md) with $d=3$, central degree four, $q=p/(1+p)$ and $a=3p$. The central occupation probability is $q$. Let $f_p$ be the density of the limiting sum $S$. Put $y=-73/500$.

**Claim.** From the [shifted ternary calibration](../curvature/shift.md) $p_0=0.66869264\ldots$ through $p=0.67001$, inclusive,
$$
                  f_p(y) f_p''(y)-f_p'(y)^2>0 .
$$

This extends the single-point certificate in the parameter direction. It covers the full activity interval from $55.50118236\ldots$ to $56.5$ needed for the [fixed-rank power theorem](fraction.md).

## 1. An integral and its finite approximations

Let $X,Y$ denote the two conditional transforms at real argument $t$, $V=(1-p)X+pY$, and
$$
                     F_p(t)=(1-q)V^4+q X^4 .
$$
Write $A_j(p)$ for the integrals on $0\le t\le8$ of
$$
                   \Re\big((-{\rm i}t)^j e^{-{\rm i}ty}F_p(t)\big)
                                      \quad (j=0,1,2).
$$
Extending to infinity gives $\pi f_p^{(j)}(y)$. Our interval calculations use $p\in[0.66869,0.67001]$.

For $N\ge64$ begin at $x_N=t/(-a)^N$ with the pair
$$
                  1-{\rm i}q x_N,\qquad 1+{\rm i}(1-q)x_N .
$$
Apply $N$ times the map
$$
             (X,Y)\longmapsto \big(((1-p)X+pY)^3,X^3\big)
$$
to obtain approximations at $t$. The exact conditional transforms obey the same recursion from argument $x_j=t/(-a)^j$ to $x_{j-1}$. The approximations converge uniformly in the stated $t,p$ ranges. Indeed, at the initial argument the errors are $O(x_N^2)$ by the uniform second moments in [the variance formulas](../curvature/trees.md), since $3p^2$ stays above one by a fixed margin. Each $N$-fold map component is a homogeneous polynomial of degree $3^N$ with nonnegative coefficients summing to one. As both initial pairs have modulus at most $\sqrt{1+x_N^2}$ in each coordinate, the final errors are at most
$$
              O(3^N x_N^2)(1+x_N^2)^{(3^N-1)/2}=o(1).
$$

Thus the corresponding finite integrals $A_{j,N}$ converge uniformly to $A_j$. We will take parameter derivatives only of the **finite** integrals, and pass inequalities on increments to the limit.

## 2. Enclosing a derivative without subtracting close transforms

At argument $x=x_j$ write the approximants as
$$
         X=1-{\rm i}q x+x^2 R_0,\qquad
         Y=1+{\rm i}(1-q)x+x^2 R_1 .
$$
The normalized remainders begin at zero. Put
$$
         U=(1-p)R_0+pR_1,\qquad
         Z={\rm i}m+xR .
$$
For each step the two new remainders are
$$
       \frac{3R+3 Z^2+x Z^3}{a^2},
       \qquad (R,m)=(U,p-q)\quad\text{or}\quad(R_0,-q)
$$
respectively, by cubing. The formula extends to $t=0$.

Write a dot for the derivative with respect to $p$ at fixed $t$. Then $\dot x=-j x/p$ and $\dot q=(1+p)^{-2}$. At depth 64, for every $N\ge64$, both remainders obey
$$
                     |R_i|\le1,\qquad |\dot R_i|\le32 .           \tag{1}
$$
For a proof by induction inwards, all steps used here have $|x|\le1/512$, $|\dot x|\le0.04$ by $a>2$ and $j\ge64$. We have $|m|\le0.41$, $|\dot m|\le1$. Under (1) either input satisfies $|R|\le1$, $|\dot R|\le34$ by the mixture rule, so $|Z|\le0.42$ and $|\dot Z|\le1.11$. Thus the new modulus is at most
$$
              (3+3\cdot0.42^2+0.42^3/512)/4<1.
$$
The new derivative has modulus at most
$$
 \frac{2}{p}+
 \frac{3\cdot34+6\cdot0.42\cdot1.11+0.04\cdot0.42^3
                                   +3\cdot0.42^2\cdot1.11/512}{4}<32.
$$
These bounds prove (1).

## 3. A rectangular interval calculation

Run the standalone [arc.py](arc.py) with Python 3.9 or later.

~~~
python3 -IB arc.py
~~~

The arithmetic encloses a real number by $(m\pm w)/2^{60}$, using integer floors and outward error radii. For a product the numerator error before scaling back is bounded by $|m_1|w_2+(|m_2|+w_2)w_1$. For inversion use
$$
      |1/x-1/m|\le w/(|m|(|m|-w))
$$
on the integer scale before restoring the factors of two. The program adds two radius units for operations with rounding. Complex numbers use rectangles. A pair consisting of the value and its parameter derivative is propagated using the product rule.

Split the parameter range into four closed intervals of width $33/10^5$. Start at depth 64 with (1) and use the whole $t$ interval down to depth 12. Then work separately on each of 512 cells in $[0,8]$ of width $1/64$. Use the normalized remainders down to depth two. Reconstruct $X,Y$ and finish with two ordinary cubic iterations. The phase $e^{-{\rm i}ty}$ uses the Taylor terms through degree 24 and an additional error $2/2^{60}$ in each coordinate, justified by $(6/5)^{25}/25!$ since $|ty|\le6/5$.

On each cell the checker encloses the three parameter derivative integrands throughout that cell. Multiplying those intervals by $1/64$ and summing proves, for all $N\ge64$,
$$
       |\dot A_{0,N}|\le4,\qquad |\dot A_{1,N}|\le4,\qquad
                              \dot A_{2,N}\ge1/2.                \tag{2}
$$
This calculation also bounds both conditional approximants on $[15/4,8]$ in modulus by $0.13$. Uniform convergence gives this modulus bound for the limiting conditional transforms and gives the integrated form of (2) for $A_j$.

## 4. Extending the integral to infinity

The [shell estimate](../curvature/shift.md) applies uniformly. In detail $a\le2.02$ and $(15/4)\cdot 2.02<8$. The maximum conditional modulus $M(t)$ satisfies $M(t)\le M(t/a)^3$. Thus on $[8a^j,8a^{j+1}]$ the modulus of $F_p$ is at most $w^{3^j}$ where $w=0.13^{12}$. Divide by $a$ until reaching the seed interval, which takes at least $j+1$ divisions if the quotient is chosen in $[15/4,(15/4)a)$. Each integral tail in §1 is bounded by the one with weight $t^2$, giving at most
$$
                   2(8\cdot2.02)^3 w/3 <10^{-6},
$$
by a geometric bound with ratio at most $2.02^3 w<1/2$.

Put $\delta=p-p_0\in[0,0.00132]$. Apply (2) in integrated form from $p_0$ to $p$, allowing the tail error at both ends. The [starting bounds](../curvature/shift.md) then give
$$
 \begin{aligned}
        \pi f_p(y)&>0.541-4\delta>0.53,\\
        |\pi f_p'(y)|&<0.0109+4\delta,\\
        \pi f_p''(y)&>0.00035+\delta/2 .
 \end{aligned}
$$
The expression $0.53(0.00035+\delta/2)-(0.0109+4\delta)^2$ is concave and positive at both endpoints, proving the claim.

The finite calculations here bound a family of integrals. They need the initial sign estimates from [shift.py](../curvature/shift.py) and the branching-limit identities. No sampling assumption about the behavior between parameters is made.
