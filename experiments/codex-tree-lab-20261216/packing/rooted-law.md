# Distribution formulas for the largest orbit

The [orbit theorem](rooted-orbits.md) gives the leading constants. The
[Cayley fluctuations](rooted-scales.md) show that a bounded window
about one center cannot describe the distribution in that model.
We can still give an asymptotic formula at **every** growing threshold.
For uniform unlabeled trees it yields a different phenomenon, a bounded
window with an explicit, nonconstant arithmetic correction to the
exponent. This correction comes from the cycle length of a typical
vertex in a random automorphism.

## 1. Three cases

Use the following table. A shape $U$ is always rooted. A vertex $v$
has $d_v$ children. In the first row, $a(U)$ denotes the size of the
root-preserving automorphism group.

| Sampling and statistic | Shapes in the sum | Critical weight $w(U)$ |
|---|---|---|
| Cayley, $M$ or $M_F$ | unordered | $e^{-\lvert U\rvert}/a(U)$ |
| Conditioned Poisson(1), $S$ | ordered | $e^{-\lvert U\rvert}/\prod_v d_v!$ |
| Uniform unlabeled, $M$ or $M_F$ | unordered | $\rho^{\lvert U\rvert}$ |

Here $S$ uses ordered path equivalence, $M$ root-preserving orbits and
$M_F$ free orbits as in [the definitions](rooted-orbits.md).
Use the uniform rooted sampling law for $M$ and the uniform unrooted
law for $M_F$. Set $\rho=e^{-1}$ in the first two rows. In the third row
$\rho\approx0.33832$ is the rooted tree radius. In all three rows the
rooted weights sum to one. The ordered weights in row two are precisely
the probabilities before conditioning.

Define $m(U)$ recursively. Take the maximum of 1 and
$b\,m(V)$ over child shapes $V$ occurring with multiplicity $b$.
This is the desired rooted statistic on $U$, since identical child
shapes give matching classes inside each copy and each such class
extends over all the copies. Here equality of shapes uses the
ordering convention of the table.

For $h\ge2$ and $m(U)<h$, put $k(U)=\lceil h/m(U)\rceil$.
Define
$$
 J_h=\begin{cases}
 \displaystyle\sum_{m(U)<h} -\log\Pr(\operatorname{Poisson}(w(U))<k(U))
        &\text{first two rows},\\[3pt]
 \displaystyle\sum_{m(U)<h} -\log(1-w(U)^{k(U)})
        &\text{third row}.
 \end{cases}                                                         \tag{1}
$$
These sums converge. Each term is $O(w(U)^2)$ since $k(U)\ge2$.
Let $Y(z)$ be the full rooted series with coefficients obtained by
replacing $\rho$ in $w$ by $z$. Put $B(z)=0$ in the first two rows
and $B(z)=\sum_{i\ge2}Y(z^i)/i$ in the third. Then
$Y=z\exp(Y+B)$ and $Y(\rho)=1$. Set $\tau=1+\rho B'(\rho)$.

**Theorem.** In each row, for the indicated statistic $X$ at size $N$,
$$
                  \Pr(X<h)=\exp(-N J_h/\tau)+o(1)                      \tag{2}
$$
as $N\to\infty$ for every integer sequence $h\to\infty$.

The weights in (1) use unrestricted tree laws. They can be evaluated
without conditioning on size $N$. Truncating at shape size $s$ loses
at most $O(\rho^s)$ since each omitted weight is at most $\rho^s$.

## 2. The rooted series with a bound on multiplicity

Let $Y_h$ sum just the shapes with $m(U)<h$. At the root each child
shape $U$ must itself pass this test and can occur from zero through
$k(U)-1$ times. In rows one and two the contribution of $b$ copies is
$w_z(U)^b/b!$ where $w_z(U)$ replaces $\rho$ by $z$ in the weight.
In the first row this is the symmetry factor. In the second the
multinomial number of child orderings cancels the factorial of the
root's degree. In the third row the contribution is $w_z(U)^b$.

Therefore, as series at zero,
$$
 Y_h=z\exp(Y_h+B_h-J_h(z)),
$$
where $B_h$ uses $Y_h$ in place of $Y$ and $J_h(z)$ uses $w_z$
in (1). In the Poisson formula the analytic probability factor
means $e^{-w_z}\sum_{j<k}w_z^j/j!$. Use the log branch at zero.

Choose $\rho<R<\min(1/2,\sqrt\rho)$. On $|z|\le R$ the functions
$J_h(z)$ are analytic and tend uniformly to zero. Indeed the Poisson
factor differs from one by at most
$e^{|w_z|}(e^{|w_z|}-1-|w_z|)<1/2$, the geometric factor by at most
$1/4$. The logs are dominated by a constant times $w_R(U)^2$,
summable by $Y(R^2)<\infty$. Each fixed shape contributes a term
tending to zero. Also $B_h\to B$ uniformly there, by absolute
convergence. At the positive point $\rho$ we have
$$
                  B(\rho)-B_h(\rho)=o(J_h).
$$
This is immediate when both series vanish. In the unlabeled case
every excluded shape has size at least $h$, so the difference is at
most $O(\rho^h)\sum_{|U|\ge h}w(U)=o(\rho^h)$. The single leaf gives
$J_h\ge\rho^h$.

Write $D_h(z)=z\exp(B_h(z)-J_h(z))$ and $D(z)=z\exp B(z)$.
Since $D(\rho)=e^{-1}$ and $D'(\rho)=\tau/(e\rho)>0$,
there is a unique real $\rho_h$ close to $\rho$ with
$D_h(\rho_h)=e^{-1}$. Uniform convergence with derivatives nearby gives
$$
                    \log(\rho_h/\rho)=(1+o(1))J_h/\tau.               \tag{3}
$$

### Uniform coefficient extraction

For clarity, the square-root analysis giving the coefficient ratio
is detailed here. Write $F(u)$ for the inverse at zero of $v e^{-v}$.
Then $Y_h=F(D_h)$ near zero. The series of $F$ is the rooted Cayley
series with radius $1/e$, positive coefficients at every positive
degree and boundary value $F(1/e)=1$. It converges absolutely on
the closed disk. At every other boundary point $|F(u)|<1$, so the
implicit function theorem continues it across the boundary there.
Near $u=1/e$ the local inverse from below has a convergent expansion
in $\sqrt{1-eu}$, beginning $1-\sqrt{2(1-eu)}$, by factoring the
double zero of $1-eve^{-v}$ at $v=1$.

Scale $z=\rho_h x$. On $|x|\le1$, $D(\rho x)$ is in the closed
disk $|u|\le1/e$ and equals $1/e$ only at $x=1$. In the third row
use the positive coefficients of $z^2,z^3$ in $B$ for strictness
on the unit circle. In the first two $D$ is the identity.
Thus away from any fixed small neighborhood of 1 the compositions
continue uniformly a little beyond this disk by compactness. Near
1 the functions $1-eD_h(\rho_h x)$ factor as $1-x$ times analytic
factors converging uniformly to a function of value $\tau$ at 1.
We obtain analytic continuation to a common disk $|x|<1+\delta$
slit from 1 to the right, and a uniformly bounded convergent expansion
near 1,
$$
 Y_h(\rho_h x)=1-b_h\sqrt{1-x}+c_h(1-x)+O(|1-x|^{3/2}),
 \qquad b_h\longrightarrow b=\sqrt{2\tau}.
$$
The branch agrees with the series by continuation along the real
interval from zero.

Consequently
$$
             [z^N]Y_h(z)=\rho_h^{-N}
               \left(\frac{b_h}{2\sqrt\pi}N^{-3/2}+O(N^{-5/2})\right)
$$
uniformly for large $h$. Indeed subtract the displayed terms and
deform the coefficient contour out to $1+\delta/2$, running along
the two sides of the short slit. The remainder contributes
$O(\int_0^{\delta/2} t^{3/2}(1+t)^{-N-1}\,dt)=O(N^{-5/2})$
there, and the outer circle is exponentially small. The square-root
coefficient itself follows from the binomial series and Stirling.
The same argument applies to $Y$ with $\rho,b$.
Dividing coefficients and using (3) proves (2) for the rooted
statistics. A relative $o(1)$ in the nonpositive exponent costs
only additive $o(1)$ in the probability even when $NJ_h$ is unbounded.

## 3. Passing from rooted to free orbits

We first compare $M$ and $M_F$ on the **rooted** sample. A tree with
$M_F\ge h$ has a witness as in §2 of [the orbit theorem](rooted-orbits.md).
Apart from exponentially rare equal halves, it contains a vertex $v$
with $b'\ge2$ copies of an identical branch $U$, giving an orbit
of size at least $h$. If the distinguished root is outside these
copies then the same permutations and internal symmetries still
work, so $M\ge h$ too.

The probability of a witness with $b'|U|\ge N/3$ is exponentially
small even after allowing up to $N$ root choices. For smaller witnesses
sum the weights of the residual trees rooted at $v$. This costs
$O(N^{-3/2})$, canceled by the normalization in the rooted sample.
There are at most $b'|U|$ choices of root inside the copies. The total
weight with this marking costs at most this factor, by orbit-stabilizer
or simply by counting rootings. Hence the disagreement probability
is at most an exponentially small term plus
$$
               O(1)\sum_{b'\ge2,\ b'|U|\ge h} b'|U|\, w(U)^{b'}=o(1),
$$
summing over all rooted shapes $U$. The series converges absolutely
by $w(U)\le\rho^{\lvert U\rvert}$ and $\sum w(U)=1$.

In labeled sampling forgetting a uniform root gives a uniform tree.
In unlabeled sampling this biases a free shape by its number $A$ of
vertex orbits. We include an argument that this bias vanishes in
total variation.

Let $U_0(z)$ count unrooted unlabeled trees. We have
$$
            U_0=Y-\tfrac12 Y^2+\tfrac12Y(z^2).
$$
Indeed on a tree any automorphism fixes a subtree, or interchanges
the ends of a central edge with no fixed vertex. Its numbers of
fixed vertices plus fixed undirected edges minus fixed directed
edges total one in both cases. Averaging by Burnside gives the
identity, since cutting a marked edge gives an unordered or ordered
pair of rooted shapes respectively.

With $r=\sqrt{1-z/\rho}$, the equation for $Y$ gives
$Y=1-br+(b^2/3)r^2+O(r^3)$, by expanding $\log Y-Y$ and matching
the cubic term. Thus the first nonanalytic term in $U_0$ is
$(b^3/3)r^3$, and the same contour argument gives coefficient
asymptotic $b^3\rho^{-N}N^{-5/2}/(4\sqrt\pi)$.

Under uniform free sampling, $\mathbb E A=[z^N]Y/[z^N]U_0\sim 2N/b^2$.
Also $A^2$ is at most the number of orbits of ordered pairs of
vertices, allowing coincidence. All trees marked with such a pair
have series $Y/(1-Y)$ by listing the rooted shapes along their
oriented connecting path. Its leading term $1/(br)$ gives
$\mathbb E A^2\le (1+o(1))4N^2/b^4$. Therefore
$A/\mathbb E A\to1$ in mean square and the bias vanishes.
This proves (2) for the free statistics.

## 4. The arithmetic correction in the unlabeled case

Count rooted unordered shapes on $s$ vertices with a marked set of
$r$ vertices. Require that no marked vertex has leaf children and that
the rooted automorphisms preserving the set act transitively on it.
Count up to isomorphism respecting the marked set and call the number
$c_{s,r}$. Define
$$
 \Psi(h)=1+\sum_{k\ge2}\sum_{s\ge1}\sum_{1\le r\le s}
       c_{s,r}\rho^{ks}\frac{\rho^{kr\lceil h/(kr)\rceil-h}}{1-\rho^{kr}}.
                                                                         \tag{4}
$$
Then $J_h/\rho^h=\Psi(h)+o(1)$. In particular $M_F$ and $M$ both
equal $\log_{1/\rho} N+O_p(1)$, but the exponent in (2) includes
a nonconstant correction even after removing $N\rho^h$.

To check this formula replace each $-\log(1-w(U)^k)$ by $w(U)^k$
at uniformly vanishing relative error, since $k|U|\ge h$.
A single leaf gives the initial 1 after division by $\rho^h$.
For any other $U$ put $q=m(U)$ and $s=|U|-q\ge1$.
A largest orbit can be chosen among leaves, since passing to a child
never decreases orbit size. Delete its $q$ leaves. Their parents form
a set of $r$ vertices of the remaining shape, with $r\mid q$ and
$q/r$ deleted leaves at each. Thus for fixed $s,q$ the number of
possibilities is at most $2^s[z^s]Y$, by choosing a subset in the
remaining shape.

For fixed $s$ and $q>s^2$, the parents are recognized after restoration
as exactly the vertices with more than $s$ leaf children. None had
other leaf children because all sibling leaves are equivalent.
All marked vertices have the same depth, so deleting the leaves cannot
turn another of their children into a leaf. The symmetries of $U$
induce a transitive action on the marked set. Conversely from any
such marked shape with $r\mid q$, adding $q/r$ leaves at each marked
vertex creates a single orbit of size $q$. No other orbit can have
that size, since only $s<q$ other vertices remain and the added
leaves are recognizable. This recovers the marked shape uniquely.
Thus for fixed $s$ and all sufficiently large $q$ the count equals
$\sum_{r\mid q}c_{s,r}$.

For each fixed $k\ge2$ sum over $\lceil h/k\rceil\le q<h/(k-1)$,
the range where $k(U)=k$. The weight after normalization is
$\rho^{ks}\rho^{kq-h}$. At fixed $k,s$ we may use the count just
proved and extend the upper limit in the geometric sum to infinity
at a cost tending to zero. Summing first over multiples of each $r$
gives (4). The actual and extended sums at fixed $k,s$ are both
bounded by $2^s([z^s]Y)\rho^{ks}/(1-\rho^k)$. This is summable in
$k,s$ because $2\rho<1$, proving the approximation.

Each term of (4) is periodic in $h$, and convergence is uniform.
Along $h=j!$ every fixed term tends to its maximum, and along
$h=j!+1$ it tends to its minimum. The limits differ already in the
term $k=2,s=r=1$. Taking $N$ nearest to $\rho^{-h}$ therefore gives
two different limiting probabilities in (2) with $N\rho^h\to1$.
The bounded window claim follows because $\Psi$ is bounded above
and at least 1.


## 5. Which distribution causes the correction?

Consider a uniform unlabeled tree, then choose a uniform automorphism
and independently a uniform vertex. Let $R_N$ be the length of that
vertex's cycle in the permutation. Use rooted trees and root-preserving
automorphisms, or unrooted trees and all automorphisms. We get the
same limiting law $R$ in both cases. Surprisingly,
$$
            \frac{\Psi(h)}{\tau}=\mathbb E\,\rho^{R\lceil h/R\rceil-h}.
                                                                         \tag{5}
$$
Thus (2) for unlabeled trees takes the form
$$
             \Pr(X<h)=\exp(-N\mathbb E\,\rho^{R\lceil h/R\rceil})+o(1).
$$
This is a distributional identity between two statistics. It does
not require any independence between a large orbit and the cycles
of an automorphism.

### Marked sets and cycles

Set $C_r(z)=\sum_s c_{s,r} z^s$. Transitivity on the marked set gives
the recursion
$$
 C_r=\mathbf1_{r=1}Y\cdot(1-z)+Y\sum_{j\mid r}C_{r/j}(z^j),                 \tag{6}
$$
where $Y=Y(z)$. Marking the root alone requires no leaf child.
Excluding the leaf as a child type gives the factor $1-z$.
Otherwise the branches containing marks must all be the same marked
shape, repeated some $j\mid r$ times. Each acts transitively on its
own marks. The unmarked branches are unrestricted. Conversely these
choices give a transitive marked set. Put $Z_r=C_r/(1-z^r)$, so
$$
              Z_r=\mathbf1_{r=1}Y+Y\sum_{j\mid r} Z_{r/j}(z^j).        \tag{7}
$$

This series sums over rooted shapes the expected number of vertices
in $r$-cycles of a uniform automorphism, weighted by $z^{|U|}$. For
fixed points this is the familiar $Y/(1-Y)$, see [Gittenberger,
Jin and Wallner, (4.3) and Lemma 7](https://www.dmg.tuwien.ac.at/bgitten/preprints/polya-struct.pdf#page=12).
To verify the general claim, group child branches by shape.
The automorphism uniformly permutes each group and uses independent
uniform internal symmetries in the copies. In a uniform permutation
of $m$ copies the expected number of copies in $j$-cycles is one
when $j\le m$, by direct counting. In a copy on such a cycle the
$j$th power acts by a product of $j$ independent uniform symmetries,
hence uniformly. To obtain $r$-cycles on vertices there we need
$j\mid r$ and internal cycle length $r/j$. Summing over all parents
containing at least $j$ copies of that shape costs $Y$ times the
weight for those $j$ copies, by deleting exactly $j$ of them.
The root itself contributes when $r=1$. This proves (7), which
determines all coefficients successively. In particular
$\sum_r Z_r(z)=zY'(z)$.

### Limiting the cycle lengths

Define the functions
$$
      E_r(z)=\mathbf1_{r=1}+\sum_{j\mid r,\,j\ge2} Z_{r/j}(z^j).
$$
These are analytic near the closed disk of radius $\rho$. Equation
(7) gives $Z_r=E_r Y/(1-Y)$. By the coefficient calculation in §3,
the probability of cycle length $r$ in rooted sampling therefore
tends to $E_r(\rho)/\tau$. Indeed its numerator is $[z^N]Z_r$ and
its denominator $N[z^N]Y$. These limits sum to one, since
$$
 \sum_r E_r(\rho)=1+\sum_{j\ge2}\rho^jY'(\rho^j)=\tau.
$$

For unrooted sampling the series of expected vertex counts in
$r$-cycles is
$$
           (1-Y) Z_r+\mathbf1_{2\mid r}Z_{r/2}(z^2).                  \tag{8}
$$
To see this, multiply the fixed-vertex and edge identity in §3
by the number of vertices in $r$-cycles before averaging. In each
marked object the average is over its stabilizer, by orbit-stabilizer
and conjugation invariance of the count. Marking a vertex gives
$Z_r$. Marking a directed edge gives $2Y Z_r$. An undirected edge
gives $Y Z_r+\mathbf1_{2\mid r}Z_{r/2}(z^2)$. Indeed distinct halves
contribute the sum of their internal counts. For two identical halves
the probability of swapping them is $1/2$. In the swapping case the
second power acts uniformly on either half, giving the extra term.
This proves (8). The first term equals $Y E_r$, the second is
analytic beyond $\rho$, and division of the coefficient by
$N[z^N]U_0$ gives the same limit $E_r(\rho)/\tau$.

Regrouping (4) by the period $kr$ gives (5) exactly. Hence
$\limsup_{h\to\infty}\Psi(h)/\tau=1$ and the liminf is
$\mathbb E\,\rho^{R-1}$. Moreover the function in (5) has **no
integer period**. For any fixed positive shift $a$, compare $h=j!$
and $h=j!+a$. Each cycle length contributes at most its maximum
in the second limit, and $R=a+1$ has positive probability and
gives a strict decrease.

## 6. Numerical size and checks

The [exact arithmetic replay](rooted_law.py) gives
$$
 \begin{aligned}
 1.216004561&<\tau<1.216004562,\\
 0.868993647&<\liminf_{h\to\infty}\Psi(h)/\tau<0.868993648.
 \end{aligned}
$$
The limsup is 1 by (5), also enclosed numerically. These estimates
give a sense of the size of the oscillation in the extreme-value law.

Run `python3 -IB rooted_law.py` with [rooted.py](rooted.py),
[rooted_orbits.py](rooted_orbits.py) and [rooted_plane.py](rooted_plane.py)
alongside it. The finite tests cover $292$ coefficients of truncated
products, $436$ free shapes for the bias calculation, and $1,003$
marked shapes through size 8 for (6).

For the numerical bounds, the script computes $Y$ and $B$ through
degree 128 from the multiset equation. With $y_j=[z^j]Y$,
$$
          j[z^j]B=\sum_{d\mid j,\,d<j}d y_d \le j\,2^j,
$$
using $y_d\le4^{d-1}$ from plane trees. Thus $\sum_{j>128}j(2x)^j$
bounds the tails of both $B(x)$ and $xB'(x)$. Using the degree-40
Taylor polynomial for the exponential with twice the next term as
error, it brackets the root of $x\exp(1+B(x))=1$ between
$0.33832185689920$ and $0.33832185689921$.

In (4) take $s\le S=64$ and $k\le K=24$. The tail bound in §4 sums to
at most
$$
      \frac1{(1-\rho^2)(1-\rho)}
        \left(\frac{(2\rho)^{S+1}}{1-2\rho}+
              \frac{2\rho^K}{1-2\rho^K}\right).
$$
The finite sum uses outward rounding at scale $10^{80}$. For a fixed
term take exponent $0$ for the maximum or $kr-1$ for the minimum
in the numerator's rounding factor.

For an independent group calculation, [rooted_cycles.py](rooted_cycles.py)
enumerates actual automorphisms and checks (7) and (8) through size 8.
Run `python3 -IB rooted_cycles.py` for $14,376$ automorphisms in $248$ groups.
