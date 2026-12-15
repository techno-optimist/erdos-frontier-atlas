# How large are the sets of phases with given decay exponents?

Fix $p>2$. For the [factorial series](phase_rate.md), let $E$ be the
set of irrational phases in $(0,1)$ whose largest holes are finite
and whose two exponents are specified as in [the spectrum](spectrum.md).
In this note we use the following parameters for that pair,
$$
 \lambda=p-1,\quad u=\mu-1,\quad s=\lambda-u,\qquad
 h=\frac{p\tau}{\beta-\tau},\qquad \beta=1-1/p .
$$
The slow exponent is $\sigma=1/\mu-1/p$ and $\tau$ is the fast one.
Thus $1\le u\le\lambda$ and $s\le h\le\lambda-1$. Define
$$
 C=\begin{cases}
 \displaystyle\frac{s(u-1)}{hu-s},
     & 1<u<\lambda,\quad h<\lambda-1,\\
 0,&\text{otherwise}.
 \end{cases}
$$
**Proposed dimension formulas.**
$$
          \boxed{\displaystyle
          \dim_H E=\frac{2-C}{1+u},\qquad
          \dim_P E=\frac{2-C}{2}.}                              \tag{1}
$$
Both stay the same if one additionally requires $\rho_n\to0$.
Here $H$ denotes Hausdorff dimension and $P$ packing dimension.

For $p=4,\mu=3$ the sizes change as follows.

| Fast power | $h$ | $C$ | Hausdorff | Packing |
|---|---:|---:|---:|---:|
| $3/20$ | 1 | 1 | $1/3$ | $1/2$ |
| $9/44$ | $3/2$ | $1/2$ | $1/2$ | $3/4$ |
| Approaching $1/4$ from below | $2^-$ | $1/3$ in the limit | $5/9$ | $5/6$ |
| $1/4$ | 2 | 0 | $2/3$ | 1 |

The discontinuity at the last row comes from the difference between
forcing a large digit after every sufficiently late starting point
within a prescribed range of denominator sizes and allowing arbitrarily
long stretches of bounded digits.

## 1. A formulation using only continued fractions

Let $B_i=\log q_i$ for the convergent denominators in increasing
order. Put $W_i=\lambda B_i-B_{i+1}$. By (2)–(5) of
[the spectrum](spectrum.md), $E$ is precisely the set with
$$
 \inf_i W_i>-\infty,\qquad
 \limsup_i B_{i+1}/B_i=u,\qquad
 \limsup_i\frac{\inf_{j\ge i} W_j}{B_i}=h.                        \tag{2}
$$
Ratios here and below start with positive denominators.
The extra shrinking condition means $W_i\to\infty$.
The proof of (1) for the arithmetic set (2) is independent of the
analytic estimates for the factorial series.

A cylinder is the set specified by a finite prefix of continued
fraction digits. Its interval has length $1/[q(q+q')]$, where $q$
is the final denominator and $q'$ the preceding one, by the
determinant identity. Appending a word of denominator $Q$ multiplies
$q$ by a factor in $[Q,2Q]$ by the continuant recurrence.
In particular, the number of possible appended words increasing
$\log q$ by at most $v$ is $O(e^{2v})$. Count rational endpoints of
denominator at most $e^v$, allowing both finite expansions. A single
digit has at most $O(e^v)$ choices.

We use the [countable-cover definition of packing dimension](https://research-repository.st-andrews.ac.uk/bitstream/handle/10023/17263/CapacityProjections_Falconer.pdf?sequence=1#page=16),
the infimum over countable covers of the supremum of the upper box
dimensions of their members.

## 2. A necessary total of large digits

Assume $1<u<\lambda$ and $h<\lambda-1$. Choose $U>u$ and $H>h$
sufficiently close that $S=\lambda-U>0$ and $H<\lambda-1$.
For all sufficiently large $i$,
$$
 B_{i+1}\le U B_i,\qquad
 \text{some }j\ge i\text{ satisfies }W_j\le H B_i.
$$
Fix one starting index and prefix beyond which both hold.
Beginning there, select such a $j$, record the step $j\to j+1$,
and restart at $j+1$. The recorded steps have ratios
$v_j=B_{j+1}/B_j\in[\lambda-H,U]$. Hence at most $O(\log B_k)$
of them occur before $k$.

Let $T_k$ be the sum of $B_{j+1}-B_j$ over these steps with $j<k$.
We claim
$$
 T_k\ge C' B_k-O(1),\qquad C'=\frac{S(U-1)}{HU-S}.              \tag{3}
$$
Put $A=(U-1)/(HU-S)$. At each recorded index $j$ we have
$T_j\ge A W_j-O(1)$ with the **same** constant. At the first step
this follows from the fixed initial prefix. To propagate to the next
one, $j'$, use
$$
 A(\lambda-v)+v-1\ge A H v\qquad(\lambda-H\le v\le U).
$$
Indeed equality holds at $U$ and the slope of the difference is
$1-A(1+H)\le0$. Therefore
$T_{j+1}\ge A H B_{j+1}-O(1)\ge A W_{j'}-O(1)$.
For arbitrary $k$ use the first selected $j\ge k$.
Then $T_k=T_j$, and $W_j\ge S B_j\ge S B_k$. This proves (3).

## 3. Upper bounds

Among prefixes with $m\le B_k<m+1$ on this fixed set, the count is
at most
$$
                       \exp((2-C')m+o(m)).                     \tag{4}
$$
Record the integer parts of the two log denominators at every
selected step before $k$. There are $\exp(O((\log m)^2))$ possible
lists. Between steps use the word count in Section 1, and at each
recorded step the single-digit count. Given the integer parts,
rounding costs only $O(1)$ in the logarithm at each step and each
intervening block. Thus the logarithm is bounded above by
$2B_k-T_k+O(\log m)$ for each list, proving (4). One can count all
markings consistent with the bounds, without deciding the marks
from the prefix alone. In the cases with $C=0$ use (4) with $C'=0$
directly from Section 1.

For every $v<u$, infinitely many $k$ have $B_{k+1}>vB_k$.
At those indices a phase lies within $e^{-(1+v)m}$ of the rational
endpoint. Summing the $D$-powers of these covering diameters over
all $m$ converges if $(1+v)D>2-C'$. Taking $v\uparrow u$ proves
the Hausdorff upper bound with $C'$.

For packing, take the last $k$ with $B_k\le t$. Then $m\le t$ and
the phase lies within $e^{-m-t}$ of that rational endpoint.
It takes $O(e^{t-m})$ intervals of length $e^{-2t}$ to cover this
neighborhood. Multiply by (4) and sum over $m\le t$, obtaining
at most $\exp((2-C')t+o(t))$ intervals since $0\le C'\le1$.
This proves the upper box bound $(2-C')/2$ on each fixed piece.
Take a countable union over starting indices and prefixes, then
$U\downarrow u$ and $H\downarrow h$, giving both upper bounds in (1).

## 4. Two types of continuation

We build subsets of (2) with $W_i\to\infty$. Throughout, use a
large fixed integer $K$. At a free step append a word whose
denominator lies in $[K,2K)$. Use canonical expansions, with last
digit at least two. No word in this pool is a prefix of another,
since reaching a later canonical endpoint at least doubles the
denominator. There are $\gg K^2$ such words. For example count
coprime pairs $1\le a<K\le q<2K$. Pairs with common factor are
bounded above by
$$
 \sum_{d=2}^K (K/d)(K/d+1)\le \tfrac34 K^2+O(K\log K).
$$
Keep every other cylinder in interval order. Thus there are still
$\gg K^2$ choices, separated by gaps of length $\gg K^{-2}$ times
the parent length. This follows by using the skipped cylinder, whose
denominator after concatenation is below $4K$ times the parent
denominator. The increment in $B$ is between $\log K$ and $\log(4K)$.
All individual partial quotients within these words are bounded
in terms of $K$.

At a large step, starting with log denominator $B$, prescribe a target
$Y$ for the next log denominator with $Y-B\to\infty$. Take
$M=\lfloor e^{Y-B}\rfloor$ and use every other digit from $M$ to
$2M$. There are $\gg M$ choices, giving the next log denominator
$Y+O(1)$. Their cylinders have lengths and gaps comparable to
$M^{-2}$ times the parent length. These estimates follow directly
from the cylinder lengths and consecutive ordering by digit.
The union is contained in an interval of length $O(1/M)$ times
the parent length.

Give equal conditional mass to all children at each step.
At each node $V$ write $B$ for its log denominator and $T$ for the
sum of the actual increments at all preceding large steps. With a
fixed sufficiently long starting word, we obtain
$$
 -\log m(V)\ \ge\ 2B-T-\eta_K B-o(B),\qquad
                      \eta_K\longrightarrow0,                   \tag{5}
$$
where $m$ is the resulting probability and the $o(B)$ is uniform
in each construction below. Indeed the loss per free step from twice
its increment is bounded by an absolute constant. There are at most
$B/\log K$ such steps. Each large step costs a bounded error from
one times its increment, and there will be only $O(\log B)$ large
steps up to $B$.

## 5. Choosing the scales

Start with $u>1$. Write $B_j^-,B_j^+$ for the log denominators
immediately before and after the $j$-th large step. These depend on
the branch. Between large steps use free steps. A fixed initial
prefix can include the first large step. The following prescriptions
all give $B_j^+/B_j^-\to u$.

* If $s>0$ and $h<\lambda-1$, stop the free steps as soon as
  $B_j^-\ge(h/s)B_{j-1}^+$, and take $Y=uB_j^-$. For $h=s$ this
  means there are no free steps.
* Otherwise stop the free steps upon reaching
  $B_j^-\ge (B_{j-1}^+)^2$. If $s>0$ take $Y=uB_j^-$ as before.
  If $s=0$ take
  $$
   Y=\lambda B_j^- - hB_{j-1}^+ - \sqrt{B_{j-1}^+}.
  $$
  This includes $h=0$.

The overshoot of every stopping threshold is at most $\log(4K)$.
In particular the ratios at large steps eventually exceed a fixed
number greater than one, uniformly. Free digits have
$W_i=(\lambda-1)B_i+O_K(1)$. At the large steps $W$ equals
$s B_j^-+O(1)$ if $s>0$, and
$hB_{j-1}^++\sqrt{B_{j-1}^+}+O(1)$ if $s=0$. These values tend to
infinity and are eventually increasing along the large steps. This
proves the first two requirements of (2).

For the third requirement look at the indices from $B_{j-1}^+$
through $B_j^-$ inclusive. In the first case and in the case $s=0$,
the next large-step value of $W$, divided by $B_{j-1}^+$, tends to
$h$. This bounds the ratios of the tail infima from above throughout
the block, with equality in the limit at its start, since the other
free-step values have lower ratio at least $\lambda-1-o(1)$ relative
to that start. In the remaining case $s>0$, $h=\lambda-1$, all
ratios of $W_i/B_i$ are at most $\lambda-1$, and at the block start
the free digit gives the limit $\lambda-1$ for the tail infimum too,
since the next large-step value divided by $B_{j-1}^+$ goes to
infinity. This proves (2).

At large-step parents the ratios $T/B$ tend uniformly to $C$.
In the first case, writing $P_j=T/B_j^-$ there, the recurrence is
$$
 P_{j+1}=\frac{s}{hu}(P_j+u-1)+o(1),
$$
whose multiplier is below one and whose fixed point is $C$. In the
other cases the squared threshold gives limit zero because the
sum of previous increases is at most $B_{j-1}^+$.

## 6. Estimating the mass of an interval

Fix $D<(2-C)/(1+u)$ positive and take $K$ sufficiently large.
At a large-step parent with interval length $l$ the estimate (5)
gives
$$
                         m(V)\le C_K (l/M)^D,                   \tag{6}
$$
since $-\log(l/M)=(1+u+o(1))B$ there. Every child then has mass at
most $O_K((l/M^2)^D)$, since $D<1$. At free steps the mass factor
is at most a constant times $K^{-2}$, hence no greater than the
length ratio raised to $D$ for large $K$. Thus at every node
$m(V)\le C'_K |V|^D$, taking $|V|$ to be the cylinder length.
The constants need not accumulate across successive large steps,
because (6) follows directly from (5) at every such parent.

For a test interval of length $r$ meeting the limit set in more
than one point, follow the common prefix in the construction up to
the first split into two or more children met by those points.
At a free split its parent length is $O_K(r)$, by the gaps.
At a large split, the gaps imply $r\gg l/M^2$ and at most
$O(r M^2/l)$ children can be met. Hence the mass is at most
$$
 C''_K(l/M)^D\min(1,rM/l)\le C''_K r^D.
$$
Points have zero mass. Summing this estimate over any interval
cover proves the Hausdorff lower bound by letting $D$ increase.

For packing take any $D'<(2-C)/2$ positive and again choose $K$
sufficiently large. At every sufficiently late large-step parent,
(5) gives $m(V)\le |V|^{D'}$. For every point of the limit set
there are consequently arbitrarily small radii $r$ for which
$m(B(x,r))\ll_K r^{D'}$. Indeed take a small constant times the
length of that parent. A ball then misses every other branch at
earlier splits because each sibling gap at those splits is at least
a fixed positive multiple, depending on $K$, of the child length.

To check the countable-cover conclusion directly, pass to dyadic
radii by rounding down. Any set of upper box dimension below $D'$
can be covered at scale $2^{-k}$ by $O(2^{kD''})$ intervals of that
diameter for some $D''<D'$ and all large $k$. Those intervals
containing a point satisfying the small-mass bound at that scale
each have mass $O_K(2^{-kD'})$. Summing over all $k$ from an
arbitrarily late index shows that the set has outer mass zero.
Countably many such sets cannot cover the construction.

Finally if $u=1$, only $h=\lambda-1$ is possible. Use only free
steps. The same interval estimate gives Hausdorff dimension as
close to 1 as desired, and the packing conclusion follows as well.

## Background

When $C=0$ the Hausdorff value is the classical $2/\mu$ for
irrationality exponent $\mu$. For background and a different
joint restriction involving the actual partial quotients see
[Cheng and Feng](https://arxiv.org/abs/2609.25812). Here the
constraint in (2) concerns an infimum over all future denominators.
The counting and measure arguments above are supplied explicitly.
This is a draft for verification, without a priority claim.
