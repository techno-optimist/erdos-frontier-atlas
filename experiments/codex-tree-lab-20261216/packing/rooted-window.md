# How far can the star extension reach?

The [star extension](rooted-spokes.md) uses a star at order $n-k$.
It shortens one tree per block of one or two rows above the star.
Its set-size test guarantees an extension from **every** packing of
the reduced list. For independent uniform unlabeled trees above
the star, the first-order threshold is logarithmic. Here we locate
the transition to bounded additive error. We allow the partition
into blocks to depend on **all** the trees.

Let $\rho\approx0.33832$ be the radius for rooted unlabeled trees.
Put
$$
          a=\log_{1/\rho} n,\qquad b=\log_{1/\rho} a,\qquad k_*=2a+b.
$$
The extra $b$ is important. Requiring a common lower bound on every
attachment orbit would miss the gain from a few very large orbits.

**Theorem.** For $k=O(\log n)$ draw the $k$ larger trees independently,
uniformly among unrooted unlabeled trees of their respective orders.
Let $p_{n,k}$ be the probability that some block partition and legal
pendant deletions pass [the set-size test (1)](rooted-spokes.md).

* If $k-k_*\to-\infty$ then $p_{n,k}\to1$.
* If $k-k_*\to+\infty$ then $p_{n,k}\to0$.
* For any fixed $C>0$, on $|k-k_*|\le C$ the probabilities stay
  bounded away from both 0 and 1.

The lower bounds hold even with pairs first and a possible single
block last. The theorem is about this sufficient criterion for
extending a packing. It makes no assumption that the smaller list
packs, and gives no obstruction to unrestricted packing.

## 1. Orbit tails

Index the larger orders by $i=0,\ldots,k-1$, with order $n-i$.
Let $P_{i,d}$ be the greatest attachment orbit size after deleting
a pendant path of length $d$, or zero if impossible. Use $d=1,2$.
Within any chosen block it suffices to consider the greatest size
because the test is monotone.

The following estimates use positive constants $c,C_1,\delta$,
which may change between bounds. They hold uniformly in the indicated
rows and lengths. For $u\ge0$ we have
$$
 \begin{split}
   \Pr(P_{i,d}>a+u)&\le C_1\rho^u+O(n^{-\delta}),\\
   \Pr(P_{i,d}\le a-u)&\le \exp(-c\rho^{-u})+O(n^{-\delta}).
 \end{split}                                                         \tag{1}
$$
For any fixed $C_2>0$ and all sufficiently large $n$ we also have
$$
 \begin{split}
  \Pr(P_{i,d}>t)&\ge c\min(1,\rho^{t-a}) && (t\le a+b+C_2),\\
  \Pr(P_{i,d}\le t)&\ge c && (t\ge a-C_2).
 \end{split}                                                         \tag{2}
$$

Here are details justifying the precision in these consequences of
[the pruning distribution](rooted-deletions.md). Its exponent uses
$K_h\asymp\rho^{h+d}$, since the factor $\Psi$ is bounded above and
below by positive constants. The rooted coefficient ratio has the
form
$$
 (1+O(\gamma^h)+O(1/n))
            \exp(-(n-i)\log(\rho_h/\rho)),\qquad
           \log(\rho_h/\rho)\asymp \rho^h
$$
for some $\gamma<1$, in the notation of
[§2 of the distribution formulas](rooted-law.md). Indeed
$D_h=Y_G\exp(-Y_G)$ and $D=Y\exp(-Y)$ have identical coefficients
through degree $h-1$ since a bad shape needs at least $h$ vertices.
The uniform analytic bound on a disk beyond $\rho$ therefore gives
$O(\gamma^h)$ convergence, also for derivatives on a slightly smaller
disk still containing $\rho$ in its interior, by Cauchy's formula.
This controls the change in the square-root coefficient.

The passage to free sampling adds $O(\gamma^h+n^{-1/2})$, allowing
a larger $\gamma<1$. Indeed the disagreement sum over repeated
branches with $j|U|\ge h$ in that proof has exponentially small
tail, since $w(U)^j\le w(U)\rho^{j|U|/2}$ for $j\ge2$.
The vertex-orbit bias is $O(n^{-1/2})$ by Cauchy–Schwarz. In its
second-moment argument the coefficient estimates for the rooted,
unrooted and ordered-pair series each have relative error $O(1/n)$
by retaining the next term of the convergent square-root expansion.
Thus the normalized second moment is at most $1+O(1/n)$.

For $h\ge a/2$ these errors are $O(n^{-\delta})$ for fixed
$\delta>0$. Taking $h=\lfloor t\rfloor+1$ gives (1) and (2)
in that range, since $\rho^b=1/a$ is much larger than any of
the errors. Smaller thresholds follow by monotonicity at $a/2$,
absorbing an exponentially small term in the error.

## 2. Why every partition fails above the window

For a block starting at $i$, the available sizes are $P_{i,1}$
for a single, and $P_{i,2},i+1$ for a pair. At integer $t$ let
$f(t)$ be the number of these sets we can fit together in $t$
labels, maximizing separately within each block. The test requires
$\sum f(t)\le t$ for $0\le t<k$.

Fix a large constant $u$ and take
$t=\lceil a+b+u\rceil$, $l=\lfloor b\rfloor$.
By (1) with probability at least $1-O(\rho^u)-o(1)$ we have
$$
           P_{i,d}\le t\quad\text{for all }i,d,\qquad
           P_{i,2}\le t-i-1\quad (0\le i<l).                         \tag{3}
$$
Indeed the first error is $O(k\rho^{b+u})=O(\rho^u)$ up to vanishing
terms, and the second uses a geometric sum.

Assume a legal partition. Under (3), every block starting among
the first $l$ rows contributes its full length to $\sum f(t)$.
All others contribute at least half their length. Thus the sum
is at least $(k+l)/2$, exceeding $t$ if $k\ge 2a+b+2u+5$.
Let $u$ tend to infinity after $n$ for the upper transition.

For $|k-k_*|\le C$, instead take $t=\lfloor a+b-C-3\rfloor$.
Again $(k+l)/2>t$. The probability of (3) is now bounded below
by a positive constant depending only on $C$. Indeed the sum of
failure probabilities over rows is bounded by (1), while each row
has probability bounded away from zero of meeting its conditions.
For the early rows use (2) for the stronger condition on $P_{i,2}$
and subtract the $O(1/a)$ failure probability for $P_{i,1}$. No
independence **within** a row is needed. Independence across rows
now suffices, using $\prod(1-q_i)\ge\exp(-\sum q_i/\eta)$ whenever
$1-q_i\ge\eta>0$. This proves the asserted lower bound on failure.

## 3. Passing the test with pairs first

For $k<3a/2$, the common bound $\lceil k/2\rceil$ on the attachment
orbits holds with high probability by (1). Assume $k\ge3a/2$.
Use $m=\lfloor k/2\rfloor$ pairs first, then a possible single,
for $h=\lceil k/2\rceil$ blocks. Write $P_j=P_{2j-2,2}$ for
$j=1,\ldots,m$. The omitted-label set in pair $j$ has size $2j-1$.
For integer $t$ define
$$
 L_t=\#\{j:P_j+2j-1\le t\},\qquad
 R_t=\#\{j:2j-1>t,\ P_j>t\}.
$$
These are the pairs contributing two and zero, respectively.
The test follows if
$$
                      h+L_t-R_t\le t                                  \tag{4}
$$
at all relevant thresholds. We can skip all $t<t_0=\lfloor a-b\rfloor$.
With high probability every chosen attachment set is larger than
$t_0$ by (1), so all deletions are legal and only omitted-label sets
can fit there. Their sizes are $1,3,\ldots,2m-1$.

Suppose $k\le 2a+b-2u-3$ for a large fixed $u$.
Set $T=\lceil a+b-u\rceil$, so $T\ge h$ and $2h-T\le a-u$.
For each $t_0\le t<k$ put $z=\max(0,T-t)$. We show simultaneously
$$
                       L_t\le t-h+2z,\qquad R_t\ge 2z.                \tag{5}
$$

If the first inequality fails, one of the counted indices satisfies
$j=t-h+2z+1+r$ for some integer $r\ge0$. This requires
$$
            P_j\le 2h-t-4z-1-2r\le a-u-|T-t|-1-2r.
$$
Summing the second tail in (1) over $t$ and $r$ gives an error tending
to zero as $u$ grows, since the nonpolynomial terms decay doubly
exponentially in $u+|T-t|+2r$ and only $O(a^2)$ terms are needed.

For the second inequality take $1\le z\le T-t_0=O(b)$.
There are at least $a/6$ eligible indices with $2j-1>t$ for large
$n$. The count $R_t$ is a sum of independent indicators. By (2) its
mean is at least
$$
                    c\min(a,\rho^{-u-z}).
$$
For large $u$ this is at least $4z$ throughout the range. A binomial
lower tail bound for independent indicators gives failure probability
at most $\exp(-c'\min(a,\rho^{-u-z}))$. The sum of these bounds tends
to zero as $n$ and then $u$ grow. This proves (4) and thus the lower
transition.

## 4. Positive probability of success throughout the window

Let $|k-k_*|\le C$ and instead set $T=\lceil a+b+C+3\rceil$.
Use the same sufficient conditions. Every event we impose is
increasing in the independent attachment sizes of the chosen blocks.
Thus any finite intersection of the events has probability at least
the product of their probabilities. This elementary form of positive
association follows in one variable by averaging
$(f(x)-f(y))(g(x)-g(y))\ge0$ over two independent copies, then by
conditioning and induction on the number of variables.

The $L_t$ conditions have a common sufficient event of positive
probability. Exclude every violation for an individual $j$ as
above. The same calculation applies with $u=0$ in the bound on
$P_j$. Thus the sum of individual failure probabilities is bounded.
For each $j$ the strongest requested bound is of the form
$P_j>t'$ with $t'\le a$. Its probability is bounded below by
(2). Multiply over $j$ as in §2.

For $R_t$ the mean is at least $c_C\min(a,\rho^{-z})$.
For $z$ larger than some fixed $z_0=z_0(C)$ the same tail argument
gives all required inequalities with probability at least $1/2$.
For $1\le z\le z_0$ it suffices to have $R_{T-1}\ge2z_0$ by
monotonicity. This probability is bounded away from zero since
$R_{T-1}$ dominates a binomial count with $\lfloor a/6\rfloor$
trials of probability $c_C/a$, with a positive limiting probability
even of exactly $2z_0$ successes.

Apply positive association to these groups of sufficient events
and to the high-probability event at $t_0$. This proves the final
claim.

## Checks

[The integer replay](rooted_window.py) tests the deterministic
implications in §§2–4. It also computes exact success fractions
for small finite samples of unlabeled trees by direct deletion
and tries all consecutive block partitions. These small cases
illustrate the reduction and are separate from the limiting proof.

Run `python3 -IB rooted_window.py` beside [rooted.py](rooted.py),
[rooted_orbits.py](rooted_orbits.py) and [rooted_spokes.py](rooted_spokes.py).
It checks $30,992$ upper-bound cases and $65,915$ pairs-first
attachment-size lists, of which $5,613$ are certified by the
sufficient inequalities. The exact tree counts below use independent
uniform unrooted unlabeled samples.

| $n$ | $k$ | Passing with pairs first | Passing with some partition | Total lists above star |
|---:|---:|---:|---:|---:|
| 8 | 2 | 187 | 233 | 253 |
| 8 | 3 | 484 | 1,163 | 1,518 |
| 9 | 4 | 9,522 | 35,961 | 71,346 |
| 9 | 5 | 3,864 | 62,790 | 214,038 |
| 10 | 2 | 3,995 | 4,693 | 4,982 |
| 10 | 3 | 40,138 | 89,489 | 114,586 |
| 10 | 4 | 246,609 | 676,819 | 1,260,446 |
