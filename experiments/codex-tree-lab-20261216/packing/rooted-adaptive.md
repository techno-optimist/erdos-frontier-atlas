# The probability of a successful extension inside the window

For the [star extension](rooted-spokes.md) with independent uniform
unlabeled trees above the star, [the window theorem](rooted-window.md)
locates the transition to bounded additive error. Here is a
probability formula valid **inside** that window. It handles a
choice of all blocks after seeing the trees.

The formula uses two short lists. One records attachment sizes in
consecutive rows near the beginning. The second records unusually
large attachment sizes among the later rows. For the latter list
only order and parity of the row indices matter. A pair can pass
over a row, so both pieces of information affect which sizes one
can exploit together.

Throughout, success means passing the set-size criterion of the
star extension. Failure does not preclude a packing.

Set
$$
 a=\log_{1/\rho}n,\quad A=\lfloor a\rfloor,\quad
 B=\lfloor\log_{1/\rho}a\rfloor,\quad T=A+B,\quad
 k=2A+B+\nu
$$
with fixed integer $\nu$. Use $\rho,\tau,\Psi$ as in the
[distribution formulas](rooted-law.md). The star has order $n-k$.
Let $p_{n,k}$ be the probability of success for some partition.

**Theorem.** For every positive integer $R$, define the probability
$\pi_R(n,\nu)$ by the experiment below, using $n$ large enough at
fixed $R$. Then
$$
     \lim_{R\to\infty}\limsup_{n\to\infty}
                    |p_{n,k}-\pi_R(n,\nu)|=0.                          \tag{1}
$$
At fixed $R$ the numbers of rows used in this experiment have
uniformly bounded expectations as $n\to\infty$. The ingredients
retain dependence on the fractional logarithms and on integer
rounding effects through $\Psi$. Equation (1) does not assume a
single limiting probability.

## 1. The experiment

A row has two cost vectors, one if used to start a single block,
one if used to start a pair. Each cost vector has positions
$-R\le r\le R$. A tiling by singles and pairs pays just the costs
at the starts of its blocks.

### Consecutive rows

Start at index $j=-2R$. For each row $-2R\le j\le 2R$
independently draw an integer $L_j$ with
$$
       \Pr(L_j\le x)=
           \exp(-n\rho^{A+x+3}\Psi(A+x+1)/\tau)
                              \qquad(-3R-1\le x\le3R-1).              \tag{2}
$$
Only this range of comparisons is used, so all lower values can
be set to the lower endpoint and all higher ones to $3R$.
These probabilities increase with $x$ by the positive sum in
(4) of [the distribution formulas](rooted-law.md).
The costs at $r$ are
$$
                    1,\qquad 2\mathbf1_{L_j+j+1\le r}.
$$
Allow the tiling to start at $j_0=-2R$ or $-2R+1$,
with initial cost $j_0$ in every coordinate.

### Exceptional rows

Write
$$
 \begin{aligned}
     \lambda_d(r)&=
       a n \rho^{T+r+1+d}\Psi(T+r+1)/\tau\qquad(d=1,2),\\
     \lambda_*(r)&=a n\rho^{T+r+5}/\tau .
 \end{aligned}                                                        \tag{3}
$$
Generate two lists independently of the consecutive rows and of
each other. The entries have a type and a level.
Use the following table of **tail means** $f(r)$, the expected
number of entries with level strictly above $r$.

| List | Type | Tail mean |
|---|---|---|
| Middle | 1 | $\lambda_1(r)$ |
| Late | 1 | $\lambda_1(r)-\lambda_*(r)$ |
| Late | 2 | $\lambda_2(r)-\lambda_*(r)$ |
| Late | Both | $\lambda_*(r)$ |

For each type in its list, use independent Poisson counts with
means $f(r)-f(r+1)$ at level $r+1$ for $-R\le r<R$, and
$f(R)$ at level $R+1$. All counts are mutually independent.
These means are nonnegative, since in (3) the subtracted term uses
only part of the constant 1 in $\Psi$ and the remaining terms
in $\rho^h\Psi(h)$ are nonincreasing in $h$.

Order each list uniformly at random, then concatenate middle
before late. For an entry of level $l$, take
$e=\mathbf1_{l>r}$ in coordinate $r$. Its costs are
$$
 \begin{array}{c|cc}
    &\text{single}&\text{pair}\\ \hline
   1&1-2e&0\\
   2&1&-2e\\
   \text{Both}&1-2e&-2e.
 \end{array}
$$
Give each entry an independent fair parity for its index $j$.

### Joining and testing

After the consecutive rows, insert each exceptional entry in its
given order, adding two or three ordinary rows **before** it so that
its index has its assigned parity. The ordinary costs are $1,0$.
End with two or three ordinary rows so that the index just after
the list has parity $\nu\bmod2$. Use this rule also when there
are no exceptional entries.

Test if there is a tiling, starting in one of the two allowed ways,
that ends exactly at this boundary and has total cost including
the initial cost at most $2r-\nu$ in every coordinate $r$.
The probability of passing is $\pi_R(n,\nu)$.
For fixed $R$, all Poisson means are $O_R(1)$ by the boundedness
of $\Psi$ and $an\rho^T$, giving the size assertion.

## 2. Why a bounded range of tests suffices

Write $P_{i,d}$ for the best size $H_d$ at order $n-i$, where
$0\le i<k$. Use both $d=1,2$.
For a block of length $d$ starting at $i$, charge cost $2f(t)-d$
at the integer threshold $t=T+r$, with $f$ from
[the set-size test](rooted-spokes.md).
This gives the following costs.

* A single costs $+1$ if $P_{i,1}\le t$ and $-1$ otherwise.
* A pair costs $+2$ if $P_{i,2}+i+1\le t$, and $-2$ if both
  $P_{i,2}>t$ and $i+1>t$. It costs zero otherwise.

Write $C_r$ for the sum of costs. The test is exactly
$$
                     C_r\le 2t-k=B+2r-\nu                             \tag{4}
$$
for all $0\le t<k$, along with legality of the deletions.
We use the tail estimates from [§1 of the window proof](rooted-window.md).
In particular all deletions are legal with high probability and all
$P_{i,d}>A-B$ with high probability, by the lower-tail bound and a
union bound over $O(a)$ rows. Below this threshold (4) is automatic
since the omitted-label sets alone pass.

The following assertions hold with probability tending to one in
the successive limits $n\to\infty$, $R\to\infty$. They hold
simultaneously for **every** tiling passing (4) at $r=0$.

### Few singles in the later rows

For any desired error probability choose a sufficiently large fixed
$u>0$. At $r=0$, except with probability $O(\rho^u)+o(1)$, all
blocks starting at $i<B-u$ cost their full lengths. Indeed failure
for a pair needs $P_{i,2}>T-i-1$, and the upper tail bounds sum
geometrically. The same estimate works for singles. Also, the number
of rows with either $P_{i,d}>T$ has bounded expectation since
$a\rho^B=O(1)$. Thus any tiling passing at $r=0$ has at most $K$
single blocks starting at $i\ge B$, up to an arbitrarily small
error probability with suitable fixed $K$. More explicitly the
prefix contributes at least $B-u$, each later single contributes one
except for losses of at most two, and the total losses from both
types of blocks are at most twice the number of exceptional rows
just counted. Use (4) and Markov's inequality.

### Thresholds above the range

With probability tending to one, for $r>R$ no pair starting at
$i\ge B+\lfloor3r/2\rfloor$ costs $+2$.
Indeed such a pair needs $P_{i,2}\le A-\lfloor r/2\rfloor-1$
or less as $i$ increases. The double-exponential lower tails in the
distance below $a$ sum to $o(1)$ in the successive limits, and
the polynomial errors total $O(a^2 n^{-\delta})=o(1)$.
Consequently
$$
                C_r\le B+\lfloor3r/2\rfloor+1+K.
$$
The extra one allows a pair straddling the cut. This suffices in
(4) for all large $R$.

### Thresholds below the range

For $r=-z<-R$ we need only $z\le 2B$, by the preliminary observation.
With probability tending to one, no pair starting at $i\ge B$ costs
$+2$ in this range, by the same summation as above.
We show that every tiling with at most $K$ singles starting there
has at least $z+K+|\nu|+1$ pairs of cost $-2$. This is sufficient
since the other blocks can contribute at most $B+1+K$ in total.

Choose $K+1$ disjoint intervals of consecutive row indices inside
$[3a/2,7a/4]$, each of length at least $c_K a$ for some $c_K>0$.
In a given tiling one such interval has no single. All its interior
rows of one parity therefore start pairs. For each interval and
**each** parity, count interior rows with $P_{i,2}>T-z$.
Their $i+1$ are automatically larger than $T-z$ too.
By independence across rows and (2) of the window proof the
expected count is at least
$$
                         c'_K\min(a,\rho^{-z}).
$$
Throughout $R<z\le2B$ this exceeds twice the required number for
large $R,n$. The lower tail bound for sums of independent indicators,
summed over intervals, parities and $z$, gives the simultaneous
assertion. Indeed the errors are bounded by a constant depending
on $K$ times $\sum_{R<z\le 2B}\exp(-c''_K\min(a,\rho^{-z}))$,
which vanishes in the successive limits.

Taking the initial error probability in the choice of $K$
arbitrarily small proves that testing $|r|\le R$ suffices
up to a vanishing error.

## 3. The costs in the remaining range

Take $|r|\le R$ and write $j=i-B$. We may make the following changes
at probability cost tending to zero in the successive limits.

* For every start with $j<-2R$ use the full length as cost. Indeed
  the upper tail at $t=T-R$ suffices, as in the early prefix of §2.
* At starts with $-2R\le j\le 2R$ use the consecutive-row costs
  of §1 with $L_j=P_{i,2}-A$. A single always costs $+1$ up to
  vanishing error at fixed $R$. A pair cannot cost $-2$ since
  $i+1\le T-R$ here, and comparing $P_{i,2}+i+1$ with $T+r$
  gives exactly the rule for $+2$. The joint law of the needed
  comparisons differs by $o(1)$ at fixed $R$ from (2), by the
  [single-length law](rooted-deletions.md) and independence.
* For all later starts no pair has cost $+2$. This follows using
  the lower tail at $t=T+R$ and summing over $j>2R$, since that
  cost requires $P_{i,2}\le A+R-j-1$.

At the beginning of the consecutive rows, one can either start
a block or have a previous pair cover the first row. Both are
possible because singles can tile any remaining prefix. The prefix
thus contributes $B+j_0$, including any such crossing pair. Subtract
$B$ from both sides of (4) to obtain the initial cost and the test
in §1.

### Exceptional costs

In the remaining part $j>2R$ take as middle rows $i<T-R$,
and late rows $i\ge T+R$. The intervening $2R$ rows have ordinary
costs up to $o(1)$ at fixed $R$, since neither attachment size
exceeds $T-R$ there with high probability. Middle and late parts
each have $a+o(a)$ rows.

In the middle part only $P_{i,1}$ matters. In the late part
$P_{i,2}>T+r$ gives the cost $-2$ for a pair, since $i+1>T+R$.
By (6) of [the joint law](rooted-joint.md), uniformly in the rows,
$$
 \begin{split}
        a\Pr(P_{i,d}>T+r)&=\lambda_d(r)+o(1),\\
        a\Pr(P_{i,1}>T+r,\ P_{i,2}>T+s)
              &=\lambda_*(\max(r,s))+o(1)
 \end{split}
$$
for all $|r|,|s|\le R$. If both exceed $T-R$, their levels above
$T$, capped at $R+1$, are equal except with probability $o(1/a)$.
Indeed the joint main term depends only on the larger threshold,
so the probability of exceeding a comparison in just one coordinate
while both exceed $T-R$ is $o(1/a)$.

Thus each possible nonordinary cost vector in each part has probability
equal to its indicated Poisson mean in §1 divided by $a$, up to
$o(1/a)$. Independence allows simultaneous replacement by these
common probabilities in each part. There are only finitely many
types at fixed $R$ and the total error over all rows is $o(1)$.
These counts and locations can now be sampled by independent
Poisson variables of the indicated means, placing the entries
uniformly in their respective parts. For detail, use independent
Poisson counts per row and type of mean equal to the corresponding
row probability, including only nonordinary types. The probability
of two or more entries in a row and the changes in the other row
probabilities are $O_R(1/a^2)$, summable to $o(1)$. Summing over
rows gives the stated means to $o(1)$ and the location rule by
the multinomial formula. A change of $o(1)$ in a Poisson mean costs
$o(1)$ in total variation by addition of an independent count.

At fixed $R$ the total numbers are tight. Thus with high probability
the exceptional rows are mutually separated and separated from the
consecutive rows and end by at least two ordinary rows. Their order
in each part is uniform, and their index parities relative to $B$
are asymptotically independent fair bits even after ordering. For
the latter, partition each part into successive pairs of indices
and possibly one leftover. At bounded counts the chance of touching
the leftover or using the same pair twice tends to zero. Conditional
on distinct pairs, the parity choices are independent and do not
affect the order.

### Why every long ordinary gap can be shortened

Consider any gap of $g\ge2$ ordinary rows. A pair from the preceding
row may cover the first, and a pair starting in the last may cover
the following row. Fix these decisions and remove the consumed
ordinary rows. The minimum cost for the rest, achieved by using
pairs and at most one single, is just the parity of the remaining
length in every coordinate. It is attained simultaneously in all
coordinates and both crossing decisions can coexist even for $g=2$.
At the end no outgoing crossing is allowed.

It follows that only the gap parity matters, determined by the
relative indices $j$ at both ends. The index just past the last
row is $k-B=2A+\nu$. This gives exactly the joining rule of §1.
All approximations have now been justified, proving (1).

## Checks

Run `python3 -IB rooted_adaptive.py`.
[The replay](rooted_adaptive.py) includes the tiling test
`passes(radius, nu, consecutive, entries)`. Supply the
$L_j$ values in order and the exceptional entries as triples
of type, level and relative index parity. Type 3 means both.
The test keeps only undominated cumulative costs at each boundary
since all future costs are additive.

The script checks $68$ gap cases by direct enumeration. It also
compares the compressed test with an independent implementation
of the uncompressed Hall inequalities for $540$ artificial profiles
at radii $1,2,3$. Respectively $122,115,103$ of the 180 profiles
per radius pass. These counts check the deterministic reduction.
They are not estimates of $\pi_R(n,\nu)$.
