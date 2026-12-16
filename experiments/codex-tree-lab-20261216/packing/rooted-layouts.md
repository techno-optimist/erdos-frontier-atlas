# A smaller universal collection at even orders

For every sufficiently large even $n$, one can cover **every**
root profile of $P_1,\ldots,P_n$ on $K_n$ by a collection of
$$
                    (4e/3)^{3n/4}\exp(o(n))
$$
unrooted layouts. In particular $2.627^n$ suffice.

This strengthens the counting bound in [§8 of the prime-core
construction](tails.md). We use that construction and the
[prime assignment proof](prime-even.md) throughout. Three refinements
matter. We charge the actual number of roots assigned each color.
We sum the dummy slot choices subject to **injectivity**.
Finally, averaging over the auxiliary coloring can substantially
increase the number of different physical assignments counted.
This gives an intermediate bound $e^n\exp(o(n))$ even with the
orientations of the old roots fixed. We then use reversal on
selected long paths and keep the gain from forced ties.

## 1. Coloring densities

Use the notation of §§3–6 of [the prime assignment](prime-even.md).
There are $M$ main requests and $2M$ available root labels $W$.
The number of tied requests, whose anchor is one root, is $L=2Mt$.
Put $Q=M-L$. Here $0\le t\le1/2$.

Fix $0<\epsilon<1/16$ and replace the probabilities of the two
colors by
$$
               f=\epsilon+(1-2\epsilon)2t,\qquad g=1-f.
$$
Keep the same rule for sampling the set $F$ on the intersection
of the available root and anchor labels. Write $G$ for its complement
**in that intersection**, $J=|G|$, $B=\max(J,\lceil5M/4\rceil)$
for the number of slots, and $\theta=M/B$.
We have $|F|=2Mf+o(p)$ and $J=2Mg+o(p)$ with high probability.

The prime assignment proof applies with constants depending on
$\epsilon$. In particular $f,g,f-t$ are all bounded away from zero.
Also
$$
          Q/J=\frac{1-2t}{2g}+o(1)\le\frac{1}{2(1-\epsilon)}+o(1).
$$
If $B>J$ then $L=\Omega(p)$ and this ratio is bounded strictly
below $\theta=4/5+o(1)$. Thus the tied slot probabilities remain
of order $1/p$ when used. If $B=J$ they are uniform. The bounded
color weights, preliminary load and variance estimates, positive
variance gap and correction all apply as before. Nothing in the
reserve changes.

Fix a target profile with the orientations specified for now.
Fix also the preparatory choices outside the main assignment.
With probability $1-o(1)$ over independent choices of the coloring
and the main step permutation, the hypotheses used for the
weighted random greedy proof hold. We may thus fix a step permutation
for which a $1-o(1)$ fraction in probability of the colorings work.
The set of such permutations itself has probability $1-o(1)$,
by Markov's inequality.

## 2. A physical history with unknown slots

For one good coloring consider a good greedy history through
$M-r$ steps. Here $r$ is the stopping parameter in the prime
assignment, so $r\log p=o(p)$. A physical history specifies
requests, signed steps and origins, in order. The actual slots
of untied requests are determined. The artificial slots of tied
requests still need to be summed out.

The probability of any full history including these slots is at
most
$$
  \exp(o(p))
  \prod_{j=0}^{M-r-1}
       \frac{1}{2p M(1-j/M)^3(1-j/B)}
$$
times the product of the preliminary color and slot factors in §4
of the prime assignment. Indeed row normalization and exact correction
cost $1+o(1)$ per step. The total available weight is at least
$(1-o(1))M(1-j/M)^3(1-j/B)$ throughout the histories counted.

### Root and anchor factors

Each tied request contributes $1/f$ at its tied root. Each untied
request contributes $1/g$ at its actual anchor. The remaining root
factors come from the weight $R$ there, taking the two values
$$
       \frac{f-t}{f(1-t)}\quad\text{on }F,\qquad
       \frac{1}{1-t}\quad\text{on }W\setminus F.
$$
The used roots exhaust $W$ except for $2r$ labels.
Hence $2M(f-t)+o(p)$ of the remaining root factors use the first
value and $2Mg+o(p)$ use the second. The combined logarithm for
this paragraph is $M H+o(p)$ where
$$
 H=-2t\log f-(1-2t)\log g+
                2(f-t)\log\frac{f-t}{f}-2(1-t)\log(1-t).              \tag{1}
$$

### Tied slots

Let $\Phi(x)=x+(1-x)\log(1-x)$, writing $\Phi$ to avoid confusion
with the set $F$. Summing the product of tied slot factors over
the possible injective choices costs at most
$$
               \exp(-B\Phi(\theta)+J\Phi(Q/J)+o(p)).                  \tag{2}
$$
For $L=0$, we have $B=J$ for large $p$ and the assertion is immediate.
Otherwise let $L',Q'$ be the two request counts used in the history.
Tied requests have slot weights
$$
              \pi_1=(\theta-Q/J)/L\quad\text{in }G,\qquad
              \pi_2=\theta/L\quad\text{on the dummy slots}.
$$
The sum is bounded by
$$
  L'!\,[z^{L'}]\,(1+\pi_1 z)^{J-Q'}(1+\pi_2 z)^{B-J}.
$$
Indeed the $Q'$ actual slots have to be avoided and the others
can be assigned bijectively after selecting them. Bound this
coefficient by evaluation at $z=L/(1-\theta)$ and division by
$z^{L'}$. In the resulting log bound replace $L',Q'$ by $L,Q$
at cost $O(r\log p)=o(p)$. Using Stirling gives
$$
 \begin{aligned}
 &-L+L\log(1-\theta)
       +(J-Q)\log\frac{1-Q/J}{1-\theta}-(B-J)\log(1-\theta)+o(p)\\
 &\qquad = -B\Phi(\theta)+J\Phi(Q/J)+o(p),
 \end{aligned}
$$
as claimed. This bound on slot choices applies even if most choices
do not lead to good histories.

### Counting assignments

Good histories have total probability $1-o(1)$. As in
[the prime-core count](tails.md), take the reciprocal probability
bound, forget the order at cost at most $(M-r)!$, choose one
feasible slot realization and complete the remaining requests.
The choice of which $r$ were left over gives only $\exp(o(p))$
multiplicity. The product of $1-j/B$ contributes
$\exp(-B\Phi(\theta)+o(p))$, canceling the corresponding term
in the reciprocal of (2). The request and root depletion factors
together with the order factorial give $\exp(-2M+o(p))$.
We get at least
$$
           (2p)^M\exp(-2M-M H-J\Phi(Q/J)-o(p))
$$
different physical assignments with the reserve completed, for
each good coloring. The replacement of $M-r$ by $M$ in the
power of $2p$ costs only $\exp(o(p))$.

## 3. Averaging the coloring

For a completed assignment counted above, all main anchors are
distinct. Every tied one used in the greedy stage must have been
colored in $F$, every untied one in $G$. For any particular choice
of the $r$ omitted requests the probability of these requirements
is at most $f^L g^Q\exp(o(p))$ by independent colors. If a required
anchor is outside the coloring domain the probability is zero.
A union bound over at most $\binom Mr=\exp(o(p))$ choices suffices.

Consequently, averaging the preceding assignment count over good
colorings and dividing by this upper bound gives at least
$$
            (2p)^M\exp(-2M-M W(t,f)-o(p))
$$
different completed assignments. Here
$$
 \begin{aligned}
 W(t,f)
    &= H+2t\log f+(1-2t)\log g+
                      2g\Phi\left(\frac{1-2t}{2g}\right)\\
    &= 2(f-t)\log\frac{f-t}{f}
       +2(1/2-f+t)\log\frac{1/2-f+t}{g}
       +1-2t-2(1-t)\log(1-t).
 \end{aligned}
$$
As $\epsilon\to0$, $f\to2t$. The two log ratios then give a
combined $-\log2$ in the limit, uniformly even at the endpoints.
Indeed $x\log(x/y)$ extends continuously at $y=0$ on
$0\le x\le y$ by taking value zero, by boundedness of $u\log u$.
Also $-(1-t)\log(1-t)\le t$. Thus
$$
                   W(t,f)\le1-\log2+o_\epsilon(1).
$$
Here the error tends to zero with $\epsilon$ after taking the
large-order limit.

Return to $n$ and the sampling law in [§8 of the construction](tails.md).
There are $M\sim n/2$ main requests, all the preparatory choices
cost $\exp(o(n))$, and conditioning on distinct ordinary anchors
gains a factor $\exp(n\Phi(1/2)+o(n))$. The extra cost
$M(1-\log2)$ cancels this gain exactly to leading order.
We obtain probability at least $\exp(-n-o(n))$ of the desired
physical assignments for a fixed orientation. This notation takes
$\epsilon$ arbitrarily small after the large-order limit, permissible
since the sampling law itself is independent of $\epsilon$.

## 4. Free reversals

In ordinary rows of [§2 there](tails.md), the long path has
length $p-i+r$, now using $r=n-p$ for the number of new vertices.
This length is odd whenever $i$ is odd. There are $n/4+o(n)$
such ordinary rows. Among them let $\delta n$ have both roots
endpoints. Each such row is tied with the original orientations,
so $t\ge\delta-o(1)$ even after removing the preparatory rows.

On each remaining odd-indexed ordinary row, independently allow
either end for measuring the long root distance. The two positions
are old and different. Neither coincides with the short root.
Indeed the short root is interior to the short arc unless its
nearer distance is zero, in which case the long root is interior
to the other arc. Both choices therefore satisfy the hypotheses
of the prime assignment lemma.

The assignments can be counted across these choices with only
$\exp(o(n))$ multiplicity by the [cycle argument](portfolio.md)
in §5 there. For precision, at each successful orientation draw an
arrow from every reversible root to its alternate position. They
form a graph of outdegree at most one. Changing the choice while
keeping all old root positions occupied once requires reversing
choices along a union of directed cycles. Even allowing the
singleton to move gives at most one additional path ending in its
old label, determined by its start.

We may restrict to histories with $o(n)$ directed cycles in this
graph. For every possible alternate head and actual root in a
reversible row their difference is a nonzero multiple of the
signed step. Require the permutation codegree bound also for these
two extra lists, by exactly the same permutation union bound as in
§6 of [the prime assignment](prime-even.md). Given the labels of
the head and actual root, at most $O(\log p)$ rows can realize them,
with boundedly many signs and origins each. At any greedy step only
$O(p\log p)$ ordered pairs of labels are joined by a previous directed
walk of length at most $\lceil\log p\rceil$. Thus at most
$O(p\log^2 p)$ physical moves can close a short cycle.
Their weights summed over slots are each $O_\epsilon(1/p)$,
and before stopping the total weight is at least a constant times
$p(1-j/M)^3$. Since $1-j/M\ge p^{-1/1000}$, the expected number
of these moves before stopping is $o(p)$. Markov's inequality
permits $o(p)$ of them while retaining the good-history probability.
Longer disjoint cycles number $o(p)$ automatically. Preparatory
and completion arrows can add only $o(p)$ cycles. This establishes
the multiplicity bound uniformly in the orientations.

Use the sharper cost estimate
$W\le1-\log2-2\Phi(t)+o_\epsilon(1)$ from §3.
Summing the probabilities of the $2^{(1/4-\delta)n+o(n)}$
orientation choices and applying the multiplicity bound gives a
coverage probability with negative log per vertex at most
$$
               1-\Phi(\delta)-(1/4-\delta)\log2+o(1)
                    \le 1-\Phi(1/4)+o(1).
$$
The function is increasing up to $\delta=1/4$ since its derivative
is $\log(2(1-\delta))$. The same uniform sampling, independent
choice of the small-clique profile and union bound as in §8 of
[the construction](tails.md) finish the proof.

## Checks

Run `python3 -IB rooted_layouts.py`. [The replay](rooted_layouts.py)
checks 1,611 finite instances of the exact slot-injection sum and
its positive-real coefficient bound by independent recursion. It
also proves $(4e/3)^{3/4}<2.627$ using a rational upper bound on $e$.
