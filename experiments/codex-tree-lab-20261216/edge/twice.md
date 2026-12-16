# The midpoint penalty at degree four is exactly one third

Use the [support theorem](support.md) and [midpoint formula](geometry.md). Take $\lambda_n\sim c(\log n)^3$ for fixed $0<c<\infty$. Put
$$
       C=\frac1{c^{1/3}\log 2},\qquad \rho=e^{-C},\qquad
       \Gamma=\frac{h_{\Delta-1}}6 .
$$
Let $l,u$ be the support endpoints of a possible limiting law of $(\alpha-X)\log\log n/(\Gamma n)$ on forests. Here $\alpha$ is the independence number and $X$ the size of a random independent set weighted by $\lambda_n^X$. Set $\xi=|l+u-1|$.

**Consequence for every degree cap $\Delta\ge4$, including unrestricted degree.** The sharp inequality of the form in [the location bound](skew.md) is
$$
                       u-l+\frac{\rho}{3}\xi\le\rho .
$$
For fixed $c$, the largest width at prescribed $\xi$ has expansion
$$
             \frac{\max(u-l)}{\rho}
                =1-\frac{\xi}{3}-\frac{8\sqrt3}{27}\xi^{3/2}
                       +O(\xi^2)\qquad(\xi\downarrow0).             \tag{1}
$$

The finite optimization behind this statement has a simple answer on a whole interval. The proof uses an analytic comparison at equality and an [integer calculation](twice.py) elsewhere. It does not require the limiting-law theorem for the optimization itself.

## 1. The alternating formula

Use [finite patterns](pattern.md), with positive vertex labels. At each binary vertex the product of its label and both children's labels is at least one. There is no condition at unary vertices. Give the leaves probabilities of positive entropy in bits. Let $G(p)$ be the infimum of the expected path cost divided by this entropy, with prices $p,1,p,1,\ldots$ on successive labels including the root and leaf. Then
$$
 G(p)=
 \begin{cases}
       (p+1)/2 & 1\le p\le2,\\
       (27p^2/32)^{1/3} & 2\le p\le25/12 .
 \end{cases}                                                       \tag{2}
$$
The first line also holds when the binary products must be exactly one, as at degree three.

Complete binary trees with uniform leaves and all labels one give the first upper bound in the limit of increasing height. For $p=2s\ge2$ alternate labels $s^{-1/3},s^{2/3}$. The two binary products are $s,1$ and the limiting cost per bit is $3s^{2/3}/2$, giving the second upper bound. For $p>2$ it is strictly below $(p+1)/2$ since $4(p+1)^3-27p^2=(p-2)^2(4p+1)$. At $p=1$ we have equality in the first bound by [the symmetric estimate](support.md). Concavity of $G$ as an infimum of affine functions therefore reduces the proof to the lower bound on the second interval, including $p=2$.

## 2. Two functions that certify the lower bound

Write
$$
 q=\tfrac23\log2,\quad r=2q,\quad R=241/240,\quad h=\log R,\quad
 \sigma=R^{10},\quad d=R^{-106},\quad b=e^{-qd},\quad A=R^{18}.
$$
For $p=2s$ with $1\le s\le25/24<\sigma$ use labels $s^{-1/3}a$ at odd positions and $s^{2/3}y$ at even positions. With trial denominator $3s^{2/3}/2$ each vertex contributes a factor $2^{-\mathrm{cost}/\mathrm{denominator}}$, namely $e^{-ra}$ or $e^{-qy}$. At an odd binary vertex with children $y,z$ we have $ayz\ge1/s\ge1/\sigma$. At an even vertex with children $a,x$ we have $yax\ge1$.

Define a small correction in logarithmic coordinates by
$$
       D(t)=\left(\frac{\max(0,\min(t/h,165)-36)}{1000}\right)^2.
$$
Take
$$
 \begin{aligned}
 V(y)&=\begin{cases}
         e^{-qy} & y\le d,\\
         b & d\le y\le1,\\
         b\exp\{-q(y+2/\sqrt y-3+D(\log y))\} & y\ge1 ,
       \end{cases}\\
 B(y)&=e^{qy}V(y),\\
 U(a)&=e^{-ra}\max\left(1,\sup_{y>0}
                  \{V(y)+V(1/(\sigma ay))\}\right).
 \end{aligned}                                                     \tag{3}
$$
Here $V$ is nonincreasing, $0<V\le1$, and $B$ is nondecreasing from one. Indeed $1/241<h<1/240$, $0\le D<1/50$ and, off its breakpoints, $0\le D'<0.07$ and $0\le D''<1/8$. Where $D'$ is positive we have $y<R^{165}<2$, so $D'(\log y)<1/\sqrt y$. For $y\ge1$ one can write
$$
                  B(y)=4b\exp\{-r/\sqrt y-qD(\log y)\}.
$$

We prove
$$
       U(a)\le1,\qquad U(a)+U(x)\le B(1/(ax))\qquad(a,x>0).         \tag{4}
$$
Then the sum over leaves of the products of factors along their paths is at most $U(a)$ at an odd root or $V(y)$ at an even root. Induct from leaves. A unary step uses only the upper bound one on its child. An odd fork uses (3) and monotonicity of $V$, an even fork uses (4) and monotonicity of $B$. The [entropy identity](support.md) now gives the desired lower bound.

The flat part of $V$ allows a whole interval of $s$ despite the changing product constraint. In finding these weights, using $D=0$ gave a useful comparison at $s=1$ but failed a test at some larger $s$. The correction lowers the contributions of larger even labels while preserving the equality case at one.

## 3. The tails and the equality case

The numerical constants used here follow from the rational bounds in the checker. In particular $0.46<q<0.463$, $0.29<qd<0.301$, $0.74<b<0.75$, $\sigma<1.043$ and $rA<1$. The bounds on $b$ follow for instance by the alternating series through degrees five and four at $0.301$ and $0.29$ respectively.

For $a\le1/400$ one child in (3) is at least $1/\sqrt{\sigma a}$. Since $V(y)\le 3e^{-qy}$ for $y\ge1$, the sum is at most
$$
          1+3e^{-q/\sqrt{\sigma a}}\le1+a/4 .
$$
For the last inequality the ratio of the exponential to $a$ increases up to $1/400$, where the exponent is below $-9$. Use $e^3>20$ by the positive series through degree eight. Thus $U(a)\le e^{-(r-1/4)a}\le1-a/2$. For $a\ge20$ use $U(a)\le2e^{-ra}$. On $[1/400,20]$ we check $U\le0.999$ below. This proves the first part of (4).

For the second, suppose $a\le x$. When $ax\le1/8$, $B(1/(ax))\ge B(8)>2$ since $r/\sqrt8+q/50<0.34$ and $4(0.74)e^{-0.34}>2$. If $x\ge20$ and $ax\ge1/8$ then
$$
             U(x)\le2e^{-rx}<\min(0.001,1/(16x))\le1-U(a).
$$
So we need only $a,x\in[1/160,20]$.

There is a central region in which no strict numerical margin is possible. First observe that
$$
                        U(a)\le 2b e^{-ra}\qquad(a\le A).           \tag{5}
$$
The supremum inside the maximum in (3) is nondecreasing in $a$, so check at $A$. If both children are at least $d$ their sum is at most $2b$. If a child is at most $d$ the grid check below gives a sum below $1.48<2b$.

Now suppose $\max(a,x)\le A$ and $ax\ge R^{-36}$. Then $D(\log(1/(ax)))=0$ and
$$
                 B(1/(ax))\ge 4b e^{-r\sqrt{ax}} .
$$
This is equality for $ax\le1$. For $ax>1$ use $B(y)\ge b e^{qy}$ for $y\le1$ and $1/(ax)+2\sqrt{ax}\ge3$. The function $t\mapsto e^{-r e^t}$ is concave up to $\log A$ because $rA<1$. Apply (5) and Jensen's inequality to $\log a,\log x$ to obtain (4) throughout this region.

## 4. Why the remaining grid checks imply continuous inequalities

Use the logarithmic functions
$$
               v(t)=V(e^t),\qquad u(t)=U(e^t),\qquad
               P(t)=B(e^t).
$$
On a grid interval of length $h$, rounding an argument to its endpoints with unchanged mean gives an expectation equal to chord interpolation. If a function has second derivative at least $-M$ and only upward derivative jumps, the value before rounding is at most this expectation plus $Mh^2/8$. This follows by adding $Mt^2/2$ to make the function convex and using variance at most $h^2/4$. The corresponding lower bound holds for second derivative at most $M$ and downward jumps. For two arguments use joint unbiased rounding so their sum also goes to adjacent grid points with its mean unchanged. For example, mark consecutive half-open intervals of the two fractional lengths in grid units and round a coordinate upward when its interval hits a uniformly shifted integer lattice.

The following are the curvature bounds needed here.

* $v'\ge-3/e$ and $v''\ge-2$ away from breakpoints. On $t>0$, with $z=q e^t$, the negative log derivative is between zero and $z$, and its derivative is at most $3z/2+q/8$. Use $v\le\min(1,3e^{-z})$. On $t<0$ use the constant or exponential formula. At $-106h$ and $165h$ the derivative jumps upward. It is continuous at the other joins.
* $u(t)+2t^2$ is convex. For a fixed child log-label $w$ put $z=r e^t$ and $m=-t-\log\sigma-w$. The second derivative of $e^{-z}(v(w)+v(m))$ is
  $$
       e^{-z}\big((z^2-z)(v(w)+v(m))+2zv'(m)+v''(m)\big)
                     \ge -2-(2+6/e)/e>-4 .
  $$
  Any derivative jumps are upward. This lower bound also works for the leaf alternative. After adding $2t^2$ the supremum preserves convexity.
* $P''\le1$ **within each grid interval**. For $t<0$ use the constant or $b\exp(qe^t)$, whose second derivative is at most $b e^q(q^2+q)<1$. For $t>0$ the log derivative is $q(e^{-t/2}-D'(t))$ and its derivative is at most $-q e^{-t/2}/2$. Since $q<1/2$ this gives $P''\le0$. All breakpoints are grid points.

Set $v_i=v(ih)$ and $P_i=P(ih)$. At a grid point $ih$ of the odd root the two children's arguments sum to $(-i-10)h$. Round them jointly, preserving that sum exactly. Thus
$$
 u(ih)\le e^{-rR^i}
       \left(\max\left(1,\sup_{j+k=-i-10}(v_j+v_k)\right)
                                           +\frac{h^2}2\right).    \tag{6}
$$
When a child index is at least $1100$, its label exceeds $72$, giving $v_j<10^{-10}$. The sum there is at most $1+10^{-10}$. The same joint rounding for the restricted check in (5) keeps the smaller child's index at most $-106$. Use $i=18$ in that check.

The [script](twice.py) bounds $u(ih)$ from above by $u_i^+$ from (6) for $-1540\le i\le770$. On $[1/400,20]$ the two adjacent grid indices lie in this range. Adding $h^2/2$ to the largest $u_i^+$ bounds $U$ throughout that interval by $0.999$.

For the remaining pair comparison, round $\log a,\log x$ jointly. For $a,x\in[1/160,20]$ their indices belong to $[-1310,770]$. If either label is at least $A$ then at least one rounded index is at least $18$. If $ax\le R^{-36}$ then the rounded indices sum to at most $-36$. Thus outside the central region it suffices to verify
$$
               P_{-i-j}-u_i^+-u_j^+\ge \frac{9h^2}{8}
                  \quad\text{if }\max(i,j)\ge18\text{ or }i+j\le-36.
$$
Indeed the two upper errors for $u$ cost $h^2/2$ each and the lower error for $P$ costs $h^2/8$. This proves (4).

### Replay

Run `python3 -IB twice.py` with Python 3.9 or later. The script replaces $h$ by $1/240$ in error terms. It brackets $q$ by the positive series for $\log 2=2\operatorname{artanh}(1/3)$ with a geometric tail. Multiplication and division with outward rounding bound $R^i$ in units of $10^{-25}$. Integer square roots give lower or upper bounds on $\sqrt{R^{-i}}$ in the same units. Every needed exponential with nonnegative argument is bounded below by a positive partial sum, rounding down each term. Reciprocals rounded up handle the negative exponents. The correction $D(ih)$ is exact.

The check covers 2,311 odd grid points and 2,165,061 unordered pairs with repetition in the stated range outside the strict central region. In units of $10^{-15}$ the smallest certified pair gap is $113{,}793{,}702{,}075$, above the error allowance $19{,}531{,}250{,}000$.

## 5. The width at nearly central midpoints

In [the midpoint calculation](geometry.md), $F(t)=tG(1+1/t)$. By (2),
$$
 F(t)=
 \begin{cases}
       (27/32)^{1/3} t^{1/3}(1+t)^{2/3}&12/13\le t\le1,\\
       t+1/2&t\ge1 .
 \end{cases}
$$
The strict alternating upper bound applies at every $0<t<1$, so the first contact with $t+1/2$ is $t_*=1$. This gives $\eta=\rho/3$.

For completeness put $y=(1-\xi)/2$, $J(t)=F(t)-t$ and $I(t)=\int_0^t ds/F(s)$. For $y$ near $1/2$ let $J(t)=y$ with $t\le1$. Then $C\ge I(1)-I(t)$ for each fixed $C>0$ once $y$ is sufficiently close to $1/2$. By the midpoint formula the largest width divided by $\rho$ is
$$
                      W(y)=\tfrac23(y+t)e^{I(1)-I(t)} .
$$
Since $y+t=F(t)$, differentiation gives $W'(y)=\tfrac23 e^{I(1)-I(t)}$. From the left at one, $F'(1)=1$ and $F''(1)=-1/12$. Hence $1-t=\sqrt{12\xi}+O(\xi)$ and $I(1)-I(t)=\tfrac23\sqrt{12\xi}+O(\xi)$. Integrating from $W(1/2)=1$ proves (1).
