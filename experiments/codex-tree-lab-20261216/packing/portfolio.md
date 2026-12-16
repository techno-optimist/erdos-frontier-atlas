# An exponential collection of layouts at prime orders

A [fixed layout](layouts.md) is a decomposition into unrooted paths, with
the singleton free to take the last label. We may reverse the paths and
relabel the host globally. A covering collection must support every
possible list of prescribed roots.

**Theorem.** For primes $p$ tending to infinity, there are covering
collections of at most $2.32^p$ layouts for all sufficiently large $p$.
For profiles with $o(p)$ central roots and $o(p)$ complementary pairs both rooted at endpoints, the
bound improves to $(e/2)^p\exp(o(p))$. This second rate is sharp. Here a
central root is the unique middle vertex of a path of even edge length.
The exceptional counts in the second statement may be bounded by any
specified function $o(p)$.

The [entropy ceiling](layouts.md) proves sharpness for the second statement
as well as giving the lower rate $e/2$ for all profiles. Indeed there are
$R_p\exp(-o(p))$ profiles even if we forbid both types of exception
altogether, by deleting one option per odd order $j\ge3$ and also requiring
an interior root in the longer member of every complementary pair. The
surviving fractions are products of factors $1-O(1/j)$, all positive
for $p\ge7$.

The collection result is asymptotic and nonconstructive. All the layouts
use the [prime-cycle construction](walecki.md). The freedom to choose the
assignment of steps to requests will matter.

## 1. The probability to estimate

Let $p=2h+1$. Work over $\mathbb F_p$ and use one cycle with each step
$1,\ldots,h$, representing the nonzero step classes up to sign. A request
$i=1,\ldots,h$ is for two paths with edge lengths $i,p-i$. Assign the
steps by a uniform random permutation and choose independent uniform
starting points for the cuts. This distribution on layouts does not
depend on the prescribed roots.

Fix an orientation of each requested path and let the two root positions
be $a_i,b_i$, counted from the starts of their successive arcs. For the
assigned step $g_i$, the roots are
$$
           x,\quad x+d_i,\qquad d_i=t_i g_i,\qquad
           t_i=i-a_i+b_i.
$$
Here $x$ is uniform. Require $t_i\ne0$ modulo $p$ throughout.
For a pair both rooted at endpoints choose only $a_i=b_i=0$.
All other pairs permit every orientation, since the paths meet only at
endpoints. Take one orientation per possible root position.

We prove, uniformly in these data, that the chance of all distinct roots
for this fixed choice is at least
$$
                            \exp(-p-o(p)).                    \tag{1}
$$
We will obtain this bound even while keeping the number of *other*
successful choices of orientations in the same layout subexponential.
The singleton goes on the unused label. In the proof of (1) we reserve
label 0 for it.

## 2. Reserve labels and requests with a flexible completion

Set
$$
        s=\lfloor p^{1-1/10000}\rfloor,\qquad
        r=\lfloor p^{1-1/1000}\rfloor.
$$
We will reserve $O(s\log^2 p)=o(p/\log p)$ requests, assign their steps in
advance and reserve twice as many labels. Then we will place almost all
remaining requests by random greedy choices. The reserve will absorb the
last $r$ unplaced requests and $2r$ unused labels. All estimates below
are for sufficiently large $p$.

First choose a set $C$ of $s$ requests and give them distinct steps so
that their $d_i$ are different even up to sign. This is greedy, since
each earlier request forbids at most two step classes. Take another $s$
requests $D$ with any unused distinct steps. Choose a set $U$ of $s$
nonzero labels such that

* every nonzero difference $d$ occurs in at least $s^2/(3p)$ ordered
  pairs within $U$,
* for every label $x$ there are at least $s^2/(3p)$ indices $i\in C$
  with $x+d_i\in U$.

A uniform set works with high probability. The expectations are
$(1+o(1))s^2/p$ and exchanging one selected label for one unselected
label changes the counts by at most four. Bounded differences for a random
permutation gives simultaneous errors $O(\sqrt p\log p)$. Here and below
this concentration follows by exposing the permutation one place at a
time, coupling two choices by a transposition and applying the
Azuma–Hoeffding inequality to the conditional expectations.

Also choose disjoint sets of unused nonzero labels $Y,V$ of sizes
$s+2r,2s-2r$. We need a sparse family of triples
$$
             (u,v,i)\in (U\cup Y)\times V\times(C\cup D)
$$
that has a perfect matching after deleting *any* $4r$ members of $U$
and *any* $2r$ members of $C$.

For each of the two outside parts make a bipartite graph to $V$ with
independent edge probability $100\log p/s$. With high probability
both graphs have maximum degree $O(\log p)$ and each still has a perfect
matching after those deletions. To verify the latter, in either direction
require every $k$-set with $1\le k\le s/4$ to have at least $k$ neighbors
among the undeletable vertices. There are at least $s$ such vertices
opposite. The failure probability is at most
$$
          \sum_{k\le s/4}p^{2k}\exp(-75k\log p)=o(1)
$$
per direction, by choosing the set and a proposed list of $k-1$ neighbors.
Also every two opposite sets larger than $s/4$ have an edge, by a union
bound over $\exp(O(s))$ choices. After deletion both sides have size
$2s-2r$. A Hall obstruction would give opposite sets without edges between
them whose sizes sum to more than this common size, contradicting either
small-set expansion or the large-set test. The degree bound follows by
the binomial tail bound. Take all triples given by two neighbors of the
same $v$ in the two graphs. This gives $O(s\log^2 p)$ triples and joining
the two matchings proves the desired property.

### A two-request switch for each triple

An active triple must place request $i$ and cover labels $u,v$ in addition
to covering its own private labels with its own private requests. An
inactive triple must cover only its private labels and requests.

If $v-u=\pm d_i$, simply place $i$ on $u,v$ in the active case, and do
nothing otherwise. In all other cases take two fresh private requests
$j,k$ and give them steps producing differences $\pm d,\pm e$. Choose
$$
                       d+e=(v-u-d_i)/2.
$$
Consider the five successive increments
$$
                    d,\quad d,\quad d_i,\quad e,\quad e
$$
from $u$ to $v$. In active mode take edges 1, 3 and 5. In inactive mode
take edges 2 and 4. Either sign of a desired difference is usable, since
we can place the first root of that pair on either of the two labels.

There is always a choice of $d$. As $d$ varies, the four internal labels
have slopes $1,2,2,1$. Those with the same slope have nonzero separation
$d_i$ or $(v-u+d_i)/2$. Thus avoiding coincidences, zero and all
previously reserved labels costs $o(p)$ choices. Also require nonzero,
unused, distinct step classes for $d/t_j$ and $e/t_k$. The two affine
functions have nonzero slopes and cannot be identically equal up to sign
because $d+e\ne0$. This costs only $o(p)$ choices too. Reserve all four
internal labels and the two requests privately. Doing this successively
leaves a reserve of the asserted size and balance.

Suppose now that outside the reserve just $r$ requests and $2r$ labels
are left. Use $2r$ labels in $U$ to place those $r$ requests by the
first property of $U$. Pair each unused outside label $x$ with an unused
$x+d_i\in U$ for a fresh $i\in C$, using the second property. These
greedy choices work since $s^2/p\gg r$ and each spent label or index
blocks at most two candidates in each count. Exactly $4r$ labels of $U$
and $2r$ requests of $C$ have been consumed. Activate the matching of
triples and leave all others inactive. This finishes the placement.

## 3. The remaining steps and the label graph

For the random permutation the probability of fixing the reserved steps
as above is at least $p^{-O(s\log^2 p)}=\exp(-o(p))$. Let $J$ denote the
remaining requests, $m=|J|\sim p/2$ and $L$ the remaining nonzero labels,
$|L|=2m$. The remaining steps are uniformly permuted. Write
$\epsilon=p^{-1/10000}\log^2 p$.

With high probability we have both of the following properties.

1. For any one of a fixed number of lists of nonzero coefficients $b_i$
   on subsets of $J$, every value of $b_i g_i$ up to sign has multiplicity
   $O(\log p)$. Include the list $t_i$. For any specified value and $k$
   indices there is at most one allowed step at each index. The union
   bound over the index sets costs at most $1/k!$ for that value.
2. For every $a\ne0$,
   $$
          \left|\frac{2}{p}\sum_{i\in J}
          \cos(2\pi a d_i/p)\right|=O(\epsilon).
   $$
   Each cosine averages to $-1/(p-1)$ over the original step set, by
   summing roots of unity. Removing the reserved steps changes this by
   $O(\epsilon)$. A transposition changes the unnormalized sum by at most
   four, so permutation concentration gives the claim simultaneously.

Fix such a permutation. Form a 3-uniform hypergraph on the disjoint
parts $J,L$, with edges $\{i,x,x+d_i\}$ whenever both labels are in $L$.
A matching is a partial placement. Each pair of vertices is in
$O(\log p)$ edges by property 1 and each edge determines its first
root uniquely.

### Exact balancing

We need weights $w_e=(1+o(1))/p$ on the edges, summing to 1 at every
vertex. The exactness matters because the reserve is larger than the final
unmatched set.

Start with weight $1/N_i$ per edge in row $i$, where
$N_i=p(1-O(\epsilon))$ counts available first labels. Let $P_{xi}$ be
the sum of those weights at label $x$ in row $i$ and let
$\ell_x=\sum_i P_{xi}$. Then $\sum_xP_{xi}=2$ and $\ell_x=1+o(1)$
uniformly. Indeed at most $O(p\epsilon\log p)$ incidences at any label
were lost to forbidden neighbors, by property 1. For an edge with labels
$x,y$ in row $i$ change its weight to
$$
       w_e=\frac{1+f_x+f_y-\sum_z P_{zi} f_z}{N_i}.          \tag{2}
$$
The row totals are unchanged. The increment to the label totals is $Qf$
where
$$
 Q=\operatorname{diag}(\ell)+M-PP^\top ,
 \qquad M_{xy}=\sum_{i:\,y-x=\pm d_i}\frac1{N_i}.
$$
The matrix $Q$ is symmetric and kills constants.

On the space of zero-sum vectors, $Q=I+o(1)$ in Euclidean operator norm.
Here are the details.

* The full-label matrix with weights $1/p$ in place of $1/N_i$ has
  additive characters as eigenvectors and property 2 bounds its
  nonconstant eigenvalues by $O(\epsilon)$. Extend a zero-sum vector on
  $L$ by zero and restrict the output back to $L$. The weight adjustment
  costs $O(\epsilon)$ in maximum absolute row sum and hence in Euclidean
  operator norm by symmetry.
* Write $P=P_0+E$ where each column of $P_0$ is uniform with total 2.
  Then $E$ has maximum absolute column sum $O(\epsilon)$ and maximum
  absolute row sum $O(\epsilon\log p)$ by the same missing-incidence
  estimates. Thus $PP^\top-P_0P_0^\top$ has norm $o(1)$ by expanding
  the product and bounding absolute row sums. The constant matrix
  vanishes on the space in question.

Solve $Qf=\mathbf1-\ell$ there, possible since the label totals sum
to $2m$. We have $\|f\|_2=O(\sqrt p\,\epsilon\log p)$. Each entry of $M$
or $PP^\top$ is $O(\log p/p)$ and both have bounded row sums. By
Cauchy–Schwarz their products with $f$ are uniformly $o(1)$, so the
diagonal part of the equation gives $\|f\|_\infty=o(1)$. This proves
the required weights in (2).

## 4. Counting almost-perfect matchings

Repeatedly select an available edge with probability proportional to
its weight and delete its three vertices. Stop after $m-r$ steps. At
time $j$ put $z=1-j/m$. We claim that with probability $1-o(1)$ the
total remaining weight $D_v$ at each surviving vertex is uniformly
$(1+o(1))z^2$ throughout.

Here is a martingale estimate with slack in the exponents. Let
$E_j=\max_v|D_v-z^2|$ over surviving vertices. Stop the analysis at
the first $E_j>z^2/2$, including that step. Before then the total weight
$W_j$ of available edges lies between $mz(z^2-E_j)$ and $mz(z^2+E_j)$
by summing over the requests. The maximum weighted codegree of any
distinct vertices is $\lambda=O(\log p/p)$.

For each $v$ record the degree increments until deletion or stopping,
recording zero on the step that deletes $v$ and thereafter. Each
increment has magnitude at most $3\lambda$. Conditional on the past,
for an edge $vab$ of weight $w$, the expected recorded loss it causes is
$$
          w\,(D_a+D_b+O(\lambda))/W_j.
$$
Indeed we count choices hitting $a$ or $b$ but not $v$, with the
three pair overlaps bounded by codegrees. Summing over $vab$ gives an
expected loss within
$$
             \frac{16E_j+10\lambda}{mz}
$$
of $2z/m$. For example, substitute $D_v=z^2+O(E_j)$ and the bounds for
$W_j$ in $2z^2D_v/W_j$, and bound the error from the two other degrees
by $2E_j D_v/W_j$.

With probability $1-o(1)$ the recorded increments minus their conditional
expectations have partial sums of magnitude at most $p^{-1/3}$
simultaneously for every vertex and time, by Azuma–Hoeffding and a union
bound. A vertex still present has recorded all its actual increments.
Since the target degree decreases by $2z/m-1/m^2$ at each step, we get,
writing $z_i=1-i/m$,
$$
 E_j\le 2p^{-1/3}+\sum_{i<j}\frac{16E_i}{mz_i}
     \le 2p^{-1/3}\prod_{i<j}\left(1+\frac{16}{m z_i}\right)
     \le 2p^{-1/3}z_j^{-16}.
$$
Here the summed codegree error is $O(\lambda\log p)$ and the last
inequality uses the left Riemann sum for the integral of $1/z$.
Since $z_j\ge r/m\ge p^{-1/1000}$ the right side is $o(z_j^2)$.
This rules out the stopping event and proves the claim.

Each such ordered history has probability at most
$$
             \prod_{j=0}^{m-r-1}\frac{1+o(1)}{p m z_j^3}.
$$
Divide the resulting count of histories by $(m-r)!$ to forget the order.
Since $\prod m z_j=m!/r!$ and
$\prod z_j\ge m!/m^m\ge e^{-m}$, there are at least
$$
             p^{m-r}\exp(-2m-o(p))
$$
partial placements. This count is unchanged at the stated precision if
we retain only histories satisfying any additional event of probability
$1-o(1)$. Complete by §2. Each completed placement has at most
$\binom mr=\exp(o(p))$ possible partial preimages, determined by which
requests of $J$ we kept. Each fixed vector of first labels has probability
$p^{-h}$ under uniform cuts. Since $(h-m+r)\log p=o(p)$, including the
probability of the reserved permutation proves (1).

## 5. Overlap from path reversals

In a successful placement draw an arrow from each root to its other
possible image in the same path, omitting central roots and both members
of double-endpoint pairs. There is at most one arrow out of each label.
The unused label has none. Changing a set of roots keeps them distinct
only if the changed arrows form disjoint directed cycles and at most
one directed path ending at the unused label. Indeed an arrow entering
an occupied label forces its occupant to move, and the selected arrows
have indegree at most one. Thus $q$ directed cycles permit at most
$(p+1)2^q$ choices, since the extra path is determined by its start.

We may require $q=o(p)$ while counting in §4. At the step for row $i$,
an alternate root and either of the two actual roots have a difference
$b_i' g_i$ for a fixed coefficient $b_i'$. This coefficient is nonzero
whenever the arrow is present. The alternate root differs from its
original and can agree with the other root only if both were endpoints.
Include the four possible lists of such coefficients in property 1 of §3.

Consider a cycle of length at most $B=\lceil\log p\rceil$ just formed by
a random greedy step. From the head of a new arrow, one can follow at
most $B$ old arrows to a tail of a new arrow, possibly taking zero steps.
There are at most $p(B+1)$ such ordered head-tail pairs in the previous
partial graph. Each pair fixes the signed difference in one of the four
lists, leaving $O(\log p)$ possible requests and then only one placement
per list and request. Thus at most $O(p\log^2 p)$ edges can create such
a cycle. Before the stopping threshold the chance of this event at the
next step is
$$
             O\!\left(\frac{\log^2 p}{p z^3}\right).
$$
Summing and using $z\ge p^{-1/1000}$ gives $o(p)$ expected events.
By Markov's inequality with probability $1-o(1)$ there are $o(p)$ such
events, each creating at most two cycles. The disjoint longer cycles
number at most $p/B$. The final completion adds $o(p)$ arrows, hence
also $o(p)$ cycles. This proves the strengthened version of (1).

## 6. Covering typical profiles

With $c$ central roots among nonsingletons and $b$ double-endpoint pairs
there are $2^{p-1-c-2b}$ orientation choices under our conventions.
Apply the strengthened (1) to each. Each elementary sample point (step assignment and cut vector) is
counted at most $\exp(o(p))$ times by §5. So its probability of supporting
the given profile, with orientations free, is at least
$$
             2^{p-1-c-2b}\exp(-p-o(p)).                    \tag{3}
$$
All estimates are uniform. If the success probability for each of $R$
profiles is at least $q_0$, a sample of
$\lceil(1+\log R)/q_0\rceil$ independent layouts misses some profile
with probability at most $R\exp(-(1+\log R))<1$. Since $\log R_p$ is
$O(p\log p)$, (1) and (3) give $\exp(p+o(p))$ layouts in general and the claimed sharp rate for
profiles with $c+2b=o(p)$. We sharpen the general bound next.

## 7. Investing layouts in endpoint and center choices

A large number of roots with no useful reversal weakens (3). In that
case we group the profiles according to those exceptional roots and
sample separately within each group. We gain because their labels can
be made distinct before asking about any other root.

Write $B$ for the $b$ double-endpoint requests and $A$ for the $c$
requests with a central root. At most one of the two paths per request
can have a central root, and its order specifies which one. Put
$$
       \beta=2b/p,\quad \tau=(2b+c)/p,\qquad
       F(x)=x+(1-x)\log(1-x),\quad F(1)=1.
$$
Here $B,A$ are disjoint. Let $\mathcal E$ be the event that the
$2b+c$ designated positions (the two starts in each request in $B$,
the center in each request in $A$) have distinct labels.

We also require a property $\mathcal G$ of the step assignment.
For $i\in B$ write $\delta_i=i g_i$. The maximum multiplicity of
$\delta_i$ up to sign, and each quantity
$$
        \left|\sum_{i\in B}\cos(2\pi a\delta_i/p)\right|,
        \qquad a\ne0,
$$
must be at most $p^{1-1/20000}$. Bound (3) still holds **with**
$\mathcal E\cap\mathcal G$ required. Indeed the placements we counted
automatically satisfy $\mathcal E$. Add the coefficient list $i$ on
$J\cap B$ to §3 and apply its permutation concentration to this sublist
for each cosine as well. The reserved terms contribute only
$O(p\epsilon)$, below the new threshold.

We claim that under the original sampling law
$$
         \Pr(\mathcal E\cap\mathcal G)
                   \le \exp(-pF(\tau)+o(p)).                \tag{4}
$$
Fix any steps satisfying $\mathcal G$. First require distinct labels for
the $b$ pairs alone. For a uniform successful placement of these pairs
(if any) let $S$ be the set of $2b$ used labels. Apply the entropy
argument from [layouts.md](layouts.md) to the $b$ start choices,
giving each pair an independent uniform priority in $[0,1]$ and revealing
the starts with smaller priorities first.

To evaluate the expected available count for pair $i$ conditional on
its priority $w$, fix the whole successful placement temporarily.
A candidate start $x$ needs both $x,x+\delta_i$ to avoid earlier labels.
Apart from $o(p)$ starts the occupied labels in this candidate, if any,
belong to distinct other pairs. Indeed at most four starts meet pair
$i$ itself and any placement pair covering both candidate labels must
have difference $\pm\delta_i$, so $\mathcal G$ bounds their number.
A label in $S$ then survives with probability $1-w$, independently for
the two candidate labels if both occupied. Hence the expected count is
$$
           p-2w|S|+w^2|S\cap(S-\delta_i)|+o(p).
$$
When $b\ge p^{1-1/40000}$, the intersections average to
$|S|^2/p+o(p)$ over the $b$ indices. Indeed, the average of translations
by $\pm\delta_i$ has nonconstant Fourier eigenvalues of magnitude at
most $p^{1-1/20000}/b=o(1)$. Apply its quadratic form to the indicator
of $S$, separating the constant vector. This estimate holds for each
fixed placement.

Jensen's inequality over placements, other priorities and a uniform
index bounds the entropy of the start vector by
$$
 b\log p + b\int_0^1\log\big((1-\beta w)^2+o(1)\big)\,dw
        \le b\log p-pF(\beta)+o(p).
$$
The positive error inside the log can be taken uniform. Its contribution
to the integral tends to zero uniformly in $\beta$ by comparison with
$\log(1+\eta/(1-w)^2)$ as $\eta\downarrow0$, using integrability at 1.
For smaller $b$ the same upper bound follows from $F(\beta)=o(1)$.

Dividing by $p^b$ gives the pair probability. The $c$ remaining centers
are independent uniform labels and avoid the pairs and each other with
probability
$$
       \frac{(p-2b)!}{(p-2b-c)!\,p^c}
          =\exp\big(-p(F(\tau)-F(\beta))+o(p)\big)
$$
by Stirling's estimate. This proves (4).

### Combining the collections

For $\tau\le0.771$, (3) and §6 cover all these profiles with a single
collection whose log size divided by $p$ is at most
$$
                   1-0.229\log2+o(1).
$$
For larger $\tau$, fix $A,B$ and condition on $\mathcal E\cap\mathcal G$.
By (3) with the extra events and (4), the corresponding rate for this
one pattern is at most
$$
                 1-(1-\tau)\log2-F(\tau)+o(1).
$$
For fixed $\tau$ the number of patterns is the coefficient of
$z^{2h-p\tau}$ in $(1+z+z^2)^h$ (a member of $B$, of $A$,
or neither). Bounding the coefficient by evaluation at $z=2/5$ adds
at most $\tfrac12\log(1.56)-(1-\tau)\log(0.4)+o(1)$ to the rate.
Putting $u=1-\tau$ gives a total at most
$$
           u(1-\log(0.8u))+\tfrac12\log(1.56)+o(1).
$$
This increases in $u$ up to $0.229$. Both bounds at the split are
strictly less than $\log(2.32)$, and there are only $p$ possible
values of $\tau$. This proves the theorem.

## Finite controls

Run `python3 -IB portfolio.py` with the [standalone checker](portfolio.py).

* At $s=5,r=1$ the check uses a complete template in place of a sparse
  one. It assigns private requests to 960 triples over the prime field of
  order 20,011. It verifies all 50 allowed deletion patterns, checking
  every remaining label and request in each completion.
* Rational linear algebra tests (2) at primes 11, 13, 17 and 19, with
  the singleton set aside and again after removing two more labels and
  one row. It verifies positive weights and exact unit sums.
* For primes 3, 5 and 7 the script checks every step permutation and
  cut vector. It counts successful orientations under §1 and compares
  them with the cycle bound in §5 at each successful placement.
* Rational inequalities using an upper Taylor bound on $e$ verify both
  rate comparisons against $\log(2.32)$.

These checks exercise the ingredients. The large-order result uses the
estimates in the proof.
