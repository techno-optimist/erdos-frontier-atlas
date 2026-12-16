# Strongly unequal costs in the finite pattern problem

Use the [finite optimization](support.md). At a binary vertex and its two children the product of the three positive labels is either required to be one (the subcubic class) or allowed to be at least one (the larger class). Unary vertices have no constraint on their child. Positions start with one at the root. For each leaf use the sum of the odd-position labels on its path times $x+\theta$ plus the sum of the even-position labels times $x$, including both endpoints. Let $F_\theta(x)$ be the infimum of the expected cost divided by the entropy in bits, over finite patterns and leaf laws of positive entropy.

Put
$$
       K=\frac{2(x+\theta)}x,\qquad F_*=3x(K/8)^{1/3},\qquad
       c_0=\frac{\log 2}3,\qquad
       \omega=\exp\{-c_0(K+2/\sqrt K)\}.
$$

**Results.** For $K\ge64$ (cost ratio at least $32$) the two classes give exactly the same $F_\theta(x)$. As $K\to\infty$, in either class,
$$
          \frac{F_\theta(x)}{F_*}
                  =1-\frac{2\omega}{\log 2}+O(K^2\omega^2).         \tag{1}
$$
The value $F_*$ is the best rate for one binary root and two leaves. It strictly exceeds $F_\theta(x)$ for every finite $K$. A small extra branch affects the rate even at very unequal costs.

For the support criterion this implies $F_\theta(x)\sim (3/4^{1/3})\theta^{1/3} x^{2/3}$ uniformly on $0<x\le1$ as $\theta\to\infty$. Consequently $\int_0^1 dx/F_\theta(x)\sim 4^{1/3}\theta^{-1/3}$ and $X_\theta(C)=0$ for all sufficiently large $\theta$ at fixed $C>0$. In particular, in the notation of the support criterion an attainable interval touching either endpoint of the full range is a point.

## 1. Normalization and a rare branch

At odd positions use a label $K^{-2/3}X$ and at even positions a label $K^{1/3}Y$. The product of the new variables at each binary vertex and its children must be at least one for an odd parent and at least $K$ for an even parent, with equalities in the subcubic class. The costs are $F_*X/3$ and $2F_*Y/3$. For a trial denominator $f$ write $c=c_0 F_*/f$. Use weights $e^{-cX}$ at odd vertices and $e^{-2cY}$ at even vertices. The sum of path products over leaves is at most one for every pattern if and only if $f\le F_\theta(x)$, by the entropy identity (4) of [the support argument](support.md). We call this sum the mass. A pattern with one leaf satisfies the inequality automatically. It suffices to work with odd roots, since a unary vertex with arbitrarily small label can change parity in either direction.

An odd root of value $1$ over even leaves both of value $1$ gives mass $2e^{-3c}$. The elementary comparison in §3 shows that no odd root over two leaves gives mass above one at $c=c_0$. Thus the single-split value is exactly $F_*$. A starting unary step followed by a split of the other parity cannot improve this. Indeed, swapping the two costs multiplies the optimal single-split value by $((x+\theta)/x)^{1/3}\ge1$ by the same normalization.

Here is a finite recursion that improves the single split. Start with an odd leaf of value $1$. At each step put a new odd root of value $1$ above two even vertices of value $1$. Each even vertex has two odd children, the root of a copy of the previous pattern and an additional vertex of value $K$ carrying two even leaves of value $1/\sqrt K$. All constraints are equalities. The masses satisfy
$$
           m_0=e^{-c},\qquad
           m_{j+1}=2e^{-3c}\big(m_j+g_c(K)\big),\qquad
           g_c(k)=2e^{-c(k+2/\sqrt k)} .
$$
If $2e^{-3c}(1+g_c(K))>1$, the affine iteration starting at $m_0$ eventually exceeds one. Thus the critical value $c_*=c_0 F_*/F_\theta(x)$ strictly exceeds $c_0$. For large $K$ it is at least
$$
                   c_0+\tfrac23\omega-O(K\omega^2).                \tag{2}
$$
Indeed the decreasing left side equals one at the solution $c=c_0+\frac13\log(1+g_c(K))$, for which $0<c-c_0\le 2\omega/3$ and $g_c(K)=2\omega+O(K\omega^2)$.

## 2. Why slack in the product constraints does not help at large $K$

Work with $c_0\le c\le 2/5$ and $K\ge64$. Suppose a pattern in the class with inequalities violates the mass bound, and let $h$ be the least such height allowing either initial parity. For height at most $j$ let $U_j(X),V_j(Y)$ be the suprema of mass in the larger class with fixed root variable and odd or even initial parity. At $j<h$ they are at most one. At $j\le h$ unary steps can be discarded since they give no more than a leaf. The binary recursion and the leaf option give
$$
 U_j(X)\le2e^{-cX},\qquad V_j(Y)\le2e^{-2cY}.
$$
Raising a root variable preserves feasibility while leaving the children fixed. In particular
$$
             U_j(X')\ge e^{-c(X'-X)}U_j(X)\qquad(X'\ge X),         \tag{3}
$$
and similarly for $V_j$ with $2c$. We use repeatedly the elementary comparison
$$
 \sup_{uv\ge s^2}\left(e^{-a u}+e^{-a v}\right)
                  =\max(1,2e^{-a s})\qquad(a,s>0).
$$
Indeed one may take $u=s e^t$, $v=s e^{-t}$ with $t\ge0$. The derivative has the sign of $as\sinh t-t$, with at most one change from negative to positive. On a bounded interval the maximum occurs at an endpoint.

### Even roots

We claim that $V_j(Y)\le e^{-cY}$ and $V_j$ is nonincreasing, at every height $j\le h$. Both properties are immediate for leaves. At a binary root with $Y\ge3$ the crude bound suffices for the first property. Otherwise the two odd children have values $X\le Z$ with $XZ\ge T=K/Y>9$. If $X\le3$ their masses sum to at most
$$
              1+2e^{-cT/3}\le1+cY\le e^{cY}.
$$
Indeed $6/(e c_0^2)<64$ and $t e^{-t}\le1/e$. If $X\ge3$, the sum is bounded by $2(e^{-cX}+e^{-cZ})$. Its maximum under these constraints occurs at $X=3, Z=T/3$ or $X=Z=\sqrt T$, by the endpoint comparison. The former case was just handled since $2e^{-3c}\le1$. For the latter, $Y+\sqrt{K/Y}\ge3(K/4)^{1/3}>6$ implies $4e^{-c\sqrt T}\le e^{cY}$. Applying the root factor proves $V_j(Y)\le e^{-cY}$.

To show monotonicity, consider only child sums $S=U_{j-1}(X)+U_{j-1}(Z)>1$ since otherwise a leaf suffices. Then $X<6$ by the crude exponential bound. Lower $Y$ to $Y'=Y/(1+\delta)$, with $0<\delta\le1/100$, increasing $Z$ to $(1+\delta)Z$. By (3) and Jensen's inequality the new sum is at least
$$
                  S\exp\{-c\delta Z U_{j-1}(Z)/S\}.
$$
The exponent loss is covered by the gain $2c\delta Y'$ at the root. Indeed
$$
 \frac{Z U_{j-1}(Z)}{S}
 \le2Z e^{-cZ}
 \le \frac{6Y}K\cdot\frac{8}{e^2c_0^2}
 <\frac{126}{64}Y < 2Y',
$$
using $1/Z\le XY/K$. Arbitrary decreases follow by subdividing. The leaf alternative also increases.

### Odd roots

Only children with values at most $16$ are needed. If $X\le6$ and a child has value $Y\ge16$, the other has value at least $1/(6Y)$. The sum is therefore at most
$$
                 e^{-c/(6Y)}+2e^{-2cY}\le1,
$$
since $1-e^{-c/(6Y)}\ge0.9c_0/(6Y)$ and $2Y e^{-2c_0Y}\le32e^{-32c_0}<0.9c_0/6$. If $X\ge6$, two equal leaves $1/\sqrt X$ give a sum at least $2e^{-4/(5\sqrt6)}>1+2e^{-32c_0}$, better than any pair with a child of value at least $16$.

Furthermore $U_j(X)$ is nonincreasing for $X\ge1$. This holds trivially for leaves. In a binary choice take $YZ=1/X$ by even-root monotonicity. Write $a=V_{j-1}(Y)$, $b=V_{j-1}(Z)$ and order the children so that $Ya\le Zb$. Decrease $X$ to $X'=X/(1+\delta)\ge1$ and increase $Y$ to $(1+\delta)Y$. The sum is at least $(a+b)\exp(-2c\delta Ya/(a+b))$ by (3) and Jensen. The root gain $c\delta X'$ in the exponent covers the loss since
$$
             \frac{2Ya}{a+b}\le\frac{2\sqrt{YZab}}{a+b}
                       \le\sqrt{YZ}=1/\sqrt X\le X'.
$$
The increased child need not stay below $16$ for this comparison in the larger class.

### Equality of the tests

Inductively, the same suprema are obtained under exact product equalities for all odd root values and for even root values through $16$. At an odd binary vertex restrict to children through $16$, then decrease one child until the product is exact, using even-root monotonicity. At an even vertex with $Y\le16$, we have $XZ\ge K/Y\ge4$. Decrease the larger child until the product is exact or the two children are equal. In the latter case, if necessary decrease both to $\sqrt{K/Y}$. All changed odd children stay above one. Thus odd-root monotonicity applies. In both cases the resulting child masses can be approached under exact product constraints by induction, without needing any supremum to be attained.

At the first violating height no even root can violate, by the bound for $V_j$. An odd violation therefore gives an equality-class violation. This proves equivalence of the tests throughout $[c_0,2/5]$. At $c=2/5$ even the odd root cannot violate, since by the exponential bound on $V_{h-1}$ and the elementary comparison above its mass is at most
$$
 e^{-cX}\max(1,2e^{-c/\sqrt X})\le1.
$$
Indeed $X+1/\sqrt X\ge3/2^{2/3}$ and $(2/5)\cdot 3/2^{2/3}>\log2$. Both critical values are therefore inside the interval and coincide.

## 3. A pair of upper weights

Take
$$
              c=c_0+\tfrac23\omega+C_2 K^2\omega^2 .
$$
We construct upper bounds $U(X),V(Y)$ in the class with inequalities. The constants below are absolute. We first fix a sufficiently large $C_1$ and then choose $C_2$ sufficiently large in terms of it. For this asymptotic argument take $M=8$, $Y_0=100$. For $k=K/Y$ define
$$
 V(Y)=\min\{1,e^{-2cY} B(Y)\},\qquad
 B(Y)=
 \begin{cases}
 1+g_c(k)+C_1 k^2 e^{-2ck},&|Y-1|\le1/4,\\
 1+2e^{-ck/M},&0<Y\le Y_0,\ |Y-1|>1/4,\\
 2,&Y>Y_0.
 \end{cases}
$$
Set
$$
      U(X)=e^{-cX}\max\{1,\sup_{YZ\ge1/X}(V(Y)+V(Z))\}.
$$
We will show $U\le1$ and $V(Y)\ge e^{-2cY}(U(X)+U(Z))$ whenever $XYZ\ge K$. These bounds then apply to every finite pattern by induction, including unary steps and leaves.

### Odd parent

For some absolute $a>0$, independently of the fixed constants $C_1,C_2$ once $K$ is sufficiently large, we claim
$$
                U(X)\le1,\qquad
                U(X)\le1-a\min\{(X-1)^2,1\}\quad(X\ge1).            \tag{4}
$$
For $X\le10^{-4}$ at least one child has value $\ge1/\sqrt X$, so their sum is at most $1+2e^{-2c/\sqrt X}\le e^{cX}$. For $X\ge M$ the crude bound $2e^{-cX}$ suffices. Otherwise a child larger than $Y_0$ gives a fixed strict gap by $e^{-10^{-4}c_0}(1+2e^{-2c_0Y_0})<1$. The remaining arguments lie in a fixed compact set, with $1/(MY_0)\le Y,Z\le Y_0$.

On this compact set $B(Y),B(Z)$ tend uniformly to one with exponentially small errors. In the limiting comparison
$$
      e^{-c_0 X}(e^{-2c_0 Y}+e^{-2c_0 Z})\le1\qquad(XYZ\ge1)
$$
equality is possible only at $(1,1,1)$. Indeed, for $Y=s e^v,Z=s e^{-v}$ and $v\ge0$, the sum of the child terms has supremum over $v$ equal to $\max(1,2e^{-2c_0s})$. Its derivative has the sign of $2c_0s\sinh v-v$, with at most one change from negative to positive. Now $X+2s\ge3$. Near equality the gap is at least a constant times
$$
                    D^2=(X-1)^2+(Y-1)^2+(Z-1)^2.
$$
Indeed the second derivative in $v$ is strictly negative at $s=1,v=0$, while $X+2s-3\ge X+2/\sqrt X-3+2(s-1/\sqrt X)$, with the first difference having a positive quadratic term at $X=1$.

For $D\ge1/K$ the exponential errors are absorbed by this gap and compactness away from equality. For $D<1/K$ we have, for either child,
$$
          B(Y)\le1+g_c(K)+O(K\omega D)+O(C_1 K^2\omega^2).
$$
This follows by the mean value theorem, since $K/Y=K+O(1)$ and $g'_c$ is $O(\omega)$ there. At $c$ in place of $c_0$ the unperturbed maximum near equality is $2e^{-3c}$ with the same quadratic gap up to an absolute factor, by the same calculation. The term $O(K\omega D)$ consumes at most half that gap plus $O(K^2\omega^2)$. Finally
$$
   2e^{-3c}(1+g_c(K))
         \le e^{-2\omega-3C_2 K^2\omega^2}(1+2\omega)
         \le e^{-3C_2 K^2\omega^2}.
$$
Taking $C_2$ sufficiently large gives (4).

For $Z$ tending uniformly to infinity we also have
$$
                      U(Z)\le g_c(Z)(1+2e^{-2cK}).                  \tag{5}
$$
Indeed the equal-child value $2e^{-2c/\sqrt Z}$ tends to two. If either child is at least $1/(2M)$ the sum has a fixed gap from two for large $K$, by the definition of $V$. For two smaller children the multiplier $B$ is at most $1+2e^{-2cK}$, and the equal pair maximizes the unperturbed sum by the preceding derivative test.

### Even parent

For $Y>Y_0$ use $U\le1$. Otherwise an improving pair with $X\le Z$ has $X<M$ and $Z\ge k/X\ge k/M$, where $k=K/Y$. Thus $U(X)+U(Z)\le1+2e^{-ck/M}$. The cap by one in the definition of $V$ causes no issue, since $2e^{-cK/(MY)}\le 2cY$ uniformly on $0<Y\le Y_0$ for large $K$.

It remains to prove the sharper bound near $Y=1$, where $4K/5\le k\le4K/3$. By (5) and monotonicity of $g_c$ at large arguments,
$$
                  U(Z)\le g_c(k/X)(1+2e^{-2cK}).
$$
If $X\le1$, use $g_c(k/X)\le g_c(k)$. If $X\ge1+1/k$, (4) gives a loss of at least $a/k^2$, more than $U(Z)$ for large $K$. In between write $w=X-1\le1/k$. The mean value theorem on $[k-1,k]$ gives
$$
            U(X)+U(Z)
                \le1+g_c(k)-a w^2+O(k e^{-ck}w)+O(e^{-2ck}).
$$
The last error includes $O(e^{-ck-2cK})$. Maximizing the quadratic proves the desired bound $1+g_c(k)+C_1 k^2 e^{-2ck}$ for an absolute $C_1$. In particular the choice of $C_1$ depends only on the absolute gap $a$ and uniform derivative estimates for $c\in[c_0,2/5]$. We may then fix $C_2$ as in the odd-parent argument.

This proves $c_*\le c_0+\tfrac23\omega+O(K^2\omega^2)$. Together with (2) and $F_\theta(x)/F_*=c_0/c_*$ it yields (1).

## 4. An exponentially small endpoint correction

Use the [endpoint ratio notation](ratios.md), now letting $c$ denote the activity multiplier in $\lambda_n\sim c(\log n)^3$. Set $b=\log2$, $a=2b/3$, $C=1/(bc^{1/3})$. Write
$$
       J(\theta)=\int_0^1\frac{dx}{F_\theta(x)},\qquad
       J_*(\theta)=4^{1/3}\int_0^1\frac{dt}{(\theta+t^3)^{1/3}},
$$
where $J_*$ replaces $F_\theta$ by $F_*$ and uses $x=t^3$. Both decrease continuously from infinity to zero for $0<\theta<\infty$, by direct inspection of $J_*$ and the identity $J(\theta)=I(1/\theta)$ in [the ratio proof](ratios.md). Define $\theta_c,\theta_c^*$ by $J(\theta_c)=J_*(\theta_c^*)=C$. The supremum of the upper-to-lower endpoint ratio for nonconstant limits is $1+\theta_c$. Since the extra branch strictly improves the one-split rate, $\theta_c>\theta_c^*$ for every $c$.

The two degree regimes have the same $\theta_c$ for large $c$, since they have the same $J$ for $\theta\ge31$. In either regime, as $c\to\infty$,
$$
 \begin{aligned}
     \theta_c^*&=4cb^3-\tfrac14+O(1/c),\\
     \theta_c-\theta_c^*&=
        \frac{3e^{-a\theta_c^*}}{4^{1/3} b^2}
        \left(1-\frac{\sqrt2\,b}{3\sqrt{\theta_c^*}}+O(1/c)\right).
 \end{aligned}                                                      \tag{6}
$$

Indeed expanding the integrand gives $J_*(\theta)=(4/\theta)^{1/3}(1-1/(12\theta)+O(\theta^{-2}))$, proving the first estimate by cubing. Also $J_*'(\theta)=-(4^{1/3}/3)\theta^{-4/3}(1+O(\theta^{-1}))$. To compute the residual use $y=\theta/x$, so $K=2(1+y)$. By (1),
$$
 \begin{aligned}
 J(\theta)-J_*(\theta)
    &=\frac{2}{3b}\int_\theta^\infty
        y^{-4/3} e^{-ay}
        \left(1-\frac{\sqrt2\,b}{3\sqrt y}+O(y^{-1})\right)\,dy\\
    &=\frac{\theta^{-4/3}e^{-a\theta}}{b^2}
         \left(1-\frac{\sqrt2\,b}{3\sqrt\theta}+O(\theta^{-1})\right).
 \end{aligned}
$$
Here $4^{1/3}e^{-a}=1$, and the second line follows by integration by parts. Both thresholds are asymptotic to $4cb^3$. Applying the mean value theorem to $J_*(\theta_c^*)-J_*(\theta_c)=J(\theta_c)-J_*(\theta_c)$ first gives $\theta_c-\theta_c^*=O(e^{-a\theta_c^*})$. Substituting this back gives (6).

## Optional check

Run the [rational checks](asymmetric.py) with Python 3.9 or later.

~~~
python3 -IB asymmetric.py
~~~

The script bounds the elementary constants in §§2–3 using Taylor polynomials with rational remainders. It independently sums leaf weights of 40 small patterns from §1 with square $K$ and rational $\exp(-c/\sqrt K)$, checking every product constraint and the affine recurrence. The unbounded-height and asymptotic arguments are analytic.
