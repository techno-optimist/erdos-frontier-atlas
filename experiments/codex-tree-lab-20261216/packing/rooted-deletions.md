# The distribution after pruning a path

Recall $H_d$ from [the orbit theorem](rooted-orbits.md). Delete a
pendant path of $d$ edges and ask how many equivalent positions the
attachment vertex then has. Maximize over the deletion. This is the
quantity governing the [star extension](rooted-spokes.md). Its leading
constant is independent of the fixed length $d$. Here we determine
its law to additive $o(1)$ in probability at every growing threshold,
including the effect of the deletion.

Use $J_h,\tau,\rho$ from [the distribution formulas](rooted-law.md),
with **unordered** rooted shapes in those sums. In both cases the
original sample is an unrooted tree. Put
$$
 A_h=\begin{cases}
       h &\text{uniform labeled tree},\\
       1 &\text{uniform unlabeled tree}.
     \end{cases}
$$

**Theorem.** For every fixed $d\ge1$ and all integer sequences $h\to\infty$,
$$
   \Pr(H_d<h)=\exp\left(-N A_h\rho^d J_h/\tau\right)+o(1).
                                                                         \tag{1}
$$
Thus relative to no pruning the exponent at threshold $h$ changes
by the factor $h e^{-d}$ for Cayley trees, but by $\rho^d$ for
unlabeled trees. In particular for the latter the law agrees to
$o(1)$ with that of the **unpruned** statistic in a uniform tree
of size $\lfloor\rho^d N\rfloor$. In (1) one may use the cycle-length
formula of [§5 there](rooted-law.md) in the unlabeled case.

The first part of the proof identifies a probability controlling
the exponent. The remaining parts compare that probability to $J_h$.

## 1. The obstruction at a root

For rooted trees initially require that the pendant path run away from
the root, and take root-preserving automorphisms after the deletion.
Call a rooted shape good if this statistic is below $h$. Write
$G$ for the good shapes and assume $h\ge2$. An orbit always refers
to the root-preserving group in the specified shape.

All child shapes must be good. Indeed every allowed deletion within a
child still works in the parent, with at least as many equivalent
vertices. A deletion directly at the root gives orbit size 1.
For the remaining cases take a rooted shape $U$ and an orbit $O$
of vertices in $U$, of size $q<h$. Add a path of length $d$ at one
member of $O$ and call the resulting shape $V$. Write
$b=\lceil h/q\rceil\ge2$. Whenever $U,V\in G$, forbid the joint event
$$
                     n_U\ge b-1,\qquad n_V\ge1,                        \tag{2}
$$
where $n_U,n_V$ are child counts by shape. These are all remaining
obstructions. Deletion in a copy of $V$ produces the shape $U$,
so the orbit at the attachment point is multiplied by $n_U+1$.
A deletion giving $q\ge h$ inside $V$ is already excluded by
goodness of $V$. A positive count of $U$ requires its goodness too.

Give the counts indexed by $G$ independent laws. Use Poisson means
$w(U)$ for labeled sampling and probabilities
$(1-w(U))w(U)^j$ for count $j$ for unlabeled sampling.
Let $P_h$ denote the probability of avoiding every event (2), and
$K_h=-\log P_h$. The all-zero assignment has positive probability
since $\sum_U w(U)=1$.

### A uniformly analytic correction

Write $Y_G$ for the ordinary shape series with weights $w_z(U)$
as in [the distribution formulas](rooted-law.md), restricted to $G$.
In formal series the child decomposition gives
$$
          Y_G=z\exp(Y_G+B_G)P_h(z),                                    \tag{3}
$$
where $P_h(z)$ replaces $w$ by $w_z$, and $B_G=0$ in the labeled
case or $B_G(z)=\sum_{j\ge2}Y_G(z^j)/j$ otherwise. Indeed the
exponential is the unrestricted multiset product on good child types,
and normalizing its individual count weights gives exactly the
independent laws used for $P_h$.

We require analytic control of $P_h$ *beyond* $\rho$. The unrestricted
product of individual normalizations need not converge there. Fix
$\rho<R<\min(1/2,\sqrt\rho)$. Work first with finitely many shapes and
write each complex count law for $|z|\le R$ as
$\delta_0+\mu_U(z)$, the unit mass at zero plus a signed or complex
measure of total mass zero. The sum of the absolute masses of $\mu_U$ is at most
$a_U=C_0w_R(U)$ for an absolute constant $C_0$, by the Poisson and
geometric series. Each law still has total mass one.

Expand the expectation of the avoidance indicator over the subset $F$
on which the $\mu_U$ terms are used. Each term is analytic by absolute
convergence and bounded by $\prod_{U\in F}a_U$. It depends only on
the induced constraints on $F$, since all outside counts are zero.
Join two shapes whenever one can be obtained by adding a length-$d$
path to the other. If a vertex of $F$ is isolated in this graph on
$F$, the indicator ignores its count and the term vanishes.

The absolute majorant over the remaining finite sets converges.
Indeed this graph has degree $O_d(s)$ at a shape of size $s$ because
one can specify an addition by its attachment point and a deletion
by its tip. Neighbor sizes differ by $d$. Hence
$$
        D=\sup_U\sum_{V\sim U} a_V<\infty,\qquad
        \sum_{UV\text{ edge}}a_Ua_V<\infty.
$$
For the second assertion use $a_V\le C_0 R^{|U|-d}$ and the convergence
of $\sum_U |U| w_{R^2}(U)$. In any $F$ without isolates choose a
maximal matching. Every other vertex is adjacent to a matched vertex.
Summing over subsets of these extra neighbors costs at most $e^{2D}$
per matched edge. Summing over all matchings costs at most
$\exp(e^{2D}\sum_{UV\text{ edge}} a_U a_V)$.

This defines $P_h(z)$ by a uniformly convergent expansion on the
stated disk and agrees with the finite-shape limit. At $z=\rho$
it is the required probability by decreasing events. For each fixed
nonempty $F$ its term tends uniformly to zero as $h\to\infty$.
Indeed all shapes in $F$ are eventually good and every threshold
$b-1$ for them tends to infinity. The count series have uniform tails
and the integral of the constant indicator is zero. Thus $P_h(z)\to1$
uniformly and $-\log P_h(z)$ is an analytic perturbation tending to zero.

### Consequence for size conditioning

In the unlabeled case, $B(\rho)-B_G(\rho)=o(\rho^h)$ as before since
every bad shape has at least $h$ vertices. Also $K_h\ge\rho^{h+d}$
for all large $h$, by (2) with $U$ a single vertex and $V$ a chain.
In the labeled case both $B$ terms vanish. Thus (3) satisfies all
the hypotheses of the coefficient calculation in
[§2 of the distribution formulas](rooted-law.md), with $K_h$ in
place of $J_h$. It gives the rooted probability
$\exp(-NK_h/\tau)+o(1)$.

The same estimate holds for $H_d$. To see this, use the comparison
in §3 of that proof. A free witness after deletion has a first group
of $b'\ge2$ identical copies of a rooted shape $U$ in the shortened
tree, with $b'|U|\ge h$, apart from the exponentially rare equal halves.
If the original root is outside those copies and the appended path,
the deletion runs away from the root and the same symmetries still work.
Counting the possible exceptional rootings costs at most $b'|U|+d$
per witness. The orbit choice and restoration of the path add at most
polynomial factors in $b'|U|$ by (3) of [the orbit proof](rooted-orbits.md).
These remain summable against $w(U)^{b'}$ for $b'\ge2$, with the
tail for $b'|U|\ge h$ tending to zero. Large witnesses on at least
$N/3$ vertices retain their exponential bound. The vanishing bias
between rooted and free sampling proved in §3 of
[the distribution formulas](rooted-law.md) uses only the underlying trees and applies unchanged.

It remains to show
$$
                            K_h\sim A_h\rho^d J_h.                      \tag{4}
$$

## 2. Unlabeled sampling

For (2) the probability of the event is exactly
$\rho^{b|U|+d}$. Sum first over all shapes $U$ and orbits of size
$q<h$, ignoring goodness. We show that this sum is
$\rho^{h+d}(\Psi(h)+o(1))$, with the function $\Psi$ in
[§4 of the distribution formulas](rooted-law.md).
The vertex of a one-point $U$ accounts for the initial 1.

For a leaf orbit in any other shape set $s=|U|-q\ge1$. The same
marked-set argument there applies even when the orbit was not chosen
to be largest. Marking this particular orbit and removing it gives a
residual shape and parent set which recover the **marked** orbit.
There are at most $2^s[z^s]Y$ choices for fixed $s,q$, and exactly
$\sum_{r\mid q}c_{s,r}$ once $q>s^2$. The same dominated sum over
$s,b$ thus gives the rest of $\Psi(h)$.

For a nonleaf orbit the vertices have disjoint descendants, so
$|U|\ge2q$. At fixed $b$ their contribution divided by $\rho^{h+d}$
is bounded by
$$
          O(1)\sum_{j\ge 2h/b}j^{-1/2}\rho^{(b-1)j-h}
$$
using the rooted tree count and at most $j$ orbits in size $j$.
This is $O(h^{-1/2})$ for $b=2$, and exponentially small for
$3\le b\le h$, since then $(b-1)2h/b-h\ge h/3$.

To see that the sum is attained to this precision, truncate to the
one-point shape and the leaf terms with bounded $s,b$ and bounded
$bq-h$. The discarded normalized contribution is arbitrarily small
uniformly for large $h$ by the summable bound and geometric tails
in the formula for $\Psi$. Only boundedly many events remain.
Apart from the one-point case each has $|U|=h/b+O(1)$, so $U,V$
are good for large $h$, and $q>|U|/2$ makes the chosen orbit unique
for its shape. Different events thus have different base shapes $U$.
Their unordered pairs $\{U,V\}$ cannot coincide since $|V|>|U|$.
Independent events have negligible intersections. If two overlap in
a shape, one still needs a positive count of a different large shape,
of probability exponentially small in $h$. The one-point event has
no such overlap. Bonferroni therefore gives the stated asymptotic
for the union probability, and hence for its negative log avoidance
$K_h$. This proves (4) for the unlabeled case.

## 3. Labeled sampling

Here $\rho=e^{-1}$, $C=(4+\log 24)/3$. The useful comparison sum
marks one orbit $O$ in one shape $U$ and uses $q=|O|<h$,
$b=\lceil h/q\rceil$ as before. Put $t=bq$. Give this choice mass
$$
                         I(U,O)=w(U)^b/b!,
                  \qquad I_h=\sum_{U,O} I(U,O).
$$
There is a lower bound
$$
                      I_h\ge e^{-Ch-O(\sqrt{h\log h})}.                 \tag{5}
$$
Indeed take $U$ a full quaternary tree with a power of four
$q\in[\sqrt{h\log h},4\sqrt{h\log h})$ leaves and mark its leaf
orbit. The extra cost of putting $b$ such trees below a root is
as in [§3 of the fluctuations proof](rooted-scales.md).

### Concentration of the comparison sum

For the route to the marked vertex write $b_1=b$ for the initial
multiplicity. The remaining $b_2,\ldots,b_s$ are the successive child
multiplicities along the route inside $U$, **including ones**.
Let $Q_0=1$ and $Q_j=b_1\cdots b_j$, so $Q_s=t$. Denote by $V_j$
the residual shape at level $j$ after cutting the $b_{j+1}$ copies
containing the next position, starting at the root of $U$. For the
last position keep its full descendant tree $V_s$. In particular
$$
                   b|U|=\sum_{j=1}^s Q_j |V_j|.
$$

Let $D=h^{2/3}$ and $D_0=h^{1/4}$. Call a choice regular when
$$
 \begin{split}
    t-h &\le D,\\
    \sum_{j:\,b_j\ne1,4} Q_j &\le D,\\
    W=\sum_j Q_j(|V_j|-1)+\sum_{j:\,b_j=1}Q_j &\le D_0 .
 \end{split}                                                         \tag{6}
$$
The omitted mass, even weighted by $t$, is $o(I_h)$.

Here are the details of that estimate. For fixed $t$, the summation
over shapes and marked orbits is bounded just as in §3 of
[the orbit theorem](rooted-orbits.md), allowing all ordered
factorizations and dropping the threshold restriction. The upper bound
$t^{O(1)}e^{-Ct}$ proves the first truncation by (5). For the second,
each non-one factor contributes excess
$Q_{j-1}\delta(b_j)$ as defined in [the fluctuations proof](rooted-scales.md).
This is at least $\eta Q_j$ with fixed $\eta>0$ when $b_j\ne1,4$.

For the third, insert the weight $e^{\theta W}$ with fixed small
$\theta>0$ satisfying $R_*=\rho e^\theta<\sqrt\rho$. In the
sum over residual shapes the factor $Z_Q$ is replaced by
$$
             Z_Q^*=\sum_V w(V)^Q e^{\theta Q(|V|-1)}
                       \le \rho^Q R_*^{-2}Y(R_*^2)
                      \quad (Q\ge2).
$$
This follows termwise after factoring out $\rho^Q$, since the inverse
automorphism factors are at most one. Each additional run of ones
uses ratio $e^{\theta Q} Z_Q^*\le Y(R_*^2)<1$. Thus the summation
over each such run and the non-one level preceding it still costs
at most a constant times $\rho^Q$, besides the unchanged factorials.
The number of non-one factors is at most $\log_2 t$. At each fixed
ordered list of non-one factors the tilted sum is therefore at most
$t^{O(1)}$ times the mass of the single choice with this list,
no intervening ones, and all residual shapes single vertices.
This choice puts the indicated number of identical children at
every level. Its marked orbit consists of all leaves. Its mass is
exactly the product of the $\rho^{Q_j}$ and the factorial factors
for the non-one levels, and it belongs to $I_h$ since $q$ and $b$
have not changed. Different lists give different choices.
After the first two truncations $t\le h+D$. Therefore
$e^{-\theta D_0}$ beats all polynomial losses **relative to $I_h$**.
This proves the third truncation even with the extra factor $t$.

### What a regular orbit looks like

For a regular term $b\le D$ for large $h$, and $q\ge h/D$. Moreover
$$
                b|U|=\tfrac43 t+O(D).
$$
Indeed $Q_j=\tfrac43(Q_j-Q_{j-1})$ whenever $b_j=4$.
The total error in summing this identity over the other levels and
including residual sizes is $O(D)$ by (6). Hence
$|U|=(4/3+o(1))q$ and $|U|+d<h$. The orbit is a leaf orbit and
is uniquely largest since $q>|U|/2$. Both shapes $U,V$ are good,
as is $U$ in the unpruned test at threshold $h$.

One more fact is important. After growing a path at a representative
of this orbit,
$$
                             w(V)=q\rho^d w(U).                        \tag{7}
$$
At each ancestor, the selected child becomes different from its
formerly identical siblings because its size increases. Any child
outside that group of copies has size at most $D_0/Q_j$ by the bound on $|V_j|-1$.
The selected child originally had size at least $t/Q_{j+1}$ by
the marked positions it contains. For large $h$ the first bound is
smaller than the second, since
$$
                    b_{j+1}D_0\le (4+D)D_0=o(t).
$$
Thus no new equality is formed. At each ancestor along the path the
symmetry factor falls by the former multiplicity $b_{j+1}$. Their
product is $q$ and the appended chain has no internal permutation,
proving (7).

### Comparing the probabilities

The probability of at least $b$ copies of any single shape of Poisson
mean $w$ lies between $e^{-w}w^b/b!$ and $w^b/b!$, by the exact count
and the factorial moment. For the unpruned events in (1) of
[the distribution formulas](rooted-law.md) this gives $J_h\sim I_h$.
Indeed every relevant shape gives a summand in $I_h$ by marking a
largest orbit. The log correction costs a factor $1+o(1)$ uniformly,
since the sum of the upper bounds over these shapes is at most
$I_h=o(1)$. In the other direction all regular terms have distinct
base shapes by uniqueness of the largest orbit, and have $w(U)=o(1)$.

The probability of (2) is at most
$$
             \frac{w(U)^{b-1}}{(b-1)!}\, w(V)
                      \le t\rho^d I(U,O).
$$
The inequality uses $w(V)\le q\rho^d w(U)$ by the stabilizer of the
attachment point. For regular terms both inequalities are equalities
up to relative $o(1)$, by (7) and the Poisson bounds. Since
$t/h\to1$ uniformly on regular terms and the other terms have
negligible total weighted mass, the sum of event probabilities is
asymptotic to $h\rho^d I_h$.

This is also the probability of the union to relative error $o(1)$.
Restrict to the regular terms. Pairs with disjoint shape sets are
independent and contribute intersections of total mass at most the
square of the sum, negligible by the exponential bound on $I_h$.
Each remaining event overlaps in a shape with at most $O_d(h)$ others,
since the adjacency graph has linear degree, regular shapes have
size at most $h$, and regular base shapes are distinct. No two events
use the same two shapes. Conditional on one, the other needs a positive
count of an additional shape of size at least $h/D$, costing at most
$\rho^{h/D}$. These intersections are negligible too. This proves
the lower bound by Bonferroni, and taking the negative log of avoidance
proves (4), finishing (1).

## Checks

[The finite replay](rooted_deletions.py) reconstructs the root constraints
and compares the resulting decisions with direct deletion and orbit
counts. It also checks the mass of the symmetric choices in the tilted
bound and the effect of growing a path at a marked leaf.

Run `python3 -IB rooted_deletions.py` beside [rooted.py](rooted.py),
[rooted_orbits.py](rooted_orbits.py) and [rooted_scales.py](rooted_scales.py).
It checks $9,141$ root recursions through size 11, $1,929$ level
constructions, and two exact subset expansions on the eight rooted
shapes through size four.
