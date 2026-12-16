# Almost all rooted path profiles at even orders

**Theorem.** A collection of $(e/2)^n\exp(o(n))$ unrooted path layouts
on $K_n$ suffices to cover a $1-o(1)$ fraction of all prescribed
root profiles as $n$ tends to infinity through **even** integers.

By [entropy](layouts.md), covering any fixed positive fraction needs
at least this many up to a subexponential factor. Together with
[odd orders](odd-portfolio.md), this gives the sharp rate for almost
all profiles without a parity restriction. The [prime-core construction](tails.md)
handles **all** profiles at sufficiently large even orders. A proof for
every even order remains open.

We count profiles up to path reversal, so the random roots in the
statement are independent and uniform in their distances to the nearer
endpoint. We prove the claim by adding one vertex to a Walecki
decomposition. This is like the [center construction](anchors.md), but
now both distinct roots and distinct spoke endpoints must survive a
random greedy algorithm. The proof uses the counting method in
[the prime case](portfolio.md) and the switches and variance arguments
in [the odd case](odd-portfolio.md).

## 1. Layouts and anchors

Write $n=p+1$ with $p=2m+1$ odd and $N=2m$. Use $m$ Walecki cycles on
$\mathbb Z_N\cup\{\infty\}$, adjoining a new label $x$. As in
[§1 of the odd proof](odd-portfolio.md), rotation $j$ has finite labels
$H_j(t)=j+\phi(t)$ at positions $0\le t<N$, followed by $\infty$ at
position $N$, where
$$
          \phi(2a)=a,\qquad\phi(2a+1)=-a-1.
$$
Use one cycle per request, now indexed by pairs of edge lengths
$$
              l,\quad R=p+2-l,\qquad 2\le l\le m+1.
$$
On each assigned cycle write $V(t)$ for traversal from a chosen origin
in a chosen direction, with indices modulo $p$. All choices of
rotation assignment, direction and origin are initially uniform and
independent except that the rotations form a permutation.

In the special request $l=2$ use the paths
$$
         (V(-1),V(0),V(1)),\qquad
         (V(0),x,V(1),V(2),\ldots,V(p-1)).
$$
The two anchors are $V(0),V(1)$, meaning that the two corresponding
spokes out of $x$ are used. We can always orient the special roots
to be distinct old labels. On the long path choose the root position
to be at least two, counting from 0. This avoids $x$ and $V(0)$.
If the short root is an endpoint choose the one avoiding that label.

For each ordinary request, $3\le l\le m+1$, use
$$
 \begin{split}
      &(u,x,V(0),V(1),\ldots,V(l-2)),\\
      &(V(0),V(-1),\ldots,V(-R)).
 \end{split}
$$
Here $V(0)$ is the anchor. The two arcs partition the cycle edges.
If all $m+1$ anchors are distinct the $u$'s can be chosen by a fixed
greedy rule, without seeing the roots. In decreasing order of $l$,
of the $m$ nonanchors at most $l-2$ are excluded by the short arc
and $m+1-l$ have been used. Take the first available label in a fixed
ordering. Use the last spare spoke as the one-edge path rooted at $x$.
The singleton takes $\infty$. Thus the random choices **conditioned on
distinct anchors** always define a layout.

Measure root positions $a,b$ from the displayed starts of the ordinary
paths. We take $a\ge2$ so the roots are at
$$
                      V(\alpha),V(\beta),\qquad
             \alpha=a-2,\quad\beta=-b.
$$
They are different when $\alpha+b$ is nonzero modulo $p$.
This can always be arranged locally. Choose $a,b$ as large as allowed
by reversal. Then $0<\alpha+b\le p$ and equality at $p$ requires both
roots endpoints. In that case take $b=0$ and $a=l$.

## 2. A typical profile and its orientation choices

Let $A_l,B_l$ be the requested nearer-endpoint distances in an ordinary
row. Call the row exceptional if $A_l\le2$ or $B_l=0$. Treat both
positions of every exceptional row as fixed by the last rule of §1.
In every other row we may take any
$$
           a\in\{A_l,l-A_l\},\qquad b\in\{B_l,R-B_l\}.
$$
The two roots and the anchor are then three different positions.

The following properties hold simultaneously for a $1-o(1)$ fraction
of profiles.

1. There are $O(\log p)$ exceptional rows. In addition, among the
   five positions
   $$
                0,\quad A_l-2,\quad l-A_l-2,\quad -B_l,\quad B_l-R
   $$
   modulo $p$, each given circular distance (including zero) occurs
   in $O(\log p)$ rows.
2. At least $c_0 p$ ordinary rows, for an absolute constant $c_0>0$,
   satisfy
   $$
     .24p\le l\le .26p,\qquad .10p\le A_l\le .11p,\qquad
           .23p\le B_l\le .24p,
   $$
   with $A_l$ odd and $B_l$ even. Call these the dense rows.

For the first assertion each event per row has probability $O(1/l)$.
For the distances, fix one of the variables when needed and solve
a congruence with coefficient $\pm1$ or $\pm2$ and either target sign.
Independence across rows, the Bernoulli tail bound and a union bound
suffice. For the second assertion the probability per eligible row is
bounded below by a positive constant.

Fix a profile with these properties. In dense rows, whatever the choice
of $a,b$, the circular distances of $\alpha-\beta$ and
$\alpha+\beta$ from zero are at least $.05p$ for large $p$.
On $o(p)$ specified dense rows used in the reserve below require
$a=A_l$, $b=B_l$. Their separation
$$
                    L=\alpha+b
$$
is odd and satisfies $.32p<L<.36p$. Moreover $\alpha$ is odd,
$b$ even and $\alpha>.09p$. Take all such designations before making
the remaining orientation choices. We have $2^{n-o(n)}$ choices of
the positions, since a central root with only one choice gives a
zero distance in property 1. Fix one of these choices for now.

## 3. A reserve with protected anchors

Use the [prime-proof template](portfolio.md) with
$$
     r=\lfloor p^{1-1/1000}\rfloor,\qquad
     s=\lfloor p^{1-1/10000}\rfloor,\qquad
     T=\lfloor p^{1-1/40000}\rfloor .
$$
First choose distinct rotations, origins and directions for the special
and exceptional rows. Take their root labels distinct and finite and
their anchors distinct and finite, greedily. In each row after choosing
a fresh rotation and a direction, each previously used label in either
role excludes at most two origins. There are only $O(\log p)$ such
rows. A label may always be used once in each role.

As before take flexible root labels $U$ of size $s$, other root labels
$Y,V_*$ of sizes $s+2r,2s-2r$, and requests $C,D$ each of size $s$.
They will support $O(s\log^2 p)$ triples
$$
             (u_*,v_*,i)\in(U\cup Y)\times V_*\times(C\cup D)
$$
admitting a perfect matching after any $4r$ deletions from $U$ and
$2r$ from $C$. These are abstract ports, unrelated to the later greedy
choices of $u$ in §1. Choose $C,D$ and all private requests for the
triples among the designated dense rows. There are enough, as their
total is $O(s\log^2 p)=o(p)$.

Reserve also a set $Z$ of $T$ possible anchor labels for the very end
of the construction. All the following sets avoid previously spent
labels in their respective roles. We can give $C,D$ distinct unused
rotations and choose $U,Z$ with the following properties.

* For every remaining request on any rotation, there are $\gg r$
  placements with both roots in $U$ and anchor in $Z$.
* For each remaining finite root label $w$ there are $\gg r$
  placements using $w$, another label in $U$ and an anchor in $Z$,
  using different members of $C$ on their assigned rotations. In this
  list for fixed $w$, both the other labels and the anchors are
  separately distinct.

To prove this, give $C$ uniform distinct available rotations in sequence.
For any fixed $w$ record placements as follows. In a row of $C$ use
positions $t,t+L$ for the roots and $t+\alpha$ for the anchor
($V$ descending through the positions, short root at $t$).
Let $0\le t\le p-2-L$. For each $t$ choose the rotation
$j=w-\phi(t)$ modulo $N$, then reduce modulo $m$ by reversal.
As $t$ varies, the other label and the anchor vary injectively,
each by the odd-shift formula of
[§1 of the odd proof](odd-portfolio.md). A given rotation modulo $m$
occurs at most twice. Discarding used rotations and previously
recorded or initially spent labels costs $o(p)$ of the possibilities.
Thus each random rotation has conditional probability bounded below
of giving a new entry. Record one if possible. By bounded differences
for martingales, simultaneously for every $w$ the lists can have
$\Omega(s)$ entries. Fix the rotations of $D$ arbitrarily among
the remaining ones.

Choose $U,Z$ independently uniformly within their respective pools.
For the second property the expected surviving count per list is
$\Omega(s^2T/p^2)$. For the first use just one direction on a fixed
rotation. There are $p-O(\log p)$ cuts not using any initially
spent or forbidden label in its role. Each survives with probability
$\Omega((s/p)^2 T/p)$, giving the same lower bound in expectation.
One transposition in either sampling permutation changes either count
by at most four, by the distinctness in the recorded lists or the
bounded number of occurrences of each label in each role. Since
$s^2T/p^2\gg r\gg\sqrt p\log p$, concentration gives both properties
simultaneously. Choose $Y,V_*$ arbitrarily disjointly among the free
labels outside $U$.

At completion we will place the last $r$ unplaced ordinary requests
with both labels in $U$ and anchors in $Z$. For the $2r$ leftover
root labels we use the lists from $C$, consuming $2r$ more labels
in $U$ and $2r$ requests of $C$. Previous choices always exclude
$O(r)$ candidates. Thus we can keep all root labels distinct and
all anchors distinct. We now explain why the matching of template
triples can complete everything else.

## 4. Two-chain switches with anchors

Use the two chains of length 64 in
[§3 of the odd proof](odd-portfolio.md). We give the refinements
that ensure the switches, in either mode, also have distinct anchors.
Apart from $Z$ and the anchors already spent, forbid all anchor labels
on earlier triples in **either** mode. There are only $O(T)$ such
labels.

For a private row use $L=\alpha+b$ as above and $k=(p-L)/2$.
The switch with successive positions $t,t+L,t+2L-p$ now uses
$$
               p-2L\le t\le p-2-L-b .
$$
The first edge is active and the second inactive. Take the active
anchor at $t+\alpha$, exactly as in §3, and the inactive anchor at
$t+L+b$ (positive direction, long root at $t+L$). These are finite
positions in the displayed interval choice. Its length in integers is
$\alpha-1$. Each parity still permits a progression of
$\lfloor m/16\rfloor$ values, so all chain-closing arguments apply.

Write $w,w'$ for initial and terminal root labels of the switch,
and $\sigma=-1$ for even $t$, $+1$ for odd $t$. By the Walecki formula
the middle label is $w'+\sigma k$ and the two anchors are
$$
          w'+\sigma(p-2b-\alpha)/2,\qquad
          w'+\sigma(p-\alpha)/2
                  \pmod N.                                     \tag{8}
$$
Indeed $2L-p,\alpha,L+b$ are odd shifts from $t$, so differences
between the resulting labels are signed half-differences of these
shifts. The two anchor offsets in (8) are distinct.

As in the odd proof, fix even parity at the last switch in each
chain. For the central edge of a triple choose root labels $y,z$ at
positions $t,t+L$ of its assigned rotation, with **even** $t$ and
$0\le t\le p-2-L$. Its anchor is at $t+\alpha$, thus at label $z+b/2$.
The two fixed final anchors at $z$ from (8) have negative offsets with
magnitudes less than $p/2$, so neither can equal $z+b/2$ modulo $N$
for large $p$. Each fixed label or anchor prohibition excludes $O(1)$
choices of $t$. Any other same-role coincidence between the two sets of
fixed offsets at $y,z$ prescribes a difference $y-z$, again excluding
$O(1)$ choices. Thus a central edge can be chosen.

Inside each chain the potential anchors are constant shifts of its
terminal joints. The same exclusions used for the joints in the
odd proof therefore avoid all anchor collisions, including between
the two modes. Explicitly the internal joint numbered $j$ has
variable part $2(q_1+\cdots+q_j)$ modulo $N$. After imposing the sum
on the 64 coordinates, each extra prohibited equality at an internal
joint, or between different internal joints, costs $O(m^{62})$ out of
$\Omega(m^{63})$ candidate chains. There are $o(m)$ exclusions.
Avoid the fixed final anchors of both chains too.

Reserve every private root label and request, and prohibit their
possible anchors and the central ones from the main greedy phase.
This uses only $O(s\log^2 p)$ private labels, requests and anchors,
in addition to $Z$. Active and inactive placements now complete the
template exactly as in the odd proof.

## 5. Simultaneous balancing

Give the remaining $M=m-o(p/\log p)$ requests a uniform assignment
of the remaining rotations. Allow both directions and all $p$ origins.
A placement uses four vertices of a hypergraph, namely its request,
two root labels and its anchor. Use separate copies for each role of
the finite labels. Restrict to available labels in each role. There
are exactly $2M$ available root labels, since all the preparations
have kept two per request, and $B=p-O(T)$ available anchors.
Set $\theta=M/B=1/2+o(1)$.

### Pair counts and preliminary loads

With high probability any two distinct vertices occur together in
$O(\log p)$ placements, even before restriction and including the two
copies of $\infty$. This is immediate for a request with a label.
For two labels, specify their roles among the three positions
$0,\alpha,\beta$. Their prescribed circular distance on the cycle
has multiplicities $O(\log p)$ by §2. As in
[§6 of the odd proof](odd-portfolio.md), a fixed finite pair can
come from a reflecting position in only one rotation per request,
so the $1/k!$ bound for a uniform permutation applies. A translating
position gives label difference $\pm k$ for the even separation $2k$,
so the multiplicity bound applies directly. If one label is $\infty$
there are at most two possible rotations per request, giving the same
argument with $2^k/k!$. Each successful request contributes a bounded
number of placements. Equal underlying labels with different roles
cannot occur, since the three positions are different.

Each request retains $2p-O(T)$ placements. Give it total weight one
shared uniformly among them. Before restriction and with weights
$1/(2p)$, the root loads were $2M/p$ and anchor loads $M/p$.
Each available label loses only $O(T\log p)$ incidences by the pair
bounds. Thus its new load $\ell_v$ differs from its target, 1 at a
root or $\theta$ at an anchor, by $O(T\log p/p)$.

### The variance matrix

For vectors $f,g$ on available roots and anchors respectively, write
$F=f_x+f_y+g_z$ on a placement with roots $x,y$ and anchor $z$.
In this section $x$ denotes a root label, unrelated to the added vertex.
Multiply each initial weight by
$$
                         1+F-\mathbb E_i F,
$$
where $\mathbb E_i$ averages over retained placements of request $i$.
Each row total stays fixed. The increment to the two load vectors is
$Q(f,g)$, where $Q$ is symmetric with quadratic form
$$
               \sum_i\operatorname{Var}_i F .
$$
This follows by expanding the covariance within each row.
The two constant directions are in the kernel. We claim the form is
bounded below by a positive constant on the unit sphere of vectors
summing to zero separately in each role.

Use just the remaining dense requests, of which there are $\Omega(p)$.
Start with all placements of a given dense row, including both
directions, and all finite labels, extending $f,g$ by zero at $\infty$.
Average the row variance over all rotations. We first show this average
is at least
$$
                    c(\|f\|_2^2+\|g\|_2^2)/p                   \tag{9}
$$
for an absolute $c>0$.

Within one rotation, pair every positive placement with the negative
placement giving the same two root labels interchanged. Their anchors
are at positions $t$ and $t+\alpha+\beta$, where $t$ was the original
anchor position. Thus the variance is at least one fourth of the
mean squared difference of these two anchor values. This bound loses
the root terms altogether.

The distance between the anchor positions is bounded below by $.05p$.
So the even separation $2k$ is at least $.05p$. Over all rotations,
restrict to the finite reflection pairs for this separation. They
form a positive fraction of all the choices and give all shifts
$[m-k+1,m+k-1]$ equally, by §1 of the odd proof. More precisely,
the mean squared difference over these pairs equals that from a
uniform finite label and a uniform shift in this interval, since
reversing a pair does not change its squared difference.
This average is at least $c'\|g\|_2^2/N$ on zero-sum vectors.
Indeed on each nonconstant frequency $1\le l\le m$ the multiplier
is the mean of $2-2\cos(\pi l d/m)$ over the interval of shifts $d$.
It tends to 2 if $l\to\infty$ by geometric summation. For fixed $l$
its limit along any subsequence with $k/m$ converging is the average
of a nonnegative, nonzero analytic function on a positive-length
interval. This gives the uniform positive bound by compactness.

Also, in each rotation,
$$
       \operatorname{Var} F
          \ge \tfrac12\operatorname{Var}(f_x+f_y)
                         -\operatorname{Var}(g_z).
$$
The last variance is at most $\|g\|_2^2/p$. For the first variance
restrict to reflection pairs at root separation $\alpha-\beta$.
This is again a positive fraction of choices. By the Fourier
variance estimate of [§4 of the odd proof](odd-portfolio.md), its
rotation average is at least $c''\|f\|_2^2/p$. The proof there works
unchanged with $k/m$ bounded below by $.05$ in place of $1/8$.
Combining a sufficiently small positive multiple of this inequality
with the anchor inequality proves (9).

Each dense full-row variance matrix has norm $O(1/p)$ since a label
has bounded multiplicity in each row. Omitting $O(T)$ rotations in
the averages costs $O(T/p)$ in total norm. The fourth-moment bound
of the odd proof applies verbatim to the random permutation of
remaining rotations, now with matrix dimension $2N$. Thus with high
probability the sum still has a uniform gap. Finally extend vectors
on the available labels by zero. Restriction to retained placements
costs $o(1)$ in the lower bound, as in that proof. In detail, for unit
vectors the retained row means have squares $O(1/p)$, and only $O(T/p)$
of a row's placements were removed. On removed placements each surviving
label contributes its squared coordinate only $O(T\log p)$ times in
total, each time with weight $O(1/p)$, by the pair bounds. Applying
the full variance upper bound given by deviations from the retained
mean gives total loss $O(T\log p/p)$. This proves the claim for $Q$.

### Corrected weights

Solve the load-correction equation on the subspace of separate zero
sums. The right side lies there since both role totals already agree
with their targets. The solution has norm $O(T\log p/\sqrt p)$.
Write $Q=\operatorname{diag}(\ell)+E$, where $E$ has bounded absolute
row sums and entries $O(\log p/p)$. Indeed the off-diagonal
co-occurrences have this entry bound by the pair counts, and the
matrix subtracted for the means is a sum of $M$ outer products
of vectors with entries $O(1/p)$ and sum 3. Cauchy–Schwarz now gives
$\|E(f,g)\|_\infty=O(T\log^{3/2}p/p)=o(1)$. The diagonal part of
the equation implies that all coordinates of the solution are $o(1)$.
We obtain exact target loads with weights $(1+o(1))/(2p)$.

## 6. Random greedy with two rates of depletion

Choose available placements with probabilities proportional to their
weights, deleting the four vertices each time. After $j$ steps put
$$
  z=1-j/M,\qquad w=1-j/B,\qquad
  D=z^2w,\qquad D'=\theta z^3.
$$
Up to step $M-r$, with high probability the weighted degrees of all
surviving requests and roots are $(1+o(1))D$ and those of surviving
anchors are $(1+o(1))D'$, uniformly.

We spell out the changes to
[§4 of the prime counting proof](portfolio.md).
Let $E_j$ be the largest absolute degree error in either type, with
analysis stopped at the first $E_j>z^3/8$. Before stopping, the total
available weight $W$ differs from $W_0=Mz^3w$ by at most $MzE_j$,
by summing over requests. In particular $W\ge Mz^3/4$ for large $p$,
as $w\ge 1-\theta>.4$. The maximum weighted codegree
$\lambda=O(\log p/p)$ controls all overlaps.

Record degree increments as before, counting zero at the step deleting
the vertex and thereafter. Their magnitudes are at most $4\lambda$.
At a surviving vertex with actual degree $d$ and target $d_0$, the
conditional expected recorded loss is
$$
                \frac dW(H+\xi),\qquad
                |\xi|\le 3E_j+6\lambda,
$$
where $H=2D+D'$ for a request or root, and $H=3D$ for an anchor.
Indeed the other three vertices of any incident edge have this
target degree sum, and the three mutual overlaps and three overlaps
with the given vertex cost at most six codegrees.

The quantities $d_0 H/W_0$ are respectively
$(2zw+\theta z^2)/M$ and $3\theta z^2/M$. They are the target
decreases up to $O(1/M^2)$ per step. The total error in the expected
decrease is bounded by
$$
           \frac{100(E_j+\lambda)}{Mz}+O(1/M^2).
$$
For instance $H\le3z^2$, $d\le 2z^2$, and $|W-W_0|/W\le4E_j/z^2$.
The separate errors from the $\xi$ term, replacing $d$ by $d_0$
and replacing $W$ by $W_0$ fit the displayed bound.

Azuma–Hoeffding and a union bound give simultaneous martingale errors
at most $p^{-1/3}$ with high probability. Exactly as in that proof
the cumulative drift estimate then gives
$$
                  E_j\le 2p^{-1/3}z^{-100}=o(z^3)
$$
since $z\ge r/M\ge p^{-1/1000}$. Thus there is no early stopping.
In particular $W=(1+o(1))Mz^3 w$ uniformly.

## 7. Counting and conditioning

Each good ordered history has probability at most
$$
        \prod_{j=0}^{M-r-1}
        \frac{1+o(1)}{2pM(1-j/M)^3(1-j/B)} .
$$
After dividing the resulting count by $(M-r)!$ to forget the order,
as in the prime case, we get at least
$$
          (2p)^{M-r}\exp\big(-2M-B F(\theta)-o(p)\big)
$$
partial placements. Here $F(t)=t+(1-t)\log(1-t)$ as in §7 of
[the prime proof](portfolio.md). The extra product over $1-j/B$
is at least $(B)_M/B^M=\exp(-B F(\theta)+o(p))$ by Stirling's
estimate, with $(B)_M$ a falling factorial.
Complete as in §§3–4, losing at most $\binom Mr=\exp(o(p))$
in multiplicity.

Fixing the $o(p/\log p)$ reserved and initial rotations costs only
$\exp(-o(p))$ in probability. For most choices of the remaining rotation
permutation, divide the count by $(2p)^m$ to allow all choices of
directions and origins. Thus the probability of success in this fixed
choice of root positions, including distinct anchors, is at least
$$
                   \exp\big(-p-p F(1/2)-o(p)\big).
$$
But distinct anchors alone have probability
$(p-2)_{m-1}/p^{m-1}=\exp(-p F(1/2)+o(p))$. Indeed the special anchors
are distinct and all the ordinary ones are independent uniform old
labels. After conditioning the success probability is therefore at
least $\exp(-p-o(p))$.

To add across choices of root positions we use the
[cycle argument](portfolio.md) from §5 of the prime proof. In a
successful placement draw arrows to the alternate root images on
paths whose choices were free, omitting positions with no alternative.
They are all on the old cycles since the first two short-path positions
were excluded in free rows. An alternate label cannot equal either
actual label of the same row, since roots are interior and those parts
of the paths are disjoint. Each proposed arrow head paired with
either actual label in that row therefore has a prescribed nonzero
distance among the five positions of §2. The pair-count argument of
§5 applies simultaneously for all four choices of roles. Each given
pair of labels occurs in $O(\log p)$ possible placements in these
roles with high probability over the rotations.

In the greedy history at most $O(p\log^2 p)$ placements can create
a directed cycle of length at most $\lceil\log p\rceil$ at any step,
by following old arrows from a proposed head to a proposed new tail.
The chance per step is $O(\log^2 p/(p z^3))$, since $w>.4$.
Thus with high probability the number of short cycles is $o(p)$,
and disjoint longer cycles number $o(p)$ as well. Completion adds
only $o(p)$ arrows. Retaining just these histories preserves the
count to the stated precision. Each sample point of rotations,
directions and origins then accounts for only $\exp(o(p))$
successful choices of root positions, by the cycle bound. In
particular $\infty$ stays the singleton throughout.

Consequently the conditioned sampling law on layouts has success
probability at least $(2/e)^n\exp(-o(n))$ for each profile satisfying
§2, uniformly. Sampling independently and using the union bound as
in [§6 of the prime proof](portfolio.md) completes the proof.

## Checks

Run `python3 -IB even_portfolio.py` alongside
[odd_portfolio.py](odd_portfolio.py).
The [checker](even_portfolio.py) verifies all 6,840 choices of rotations,
origins and signs having distinct anchors at orders 6 and 8, including
the exact edge partitions. It checks the local root rules for 19,822
paired profiles through order 48. It constructs 48 examples of the
two-chain switch, verifying the assigned rotations, disjoint labels,
anchors and root offsets in both modes. Finally, for $p=101$, $l=25$
and $A_l=11,B_l=24$, it checks all four position choices in (9).
Each summed full-row variance matrix has rank 198 on the subspace of
separate zero sums, certified by modular elimination. These are checks
on the construction and calculations. The estimates in the proof are
asymptotic.
