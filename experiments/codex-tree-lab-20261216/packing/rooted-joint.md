# Several pruning lengths on the same random tree

In a uniform Cayley tree the best attachment orbit sizes after
pruning lengths $1$ and $2$ become asymptotically independent.
For uniform unlabeled trees they retain a shared source of randomness.
A vertex with many leaf neighbors can furnish both large orbits
if it has the right extra pendant paths.

Use the [pruning statistics](rooted-orbits.md) $H_d$, including
$H_0$ for the largest orbit before pruning. All are evaluated on
**one** unrooted tree of size $N$. Fix an integer $D\ge1$ throughout.

**Theorem for labeled sampling.** The total variation distance between
the law of $(H_0,\ldots,H_D)$ and the product of its marginal laws
tends to zero.

**Theorem for unlabeled sampling.** Use $\rho,\tau,\Psi$ from
[the distribution formulas](rooted-law.md). Form a vector as follows.

* Start with independent nonnegative integer values $B_d$, $0\le d\le D$,
  with distribution
  $$
            \Pr(B_d<h)=
                 \exp(-N\rho^{h+d}(\Psi(h)-1)/\tau),\qquad h\ge1.        \tag{1}
  $$
  These are valid distribution functions since
  $\rho^h(\Psi(h)-1)$ is nonincreasing to zero by (4) there.
* Independently draw a Poisson number of points of mean $N/\tau$.
  At each point draw a nonnegative integer $G$ with
  $\Pr(G\ge j)=\rho^j$, $j\ge0$. Also give it independent marks,
  one for each $1\le d\le D$, present with probability $\rho^{d+1}$.
  The choices at different points are independent.
* Take the maximum of $B_0$ and all the $G$ values. In coordinate
  $d>0$ take the maximum of $B_d$ and all $G+1$ from points marked
  for that $d$.

The resulting law differs in total variation from that of
$(H_0,\ldots,H_D)$ by $o(1)$.

For example take $D=2$ and $h=\lfloor\log_{1/\rho}N\rfloor$.
Then
$$
 \frac{\Pr(H_1<h,H_2<h)}{\Pr(H_1<h)\Pr(H_2<h)}
         = \exp(N\rho^{h+4}/\tau)+o(1).
$$
Indeed the probability at one point of $G\ge h-1$ and both marks is
$\rho^{h-1}\rho^2\rho^3$. The denominators stay bounded away from
zero by the [single-length laws](rooted-deletions.md). The ratio
therefore stays bounded away from one.

## 1. A joint test at the root

We record the modifications to [the pruning proof](rooted-deletions.md).
We can use any nonempty subset $I\subseteq\{0,\ldots,D\}$ of the
coordinates. Write $h_d$ for their thresholds and $h=\min_{d\in I}h_d$.
Always assume $h\to\infty$. Use the corresponding rooted tests first,
requiring paths to grow away from the root and taking root-preserving
automorphisms. Require **all** tests to be below their thresholds.

Each child must be a jointly good shape. On these child types use
the independent count laws of §1 of the pruning proof. In addition
to child goodness, forbid the following events.

* When $0\in I$, for each child shape $U$ with largest orbit size
  $q=m(U)$, forbid $n_U\ge\lceil h_0/q\rceil$.
* For $d\in I$ positive, take a shape $U$ and an orbit of size
  $q<h_d$ in it. Let $V$ be obtained by growing a path of length
  $d$ at a member of this orbit. If $U,V$ are jointly good, forbid
  $n_U\ge\lceil h_d/q\rceil-1,\ n_V\ge1$.

These conditions are necessary and sufficient by the individual
recursions. Let $K_I$ be minus the logarithm of the probability of
avoiding all forbidden events. It is evaluated at the critical
weights $w(U)$.

The generating function proof applies with $K_I$ as correction.
To verify analyticity, first impose the single-shape conditions
if present. Their log correction is the sum (1) of
[the distribution formulas](rooted-law.md) restricted to jointly
good shapes, still uniformly convergent and vanishing on a disk of
radius $R>\rho$ as there. The normalized counts are then independent
truncated counts. Their normalizations stay bounded away from zero
on that disk because all thresholds are at least two. Thus each
complex count measure still differs from the mass at zero by at most
$O(w_R(U))$ in absolute mass, with uniform count tails. The graph
of all two-shape constraints has degree $O_D(s)$ at size $s$, with
neighbor sizes within $D$. The maximal matching expansion in §1 of
the pruning proof therefore applies unchanged. This proves uniform
analytic convergence of the joint correction to zero.

Write $\rho_I$ for the perturbed radius and $\Delta_I$ for
$B(\rho)-B_{\rm good}(\rho)$ in the rooted series equation
($B=0$ for labeled sampling). Then
$$
 \begin{split}
   \Pr(H_d<h_d\ \text{for }d\in I)
       &=\exp(-N\log(\rho_I/\rho))+O(\gamma^h+N^{-1/2}),\\
   \log(\rho_I/\rho)&=(K_I+\Delta_I)(1+O(\gamma^h))/\tau
 \end{split}                                                         \tag{2}
$$
for some fixed $\gamma<1$. In the unlabeled case
$\Delta_I=o(\rho^h)$, since a bad shape needs at least $h$ vertices.

For detail on these errors, the analytic argument of the inverse
tree function agrees in its first $h-1$ coefficients with the
unrestricted one. The convergence on a larger disk is uniform, so
it and its first two derivatives differ by $O(\gamma^h)$ on a
neighborhood of $\rho$ by Cauchy's formula. At $\rho$ the argument
is $e^{-1}\exp(-K_I-\Delta_I)$, giving the radius estimate by the
nonzero limiting derivative $\tau/(e\rho)$. The leading coefficient
of the square-root expansion also changes by $O(\gamma^h)$. Uniform
coefficient extraction gives a further relative $O(1/N)$ error.
Pass to unrooted sampling as in [§1 of the window proof](rooted-window.md),
summing the exceptional-root witness bound over the finitely many
lengths and using the same vertex-orbit bias estimate. The argument
there uses only the single-length proofs.

## 2. Labeled trees

We prove the required factorization directly for the **actual**
corrections. For every choice of thresholds in
$[.95a,1.05a]$ with $a=(\log N)/C$ and $C=(4+\log24)/3$,
there is a fixed $c>0$ such that
$$
                K_I=\left(\sum_{d\in I} K_{\{d\}}\right)
                           (1+O(\exp(-c h^{1/4}))).                     \tag{3}
$$

For each $d$ keep just the regular terms of §3 of the
[pruning proof](rooted-deletions.md), at its own threshold $h_d$.
For $d=0$ use the same truncation for the upper masses
in that proof's concentration argument, namely $w(U)^b/b!$
with $b=\lceil h_0/q\rceil$. Each regular orbit is uniquely largest.
Their base shapes have sizes
$$
         h_d^{1/3}\le |U| \le (2/3+o(1))h_d ,
$$
so all shapes involved are jointly good, including the length-$d$
extensions. Thus all regular events for each marginal are still
tested in the joint problem.

We recall why restricting to regular terms costs relative
$O(\exp(-c h^{1/4}))$ in total event probability, allowing $c$ to
decrease. The cutoffs $h_d^{2/3}$ on overshoot and total exceptional
products lose at most $h_d^{O(1)}\exp(-Ch_d-c'h_d^{2/3})$ for a
fixed $c'>0$. The lower comparison mass (5) there is
$\exp(-Ch_d-O(\sqrt{h_d\log h_d}))$.
The residual-size truncation loses a factor at most
$h_d^{O(1)}\exp(-\theta h_d^{1/4})$ relative to that threshold's
full comparison sum. These estimates hold even with a weight equal
to the product $bq$, which bounds the extra factor for positive
lengths. The regular terms alone attain at least a constant times
the comparison sum by the Poisson bounds and the exact symmetry
factor after path growth. This proves the claimed loss.

Sum the probabilities of the remaining regular events in the
original independent count laws. For two events using disjoint shape
sets, their intersection probability is the product. These intersections
cost at most the square of the total, exponentially small relative
to the sum. Two distinct two-shape events cannot use the same pair,
since the size difference determines the length and the base orbit
is uniquely largest. Each shape occurs in $O_D(h)$ events because
of the degree bound and the size range. If two events overlap in
a shape, condition on a single-shape event first if there is one.
The other event then needs a positive count of a fresh shape of
size at least $h^{1/3}$. This costs at most $\exp(-h^{1/3})$.
Distinct single-shape events never overlap in a shape.
By Bonferroni these estimates give (3), since they apply also to
each marginal and replacing the union probability by the log
correction costs an exponentially small relative error.

Now (2) and (3) give the joint probability as the product of the
true marginal probabilities with additive error
$O(\exp(-c h^{1/4}))$. A relative error of that order in a
nonnegative exponent costs at most that order in the exponential.
Use finite differences in the thresholds to compare point masses
and sum over the integer box $[.96a,1.04a]^{D+1}$. There are only
$O((\log N)^{D+1})$ points, so the accumulated error tends to zero.
The [leading term](rooted-orbits.md) puts all coordinates in this
box with probability tending to one, proving the first theorem.

## 3. Unlabeled trees

Take $h_d=h+O(1)$ for $d\in I$. For the points in the theorem let
$A_I$ be the probability that **one** point reaches some threshold
in $I$. We claim
$$
          K_I=A_I+\sum_{d\in I}\rho^{h_d+d}(\Psi(h_d)-1)+o(\rho^h).
                                                                         \tag{4}
$$

Take first the base shape $U$ consisting of a single vertex.
The child count $n_U$ has the law of $G$. For $d>0$, the extended
shape $V$ is a chain on $d+1$ vertices rooted at one end, present
with probability $\rho^{d+1}$. These shapes are distinct and all
counts are independent. Thus the union probability of just these
forbidden events is exactly $A_I$.

For all the other base shapes use the bounded truncations of §2 of
[the pruning proof](rooted-deletions.md), or §4 of
[the distribution formulas](rooted-law.md) for $d=0$.
In detail keep leaf orbits with bounded $|U|-q$, bounded
$b=\lceil h_d/q\rceil$ and bounded $bq-h_d$.
At each fixed truncation there are only boundedly many terms.
All base and extended shapes are jointly good for large $h$ since
$|U|=h_d/b+O(1)$, and the specified leaf orbit is uniquely largest.
The discarded sum divided by $\rho^h$ can be made arbitrarily
small by increasing the truncations, by the summable tail bounds
in those proofs. For each $d$ the remaining sum to that precision
is $\rho^{h_d+d}(\Psi(h_d)-1)$, the subtracted 1 accounting for
the one-point base shape.

No retained term shares a shape with the one-point events.
Intersections between retained terms are negligible by the same
argument as for labeled trees, now with only boundedly many events
and all shape sizes tending to infinity. This proves (4).
In particular, for the two positive lengths $1,2$,
$$
        A_{\{1,2\}}=\rho^{h_1+1}+\rho^{h_2+2}
                            -\rho^{\max(h_1,h_2)+4}.                   \tag{5}
$$

For $h_d=\log_{1/\rho}N+O(1)$, equations (2) and (4) give the
joint distribution functions to $o(1)$. The model in the theorem
has joint probabilities
$$
       \exp(-NA_I/\tau)\prod_{d\in I}\Pr(B_d<h_d)
$$
by independent Poisson sampling. Thus its distribution functions
have the same approximation. All marginal laws in both models
are tight after subtracting $\log_{1/\rho} N$ by the bounded
positive correction in the single-length laws. Finite differencing
on boxes of arbitrarily large fixed radius gives convergence in
total variation, as asserted.

### A rare-event consequence

Put $a=\log_{1/\rho}N$ and $T=\lfloor a\rfloor+
\lfloor\log_{1/\rho}a\rfloor$. For fixed integers $r,s$ we have
$$
 \begin{split}
 \Pr(H_d>T+r)&=N\rho^{T+r+1+d}\Psi(T+r+1)/\tau +o(1/a),\\
 \Pr(H_1>T+r,\ H_2>T+s)&=N\rho^{T+\max(r,s)+5}/\tau +o(1/a).
 \end{split}                                                         \tag{6}
$$
Indeed at these thresholds $N\rho^h=\Theta(1/a)$. The errors of
(2) are $o(1/a)$ in probability and those of (4) are $o(1/a)$
after multiplication by $N$. Expand the exponential to first order
and use (5). The argument is unchanged if the definition of $T$ uses
a common reference order $n$ with $N=n-O(\log n)$, replacing the
leading factors $N$ by $n$.

## Checks

Run `python3 -IB rooted_joint.py` alongside [rooted.py](rooted.py),
[rooted_orbits.py](rooted_orbits.py) and
[rooted_deletions.py](rooted_deletions.py).
[The replay](rooted_joint.py) compares direct orbit calculations
and the joint local rules at $97,605$ threshold vectors through
size 10, for lengths $0,1,2,3$. It checks the shared-point
inclusion-exclusion calculation at 256 quadruples of thresholds
using geometric counts with parameter $1/3$.
