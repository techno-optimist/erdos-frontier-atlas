# The fourth neighbor changes the shape

A test of the [variational description](support.md) · 16 December 2026

At activity $\lambda_n\sim c(\log n)^3$ the proposed limiting laws of the independent-set shortfall depend on the degree cap $\Delta$. Part of the dependence is just a change of units. Write $\Gamma_\Delta=h_{\Delta-1}/6$ and measure the shortfall as
$$
                   Z_n=\frac{(\alpha-X)\log\log n}{n\Gamma_\Delta}.
$$
Does anything still change?

**Yes, for every $0<c<\infty$**, subject to the linked support theorem. The normalized class for degree at most three is strictly contained in the normalized class for degree at most four. The difference can be seen with a law on just two points. All higher caps and unrestricted degree have the same normalized class as degree four in that theorem.

## 1. One strict inequality is enough

Use the [finite patterns](pattern.md). Label the vertices of a finite rooted unary or binary tree by positive numbers. At each fork with parent $a$ and children $b,d$, require $abd=1$ in the degree-three case and $abd\ge1$ in the degree-four case. Let $A,B$ be the expected sums of the labels on the two alternating parities of a path from root to leaf, divided by the entropy in bits of the law on the leaves. Require positive entropy. The root counts in $A$. Define
$$
       G_j(p)=\inf \{p A+B\},\qquad j=3,4,
$$
using the respective constraints. Symmetry in the closure allows the other starting parity. The extra inequality freedom gives $G_3\ge G_4$.

**A quantitative gap.** At $p=52/25$,
$$
                  G_4(p)<1.53974<1.53982<G_3(p).                  \tag{1}
$$
For the first inequality use complete binary trees, uniformly distributed leaves, and two alternating labels
$$
              a=(2/p)^{1/3},\qquad b=a^{-2}.
$$
Then $ba^2=1$ and $ab^2=p/2>1$. As the depth grows the cost per bit tends to $(pa+b)/2=(27p^2/32)^{1/3}$. This particular construction really uses the slack at every second level. Proving a gap requires ruling out *every* alternative using only equality, including very uneven sibling labels, arbitrary depths and biased leaf probabilities.

## 2. Rounding without breaking a fork

Take a grid of powers of $r>1$. At every vertex write its label as $r^{k+t}$ with integer $k$ and $t\in[0,1)$. Round its exponent up with probability $t$ and down otherwise. We can couple these choices so that **every fork equality holds exactly**.

In a triple of exponents summing to zero, the three fractional parts sum to an integer. If it is one, pick just one upward round according to these fractions. If it is two, choose one downward round according to their complements. If zero all three exponents are integers. Start by rounding the root and then at each fork sample the two children's rounds conditional on the parent's round, using this triple law. Unary edges use fresh rounds. Each vertex has only one parent, so no other constraints conflict.

This also works for a product lower bound. For three fractional parts mark consecutive intervals of those lengths on the real line. Choose a uniform shift of the integer lattice. Round a coordinate up just when its half-open interval contains a lattice point. The total number of upward rounds is at least the floor of the total fractional part, sufficient for the inequality. The equality cases above are special cases.

For any label the expected multiplicative increase is at most
$$
         1+\frac{r(\log r)^2}{8}\le 1+\frac{(r-1)^2}{8}.
$$
Indeed the error of chord interpolation of $r^t$ on $[0,1]$ is at most its maximum second derivative divided by eight. Divide by $r^t\ge1$ and use $\log r\le(r-1)/\sqrt r$, from $2\sinh(z/2)\ge z$ at $z=\log r$. The leaf probabilities are held fixed, so the same factor applies to the expected cost per bit.

## 3. A certificate on the infinite grid

Set $r=51/50$, $f=1.53990$, $p_0=52/25$, $p_1=1$ and $\gamma_s=p_s(\log 2)/f>2/5$. For the equality problem we exhibit two functions $w_s$ on the grid with values in $(0,1]$ satisfying
$$
    e^{\gamma_s a}w_s(a)\ \ge\
      \max\{1,\ w_{1-s}(b)+w_{1-s}(d)\}
                \qquad (abd=1).                                   \tag{2}
$$
A leaf or unary vertex uses the first term only. By induction from the leaves, the sum over paths of $2^{-D/f}$ is at most one, with $D$ the sum of the labels times their alternating prices. The [entropy inequality](support.md#2-entropy-turns-the-optimization-into-a-path-inequality) gives expected cost at least $f$ times leaf entropy. Apply this to the rounded tree and take expectations. Thus
$$
             G_3(52/25)\ge\frac{1.53990}{1+1/20000}>1.53982.
$$

For $-300\le i\le300$ read $w_s(r^i)$ from row $s$ of [the table](separation.txt), starting with row zero. Each integer is in units of $10^{-15}$. For $i<-300$ take $w_s=1$. For $i>300$ use $w_s(a)=2e^{-\gamma_s a}$. Here is why the finite checks suffice.

* For $a>r^{300}>360$, the left side is two. The weight is below $10^{-15}$ and below $2/(5a^2)$ since $a^2 e^{-2a/5}$ decreases there.
* For $a<r^{-300}$, one child has label $y\ge a^{-1/2}>r^{150}$. Both the table and the large-label rule give weight at most $2/(5y^2)\le 2a/5$. The other has weight at most one. Use $e^{\gamma_s a}\ge1+2a/5$.
* For a table parent, a child above the table costs at most $10^{-15}$ in the right side of (2). If a child is below the table and the other is inside, use one for the small child's weight. Both children cannot be below the table. When both are in the table the exponents satisfy $i+j+k=0$ exactly. This is the step that uses equality.

## 4. Different normalized laws for every activity multiplier

In the notation of [the support theorem](support.md), write $F_{j,\theta}(x)=xG_j(1+\theta/x)$, $C=1/(c^{1/3}\log 2)$. The maximum of $u-(1+\theta)l$ over achievable normalized endpoint pairs $(l,u)$ is $X_{j,\theta}(C)$, given by descending from 1 for time $C$ with speed $F_{j,\theta}$ and stopping at zero. The reflected functional has the same maximum. Thus $F_{3,\theta}\ge F_{4,\theta}$ gives containment of the two classes.

For strictness put $s=25/27$ and choose $T>s$ by
$$
                    \int_s^T\frac{dt}{F_{4,1}(t)}=C.
$$
This is possible since $t\le F_{4,1}(t)\le t+1/2$. By (1) and continuity the integral with $F_{3,1}$ instead is strictly smaller. Set $\theta=1/T$. Substituting $x=t/T$ in the descent formula gives
$$
                 X_{3,\theta}(C)<s/T=X_{4,\theta}(C).
$$
A maximizing endpoint pair for degree four therefore violates a necessary inequality for degree three. Since its functional is positive, the endpoints differ. Equal masses there give the promised example.

The gap in (1) does not persist at all cost ratios. For a ratio of 32 or more the [large-ratio argument](asymmetric.md) gives equal costs. This leads to a [single threshold](common.md) for agreement of the largest possible ratio of the two endpoints.

## Replay and search notes

Run `python3 -IB separation.py` here. The [checker](separation.py) uses integers and rational numbers, including a lower partial sum for $\log 2$ and a Taylor expansion of the positive exponential with every term rounded down. It checks 1,202 weights and 541,802 ordered grid triples, the two tails, and both numerical comparisons in (1). The general rounding and limit arguments are mathematical steps.

A first search compared the two local conditions by iterating (2) from the leaf weights. On much of the range the two numerical answers appeared indistinguishable. The best place to look was just above $p=2$, where the alternating construction starts to benefit from extra slack. To reproduce the table add `--derive`. This raises weights from zero to the smallest integer sufficient at each update, using the current weights on the other parity. The recorded table stabilized after 1,061 passes. Acceptance uses only the final inequalities.
