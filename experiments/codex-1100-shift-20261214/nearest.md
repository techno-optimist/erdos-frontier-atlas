# Nonbinary digits for the pinned experiment

This note checks the local inequality at every exponent $e\ge2$.
Take $\lambda=1/2$, $\mu=.05189292$, $\theta=.8842925$. We use
natural logarithms. Our target for the cost per digit is
$$
 (1-\mu)P_e+\mu I_e \le \tfrac72\theta\log(e+1),                 \tag{1}
$$
where $P_e$ bounds the pinned cost and $I_e$ bounds the independent
cost, **before** division by $7/2$. The proof allows arbitrary joint
laws of the digits of the first divisor pair.

We use the notation of [sides.md](sides.md). In the pinned experiment
$C$ is uniform on the layer of size $m$. The marks $J_i$ are independent
conditional on $C$, each drawn using only $C_i$. Draw $U$ from the
conditional law of $C$ given $J$, independently of $C$ given $J$.
The distribution of $C$ is allowed to couple the coordinates even
after this conditioning. As usual, $D=\min(C,U)$ and $V=|C-U|$.
Write $h=\log m$.

## 1. Which terms have to be bounded

For clarity the global calculation works as follows. We have
$$
 H(C,U)=h+H(U\mid J)+H(J\mid C)-H(J\mid C,U)
$$
and $H(U\mid J)=h+H(J\mid C)-H(J)$. Using
$$
 H(U\mid C,D)=H(U\mid C,D,J)+H(J\mid C,D)-H(J\mid C,U)
$$
in (2) of [sides.md](sides.md) gives
$$
 \begin{aligned}
 \tfrac72 h\le{}&
 H(Y)+H(Z)+H(V)+H(C\mid U,V)\\
 &+H(U\mid C,D,J)-\tfrac12 H(U\mid J)\\
 &+\tfrac32 H(J)-\tfrac72 H(J\mid C)
   +H(J\mid C,D)+H(J\mid C,U)+3\log2 .
 \end{aligned}                                                     \tag{2}
$$
Subadditivity and conditioning give the corresponding coordinate
bounds for the first and third lines. In particular $H(J\mid C)$
is exactly the **sum** of $H(J_i\mid C_i)$ by our channel choice,
as required for its negative sign. The second line is at most the
sum of the brackets
$$
 H(U_i\mid C_i,D_i,U_{<i},J)-\tfrac12 H(U_i\mid U_{<i},J).
                                                                    \tag{3}
$$
Here the conditioning retains the **entire** vector $J$.

In the independent experiment of [chain.md](chain.md), $U=A'$ or
$B'$ and the two costs are averaged. At exponent $e$ write $x=C_i$,
$u=U_i$, $b=e+1$. Each of the first three entropies costs at most
$\log b$. Given $u,|x-u|$ there are at most two values of $x$ and
only one when $u=0$. The averaged law of $u$ has mass at least $1/2$
at zero. Thus the fourth entropy costs at most $\tfrac12\log2$.
The independent bracket is at most $\tfrac12 H(u)$ by dropping
conditioning. Its average costs at most
$\tfrac12(\log2+\tfrac12\log e)$ by concavity, grouping all $e$
nonzero values. We may therefore take
$$
                   I_e=3\log b+\log2+\tfrac14\log e.              \tag{4}
$$

## 2. An adjacent mark for exponents 2 through 5

Mark the digit $x$ by $x-1$ with probability $\alpha_x$ and by $x$
otherwise, with $\alpha_0=0$. Conditional on $J_i=j$, both $x,u$
belong to $\{j,j+1\}$, restricted to $[0,e]$. Write $c_j=\Pr(x=j)$,
$$
 M_j=(1-\alpha_j)c_j,\qquad N_j=\alpha_{j+1}c_{j+1},\qquad N_e=0.
$$
Given the **whole** mark vector with $J_i=j$, write
$p=\Pr(x=j+1\mid J)$. Then $x,u$ are independent with the same
conditional law. Write
$d_j=\mathbb E[\mathbf1_{J_i=j}p(1-p)]$. The only atoms of
$(J_i,x,u)$ have masses
$$
\begin{array}{c|cc}
 J_i=j & u=j & u=j+1\\\hline
 x=j   &M_j-d_j& d_j\\
 x=j+1 &d_j& N_j-d_j .
\end{array}                                                       \tag{5}
$$
For $j=e$ keep only the top left entry, with $d_e=0$.
In particular $0\le d_j\le M_j$.

Given $J$, the digit $x$ is independent of $(U_{<i},u)$. When
$x=j+1$, the minimum identifies $u$. When $x=j$, the minimum gives
no information about $u$. Thus the conditional contribution in
(3) is $(1/2-p)H(u\mid U_{<i},J=\text{given vector})$, at most
$(1/2-p)_+\phi(p)$. Define
$$
 G(v)=\left(1-\frac1{2(1-v)}\right)_+\phi(v),\qquad G(1)=0,
$$
where $\phi$ denotes binary entropy. For $0<r<1/2$ set
$S=G'(r)$ and $T=G(r)-rS$. If $T+S\ge0$, then
$G(v)\le T+Sv$ throughout $[0,1]$. Indeed, on $[0,1/2]$ the
first factor in $G$ is nonnegative, decreasing and concave
while $\phi$ is nonnegative, increasing and concave. The second
derivative of their product is nonpositive in the interior, so the
tangent majorizes $G$ on that interval. On $[1/2,1]$ it suffices
to check the endpoints since $G=0$ there.

Choose such a tangent $(T_j,S_j)$ for each $j<e$. Multiply by $1-p$
and average over $J$, using
$\mathbb E[\mathbf1_{J_i=j}(1-p)]=M_j$. The total cost of (3) is
at most
$$
                      \sum_{j<e}(M_j T_j+d_j S_j).               \tag{6}
$$

## 3. Finite trial checks

For each exponent use the following channel and trial parameters,
in units of $10^{-5}$. Values in a row are in increasing index order.

| $e$ | $\alpha_1,\ldots,\alpha_e$ | $\bar c_0,\ldots,\bar c_e$ | $\bar d_0,\ldots,\bar d_{e-1}$ |
|---|---|---|---|
| 2 | 33517, 17266 | 41356, 35251, 23393 | 7984, 3080 |
| 3 | 51861, 23810, 32833 | 30254, 28629, 26547, 14570 | 8340, 3659, 3400 |
| 4 | 40037, 19734, 27568, 21182 | 23948, 22368, 23884, 19383, 10417 | 5561, 2990, 3636, 1713 |
| 5 | 44567, 18200, 33067, 23969, 23678 | 19598, 18740, 19027, 19418, 15578, 7639 | 4957, 2229, 3860, 2519, 1411 |

Use $r_j=\min(.27,\bar d_j/\bar M_j)$ for (6). Make a trial
distribution $w$ by (5) using $\bar c,\bar d$. Every allowed atom
has positive trial probability. For an atom $(j,x,u)$ put
$a=\min(x,u)$ and $v=|x-u|$. Under $w$, let $R$ be the equal
mixture of the laws of $a$ and $a+e-x$, let $W$ be the law of $v$,
and $Q$ the law of $j$. Use the cost
$$
 \begin{aligned}
 L_{j,x,u}={}&-\log[R(a)R(a+e-x)W(v)]-\tfrac32\log Q(j)\\
  &-\log[\Pr_w(x\mid u,v)\Pr_w(j\mid x,a)\Pr_w(j\mid x,u)] .
 \end{aligned}                                                   \tag{7}
$$
Indeed $Y_i,e-Z_i$ are $a,a+e-x$ in some order. The trial entropy
inequality gives the desired bound on all positive terms in the
first and third lines of (2) by taking the expectation of (7) under
the **actual** law (5). This explicitly charges all three conditional
entropies even when different adjacent pairs use the same digit.
The remaining negative term contributes
$-\tfrac72\sum_x c_x\phi(\alpha_x)$ exactly.

For $j<e$ set
$$
 \Delta_j=L_{j,j,j+1}+L_{j,j+1,j}-L_{j,j,j}-L_{j,j+1,j+1}+S_j .
$$
Take $T_e=\Delta_e=0$. Combining (5) to (7) and using $d_j\le M_j$
gives an upper bound $\sum_x c_x B_x\le P_e=\max_x B_x$ where
$$
 B_x=(1-\alpha_x)[L_{x,x,x}+T_x+(\Delta_x)_+]
      +\alpha_x L_{x-1,x,x}-\tfrac72\phi(\alpha_x).               \tag{8}
$$
Omit the term with index $-1$ at $x=0$. Evaluating both endpoints
in (8) avoids any sign assumption on $\Delta_x$.

## 4. One diagonal trial for every $e\ge6$

Choose $J_i=x$. This forces $x=u$, $v=0$ and (3) vanishes.
Only $H(Y_i)+H(Z_i)+\tfrac32 H(x)$ remains. Give $x=e$ trial
probability $p=.046$ and spread the rest equally over the other
$e$ digits. Use the same trial for $Y_i,e-Z_i$ with $p$ replaced
by $r=(1+p)/2$, since one digit is $e$ and the other is $x$.
This gives
$$
 P_e=\max\left\{-\log\frac{r(1-r)}e-\tfrac32\log\frac{1-p}e,
                 -2\log r-\tfrac32\log p\right\}.
$$
The first expression dominates at $6$ and increases with $e$.
As a function of $\log(e+1)$ its slope is at most $(5/2)(7/6)$.
The slope of (4) is at most $3+7/24$. Their mixture has slope
strictly below $(7/2)\theta$. Thus the positive margin in (1) at
$e=6$ suffices.

Run the self-contained check with

~~~sh
python3 -IB nearest.py
~~~

The replay brackets logarithms by extracting powers of two to get
$1\le z\le2$, then using $y=(z-1)/(z+1)$ and 24 terms of the series
$\log z=2\sum_{i\ge0}y^{2i+1}/(2i+1)$. The tail is between zero
and $2y^{49}/(49(1-y^2))$. The margins in (1) in millionths,
rounded down, are $2034,24339,76080,111583,30201$ for $e=2,\ldots,6$
respectively. Every supporting line used in (6) has value above
$.01$ at $1$. As controls, $r=.3$ makes that value negative,
and $\mu=.1$ fails the sufficient comparison (8) at exponent two.
