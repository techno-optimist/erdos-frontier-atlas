# Finite approximations to the support formula

The [support theorem](support.md) optimizes over real labels and arbitrary finite trees. Here are explicit error bounds for replacing that optimization by a finite recursion. This gives a way to approximate its constants to arbitrary accuracy. It need not be fast for high precision. The [separate degree comparison](separation.md) uses a different certificate to decide a narrow gap.

## 1. Cutting at a bounded depth

Fix $x>0,\theta\ge0$ and write $F=F_\theta(x)$. Odd positions cost $\alpha_0=x+\theta$ per unit of label, even ones cost $\beta_0=x$. Write $C$ for the expected total cost in one finite pattern, $H$ for the entropy of its leaf distribution in bits. Thus $F$ is the infimum of $C/H$ for $H>0$.

For $D\ge1$ integral let $F^{[D]}$ denote the analogous infimum for **full binary** rooted trees of depth at most $D$ edges, allowing either initial parity. We have
$$
                   \frac D{D+1} F^{[D]}\le F\le F^{[D]}.                   \tag{1}
$$
For the right inequality prepend an arbitrarily cheap unary vertex if needed to exchange parities.

To see the left inequality, first cut every edge whose parent has just one child. Each component is full binary, possibly just one vertex. Keep each vertex's original parity. In any component reached with positive probability use the conditional law of the exit leaf given entry. Expected costs sum to $C$ after weighting by entry probabilities. Entropies weighted the same way sum to $H$ by the chain rule, or by summing the binary conditional entropies at each branching vertex.

Choose one residue class of depths modulo $D$, using the same class within all the components. Split at every nonroot internal vertex at those depths, **including** that vertex as both the last vertex of the preceding part and the root of the next. This preserves every binary product constraint and introduces each branching choice only once. Thus the weighted entropies still sum to $H$. For a uniform residue class the expected duplicated cost is at most $C/D$, so one choice gives total cost at most $(1+1/D)C$. The resulting full binary pieces have depth at most $D$. Each costs at least $F^{[D]}$ times its entropy, also when the entropy is zero. This proves (1).

## 2. An explicit box for the labels

Fix $0<\epsilon<1$ and put
$$
     U=2(2x+\theta),\qquad
     \gamma=\min\left\{\frac12,
          \left(\frac{3x}{(D+2)(4D)^{1/3}U}\right)^6\right\}.
$$
In calculating $F^{[D]}$ take patterns with $C/H\le U$. This suffices since a root with two leaves of equal mass and all labels one has ratio $U/2$.

First $H\ge\gamma$. Let $1-v$ be the mass of a heaviest leaf, so $H\ge-\log_2(1-v)\ge v$. If $v<1/2$, at one of at most $D$ vertices on that leaf's path, the other child receives mass at least $v/D$. The parent and preferred child have mass at least $1/2$ each. By their triple product constraint and the arithmetic-geometric mean inequality,
$$
         C\ge3x\left(\frac{v}{4D}\right)^{1/3},\qquad
         H\le H_2(v)+v D\le (D+2)\sqrt v ,
$$
where $H_2$ is binary entropy in bits, bounded as in [the ratio calculation](ratios.md). Together with $C/H\le U$ this gives $v\ge\gamma$.

Delete leaves of probability below
$$
                   \xi=\frac{\epsilon^2\gamma^2}{64(D+2)^2 2^D}
$$
and vertices on no remaining path. The retained tree can have unary vertices. Keep the conditional law on its leaves. For deleted mass $p\le 2^D\xi$, the retained entropy multiplied by $1-p$ is at least $H-H_2(p)-pD\ge H-\epsilon\gamma/8$. In particular it is positive. The expected cost before renormalizing does not increase. Since the mass through every remaining vertex before renormalizing is at least $\xi$, every remaining label is at most $UD/(x\xi)$ by $C\le UD$.

Choose an integer $M$ with
$$
        M\ge \max\left\{2,\frac{UD}{x\xi},
                     \sqrt{\frac{8(D+1)(x+\theta)}{\epsilon x\gamma}}\right\}.
$$
Every label participating in a remaining binary constraint is at least $M^{-2}$ because the other two labels are at most $M$. Raise any smaller label to $M^{-2}$. This increases the expected cost before renormalizing by at most $(D+1)(x+\theta)M^{-2}\le\epsilon x\gamma/8\le\epsilon C/8$, using $C\ge x H$ from [the support bound](support.md). The new ratio has increased by a factor of at most $(1+\epsilon/8)/(1-\epsilon/8)\le1+\epsilon$.

## 3. The finite recursion

Take any rational $r>1$ and choose the least positive integer $K$ with $r^K\ge M^2$. Round the base-$r$ logarithms of labels to adjacent integers by the [joint rounding rule, §2](separation.md), using the grid
$$
                        \mathcal G=\{r^i:-K\le i\le K\}.
$$
For clarity the fractional parts at a binary triple can be realized as the means of three bits whose sum meets the lower integer target, or equals the target when equality is required. Indeed the polytope given by the unit cube and this sum constraint has only integral vertices. Two fractional entries could move in opposite directions, and a lone fractional entry could move unless the sum were tight, which would force integrality. Glue the triple laws from the root down by conditioning on each already chosen parent bit. Every coordinate has the right mean. Under unbiased rounding the expected label grows by a factor at most $1+(r-1)^2/8$ by the chord estimate there. Hence some joint choice gives at most that factor for the total weighted cost.

Let $Q$ be the minimum ratio on grid-labeled trees of depth at most $D$, now allowing unary vertices and either initial parity. Then
$$
       \boxed{\quad
          \frac{Q}{(1+1/D)(1+\epsilon)(1+(r-1)^2/8)}
                          \le F\le Q .
                 \quad}                                            \tag{2}
$$
The upper estimate uses the same tiny initial unary vertex as in §1. The lower estimate follows by applying the preceding approximations to a sequence approaching $F^{[D]}$.

No discretization of the leaf probabilities is needed. To compare $Q$ with $z>0$, put $c_+=x+\theta$, $c_-=x$ and define
$$
   W_0^\pm(a)=2^{-c_\pm a/z}
$$
for $a\in\mathcal G$. For $j\ge1$ put
$$
  W_j^\pm(a)=2^{-c_\pm a/z}
       \max\left\{1,\ \max_b W_{j-1}^\mp(b),\
                   \max_{b,d}\big(W_{j-1}^\mp(b)+W_{j-1}^\mp(d)\big)
            \right\}.                                              \tag{3}
$$
The labels in the maxima range over the grid. In the final maximum require $abd\ge1$ or $abd=1$ for the subcubic case. This recursion maximizes the sum over leaves of $2^{-\text{path cost}/z}$ by choosing a leaf, one child or two. By [the entropy identity (4)](support.md), the largest value over $W_D^\pm(a)$ equals one precisely at $z=Q$. It is strictly increasing in $z$, as a maximum over finitely many strictly increasing functions. Trees with a single leaf give values below one at every finite $z$.

For rational input parameters one may enclose these powers by ordinary converging bounds for exponentials and $\log 2$. To avoid needing equality decisions, search for pairs of nearby positive rationals at which the rigorous comparisons are strict in opposite directions, interleaving the precision increases. Such pairs exist at arbitrary resolution by continuity and strict increase. The finite grid and (2) then give arbitrarily tight relative enclosures as $D$ grows, $\epsilon$ decreases and $r$ approaches one.

The scalar integral $I(T)$ of [the endpoint ratio note](ratios.md) is computable by the same bounds. On a compact subinterval of $(0,T]$ bracket the integral by monotone sums using the enclosures for $F_1$ in the original slope notation. The omitted interval $[0,\delta]$ costs at most $3\delta^{1/3}$ since $F_1(x)\ge x^{2/3}$. The inverse follows by strict bracketing. This concerns approximation of constants. It makes no claim of a finite yes-or-no test on the boundary of the set of possible laws.

## Small check

Run the [integer and rational check](finite.py) with Python 3.9 or later.

~~~
python3 -IB finite.py
~~~

For depth two and labels $1/2,1,2$ the script enumerates all leaf-cost vectors at $x=\theta=2$ independently of the value recursion. There are $4,534$ labeled trees counting both root parities and the two constraint regimes. Choosing four rational values of $2^{-1/z}$ makes every power rational. The direct sums agree with all 48 computed maxima, including tests on both sides of the comparison with one. This is a finite check of (3). It does not assert that such a small grid suffices for accurate approximation in (2).
