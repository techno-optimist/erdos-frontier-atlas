# The midpoint penalty for subcubic trees

Use the critical scale $\lambda_n\sim c(\log n)^3$ and [the normalized endpoint notation](geometry.md). For support endpoints $l,u$ of a limiting law let $\eta_\Delta$ be the **largest** coefficient allowed in
$$
      u-l+\eta_\Delta|l+u-1|\le\rho,\qquad
      \rho=\exp\big(-1/(c^{1/3}\log 2)\big).
$$
Subject to the linked support and midpoint results, our bounds for every $0<c<\infty$ are
$$
               0.353\ \le\ \frac{\eta_3}{\rho}\ <\ 0.354,
        \qquad
               \frac{\eta_\Delta}{\rho}\le\frac13
                   \quad(\Delta\ge4).                              \tag{1}
$$
The last comparison includes unrestricted degree. This gives a second proof of [strict separation](separation.md) after normalization. The distinction is already visible in how fast the largest width decreases on moving away from the midpoint $1/2$.

We prove the numerical statements about the finite optimization independently of its application to limiting laws. The two subcubic bounds use a [short exact checker](coefficient.py), with no stored tables.

## 1. An equality test

In the [finite optimization](support.md), write $A,B$ for the expected sums of positive labels at odd and even positions down a root-to-leaf path, divided by the leaf entropy in bits. Put
$$
                  g(\delta)=\inf\big((1+\delta)A+(1-\delta)B\big).
$$
For $0<\delta<1$, $t=(1-\delta)/(2\delta)$, one has $F_1(t)=(t+1/2)g(\delta)$. Thus $g(\delta)\le1$ and, by [the midpoint formula](geometry.md), $\eta_\Delta/\rho$ is exactly the largest $\delta$ with $g(\delta)=1$.

When $\Delta\ge4$ take $p=(1+\delta)/(1-\delta)>2$. The alternating complete binary construction in [the degree comparison, §1](separation.md) gives $\inf(pA+B)\le(pa+a^{-2})/2$ for $a=(2/p)^{1/3}$. This is strictly less than $(p+1)/2$ by strict minimization at $a\ne1$, giving the last bound of (1).

Now take $\Delta=3$. Put $b=\log2$ and $c_\pm=(1\pm\delta)b$. Represent each label as $e^z$. At a binary vertex with log labels $z$ at the parent and $u,v$ at the children, one has
$$
                             z+u+v=0 .                            \tag{2}
$$
With alternating signs along each path, assign each vertex a factor $\exp(-c_\pm e^z)$. Define the mass of a pattern to be the sum over leaves of the product of the factors on that leaf's path, including both endpoints. By [the entropy identity](support.md), $g(\delta)=1$ exactly when every pattern has mass at most one. We can allow either starting parity by prefixing a unary vertex with arbitrarily small label. One-leaf patterns have mass below one directly.

Equivalently, there must exist two functions $w_s(z)$, $s\in\{+,-\}$, such that
$$
 \begin{aligned}
       0<w_s(z)&\le1,\qquad \phi_s(z)=\exp(c_s e^z)w_s(z)\ge1,\\
       \phi_s(z)&\ge w_{-s}(u)+w_{-s}(v)\qquad(z+u+v=0).           \tag{3}
 \end{aligned}
$$
Sufficiency follows by induction, using $\phi_s\ge1$ at leaves and unary vertices. For necessity let $w_s(z)$ be the supremum of masses over finite patterns with root sign $s$ and log label $z$. The leaf and binary choices imply (3), even when the suprema are approached only in the limit.

## 2. Seven forks rule out $\delta=0.354$

Assume equality holds at this $\delta$ and use the supremum functions from §1. At $z=u=v=0$ both inequalities in the second line of (3) are equalities, since $e^{c_++c_-}=4$. Therefore
$$
 W_s(z)=\frac{w_s(z)}{w_s(0)},\qquad
 W_s(z)\ge\frac12\exp(-c_s(e^z-1))\big(W_{-s}(u)+W_{-s}(v)\big).  \tag{4}
$$
Moreover $\liminf_{z\to0} W_s(z)\ge1$. For a fixed finite pattern rooted at zero, add $(-1/2)^j z$ to each log label at depth $j$, starting at depth zero. This preserves every equality (2) and the mass varies continuously. Apply this to patterns approaching $w_s(0)$.

Iterate (4) with tied children $u=v=-z/2$ and take the lower limit. This gives
$$
 W_s(z)\ge
 T_s(z)=\exp\left(-\sum_{j\ge0}c_{(-1)^j s}
                      \big(e^{(-1/2)^j z}-1\big)\right).           \tag{5}
$$
Now take a path of eight log labels
$$
 (z_0,\dots,z_7)=(0,5,-8,45,-87,245,-251,400)/128
$$
with alternating signs $s_i$, starting with minus. Set $V_7=T_{s_7}(z_7)$, then work backwards by
$$
 V_i=\tfrac12\exp(-c_{s_i}(e^{z_i}-1))
                \big(V_{i+1}+T_{-s_i}(-z_i-z_{i+1})\big).
$$
Each step is one fork with a tied continuation off the path. Equations (4)–(5) give $1=W_-(0)\ge V_0$, whereas the checker proves $V_0>1.000001$. For (5) it takes forty terms. The rest has absolute value in the exponent at most $4\cdot2^{-40}|z|$, since $c_s<1$ and $|e^x-1|\le2|x|$ for $|x|\le1/2$.

## 3. A quadratic near the origin at $\delta=0.353$

For this $\delta$ we exhibit functions satisfying (3). Take
$$
  H=192,\quad h=1/H,\quad J=4,\quad K=1152,\quad Kh=6,\qquad
                       \epsilon=1/80000.
$$
Call $|z|\le Jh$ the central interval. There take
$$
 \begin{gathered}
 a_-=0.753,\qquad a_+=2^{-\delta}a_-,\qquad
 D_\pm=2b(1/3\pm\delta),\qquad E_+=0.07,\quad E_-=0.4,\\
               w_s(z)=a_s(1-D_sz-E_sz^2/2).
 \end{gathered}                                                    \tag{6}
$$
If all three log labels are central, the child sum is maximized at $u=v=-z/2$ by concavity. The function $\phi_s(z)-2w_{-s}(-z/2)$ and its derivative both vanish at zero since $e^{c_s}a_s=2a_{-s}$ and $c_s-D_s=D_{-s}/2$. The checker verifies on each central cell of length $h$ that
$$
              0<w_s\le1,\quad 1\le\phi_s\le2,\qquad
                        -a_{-s}E_{-s}/2<\phi_s''<1.                \tag{7}
$$
Thus the difference has positive second derivative, proving the fork inequality there. To compute the bounds write $p=w_s/a_s$, $t=c_s e^z$ and use
$$
                  \phi_s''=a_s e^t\big(-E_s+2tp'+(t+t^2)p\big).
$$

## 4. Grid values and interpolation outside the central interval

Set $w_s(z)=1$ for $z\le-6$ and $\phi_s(z)=2$ for $z\ge6$. At the other grid points $ih$ outside (6), the checker constructs rational values of $\phi_s$ in units of $10^{-12}$. **Interpolate $\phi_s$ linearly** on grid cells in $[-6,6]$ outside the central interval, using the exact endpoint values at $\pm Jh,\pm6$. Define $w_s(z)=e^{-c_s e^z}\phi_s(z)$ throughout. The following are the finite tests.

* On the grid $-K\le i\le K$ one has $1\le\phi_s(ih)\le2$, and $w_s(ih)\le1-\epsilon$ except at $i=-K$ where $w_s=1$.
* The first linear cell has nonpositive slope. Every linear cell except the last has slope at most one.
* For $|i|\le K$, all integers $j,k$ with $i+j+k=0$ and $\max(|i|,|j|,|k|)\ge J$ satisfy
  $$
                \phi_s(ih)\ \ge\ w_{-s}(jh)+w_{-s}(kh)+\epsilon.    \tag{8}
  $$
  Above $K$ a child's weight is below $2\cdot10^{-12}$ by $c_s e^{6-h}>100$. Below $-K$ a child's weight is one and the other's index is greater than $K-i$. Thus only finitely many cases are needed, since both children cannot be below the grid.

Here are the details extending the tests to the continuum. On each linear cell, with $t=c_s e^z$,
$$
                w_s''=e^{-t}\big((t^2-t)\phi_s-2t\phi_s'\big)
                            \ge-5/4 .                             \tag{9}
$$
Indeed $t^2-t\ge-1/4$ and $2te^{-t}\le2/e<3/4$. On the last cell $t>100$, so even the bound $\phi_s'\le H$ works. The same lower bound on $w_s''$ holds in each central cell by (6), and in both tails directly. Consequently on every grid cell $w_s$ is bounded by its chord plus $(5/4)h^2/8$. This shows $w_s\le1$ using the grid slack, the decreasing first cell, the central proof and the explicit tails. Also $\phi_s\ge1$ everywhere.

For a parent with $z\ge6$, (3) follows already. For $z\le-6$, one child has log label $y\ge-z/2\ge3$, hence its weight is at most
$$
        2\exp(-0.44 e^y)\le0.44 e^{-2y}\le c_s e^z .
$$
Here both $c_s>0.44$, and the middle comparison at $y=3$ follows from $e^3>20$, $e^6<405$ and $0.44 e^{8.8}>810$. The ratio decreases thereafter. Use $\phi_s(z)\ge1+c_s e^z$.

For $|z|<6$ with at least one argument outside the central interval, use [joint unbiased rounding](separation.md) on $z/h,u/h,v/h$. Each coordinate rounds to an adjacent integer, its expectation is unchanged, and their sum stays zero. Every rounded triple has at least one absolute index at least $J$, so (8) applies. The expectation of each rounded function is its chord at the unrounded point. By (7) and linear interpolation the parent's chord is at most $\phi_s(z)+h^2/8$. Each child's chord is at least its weight minus $(5/4)h^2/8$ by (9). Since
$$
                   \big(1+2\cdot5/4\big)h^2/8<\epsilon,
$$
we obtain (3) in the remaining cases. This proves (1).

## Replay

Run the [Python checker](coefficient.py) with Python 3.9 or later.

~~~
python3 -IB coefficient.py
~~~

The checker constructs outer values by increasing them until the grid inequalities hold, keeping the central and tail values fixed. It verifies the final values independently of convergence. Integer indices for grid arrays are shifted up by $K$. Natural logarithm bounds use the first 18 terms of $2\sum_{j\ge0}3^{-2j-1}/(2j+1)$ for $\log2$, with remaining error below $3\cdot3^{-37}$. Exponentials use $(1+x/m)^m\le e^x\le(1-x/m)^{-m}$ for $m=2^{64}$ and $|x|<m$, with rational outward rounding at every squaring. The two central parities give 16 cells. Including the endpoints there are 4,610 grid values. The upper obstruction is checked separately.
