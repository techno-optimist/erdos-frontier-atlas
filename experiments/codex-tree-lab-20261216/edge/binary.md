# Subcubic trees at a fixed fraction of the maximum rank

For independent sets in a forest write $i_j$ for the count of size $j$, $\alpha$ for the maximum such size and $\mu_\lambda$ for the mean size when the weight is $\lambda^j$. In the class of subcubic forests (maximum degree at most three), let $A_{3,F}(\lambda)$ be the infimum of $\mu_\lambda/\alpha$ over nonempty finite forests. Let $A_{3,T}(\lambda)$ be the lower limit of the minimum ratio on subcubic trees of order $n$ as $n\to\infty$.

For $G=F,T$ let $R_{3,G,c}(n)$ be the largest number of consecutive ranks $j\le c\alpha$ with $i_j^2<i_{j-1}i_{j+1}$ among $n$-vertex subcubic forests or trees respectively.

**Proposed theorem.** For every fixed
$$
                          0.911942\le c\le0.9125
$$
and either class $G$, let $A_{3,G}(L)=c$, let $L=p/(1-p)^3$ with $0<p<1$, and put $\beta=\log_2(2p)$. Then
$$
             R_{3,G,c}(n)\asymp_c (n/\log n)^\beta,
                    \qquad 0.641<\beta<0.704.                   \tag{1}
$$
The lower bound holds at every sufficiently large order. The upper bound also permits weak log-convexity.

The two numerical ingredients are a subcubic lower bound on the mean, and a uniform curvature calculation for the binary branching limit. The [logarithmic factor argument](glue.md) then applies with binary branching. The proof uses no assumption that the two thresholds coincide.

## 1. A bound at activity 127

We claim that for **every subcubic forest**
$$
                      \mu_{127}\ \ge\ (73/80)\alpha .             \tag{2}
$$
It suffices to handle a tree. Write $\lambda=127$, $q_0=\lambda/(1+\lambda)$, $c_0=73/80$. The singleton satisfies (2) since $q_0>c_0$. Root any larger tree at a leaf, so each vertex has at most two children, and the root has one.

For each vertex write $t$ for its occupation probability in its full descendant subtree, $X$ for the **whole tree** occupancy probability of its parent (zero at the root), and $x=t(1-X)$ for its own whole-tree occupancy probability. Use the quantities
$$
 h=-\log(1-t),\qquad H=\log(\lambda(1-t)/t)=\sum_i h_i,
$$
where $i$ indexes children. Since the subtree odds are $\lambda\prod_i(1-t_i)$, every $h$ belongs to $[\ell,r]$ where
$$
         \ell=\log(1+\lambda/(1+\lambda)^2),
                 \qquad r=\log(1+\lambda).
$$
Let $g\in\{0,1\}$ be the independence number of the descendant subtree minus the sum of the corresponding child values. Then $g=1$ exactly when all child gains $g_i$ are zero, including the case of no children. The gains sum to $\alpha$.

Use the four integer rows in [binary.py](binary.py) divided by $10^7$ as piecewise linear functions $R_{00},R_{01},R_{10},R_{11}$ respectively on the 13 knots $j q_0/12$ for $0\le j\le12$. Put
$$
             P_g(h,X)=R_{g0}(X)+\frac{h-\ell}{r-\ell}
                                      [R_{g1}(X)-R_{g0}(X)].
$$
The rows were found by a linear program. Its sampled constraints play no role in the proof. The script checks concavity of every row and proves the following inequalities on their full domains,
$$
 J=x-c_0g-P_g(h,X)+\sum_i P_{g_i}(h_i,x)\ge0.                  \tag{3}
$$
At the root **omit** $P_g(h,X)$ and take $X=0$. Summing cancels every other potential exactly and gives (2).

### Reducing to a one-variable inequality

At a nonroot, it suffices to test $X$ at each knot since $-P_g(h,X)$ is affine between knots and each incoming potential is concave in $x=t(1-X)$. The leaf test is immediate from $t=q_0$. For one child use $h_1=H$. For two children of the same gain, both may be taken with $h_i=H/2$ by affinity in $h_i$. For unlike gains and given $H$, the minimum occurs at an endpoint in $h_1$, again by affinity. Thus one height is fixed at $\ell$ or $r$, and the other is $H$ minus this fixed height. Test both assignments of gains for each fixed height.

In all cases with children, write $h_i=k_i H+d_i$, with $k_i\in\{0,1/2,1\}$, and let $t$ vary over the interval corresponding to all admissible $H$. The endpoints are rational since they use only products of $e^\ell,e^r$ in $t=\lambda/(\lambda+e^H)$.

### The chord error

Here is the exact test between two endpoints $u,v$ with $0<u<v<1$. Put
$$
 m=(1-v)^{-2},\quad M=\max(m,u^{-2}),\quad
 dH=H(u)-H(v),\quad f=R_{g1}(X)-R_{g0}(X)
$$
with $f=0$ for the root. Let
$$
       s_i(t)=k_i[R_{g_i1}(x(t))-R_{g_i0}(x(t))].
$$
The shortfall of $J(t)$ below the smaller of its endpoint values is at most
$$
 \frac1{r-\ell}\left[
    \frac{(v-u)^2}{8}
        \left(m|f|+M\sum_i\max(|s_i(u)|,|s_i(v)|)\right)
       +\frac{dH}4\sum_i |s_i(u)-s_i(v)|\right].                 \tag{4}
$$
Indeed, interpolate each incoming potential in $x$ at fixed $H(t)$, which gives a lower bound by concavity. Interpolate $h(t)$ and $H(t)$ by their chords using the second derivative bounds $m,M$ and the coefficients just displayed. The two interpolations of each incoming potential have a mixed term bounded in modulus by $\theta(1-\theta)dH\,|s_i(u)-s_i(v)|/(r-\ell)$ with $\theta=(t-u)/(v-u)$. This gives (4).

The Python checker encloses the logs with the [rational routine](annuli.md), bisecting until the lower bound from (4) is nonnegative. It closes 1,252 nonroot intervals and 21 root intervals at maximum depth 11, in addition to the leaf and singleton tests.

## 2. A binary curvature interval

Let $p_*$ be the [shifted binary calibration](../curvature/shift.md) with $2p_*\in(1.5594254,1.5594255)$ and $\lambda_*=p_* /(1-p_*)^3=72.9401052\ldots$. We claim the [binary limit](../curvature/limit.md) for $a=2p$, $q=p/(1+p)$ and a center of degree three occupied with probability $q$ has density $f_p$ with
$$
          f_p(y)f_p''(y)-f_p'(y)^2>0
           \qquad(y=-11/250,\quad p_*\le p\le0.81450).          \tag{5}
$$

This uses the [parameter derivative method](arc.md), now for binary branching. With conditional transforms $X,Y$ at real argument $t$ set $V=(1-p)X+pY$ and $F=(1-q)V^3+qX^3$. Denote the integrals of $\Re((-{\rm i}t)^j e^{-{\rm i}ty}F)$ from 0 to 12 by $A_j$, $j=0,1,2$. Extending the integrals to infinity gives $\pi f_p^{(j)}(y)$.

For the finite approximation of depth $N\ge64$ start at $x_N=t/(-a)^N$ with $1-{\rm i}q x_N,1+{\rm i}(1-q)x_N$. Apply $(X,Y)\mapsto(V^2,X^2)$ successively $N$ times to reach argument $t$. The conditional approximants converge uniformly for $t\in[0,12]$, $p\in[0.77970,0.81450]$ by the same homogeneous polynomial argument as in [arc.md, §1](arc.md). The initial errors are $O(x_N^2)$ by uniform second moments, and $2^N x_N^2\to0$ uniformly since $2p^2>1$ with a fixed margin. Denote the finite integrals by $A_{j,N}$.

### Uniform starting bounds

At depth $j$ write $x=x_j=t/(-a)^j$,
$$
       X=1-{\rm i}q x+x^2 U,\qquad
       Y=1+{\rm i}(1-q)x+x^2 V_1.
$$
Both remainders start at zero. Their updates from depth $j$ to $j-1$ are
$$
     \frac{2R+Z^2}{a^2},\qquad Z={\rm i}m+xR,\qquad
      (R,m)=((1-p)U+pV_1,p-q)\ \text{or}\ (U,-q).
$$
With dots denoting derivatives in $p$ at fixed $t$, use $\dot x=-jx/p$ and $\dot q=(1+p)^{-2}$. At depth 64 both remainders have modulus at most one and derivative modulus at most 32. Indeed for $j\ge64$ we have $|x|<1/512$, $|\dot x|<0.04$, $|m|<0.45$, $|\dot m|\le1$ and $a^2>2.43$. Inductively $|R|\le1$, $|\dot R|\le34$, so $|Z|<0.46$, $|\dot Z|<1.11$. The new modulus is bounded by $(2+0.46^2)/2.43<1$ and the new derivative modulus by
$$
               2/0.77970+(68+2\cdot0.46\cdot1.11)/2.43<32.
$$

### Exact integration bounds

The [C++ checker](binary.cpp) encloses values and their parameter derivatives for the finite approximants. Its 87 parameter intervals have width $40/10^5$. For each, use the starting bounds at depth 64 and the full $t$ range down to depth 17. Then on each interval of width $1/128$ in $[0,12]$ update the remainders to depth three. Recover the conditional transforms and finish with three ordinary squaring steps. Use the Taylor polynomial of degree 20 for $e^{-{\rm i}ty}$ with coordinate error bounded by $2/2^{46}$ since $|ty|<3/5$ and $(3/5)^{21}/21!<2/2^{46}$.

The arithmetic stores real intervals $(m\pm w)/S$, $S=2^{46}$, using rectangles for complex values. A product has numerator error at most $|m_1|w_2+(|m_2|+w_2)w_1$ before rescaling. Add two units to the integer radius in rounded products, rational rescalings and endpoint conversions. Inversion uses positive endpoints, rounded outwards. All stored midpoints and radii are checked in modulus below $2^{60}$. Pairwise sums and differences fit signed 64 bits. Full products and their radius calculations are below $3\cdot 2^{120}$ in modulus before rescaling and use signed 128 bits. The other integer factors in ball operations are bounded by $10^5$. The squared modulus tests use sums of two squares of numbers smaller than $2^{61}$, also fitting the wide type.

Summing the integrand intervals times $1/128$ gives, for **every** $N\ge64$,
$$
       |\dot A_{0,N}|\le5,\qquad |\dot A_{1,N}|\le4,\qquad
                                  \dot A_{2,N}\ge2 .             \tag{6}
$$
The conditional approximants on $[35/8,12]$ also have modulus at most $4/25$. By uniform convergence the same modulus bound holds for the limiting transforms and the integrated form of (6) holds for increments of $A_j$. This takes no derivative of an infinite limit.

### Tails and sign

The maximum conditional modulus satisfies $M(t)\le M(t/a)^2$. Since $a<1.63$ and $(35/8)\cdot1.63^2<12$, each $t\in[12a^j,12a^{j+1}]$ admits at least $j+2$ divisions by $a$ before leaving the range $t\ge35/8$. Divide down into $[35/8,(35/8)a)$. Then
$$
                    |F(t)|\le w^{2^j},\qquad w=(4/25)^{12}.
$$
The three integral tails are each bounded using weight $t^2$ by $2(12\cdot1.63)^3w/3<2\cdot10^{-6}$ since the successive bounds have ratio at most $1.63^3w<1/2$.

For $\delta=p-p_*\in[0,0.03480]$, combine the [initial enclosures](../curvature/shift.md), integrated (6), and the tail bounds at both endpoints. We obtain
$$
       \pi f_p(y)>0.43,\qquad
       |\pi f_p'(y)|<0.00324+4\delta,\qquad
       \pi f_p''(y)>0.00023+2\delta.
$$
The concave quadratic $0.43(0.00023+2\delta)-(0.00324+4\delta)^2$ is positive at both endpoints. This proves (5).

## 3. From the certificates to the run length

The threshold functions are continuous and strictly increasing with positive lower slope in log-activity on compact intervals by [bounded.md, §1](bounded.md) and [glue.md, §3](glue.md). These parts work already for $\Delta=3$. The [subcubic decorated paths](../curvature/shift.md), taken without the branching core, have mean ratios strictly bounded above by a constant less than $0.911942$ at $\lambda_*$. More precisely [shift.py](../curvature/shift.py) verifies $(M+1-x)/\alpha_R<0.911942$ for the binary decoration. Therefore for either class
$$
                    \lambda_*<L\le127
$$
by (2). This locates $p(L)$ in the interval of (5).

**Upper bound.** For every $\lambda\in[\lambda_*,127]$ the [binary power comparison](powers.md) works with $s=\log2/(-\log p(\lambda))>2$. Indeed its parameter $\gamma$ satisfies
$$
             \gamma\le
               \frac{2\log2\,[-\log(1-p)]}{1+2p}
               <\frac{2\cdot0.7\cdot1.7}{1+2\cdot0.77970}<1 .
$$
Root at a leaf of each nontrivial tree. There are at most two children everywhere, and on this compact interval the weights in that comparison are comparable to $\sqrt{t_v}$ by bounded degree. At smaller positive activities the uniform power bound at $\lambda_*$ uses the clipping argument of [powers.md, §4](powers.md). Thus the variance estimate (4) of [glue.md](glue.md) applies in the binary interval with exponent $b_0=\log_2(2p(\lambda))$. Optimizing in log-activity as in §4 there proves the desired upper bound. The derivative of $b_0$ in log-activity is positive and bounded below on the interval.

**Lower bound.** Use [fraction.md, §3](fraction.md) and [bounded.md, §3](bounded.md) with the following substitutions. At $\lambda_n=L\exp(-1/\log n)$ and odd height $h$, form the core by joining three copies of $T_h^-$ from the [degree construction](degree.md) for $d=2$ at a fresh center. All degrees are at most three. Its order is comparable to $2^h$. Put $p_n=p(\lambda_n)$, $q_n=p_n/(1+p_n)$ and $a_n=2p_n$. The normalization and centering become
$$
 B_n=-Y_\infty(\lambda_n)(-a_n)^h/(1+a_n),\qquad
 m_n=3 E X(T_h^-)-3(p_n-q_n) B_n .
$$
The same uniform convergence proof applies since $2p_n^2>1$ by a fixed margin and $p_n$ stays below one by a fixed margin. The center probability tends to $q=p(L)/(1+p(L))$. Thus the core has precisely the binary limit used in (5), with convergence of the first two moments.

Take $2^h\asymp n/\log n$ with sufficiently small fixed upper constant, giving $B_n\asymp(n/\log n)^\beta$. Use pieces of order at most $m=\lceil(\log n)^4\rceil$ for the remaining vertices. In the connected case take the tree of order $s\asymp m$ from (5) of [glue.md](glue.md), and join copies along their chosen leaves as in [bounded.md](bounded.md), including the path suffix and the edge to a leaf of the core. In the forest case take a tree minimizing the ratio up to order $m$ and use disjoint copies and isolated vertices. The ratio cost $O(1/m)$ before joining is $o(1/\log n)$, so the lower slope leaves a margin $\epsilon/\log n$ below $c$ for some fixed $\epsilon>0$. The connected joining cost $O(ns^{0.704-1}+s)$ is $o(n/\log n)$ as $4(1-0.704)>1$. The variance $O(nm)$ of the added part before joining is $o(B_n^2)$. Conditioning on the joining edge preserves the limit and moments by the initial-level argument of [bounded.md](bounded.md). These estimates give the same rank bound below $c\alpha$ as there.

Now the [local profile theorem](profiles.md) and the strict sign (5) give the consecutive run at every sufficiently large order. This proves (1).

## Replay

Run with Python 3.9 or later and a C++17 compiler offering signed 128-bit integers. The output executable can be placed in a temporary directory.

~~~
python3 -IB binary.py
out=$(mktemp -d)
c++ -std=c++17 -O2 -Wall -Wextra -pedantic binary.cpp -o "$out/atlas-binary"
"$out/atlas-binary"
python3 -IB ../curvature/shift.py
python3 -IB degree.py
~~~

The first script uses the log bounds in [annuli.py](annuli.py), verifies (2), and checks the scalar bounds in §§2–3 including $0.641<\beta<0.704$. The C++ calculation covers 133,632 rectangles. Its upper, upper and lower derivative bounds, multiplied by $2^{46}$, are 281426233003829, 228715445411380 and 185485713364332 respectively. The other two scripts supply the initial sign, decoration and construction checks. The limiting arguments are separate mathematical dependencies.
