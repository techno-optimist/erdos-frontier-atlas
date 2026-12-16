# Why the Cayley orbit has large downward fluctuations

For labeled sampling, the [orbit theorem](rooted-orbits.md) gives the
same leading term
$$
            a=\frac{\log N}C,\qquad C=\frac{4+\log 24}{3}
$$
for $H_d$ after any fixed length of deletion, including $H_0$ before
deletion. It also applies to ordered multiplicity $S$ and root-preserving
multiplicity $M$ of the conditioned Poisson tree. Here is a refinement.
**Centering at this leading term gives no tight error.** The obstruction
comes from arithmetic on the possible branch counts.

For any of the statistics just listed call the answer $X$. There are
absolute constants $A,c>0$ such that, for each fixed $d$,

* with probability tending to one,
  $a-A\sqrt{a\log a}\le X\le a+A\log a$,
* along one sequence of sizes, $|X-a|\le A\log a$ with probability
  tending to one,
* along another, $X\le a-c\sqrt a$ with probability tending to one.

There is **no deterministic centering** that makes the errors tight.
At suitably chosen sizes the law has positive mass at a particular
power of four, and also positive mass below it by order $\sqrt a$.
Thus the obstruction is present even within a single distribution.

## 1. Excess cost over the optimum

Write
$$
            \delta(b)=b+\log b!-C(b-1),\qquad b\ge2.
$$
By the unique minimizer in (1) of the orbit proof,
$\delta(4)=0$ and $\delta(b)\ge\eta b$ for all other $b\ge2$,
with a fixed $\eta>0$. Indeed the ratio to $b$ tends to infinity.

For an integer $t\ge2$ write $u(t)$ for the result of dividing out
all factors of 4. In every ordered factorization of $t$, look just
after the last non-four factor. If there was such a factor $b_j$,
the prefix product $Q_j$ at that point is at least $u(t)$, since
the remaining factors are all fours. Thus
$$
      \sum_i Q_{i-1}\delta(b_i)\ge
           \eta Q_j\ge\eta u(t).
$$
If all factors are fours, $u(t)=1$ and we can lose the constant
$\eta$ in this inequality.

In the product estimate in §3 of the orbit proof the main exponent
before taking its negative was exactly
$C(t-1)+\sum_i Q_{i-1}\delta(b_i)$. Keeping the excess, we obtain
$$
 \Pr(\text{some orbit of size }t\text{ after an allowed deletion})
       \le O(N)t^{O(1)}e^{-Ct-\eta u(t)}+e^{-\Omega(N)}.               \tag{1}
$$
For clarity this event only counts the orbit at the attachment point,
with an arbitrary marked vertex when $d=0$. To bound $S$ or $M$ from
above, use $H_0$.

Summing above $t=a+A\log a$ gives the uniform upper bound for
large enough $A$. In fact $H_0\le a+O_p(1)$ in the one-sided sense
that $(H_0-a)_+$ is tight. To see this, §2 of the orbit proof can
omit the factor $t$ in its (3) for $d=0$. Also its $Z_Q$ is
$\rho^Q(1+O(\rho^Q))$ since all nonleaf shapes have weight at most
$\rho^2$, and the sum of their weights is at most one. The factors
$Z_{Q_i}/(1-Z_{Q_i})$ after removing $\rho^{Q_i}$ thus give
a bounded product over strictly increasing $Q_i$. Finally group
factorizations by the prefix product $v$ after the last non-four
factor, or $v=1$ for all fours. There are at most $v^2$ possible
prefixes and at most one suffix per prefix, so their remaining
total cost factor is bounded by
$1+\sum_{v\ge2}v^2 e^{-\eta v}$. This removes the polynomial loss
in the upper estimate without the $u(t)$ bonus. For $d>0$ the
same reasoning works with the original factor $t$ retained. Thus
for $\beta=\mathbf1_{d>0}$ we also have the bound
$$
              O(N)t^\beta e^{-Ct}+e^{-\Omega(N)}                    \tag{2}
$$
for the event in (1).

### Exact minimum at a given size

The minimum of $\sum_i Q_{i-1}(b_i+\log b_i!)$ has a simple rule.
Factor $t$ into primes and replace as many pairs of twos as possible
by fours. Use these factors in decreasing order of
$g(b)=(b+\log b!)/(b-1)$, namely

* the primes at least 11, in decreasing order,
* a possible single 2,
* then all 7s, 5s, 3s and 4s, in that order.

Indeed the cost of placing $a,b$ consecutively instead of $b,a$,
before multiplication by their prefix, differs by
$(a-1)(b-1)(g(b)-g(a))$. The order follows from (1) of the
[orbit proof](rooted-orbits.md) and $g(7)<g(2)<g(11)$.
Two adjacent twos cost more than one four, so after sorting there
can be at most one two in an optimum.

Every composite factor $ab\ne4$ with $2\le a\le b$ costs more
than splitting it into $a$ followed by $b$. This is equivalent to
$$
                        \frac{(ab)!}{a!(b!)^a}>e^a.
$$
The left side counts partitions into $a$ blocks of size $b$.
For $a=2$ it is at least $\binom63/2=10$. For $a\ge3$ first
arrange the objects in $b$ layers of $a$ elements and distribute
one object of each layer to each block, ordering the blocks by
the first layer. This gives at least $(a!)^{b-1}\ge(a!)^2>e^a$.
The rule follows. The corresponding tree with one uniform arity per
level has negative log weight exactly one plus this minimum.

## 2. A sequence where every nearby size is expensive

Let $m=4^j$, $y=m^2+m/2$ and $N=\lceil e^{Cy}\rceil$.
Then $a=y+o(1)$. Every integer with $|t-y|\le m/4$ avoids all
multiples of $m$, so the largest power of four dividing it is at
most $m/4$. Hence $u(t)\ge m$. For $\kappa>0$ sufficiently small,
the sum of (1) over $y-\kappa m\le t\le y+m/4$ is at most
$$
                   m^{O(1)}\exp((C\kappa-\eta)m)=o(1).
$$
All larger $t$ are already excluded with high probability. Since
$m\sim\sqrt a$, this proves the downward gap.

## 3. Shapes that nearly meet the upper estimate

Take $b\ge2$ copies of a full quaternary tree with $m=4^j$ leaves
and make their roots the children of one new vertex. The $t=bm$
leaves are all equivalent, including in the ordered path sense.
In the weight notation of the orbit proof this shape has
$$
                  -\log w = 1+C(t-1)+\delta(b).
$$
For $H_d$ append the path of length $d$ at one leaf, increasing this
cost by at most $d$.

Let $h=a-A\sqrt{a\log a}$ and choose $m$ a power of four in
$[\sqrt{a\log a},4\sqrt{a\log a})$. Set $b=\lceil h/m\rceil$.
Then $h\le t<h+m$ and $\delta(b)=O(b\log b)=O(\sqrt{a\log a})$.
Taking $A$ large gives $Nw\gg\log N$, so the avoidance bound (5)
of the orbit proof gives the claimed lower bound.

Finally let $t=4^j$ tend to infinity and take
$N=\lceil t^2e^{Ct}\rceil$. Use the pure quaternary tree, with cost
$1+C(t-1)$ before the possible addition of the path.
Again $Nw\gg\log N$, but now $a-t=O(\log a)$. This gives the
other sequence of sizes.

## 4. A distribution split across a growing gap

Take $y=4^j$, $m=4^{\lfloor j/2\rfloor}$ and
$N=\lfloor\lambda e^{Cy}/y^\beta\rfloor$ for a small fixed
$\lambda>0$. Use $d=0$ for $S,M$. For $0<|t-y|\le m/2$ we
have $u(t)\ge m$, since $m$ divides $y$ but cannot divide $t$.
As in §2, for sufficiently small fixed $\kappa>0$ we can exclude
**all** $t\ge y-\kappa m$ except $y$ with probability tending
to one. By (2) the probability of an orbit of size exactly $y$
is at most $K\lambda+o(1)$ for some fixed $K$. Choose $\lambda$
so this is eventually below $1/2$. Hence
$\Pr(X< y-\kappa m)\ge 1/2-o(1)$.

On the other hand the pure quaternary shape with $y$ leaves and
a possible appended path has weight
$$
                    w(P)= y^\beta e^{-1-C(y-1)-d}.
$$
Indeed for $d>0$ at every ancestor the distinguished child is now
strictly taller than the others, reducing its local factorial
from $4!$ to $3!$. Consequently $Nw(P)$ tends to
$\mu=\lambda e^{C-1-d}>0$.

Count occurrences $Z$ of $P$ as a fringe subtree of a uniform
rooted labeled tree of size $N$, writing $s=|P|=O(\log N)$.
For $r=1,2$, with falling factorials,
$$
   \mathbb E(Z)_r=
   \frac{(N)_{rs}(N-rs)^{N-rs-1+r}}
        {a(P)^r N^{N-1}}
     \sim (Nw(P))^r.
$$
Here $a(P)$ is the rooted automorphism group size. Distinct fringe
subtrees of the same size are disjoint. Choose the ordered disjoint
copies, choose any rooted labeled residual tree and attach each
copy at any residual vertex. The asymptotic follows from $s^2/N=o(1)$.
Cauchy–Schwarz gives $\Pr(Z>0)\ge \mu/(1+\mu)-o(1)$.
Forgetting a uniform root gives a uniform unrooted labeled tree.
By §3 every such occurrence implies $X\ge y$ and all values above
$y$ occur with probability $o(1)$. Therefore
$\Pr(X=y)\ge\mu/(1+\mu)-o(1)$. The two ranges are separated by
order $\sqrt a$, proving the assertion about centering.

[The arithmetic replay](rooted_scales.py) minimizes the exact cost
over all ordered factorizations at small $t$ and checks both the
quaternary equality cases and the deficit intervals.
Run `python3 -IB rooted_scales.py` beside [rooted.py](rooted.py)
and [rooted_orbits.py](rooted_orbits.py). It compares $2,099$
factorizations for $2\le t\le160$ using rational bounds on $e$,
checks $131,086$ divisibility tests and verifies $46$ small
instances of the exact fringe moment formula.
