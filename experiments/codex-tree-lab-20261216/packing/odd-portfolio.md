# Exponentially many layouts suffice at every odd order

The [prime-order count](portfolio.md) assigns a different constant step to
each pair of paths. At composite orders some steps no longer give Hamilton
cycles. We can instead use the classical Walecki decomposition. There are
two obstacles. Some relative root positions repeat the same host
difference in many cycles. And the short switch used to finish almost
complete placements no longer works. We count only part of each cycle
and use longer switches.

**Theorem.** At odd orders $n$ the minimum size of a collection of
[layouts](layouts.md) covering all rooted path profiles is at most
$$
              (\sqrt2\,e^{3/2})^n\exp(o(n)).
$$
In particular $6.34^n$ suffice for all sufficiently large odd $n$.
Together with the [entropy lower bound](layouts.md), this puts its
logarithm at $\Theta(n)$. For a $1-o(1)$ fraction of profiles §6 gives the sharp rate $e/2$. The [odd-order construction](path-offsets.md)
already gives existence for every order in the sequence.

We use the reserve template and counting lemma in
[the prime proof, §§2 and 4](portfolio.md). This note gives the changes.
All logarithms are natural.

## 1. One reflection per eligible pair

Write $n=2m+1$, $N=2m$. Use $\infty$ as singleton and finite labels
$\mathbb Z_N$. The cycle of rotation $j$, for $0\le j<m$, has $\infty$
followed cyclically by
$$
       H_j(a)=j+\phi(a),\quad 0\le a<N,\qquad
       \phi(2t)=t,\quad \phi(2t+1)=-t-1.
$$
The finite consecutive edges have sums $2j-1,2j$ modulo $N$,
exhausting both sums (respectively $m$ and $m-1$ edges).
The ends at $\infty$ are $j,j+m$. This proves the decomposition,
and rotation $j+m$ reverses rotation $j$.

As in the prime case, give request $i=1,\ldots,m$ the two paths of
edge lengths $i,n-i$. Put the requested roots at distances
$a_i\le i/2,b_i\le(n-i)/2$ from the starts of consecutive arcs, so
one option for their directed separation is $d_i=i-a_i+b_i$.
By reversing the shorter path we have another option $d_i=a_i+b_i$.
Ignore a zero separation. Let $L_i$ be the odd
one of $d_i,n-d_i$, and $2k_i=n-L_i$ the even one. The first option has
$L_i,2k_i\ge i/2$. Unless specified otherwise choose the option
maximizing $k_i$. This gives
$$
         2k_i\ge j_i,\qquad j_i=
            \begin{cases}
            i/2 & i\text{ even},\\
            (n-i)/2 & i\text{ odd}.
            \end{cases}
$$
For even $i$ the first option already proves this.
For odd $i$ the options have opposite parities. If the first is odd,
the first option gives $2k_i=n-i+a_i-b_i\ge(n-i)/2$.
Otherwise the two possible even separations sum to
$(i-a_i+b_i)+(n-a_i-b_i)\ge n$.
The numbers $j_i$ are a permutation of $1,\ldots,m$, by halving
the even member of each complementary pair.


We choose a uniform assignment of rotations to requests and
independent uniform starting labels of the cuts. We will count choices
supporting the roots in the stated orientations. In a given cycle,
any unordered pair at the prescribed separation corresponds to a unique
cut start, since the order is odd.

Most of the proof uses only **reflection edges**
$$
                 H_j(a), H_j(a+L_i),\qquad 0\le a\le 2k_i-2.
$$
There are $q_i=2k_i-1\ge i/2-1$ of them, with maximum degree two.
Across the $m$ rotations they give precisely the pairs with directed
difference in $[m-k_i+1,m+k_i-1]$, each unordered pair once.
Indeed, writing $k=k_i$, the difference for even $a$ is
$-(a+m-k+1)$ and for odd $a$ is $a+m-k+1$. Together these fill the
interval exactly modulo $N$. Allowing $j$ modulo $N$ now gives each
ordered pair once, and reducing modulo $m$ identifies its reversal.
In particular a specified pair of labels determines at most one
possible rotation for any request. In the full set of rotations the
total degree at each label is $q_i$.

## 2. Preparing the reserve

Let $\alpha=1/40000$, $T=\lfloor n^{1-\alpha}\rfloor$.
Keep $s=\lfloor n^{1-1/10000}\rfloor$ and
$r=\lfloor n^{1-1/1000}\rfloor$ from the prime proof.
Here $r\ll s\ll T$ and $T\log n=o(n)$.
All preparatory choices of rotations and cuts involving $O(T)$
requests cost $\exp(-o(n))$ in probability. Equivalently we will
count all remaining successful choices with these choices fixed.

First place requests $1,\ldots,T$ on distinct rotations with disjoint
reflection edges. For each take the candidate $a=0$ in a uniform
currently allowable rotation. Each already spent label excludes at
most two rotations and each fixed label is used with conditional
probability $O(1/n)$. Thus for every later request $i$ on *every*
rotation, at most
$$
                  O(T q_i/n+\sqrt T\log n)
$$
of its reflection edges need be lost to these labels. Indeed its
support has size at most $2q_i$, so at each step the conditional
expectation of the loss is $O(q_i/n)$ and the increment is bounded
by four. Apply Azuma–Hoeffding to the differences from those
conditional expectations and take a union bound. Fix such a choice.

Recall the template from [§2 of the prime proof](portfolio.md).
Take flexible labels $U$ of size $s$, flexible requests $C$ of size $s$,
additional labels $Y,V$ of sizes $s+2r,2s-2r$ and additional requests
$D$ of size $s$. Use the same $O(s\log^2 n)$ triples
$(u,v,i)\in(U\cup Y)\times V\times(C\cup D)$ with the matching property
after arbitrary deletions of $4r$ labels in $U$ and $2r$ requests in $C$.
Choose $C,D$ and all private requests used below from the range
$i\ge m/2$. For these $O(s\log^2 n)$ designated requests use the
**first** orientation option of §1, so $2k_i,L_i\ge m/4$.
This designation can be made before any placements using the size
bound for the template, which depends only on the part sizes.

For $C$ we can fix distinct unused rotations giving each still free
label $x$ at least $s/20$ distinct reflection neighbors among free labels,
via distinct requests of $C$. To see this, choose the rotations
successively without replacement. For a given $x$ the next request
has $q_i\ge m/4-1$ possible neighbors across all rotations. Discarding
unavailable rotations, spent labels and neighbors already recorded
costs $O(T+s)$ of them. At most two belong to one rotation. Hence
at each step there is conditional probability at least $1/10$ of
recording a new neighbor. The bound follows simultaneously by
martingale concentration. Fix the rotations of $D$ arbitrarily among
those remaining.

Now choose $U$ uniformly among labels still free, so that

* for each such $x$, at least $s^2/(50n)$ of its recorded neighbors
  belong to $U$,
* for every $i>T$ on every rotation, at least $q_i s^2/(3n^2)$
  reflection edges are internal to $U$.

Indeed the first expectation is at least $s^2/(20n)$ and the second
at least $(1-o(1))q_i s^2/n^2$ by the initial loss bound. Both
requirements follow by bounded differences as before, since a swap
of selected and unselected labels changes counts by at most four.
The lower bounds are both $\gg r$, since $q_i\ge T/2-1$ and
$\alpha+2/10000<1/1000$. Choose $Y,V$ disjointly from unused labels.

If the placement outside the reserve leaves $r$ requests and $2r$
labels, we can therefore pair each request on two labels in $U$ and
each label via a fresh request in $C$ to another free label in $U$,
exactly as in the prime case. All that remains for this step of the
proof is to realize the template triples.

## 3. A chain of switches

We implement a triple $(u,v,i)$ by choosing a private reflection edge
$y,z$ for request $i$ in its assigned rotation. Two chains connect
$u$ to $y$ and $v$ to $z$. Each chain consists of 64 switches in
series. Each switch uses one new private request and has two possible
placements in a single rotation, on the first or second edge of a
two-edge path. If the triple is active use the first edge of every
switch and place $i$ on $y,z$. Otherwise use every second edge.
In both cases all private labels and requests are used once, and
$u,v,i$ are used only when active. All private requests can be chosen
different as the total is $O(s\log^2 n)=o(n)$.

### What one switch permits

For a private request write $k=k_i$, $L=n-2k$.
The three successive positions
$$
                   a,\ a+L,\ a+2L\bmod n
$$
in the cycle give three finite labels if
$$
             \max(0,4k-n)\le a\le 2k-2.
$$
Here we index $\infty$ by $N$. The third position is $a+n-4k$.
We require one reflection edge followed by one wrapping edge.
Call the labels $w,x,w'$ in order. Direct substitution gives
$$
 \begin{array}{c|cc}
 & w'-w & x-w'\\ \hline
 a\text{ even}&-(a+m-2k+1)&-k\\
 a\text{ odd}&a+m-2k+1&k .
 \end{array}                                                   \tag{5}
$$
For fixed $w$ take rotation $w-\phi(a)$ reduced modulo $m$.
This reduction is valid since we may use the reversed cycle.
For either parity of $a$ the possible shifts $w'-w$ include a
progression $d+2q$, $0\le q<\lfloor m/16\rfloor$. Indeed the range
for $a$ has at least $\min(2k,L)-1\ge m/4-1$ terms, and decreasing
$a$ in the even case makes the progression increasing.
The two parities give opposite shift parities. With a progression
chosen, the rotation modulo $m$ has the form $w+c+q$ for a fixed $c$.

### Joining the switches without collisions

For each chain prescribe the final switch to use even $a$. Choose
$y,z$ so that these and the two final middle labels given by (5),
namely $y-k_{\rm last}$ and $z-k'_{\rm last}$, are distinct and avoid
all spent and reserved labels. The assigned rotation for $i$ supplies
$\Omega(n)$ reflection edges. Avoiding forbidden labels costs $o(n)$
choices by maximum degree two. Pairwise coincidences among the four
expressions can only forbid a bounded number of fixed differences
between $y,z$ and each difference occurs at most twice in this rotation,
by §1.

For one chain let $K=64$, the endpoints $w_0,w_K$ now fixed.
Choose the switch parities so the target shift has the right parity.
The only closing condition on the $K$ coordinates is
$$
                  q_1+\cdots+q_K=S\pmod m .
$$
It has $\Omega(m^{K-1})$ solutions in the progression ranges. Pick
a representative $S'$ between $1.5m$ and $2.5m$, and take each of
the first $K-1$ integers within $m/(200K)$ of $S'/K$.
The last integer determined by the sum is still in the allowed range.

Each internal joint $w_j$ has form constant plus $2\sum_{t\le j}q_t$
modulo $N$, and its corresponding middle label is $w_j\pm k_j$ with
nonzero offset. Equalities to forbidden labels or to labels at a
different internal joint cost $O(m^{K-2})$ solutions each by fixing
all but one variable. This also avoids the prechosen endpoints and
final middle labels. For rotations modulo $m$ the coefficient vectors
in $q_1,\ldots,q_{K-1}$ are
$$
       (2,\ldots,2,1,0,\ldots,0)\quad(j<K),\qquad
       (1,\ldots,1)\quad(j=K),
$$
by substituting the closing condition. Each vector has a unit entry
and every difference of two has an entry $1$ or $-1$. Thus forbidden
or repeated rotations cost $O(m^{K-2})$ solutions per condition too.
There are $o(m)$ conditions in total. This allows the chains to be
chosen one at a time, all labels and rotations private except for
the required ports. This proves the reserve property.

## 4. Balancing the remaining reflection edges

Let $J$ be the remaining requests, $M=|J|=m-O(T)$, and let $W$ be
the remaining $2M$ labels. Give $J$ a uniform random bijection to the
remaining rotations. Keep each reflection edge of that request whose
labels are both in $W$. Uniformly, each request retains
$$
 q'_i=q_i(1-O(n^{-\alpha})).
$$
Indeed after the initial loss estimate of §2 the additional loss is
$O(s\log^2 n)$. Divide by $q_i\ge T/2-1$ and use $1/10000=4\alpha$.

With high probability every label pair occurs in $O(\log n)$ rows,
by the uniqueness in §1 and the same $1/k!$ estimate as in the prime
proof. Give each edge of row $i$ weight $1/q'_i$. The total $\ell_x$
at any label in $W$ satisfies, simultaneously with high probability,
$$
                 \ell_x=1+O(n^{-\alpha}\log n).
$$
To see this, first use weights $1/q_i$ on retained edges. Across the $m$ rotations
the weighted degree at $x$ in each row sums to 1 by §1. Removing the
unavailable rotations and neighbors outside $W$ costs at most
$O(T/q_i)$ per row, since the degree at each rotation is at most two
and every neighbor occurs at most once. Averaging over
the $M$ available rotations and summing, the expected load thus differs
from 1 by $O(T\log n/M)$ since $\sum_{i>T}1/q_i=O(\log n)$.
A transposition changes the sum by $O(1/T)$, giving simultaneous
errors $O(\sqrt n\log n/T)$. Finally the weight rescaling is $1+O(n^{-\alpha})$.

Write $P_{xi}$ for the label load in row $i$. As in (2) of the
[prime proof](portfolio.md), the weight correction we seek is
$$
       w_e=(1+f_x+f_y-\textstyle\sum_z P_{zi}f_z)/q'_i
$$
on an edge with labels $x,y$. Again the increment to the label totals is
$Qf$, with $Q=\operatorname{diag}(\ell)+A-PP^\top$ where $A$ is the
symmetric weighted adjacency matrix of the label pairs. Equivalently,
$$
             f^\top Q f=\sum_{i\in J}\operatorname{Var}_i(f_x+f_y),
                                                               \tag{6}
$$
where each row chooses one of its retained edges uniformly.
This time the rows can be supported on short intervals. We prove a
uniform positive lower bound for (6) on zero-sum unit vectors by using
only the rows $i\ge m/2$.

### A Fourier variance estimate

First fix such a row and work on *all* $N$ finite labels. For rotation
$j$ let $Q_{ij}$ be the matrix of its variance over the full set of
$q_i$ reflection edges. It is positive semidefinite with norm $O(1/n)$,
since
$$
       \operatorname{Var}(f_x+f_y)\le 2\,\mathbb E(f_x^2+f_y^2)
                   \le 4\|f\|_2^2/q_i
$$
by maximum degree two. Averaging $Q_{ij}$ over all $m$ rotations
is equivalent to averaging over all $N$ shifts, by reversal.
The resulting translation-invariant matrix has eigenvectors the
additive characters. For a nonconstant character of frequency $t$ its
eigenvalue times $N$ is the variance (mean squared absolute deviation)
of
$$
            e^{it\phi(a)}+e^{it\phi(a+L_i)},
            \qquad 0\le a\le 2k_i-2.                         \tag{7}
$$
By conjugation take $t=\pi l/m$, $1\le l\le m$.

This variance is bounded below by a positive constant, uniformly for
these rows and large $m$. To verify, suppose along some sequence it
tends to zero. Pass to a subsequence with $k_i/m\to\gamma$ in
$[1/8,1]$ (here $2k_i\ge i/2\ge m/4$). The conditional variances on even and odd $a$ must
both tend to zero. Write $k=k_i$. The two lists in (7) are
$$
 \begin{array}{ll}
 e^{itj}+e^{-it(j+m-k+1)}, &0\le j<k,\\
 e^{-it(j+1)}+e^{it(j+m-k+1)}, &0\le j<k-1 .
 \end{array}
$$

* If $l,m-l$ both tend to infinity, the averages of $e^{itj}$ and
  $e^{2itj}$ over either range tend to zero by the geometric sum
  formula. Both variances tend to 2.
* If $l$ is fixed, the first list converges in its first two moments
  to those of $e^{i\pi l x}+e^{-i\pi l(x+1-\gamma)}$ for $x$ uniform
  on $[0,\gamma]$. This is a nonconstant function.
* If $m-l$ is bounded, both means tend to zero. The cross terms in
  the two squared moduli are $2\cos(t(2j+m-k+1))$ and
  $2\cos(t(2j+m-k+2))$. Their averages cancel up to $o(1)$ as
  $t\to\pi$, so the two variances sum to $4+o(1)$.

These cases exhaust further subsequences. This proves the variance
bound. Consequently the expected sum of the dense-row matrices
$Q_{ij}$ for our random rotation assignment is bounded below by a
positive constant on zero-sum unit vectors. Indeed there are
$\Omega(n)$ such rows and replacing the full rotation averages by
averages over available rotations costs only $O(T/n)$ in total
operator norm.

### Concentration and restriction

The random sum differs from its expectation by $o(1)$ in operator
norm with high probability. Here is a fourth-moment verification.
Expose the rotation permutation successively, using the martingale
of conditional expected matrix sums minus the initial expectation.
Each difference $X$ has operator norm at most $a=O(1/n)$, by the
transposition coupling and the individual norm bounds. For the
partial martingale sum $S$ before adding $X$, conditional expectation
gives
$$
 \begin{split}
    \mathbb E\operatorname{tr}(S+X)^2&\le\operatorname{tr} S^2+Na^2,\\
    \mathbb E\operatorname{tr}(S+X)^4&\le\operatorname{tr} S^4
        +6a^2\operatorname{tr} S^2
        +4a^3\sqrt{N\operatorname{tr} S^2}+Na^4 .
 \end{split}
$$
Linear terms vanish. For the alternating quadratic term use
$|\operatorname{tr}(SXSX)|\le\|SX\|_{\mathrm F}^2\le a^2\operatorname{tr} S^2$,
where $\mathrm F$ denotes the Frobenius norm. The other terms follow
from the same Cauchy–Schwarz bounds. Summing over $O(n)$ steps gives
expected fourth trace $O(n^3a^4)=o(1)$, which suffices by Markov's
inequality.

Extend a zero-sum unit vector on $W$ by zero and restrict each
dense row to the retained edges. For each row let $\mu_i$ be the
mean of $f_x+f_y$ on these edges. Its full variance is at most the
full average of $(f_x+f_y-\mu_i)^2$. On retained edges this contributes
at most the retained variance, while deleted edges contribute $o(1)$
in total over dense rows. In detail, $\mu_i^2=O(1/n)$ by degree two,
and the fraction deleted per dense row is $O(T/n)$. For the $f$ terms,
each surviving label has at most $O(T\log n)$ incidences to deleted
labels by the pair bound, each with weight $O(1/n)$. Summing against
$f_x^2$ gives $O(T\log n/n)$. Thus (6) has the desired lower bound.

Now solve $Qf=\mathbf1-\ell$ on the zero-sum subspace, which contains
the right hand side by $|W|=2M$. Then
$\|f\|_2=O(\sqrt n\,n^{-\alpha}\log n)$. Entries of $A,PP^\top$ are
$O(\log n/T)$ and their row sums are bounded. By Cauchy–Schwarz their
products with $f$ have supremum norm
$O(n^{-\alpha/2}\log^{3/2} n)=o(1)$. As in the prime proof the
diagonal part of the equation now gives $\|f\|_\infty=o(1)$.
We have exact unit loads with $w_e=(1+o(1))/q_i$.

## 5. Counting layouts

The weighted random greedy argument of
[the prime proof, §4](portfolio.md) applies to the hypergraph of
requests and labels with these weights. A pair of labels occurs in
$O(\log n)$ edges and a label with a request in at most two. The maximum
weighted codegree is now $O(\log n/T)$, which still gives simultaneous
martingale errors at most $n^{-1/3}$ with high probability, since
$n^{-2/3}/(n(\log n/T)^2)\gg\log n$. The accumulated drift error from
codegrees is $O(\log^2 n/T)=o(n^{-1/3})$. Hence the total available
weight after $j$ steps is $(1+o(1))M(1-j/M)^3$ with high probability
through step $M-r$.

In bounding a history probability the factors $p$ in the denominator
in the prime proof become $q_i$ for the selected requests. Their product
is at least $n^{-r}\prod_{i\in J}q_i$. Forget order as there, then
complete by §§2–3, losing at most $\binom Mr=\exp(o(n))$ in multiplicity.
Thus the number of successful cut vectors for each good assignment of
rotations is at least
$$
             \exp(-2M-o(n))\prod_{i\in J}q_i .
$$
The omitted rows number $O(T)$. For rows in $J$ we used the
maximizing choice of §1, so $q_i\ge\max(1,j_i-1)$. The permutation
property gives $\prod_{i\in J}q_i\ge (m-1)!\,n^{-O(T)}
=m!\exp(-o(n))$.
Divide by $n^m$ and include the $\exp(-o(n))$ cost of preparatory
rotations. Stirling's estimate gives success probability at least
$$
       \exp\left(-n-\tfrac n2(1+\log2)-o(n)\right).
$$
This bound is uniform in the profile. Sampling independently as in
§6 of the prime proof gives the asserted collection.

## 6. The sharp rate for almost all profiles

At **all odd orders**, a collection of
$(e/2)^n\exp(o(n))$ layouts suffices for a $1-o(1)$ fraction of the
profiles counted by $R_n$ in [layouts.md](layouts.md). Conversely
covering even a fixed positive fraction requires at least
$(e/2)^n\exp(-o(n))$ layouts by the entropy ceiling there.

Here is a useful sufficient condition. In each request consider the
four potential root positions around a cycle starting at 0,
$$
                     a_i,\ i-a_i,\ i+b_i,\ n-b_i.
$$
For every circular distance from 0 through $m$, suppose the number
of requests realizing that distance between two of the four positions,
including coincidences for distance zero, is at most $C_0\log n$.
Here $C_0$ is a sufficiently large absolute constant. This condition
holds for a $1-o(1)$ fraction of profiles. Indeed under uniform
independent root orbits, $a_i$ is uniform on $0,\ldots,\lfloor i/2\rfloor$
and $b_i$ on $0,\ldots,\lfloor(n-i)/2\rfloor$. Each of the six
distances equals a prescribed value with probability $O(1/i)$.
This follows by fixing one variable if needed and solving an affine
congruence with coefficient $\pm1$ or $\pm2$ and either sign of the
target. Hence the expected number per distance is $O(\log n)$.
Apply the independent Bernoulli tail bound across requests, then
take a union bound over distances. In particular there are only
$O(\log n)$ requests with central roots or with both roots endpoints.

Require also that at least $n/1000$ rows with $i\ge m/2$ have
$a_i\ge i/3$ and $b_i\ge(n-i)/3$. Again this holds with probability
$1-o(1)$ by independence, since each eligible row has probability
$1/9+o(1)$. Call these rows dense. In every choice of orientations,
their two separations are both at least $n/3$.

Fix such a profile and any allowed choices of orientations as in
[§1 of the prime proof](portfolio.md). For *all* requests now take
all finite pairs at their required distance in a cycle. This gives
$n-2$ edges per rotation, of maximum degree two. In addition to
the reflection edges there are pairs with positions in the finite
list differing by $2k_i$ and hence with label difference $\pm k_i$.
Here $k_i,L_i$ are defined from the new chosen separations.
For random assignments of the remaining rotations the maximum
codegree stays $O(\log n)$ with high probability. The reflection
part follows as before. For the other edges $k_i$ specifies the
distance uniquely and the multiplicity condition applies.

Use the same reserve with these changes.

* No initial placements are necessary. Take $C,D$ and all private
  requests from the dense rows. Their reflection edges alone support
  the chain proof and the recorded-neighbor argument of §2.
* In the internal-edge condition on $U$, count the full $n-2$ edges,
  for every request and rotation. The same bounded-differences proof
  works. This handles even very short separations.

Every remaining row retains $(1-o(1))n$ edges. The load estimate of
§4 holds with the same or smaller error. In detail, free the deleted
labels temporarily. Every label has degree two in each row except for
the loss of a possible neighbor at $\infty$. For a fixed finite label
and a given request at most two rotations cause that loss, so the
same permutation union bound as before gives only $O(\log n)$ such
losses per label. The $O(s\log^2 n)$ deleted labels cost at most
$O(s\log^3 n)$ further incidences by the codegree bound. For the
variance argument use just the dense rows and just their retained
reflection edges. They give a lower bound on the full retained row
variance up to a constant factor, by conditioning on that subset of
edges which has probability bounded below. The Fourier proof and
fourth moment argument then apply unchanged. Thus the corrected weights
are $(1+o(1))/n$. Counting as in §5 gives success probability at
least $\exp(-n-o(n))$ per orientation.

Finally the cycle argument of
[§5 of the prime proof](portfolio.md) applies with one modification.
Given a head and tail with finite labels, each possible choice of
their roles determines their required separation within each request.
This is one of the six distances above. At most $O(\log n)$ requests
can realize the given labels in those roles, simultaneously with high
probability, by the same reflection and translation codegree argument
just used, now for all four role choices. Each request and its rotation
then determine at most one cut start. An arrow to $\infty$ cannot close
a cycle. Hence the cycle overlap is still subexponential on the
histories counted there. The $2^{n-o(n)}$ allowed orientation choices
give a probability at least $(2/e)^n\exp(-o(n))$. The sampling argument
now gives the claimed sharp rate.

## Finite controls

Run `python3 -IB odd_portfolio.py`. The [checker](odd_portfolio.py) verifies
278,784 reflection edges and 5,456 switch positions through order 65.
For $17\le m\le24$ it verifies 148 positive principal cofactors of
the summed full-row variance matrices by exact fraction-free elimination.
It also constructs 40 triples with two chains of length 64 each,
checking both activation modes on actual cycle rotations. The
asymptotic claims rely on the analytic estimates, including a uniform
variance bound stronger than finite positivity.
