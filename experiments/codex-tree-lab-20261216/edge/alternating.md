# Where the alternating formula ends

The [degree-four calculation](twice.md) gives the optimum for prices $p,1$ up to $p=25/12$. There are two prices at which the description changes. The first is exactly two. Here we bracket the second.

Use any degree cap at least four, or unrestricted degree. In a [finite pattern](pattern.md), label the vertices of a rooted unary or binary tree by positive numbers. At each binary vertex the product of its label and the two child labels must be at least one. Charge $p$ per unit of label at odd positions down a path and one at even positions, counting the root at position one. Let $G(p)$ be the infimum of expected path cost divided by the entropy in bits of the law on the leaves, with positive entropy.

**Proposed result.** There is a number $p_{\rm alt}$ with
$$
                      2.138<p_{\rm alt}<2.139
$$
such that
$$
 \begin{array}{ll}
 G(p)=(p+1)/2 & 1\le p\le2,\\
 G(p)=(27p^2/32)^{1/3}&2\le p\le p_{\rm alt},\\
 G(p)<(27p^2/32)^{1/3}&p>p_{\rm alt}.
 \end{array}                                                       \tag{1}
$$
Both sides of the bracket have finite checks in [alternating.py](alternating.py). The lower side uses a separate proof from [the explicit weights](twice.md). It adapts the [interpolation argument for degree three](coefficient.md) to inequalities at the forks.

## 1. Why there is just one second transition

Set $p=2s$, $s\ge1$. Write the odd labels as $s^{-1/3}a$ and the even labels as $s^{2/3}y$. After division of all costs by
$$
                     f=3s^{2/3}/2=(27p^2/32)^{1/3}
$$
the prices of $a,y$ are $4/3,2/3$ respectively. For a parent and its two children the new product must be at least $1/s$ at an odd parent and at least one at an even parent. Consequently $G(2s)/f$ is nonincreasing in $s$. It is at most one by using all new labels one in complete binary trees with uniform leaves and increasing height. It is continuous since $G$ is positive, finite and concave as an infimum of affine functions on positive prices.

Let $q=2(\log 2)/3$ and $r=2q$. The [entropy identity](support.md) gives $G(2s)/f=1$ precisely when the following mass is at most one on every finite pattern. Assign factors $e^{-ra}$ and $e^{-qy}$ to odd and even vertices, take products on each path including both endpoints, and sum over leaves. One-leaf patterns have mass below one. A unary vertex with arbitrarily small label lets us allow either initial parity.

We prove the mass test at one $2s>2.138$ and disprove it at $2s=2.139$. The preceding monotonicity and continuity then give the last two lines of (1). The line through two also follows from concavity, the [symmetric lower bound](support.md) $G(1)=1$, and the upper bound $(p+1)/2$ obtained with all original labels one.

## 2. A fork with a short unequal continuation

Take $s=2139/2000$ and suppose the mass test holds. Write $M(a),L(y)$ for the suprema of masses at prescribed odd and even roots, both divided by the unscaled supremum at even label one. Thus $L(1)=1$. Every allowed fork gives
$$
 M(a)\ge e^{-ra}(L(y)+L(z)),\qquad L(y)\ge e^{-qy}(M(a)+M(x))
$$
for $ayz\ge1/s$ and $yax\ge1$ respectively. Each child supremum can be approached independently. A unary step also gives $L(y)\ge e^{-qy}M(x)$ with no constraint. At labels one,
$$
      M(1)\ge2e^{-r},\qquad 1\ge2e^{-q}M(1).
$$
These are equalities because $4e^{-q-r}=1$. In particular at the odd root one,
$$
                     L(y)+L(1/(sy))\le2.                           \tag{2}
$$

For lower bounds on $M,L$ use tied children. At an odd root $a$ use two even ones if $sa\ge1$, else use two labels $1/\sqrt{sa}$. At an even root $y>1$ use two labels $1/\sqrt y$. In the calculation square roots are rounded slightly upward, preserving the product inequalities. Stop at $L(1)=1$. These rules are needed only at the finite list of arguments in this check.

Use the exact decimal inputs
$$
            (y,x,w,a,t,v)=(0.932,0.763,1.347,0.291,1.105,0.282).
$$
Put $z=1/(xy)$, $u=1/(szw)$, $a'=1/(au)$ and $e'=1/(sa't)$. Instead of tied children at $y$, take a path through $z,u,a',e',v$ with the other child at each of the first four vertices respectively $x,w,a,t$. The step from $e'$ to $v$ is unary. Explicitly,
$$
 \begin{aligned}
     Z_1 &= e^{-qe'}M(v),\\
     Z_2 &= e^{-ra'}(L(t)+Z_1),\\
     Z_3 &= e^{-qu}(M(a)+Z_2),\\
     Z_4 &= e^{-rz}(L(w)+Z_3),\\
     Z_5 &= e^{-qy}(M(x)+Z_4) \ \le L(y).
 \end{aligned}
$$
Substitution of the tied lower bounds gives $Z_5+L(1/(sy))>2.000007$, contradicting (2).

## 3. Analytic regions for the lower side

Now take
$$
 h=167/40000,\qquad s=e^{16h},\qquad b=1499/2000,\qquad K=1440.
$$
Thus $2s>2.138$. Work in **log labels** $z$ with signs $\nu=A,B$ for odd and even positions and costs $c_A=r,c_B=q$. We seek functions $w_\nu$ on log labels, one per sign, and write $\phi_\nu(z)=e^{c_\nu e^z} w_\nu(z)$. The required inequalities are
$$
 \begin{gathered}
   0<w_\nu\le1,\qquad \phi_\nu\ge1,\\
   \phi_A(z)\ge w_B(u)+w_B(v)\quad(z+u+v\ge-16h),\\
   \phi_B(z)\ge w_A(u)+w_A(v)\quad(z+u+v\ge0).
 \end{gathered}                                                     \tag{3}
$$
Induction bounds each mass by the corresponding $w_\nu$. Leaves and unary vertices use $\phi_\nu\ge1$.

On two central intervals prescribe
$$
 \begin{aligned}
    \phi_A(z)&=2b &&(-20h\le z\le16h),\\
    \phi_B(z)&=\begin{cases}
            b e^{q e^z} & -40h\le z\le0,\\
            4b e^{-r e^{-z/2}}&0\le z\le50h .
           \end{cases}
 \end{aligned}                                                     \tag{4}
$$
Outside $[-Kh,Kh]$ and at its endpoints prescribe $w=1$ on the left and $\phi=2$ on the right. At the other grid points the checker supplies values of $\phi$ in units of $10^{-14}$. Between those points **interpolate $\phi$ linearly** on each grid cell outside (4) and inside $[-Kh,Kh]$.

In addition to the first line of (3), the verification below gives
$$
  \begin{array}{ll}
     \phi_A(z)\ge2b& z\ge-20h,\\
     \phi_A(z)\le2b& z\le16h,\\
     w_B(z)\le b& z\ge-40h .
  \end{array}                                                      \tag{5}
$$
Thus the odd fork is settled when $z\ge-20h$ and both children are at least $-40h$. For an even parent in (4) and children $u,v\le16h$, concavity of $z\mapsto e^{-r e^z}$ through $16h$ gives
$$
   w_A(u)+w_A(v)
       \le2b(e^{-r e^u}+e^{-r e^v})
       \le4b e^{-r e^{-z/2}}\le\phi_B(z).
$$
Indeed $r e^{16h}<1$, $u+v\ge-z$, and $e^z+2e^{-z/2}\ge3$.

A parent beyond $Kh$ has $\phi=2$. For $z\le-Kh$ one child has log label $u\ge(-0.07-z)/2>2.9$. Using $\phi\le2$, its weight is at most
$$
             2e^{-0.46e^u}\le0.42e^{-2u}\le c_\nu e^z .
$$
The middle comparison holds at $2.9$ by $e^{2.9}>18$, $e^{5.8}<350$ and $0.42e^{8.28}>700$, and the ratio decreases thereafter. For the last inequality use $0.46e^{-0.07}>0.42$. The other child has weight at most one and $\phi_\nu(z)\ge1+c_\nu e^z$.

## 4. Interpolation checks

Use margin $\epsilon=\lceil10^{14}/120000\rceil/10^{14}$. The following tests cover indices from $-K$ through $K$.

* $1\le\phi\le2$ and $0<w\le1-\epsilon$ except for $w=1$ at $-K$. The bounds on $\phi_A$ in (5) hold. Also $w_B\le b-\epsilon$ for indices at least $50$.
* The first linear cell is nonincreasing in $\phi$. The slope of each linear cell except the last is at most one.
* For every admissible grid triple with parent index $i\in[-K,K]$ and child indices $j,k$ the corresponding fork inequality in (3) holds with additive slack at least $\epsilon$ whenever
  $$
  \begin{array}{ll}
   i\le-20\ \text{or }\min(j,k)\le-40&\text{at an odd parent},\\
   i\le-40\ \text{or }i\ge50\ \text{or }\max(j,k)\ge16&\text{at an even parent}.
  \end{array}
  $$

To extend these checks, on each linear cell $w''=e^{-t}((t^2-t)\phi-2t\phi')$ where $t=c_\nu e^z$. This is at least $-5/4$ by $t^2-t\ge-1/4$ and $2te^{-t}\le2/e<3/4$. On the last cell $t>100$, so even $\phi'\le1/h$ suffices. The same lower bound holds on the tails and the central cells. In (4) the odd weight is simply $2b e^{-t}$. The even weight is constant up to zero, then $b\exp(-q(e^z+2e^{-z/2}-3))$, giving $w_B''\ge-q(5/4+1/2)b>-5/4$ since $e^{50h}<5/4$. Throughout $[-Kh,Kh]$ each $\phi$ has second derivative at most one inside each grid cell. This follows from (4), since on the negative part $\phi_B''\le b e^q(q+q^2)<1$ and on the positive part $\phi_B''\le0$.

The chord of a function with second derivative bounded below by $-M$ falls below its value by at most $Mh^2/8$. Apply convexity after adding $Mz^2/2$. The reverse bound holds with an upper bound on the second derivative. Thus $w\le1$ throughout by the margin, the decreasing first cell and the tails. The bounds on $\phi$ and (5) likewise hold by the margin, interpolation and the explicit formulas, which are nondecreasing for $\phi_B$ in (4).

For every remaining fork round all three log labels divided by $h$ jointly to their adjacent integers, preserving each mean and rounding the sum to an adjacent integer. For example, mark consecutive half-open intervals of lengths equal to the fractional parts and round each upward when its interval contains a uniformly shifted integer lattice point. The sum therefore remains at least the integer threshold. The inclusive conditions above hold for every rounded triple since at least one corresponding strict inequality held before rounding. Expected rounded values equal the chords. These give a loss in (3) of at most $(1+2\cdot5/4)h^2/8<\epsilon$. This completes the proof.

## Replay details

Run `python3 -IB alternating.py`. No external packages or data files are needed. As in [the subcubic check](coefficient.md), bounds for $e^x$ use $(1+x/m)^m$ and $(1-x/m)^{-m}$ with $m=2^{64}$ and rational outward rounding at each squaring. The checker brackets $q$ by the first twenty terms of the positive series for $(4/3)\operatorname{artanh}(1/3)$ and a geometric tail. In the obstruction each square root is rounded upward to within $10^{-36}$.

For the grid calculation, array indices are shifted up by $K$. Given a shifted parent index $i$ the two shifted child indices must sum to at least $T=3K-i-16$ or $3K-i$ according to parity. The function `peak` uses upper bounds on child weights. A child above the grid contributes at most $10^{-14}$, and one below the grid forces the other's index above $T$. Within the grid, precompute the largest weight bound at or beyond every index. With no child restriction the maximum is obtained by summing two of these suffix maxima at indices summing to $T$, since each permitted pair dominates a pair of indices with sum exactly $T$. For a restricted child one can fix its index and use a suffix maximum for the other, imposing a lower bound on one child directly in the suffix when needed.

The checker raises outer values until it finds a suitable set, then tests all grid constraints regardless of convergence. The replay checks 5,762 grid points with four construction passes. In units of $10^{-14}$ the obstruction gives at least $200{,}000{,}735{,}229{,}074$ against $200{,}000{,}000{,}000{,}000$.
