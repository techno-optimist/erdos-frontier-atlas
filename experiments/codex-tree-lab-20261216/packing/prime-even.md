# All rooted paths one above a sufficiently large prime

**Theorem.** For every sufficiently large odd prime $p$, the paths
$P_1,\ldots,P_{p+1}$ decompose $K_{p+1}$ with **arbitrary** prescribed
roots all on different labels.

This is an asymptotic existence proof. It does not specify a cutoff.
The [finite calculation](even.md) has no such size hypothesis in
its tested range. The [typical-profile argument](even-portfolio.md)
works at every even order asymptotically, but its multiplicity estimates
do not cover arbitrary profiles. The change here is to use prime steps
and to separate the anchors that must coincide with roots.

We use the [two-spoke layout and greedy estimates](even-portfolio.md)
from §§1 and 6 there. We give the other ingredients in detail.
All estimates are uniform in the requested roots.

## 1. Root pairs and two kinds of anchors

Write $p=2m+1$. Use old labels $\mathbb F_p$ and a new vertex $x$.
Use one cycle per step class $\{g,-g\}$ in the field, giving a
Hamilton decomposition of $K_p$. Write $V(t)=z+tg$ for a choice of
signed step and origin. Pair the edge lengths $l,R=p+2-l$ for
$2\le l\le m+1$.

On one arbitrary step put the special pair $l=2$ on
$$
         (V(-1),V(0),V(1)),\quad
         (V(0),x,V(1),\ldots,V(p-1)).
$$
The anchors are $V(0),V(1)$. As in the even proof the two root labels
can be chosen distinct and old. Reserve any other old label for the
singleton. The one-edge path will be rooted at $x$.

The ordinary pairs use
$$
          (u,x,V(0),V(1),\ldots,V(l-2)),\qquad
          (V(0),V(-1),\ldots,V(-R)).
$$
The $u$'s are determined at the end from the anchors by the greedy
rule of [§1](even-portfolio.md). Thus it suffices to assign step
classes bijectively, with signs and origins, making the anchors
$V(0)$ distinct, and separately the root labels distinct. The
special labels and singleton must be respected in their own roles.

Measure the roots at positions $a,b$ from the starts shown, choosing
the larger distances under reversal. If both roots are endpoints,
use $a=l,b=0$ instead. We always have $a\ge2$ and
$0<a-2+b<p$. The two roots are at offsets $\alpha=a-2$ and
$\beta=-b$ from the anchor in the traversal. In particular they are
distinct in the field.

For a fixed signed step the root labels are
$$
       X,\quad Y=X+d,\qquad d=(\beta-\alpha)g.
$$
Any $X$ is possible and the required anchor is
$$
           X+\lambda d,\qquad \lambda=-\alpha/(\beta-\alpha).
$$
Call the request **tied** if its anchor is one of its roots, i.e.,
$\lambda=0$ or 1. This includes every double-endpoint pair. For
an unordered pair of labels at the right difference up to sign, either
end can be the tied anchor, by reversing the step. In the untied case
the anchor positions use either coefficient $\lambda,1-\lambda$ from a
specified end. All coefficients may vary from request to request.

## 2. The reserve

Take
$$
    r=\lfloor p^{1-1/1000}\rfloor,\qquad
    s=\lfloor p^{1-1/10000}\rfloor,\qquad
    T=\lfloor p^{1-1/40000}\rfloor.
$$
Use the matching template of [§2 of the prime proof](portfolio.md).
Its flexible labels $U$ and flexible requests $C$ each have size $s$.
The other two label sets $Y_*,V_*$ have sizes $s+2r,2s-2r$,
and $D$ contains another $s$ requests. There are $O(s\log^2 p)$
triples $(u_*,v_*,i)$ in
$(U\cup Y_*)\times V_*\times(C\cup D)$ permitting a perfect matching
after arbitrary deletions of $4r$ labels of $U$ and $2r$ requests of $C$.
These labels are ports for roots. All requests of $C,D$ and all
private requests for the switches below are chosen of **one type**,
tied or untied, whichever is more numerous. Their number is $o(p)$.

Take a further pool $Z$ of $T$ anchor labels, disjoint from $U$.
Neither $U$ nor $Z$ may use any initially spent label in either role.
The other ports and private root labels also avoid initially spent
labels and the whole of $Z$. Other than the disjointness requirements spelled out here,
root labels and anchors may coincide.

### Flexible placements

For each $i\in C$ choose its step and sign, thus $d_i$.
Make the steps distinct up to sign and the differences $d_i$ distinct.
In the untied case make $\lambda_i d_i$ distinct as well. All
requirements use nonzero multipliers and cost just $O(s)$ exclusions.
In the tied case order the two root labels here so that the second
is the anchor, using the corresponding signed difference. Give $D$
any further distinct unused step classes.

We can choose $U,Z$ to guarantee both of the following properties.

* Every ordinary request on any step has $\gg r$ placements with
  both root labels in $U$. For an untied request also require its
  anchor in $Z$.
* For every old label $w$ there are $\gg r$ indices $i\in C$ with
  $w+d_i\in U$, and, if untied, $w+\lambda_i d_i\in Z$.

Indeed use a random disjoint choice. For an untied request the three
labels in each test are distinct, so the expected counts are
$\Omega(s^2T/p^2)$ in both tests. The $O(1)$ initially unavailable
labels cost only $O(1)$ candidates for each test by the distinct
shifts or by translation. Tied requests have even larger expectations.
A transposition in the sampling permutation changes any count by
$O(1)$, so the claims hold simultaneously by bounded differences,
as $s^2T/p^2\gg r\gg\sqrt p\log p$.
Choose the remaining ports disjointly among unused labels.

After the main placement leaves $r$ requests and $2r$ free root labels,
place each remaining request on two labels of $U$ and each remaining
label via a different member of $C$ to one label of $U$.
Untied anchors are in $Z$ and tied anchors in $U$. All these placements
can be made greedily because each used label or index eliminates at
most a constant number of candidates per list. This uses $4r$ labels
of $U$ and $2r$ requests of $C$.

### Triple switches

For each triple $(u_*,v_*,i)$ take a central edge $y,z=y+d_i$ for
request $i$. Give it private root labels avoiding all earlier reserved
root labels and ports. If untied, choose the anchor $y+\lambda_i d_i$
outside $U,Z$ and all forbidden or earlier possible anchors. In the
tied case take $y$ as anchor, reversing the assigned step sign
if necessary. These choices exclude $o(p)$ values
of $y$.

Connect $u_*$ to $y$ and $v_*$ to $z$ by chains of two switches
each. More precisely a chain from $w$ to $w'$ has successive increments
$$
                    a,\ a,\ b,\ b,\qquad a+b=(w'-w)/2 .
$$
The first two edges are alternatives for one private request and the
last two for another. In active mode take edges 1 and 3 of both chains
and the central edge. In inactive mode take edges 2 and 4 of both
chains. This uses every private root label and private request in
either mode. Only the active mode uses the two ports and request $i$.

There are $p-o(p)$ choices of $a$ giving fresh and nonzero step
classes for the two private requests and avoiding all forbidden or
repeated root labels. Indeed their differences up to sign are $a,b$.
The required step functions are affine of nonzero slope and cannot
coincide identically up to sign since $a+b\ne0$. The private labels
are $w+a,w+2a,w'-b$. The two with equal slope have nonzero
separation $(w'-w)/2$.

For tied requests use the middle label of each two-edge switch as
anchor in both modes. These are private, and so is the tied anchor
on the central edge. For untied requests consider the first switch.
Its two possible anchors may be chosen as
$$
                 w+c a,\qquad w+c'a,
$$
where $c\in\{\lambda,1-\lambda\}$ and
$c'\in\{1+\lambda,2-\lambda\}$. Choose $c,c'$ avoiding 0 and 2.
This is possible since $\lambda\ne0,1$.
For the other switch, describing the same choices from the *far*
end, the anchors are $w'-e b$ with $e$ likewise avoiding 0 and 2.
Therefore all are nonconstant affine functions of $a$. No anchor
from one switch can agree identically with an anchor from the other.
Equal slopes would give a common coefficient $c=e$, and equality
of constants would force $c=2$. Avoid every collision between
switches and all previously specified possible anchors, including
the central ones. Avoid $U,Z$ too. These are only $o(p)$ further
exclusions. No constraint between mutually exclusive choices of
the same switch is needed.

This finishes the reserve. In the main placement, exclude all reserved
root labels as roots. Exclude as anchors the special anchors, all possible
switch and central anchors, and $U,Z$. The two roles are otherwise
independent. Only $O(T)$ labels have been removed from either role.

## 3. Separating tied and untied anchors

There are $M=m-o(p/\log p)$ remaining requests and a set $W$ of
exactly $2M$ available root labels. Let $L$ be the number of tied
requests left. Put
$$
        t=L/(2M),\qquad f=t+1/4,\qquad g=1-f.
$$
Thus $1/4\le f,g\le3/4$. Inside the intersection of $W$ and the
available anchor labels take a random set $F$ of density $f$ by
independent choices. Let $G$ be the rest of that intersection.
Both sizes are within $O(T)$ of $fp,gp$ with high probability.

* A tied request uses its tied root in $F$ and its other root in $W$.
* An untied request uses both roots in $W$ and its anchor in $G$.

Tied anchors will be distinct by root disjointness alone. Untied ones
are kept distinct in a separate set of slots. The following extra
slots let us give every request exactly one slot and use the same
depletion estimates for both types.

Set $B=\max(|G|,\lceil5M/4\rceil)$ and $\theta=M/B$.
The slots consist of $G$ plus $B-|G|$ dummy symbols. An untied
request occupies its anchor slot. Each tied request occupies an
arbitrary slot without using it as an actual anchor. For $L>0$ give
tied requests the slot distribution
$$
             \pi_z=\frac{\theta-\mathbf1_{z\in G}(M-L)/|G|}{L}.
$$
It sums to one. If $B=|G|$ this is uniform. Otherwise
$L\ge p/8-o(p)$ and
$(M-L)/|G|\le 2/3+o(1)$, since asymptotically this ratio is
$(1/2-t)/(3/4-t)$ while $\theta=4/5+o(1)$.
Thus every $\pi_z=\Theta(1/p)$ in that case too.
No $\pi$ is needed for $L=0$.

## 4. Preliminary weights

Assign the remaining step classes by a uniform permutation. A move
contains one request, two root labels and one slot. Distinguish the
two root positions in indexing moves, even though they use a common
pool. Tied requests may have different moves for the same physical
placement with different slots.

Define three bounded functions on the field,
$$
        U_F=\frac{\mathbf1_F}{f},\qquad
        U_G=\frac{\mathbf1_G}{g},\qquad
        R=\frac{\mathbf1_W-t U_F}{1-t}.
$$
On their supports the values are bounded below by positive absolute
constants, since $f-t=1/4$. Each function has sum $p+O(T)$.
Use both signs of the assigned step. The preliminary move weights are

* $R(X)R(Y)U_G(Z_0)/(2p)$ for untied roots $X,Y$ with actual anchor
  $Z_0$ (which is also the slot),
* $U_F(X)R(Y)\pi_z/(2p)$ for tied root $X$, other root $Y$ and slot
  $z$, reordering the two roots in this notation if necessary.

Zero weights are omitted. For each row divide by its total to
normalize. The corresponding **reference experiment** chooses the
two roots and slot independently. For an untied row use the probability
laws proportional to $R,R,U_G$. For a tied row use the laws proportional
to $U_F,R,\pi$.

Under these reference experiments the combined root loads at every
label of $W$ are $1+O(T/p)$. Indeed the unnormalized sum is
$$
                 L U_F+(2M-L)R=2M\,\mathbf1_W,
$$
and normalizing divides each term by $p+O(T)$.
The combined slot loads are exactly $\theta$ by the choice of $\pi$.
The next section proves we can use these experiments for balancing
the actual moves.

## 5. Why the reference experiments apply

For each row, first average over **all** step classes, even the
reserved ones. Use the same random $F$ throughout. For root coordinates
$u$ on $W$ and slot coordinates $v$ on the $B$ slots, the row
variance matrix is the matrix of the quadratic form
$$
                  \operatorname{Var}(u_X+u_Y+v_z)
$$
under the normalized moves at the given step. We average the
**matrices**, so this is a mean of conditional variances. We claim
that with high probability over $F$, uniformly for all rows,

1. at every step the preliminary row total is $1+O(T/p)$,
2. the step-averaged loads at each coordinate differ from their
   reference values by $O(T/p^2)$,
3. the step-averaged variance matrix differs from the reference
   variance matrix by $O(T/p^2)$ in Euclidean operator norm.

Here are the details. Generate $F$ by independent Bernoulli variables
of mean $f$ on the whole field, then discard the $O(T)$ unavailable
labels. Before discarding anything use the two complementary classes
on the field and the whole field for $W$. Each of $R,U_F,U_G$ then
has expectation one at every label.

### Products of color weights

For any fixed number at most four of distinct affine functions
$x\mapsto a_j x+b_j$ with all $a_j\ne0$, the mean over the field
of a product of one such color weight at each function value is
$1+O(T/p)$, simultaneously for all these choices with high probability.
Indeed the expectation before exclusions is 1 apart from at most six
inputs giving coincidences, and changing one Bernoulli variable affects
at most four summands, all bounded. The bounded-differences inequality
and a polynomial union bound give simultaneous errors
$O(p^{-1/2}\log p)$. Excluding the unavailable labels or omitting
one input such as zero costs $O(T/p)$ in the mean.

We use this estimate for the number of **origins** first.
For either sign, the actual labels in a move are distinct translates
of its first root, with the tied slot summed out. Thus row totals
satisfy claim 1. In the other two claims we may work with the
preliminary weights, putting the normalization back at the end.
At any step individual coordinate loads are $O(1/p)$ by the number
of placements per label, or by $\pi_z=O(1/p)$. Their outer products
and the uncentered second-moment matrices have absolute row sums
$O(1/p)$ since a move has just three non-request entries.
The $O(T/p)$ rescaling therefore costs $O(T/p^2)$ in the asserted
norms.

Next fix a label in one actual role and average over the **step**.
Sum over both signs, so the variable can range over the nonzero
field elements. After taking out the weight of this label, the
other actual roles have the form $x+c_j d$ for the fixed label $x$
and varying signed step $d$, with distinct nonzero $c_j$. The
product estimate therefore gives the marginal equal to the fixed
label's weight divided by $p$, with error $O(T/p^2)$. This is the
corresponding reference marginal to the same precision. Tied slots
have the prescribed law directly. This proves claim 2.

For the subtracted mean term in the variance, we need the average of
**products of conditional marginals**. At each fixed step write each
marginal at a given actual label as above, averaging the two signs
and summing over the allowed roles of that label. For two different
field labels $x,y$, each product is a sum of terms with at most four
other color factors and an overall $O(p^{-2})$ factor. In the signed
step variable the affine functions from the two marginals have
different intercepts $x,y$ and are distinct even if their slopes
agree. Averaging over step classes after summing both signs is the
same as averaging over nonzero steps, since the product of the two
sign averages is even. Apply the product estimate to each term.
The difference from the product of reference means is $O(T/p^3)$
per entry. If $x=y$ use only the trivial $O(p^{-2})$ bound, affecting
at most two entries per matrix row since field labels have at most two
roles as coordinates (root or slot). For a tied slot its factor
$\pi_z$ is already independent of the step. The total absolute
row-sum error is $O(T/p^2)$.

### The uncentered second moments

The diagonal terms follow from the marginals because the two actual
roots never coincide. The independent reference law can put both
roots on the same label, contributing only $O(p^{-2})$ more.
For distinct actual roles, before weighting, averaging over all step
classes and both signs gives the uniform ordered pair of different
field elements. This uses the field assumption and the nonzero
difference of the two position coefficients. In a tied row there
is no third actual role and this differs from independent sampling
only by the missing diagonal and the normalization. Tied slots are
independent as before.

For an untied row the third coordinate has the form $a x+b y$
with both coefficients nonzero, because the three position
coefficients are distinct. Thus the joint matrix for two roles,
using preliminary weights, has entries
$$
               \frac{U(x)V(y)H(ax+by)}{p(p-1)},\qquad x\ne y ,
$$
where each of $U,V,H$ is one of the three color weights.
Replacing $H$ by 1 has operator-norm cost $O(T/p^2)$.
Indeed all Fourier coefficients
$$
               \sum_z(H(z)-1)\exp(2\pi i l z/p)
$$
are $O(T)$ simultaneously. Before exclusions this follows by bounded
differences on the real and imaginary parts and a union bound, and
the exclusions cost $O(T)$ deterministically. The matrix
$H(ax+by)-1$ is a row and column permutation of the circulant
$H(x-y)-1$, whose operator norm is the largest absolute Fourier
coefficient by the orthogonal character basis. Restricting to the
appropriate coordinates and multiplying by the two bounded diagonal
weights preserves the order of the bound. Removing its diagonal
changes the unscaled norm by $O(1)$. With this replacement the
joint matrix agrees with the reference one up to the required error,
by the missing diagonal and the factors $p+O(T)$ used to normalize.
There are only finitely many role pairs per row. This proves claim 3.

## 6. Exact balancing and completion

Fix a realization of $F$ with these properties. Omitting the reserved
step classes in the averages costs at most $O(T/p^2)$ per request
for the loads and variance matrices, since the individual loads
and matrix norms are $O(1/p)$. For a uniform permutation of the
remaining steps, with high probability,

* all root and slot loads differ from target by $O(T/p)$,
* the summed variance matrix $Q$ differs from the summed reference
  one by $o(1)$ in operator norm.

For the loads, a transposition changes any total by $O(1/p)$, so
permutation concentration gives errors $O(\log p/\sqrt p)$ in
addition to the $O(T/p)$ from the averages. For the matrices apply
the [fourth-moment bound of the odd proof, §4](odd-portfolio.md)
with dimension $O(p)$ and norm increments $O(1/p)$.
Also require all weighted codegrees in the hypergraph of moves
to be $O(\log p/p)$. Any two distinct actual roles at fixed labels
in one request prescribe a unique step class if possible. The
permutation union bound of [the prime proof, §3](portfolio.md)
therefore gives $O(\log p)$ occurrences for each pair of labels,
summing over the bounded number of choices of roles. Tied slots
contribute at most $O(1/p)$ in total to any root-slot codegree
by the factor $\pi_z$. Request-label codegrees are individual
marginals already bounded. Fix such a permutation.

The reference variance matrix is bounded below by a positive constant
on the unit sphere of vectors with zero sums separately over roots
and slots. Indeed independent coordinates contribute additive variances.
Each request has at least one root with law proportional to $R$,
which gives every label of $W$ mass at least $c/p$. For a zero-sum
vector its variance under this law is at least $c/p$ times its
squared norm, by minimizing the squared deviation from a constant.
For slots the law is uniform if $B=|G|$. Otherwise the $\Omega(p)$
tied requests have every slot probability at least $c'/p$.
This proves the lower bound, hence also a lower bound for $Q$.

We now have precisely the conditions for the correction in
[§5 of the even proof](even-portfolio.md). In more detail, multiply
each normalized weight by
$$
                   1+u_X+u_Y+v_z-\mathbb E_i(u_X+u_Y+v_z)
$$
using the actual row mean. Row totals stay fixed and the load
increments are $Q(u,v)$. Solve on the subspace of separate zero sums,
where the target minus the actual load vector lies because the role
totals agree. The solution has norm $O(T/\sqrt p)$.
Outside the load diagonal, the correction matrix consists of
co-occurrence weights and subtracted mean outer products, with
bounded absolute row sums and individual entries $O(\log p/p)$.
Here the subtracted mean terms also affect the diagonal. By
Cauchy–Schwarz the product of this remainder with the solution
has supremum norm $O(T\sqrt{\log p}/p)=o(1)$. The load diagonal
is bounded away from zero, so the solution has supremum norm $o(1)$.
All weights therefore stay positive on the allowed moves.
We have exact loads 1 at each request and root, $\theta$ at each
slot, with weighted codegrees $O(\log p/p)$.

Run the weighted greedy algorithm of
[§6 of the even proof](even-portfolio.md). The only parameter change
is $\theta\le4/5$ in place of $1/2+o(1)$. For clarity the error
estimate still works as follows. At step $j$ write
$z=1-j/M$, $w=1-j/B\ge1/5$. The targets are $D=z^2w$ and
$D'=\theta z^3$. Stop the analysis when the absolute degree error
$E$ first exceeds $z^3/16$. Before then the total available weight is
at least $Mz^3/8$. In the expected loss estimate there, the actual
degree is at most $2z^2$, the other three target degrees sum to at
most $3z^2$, and the relative error in the total weight (dividing
by its actual value) is at most $8E/z^2$. Thus the drift error is
at most
$$
                200(E+\lambda_*)/(Mz)+O(1/M^2),
$$
with maximum weighted codegree $\lambda_*=O(\log p/p)$.
The same martingale and product bounds give
$E\le2p^{-1/3}z^{-200}=o(z^3)$ through $M-r$ steps since
$z\ge p^{-1/1000}$. In particular a placement reaching this point
exists.

There are now exactly $r$ requests and $2r$ root labels left.
Complete by §2. Every real anchor in the main part was either a
distinct root in $F$ or a distinct slot in $G$. Discard all artificial
slot choices for the tied requests. The reserved placements respect
both kinds of anchors. The greedy choice of the $u$'s now gives
the desired decomposition.

## Computational controls

Run `python3 -IB prime_even.py`. The [standalone checker](prime_even.py)
verifies all ordinary path orbits and all edges of 1,122 directly
constructed layouts with prescribed roots. It exhausts the profiles
at $p=5,7$ and samples at $p=11,13,17,19$, including every pattern
of tied and untied ordinary rows at those four primes.

Two profiles at $p=5$ fail these particular choices of orientations.
In the order $(l,R)=(2,5),(3,4)$, their nearer-endpoint distances
are $((0,2),(1,1))$ and $((0,2),(1,2))$. The direct search fixes
the special origin and step by affine relabeling, uses the farther
root position on the spanning path, and on the short special path
uses its first endpoint when available and noncolliding.
Both profiles have [unrestricted solutions](even.md). The
asymptotic proof makes no assertion about these fixed orientations
at small sizes.

The checker also tests all 1,681 pairs of untied switch coefficients
over the field of order 43. It solves three small synthetic versions
of the load correction by exact rational arithmetic at $p=13$,
covering no ties, mixed ties, and all ties. Every resulting weight
is positive and all target loads are checked exactly. The general
large-order result uses the proof above.
