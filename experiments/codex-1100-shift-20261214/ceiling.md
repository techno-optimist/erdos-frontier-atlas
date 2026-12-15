# How far can mixed radices take the lower bound for runs?

The lower bound in [strings.md](strings.md) is optimal up to $o(1/r)$
in the logarithm of its rate within a class allowing multiple digit
systems, overlapping representations, ambiguous carries and extra
atoms. The bound counts **all** runs in these orders.

## 1. The class

Fix $0<\epsilon<1$, an integer $D\ge1$ and $C\ge1$. We allow
$C=r^{o(1)}$ as $r\to\infty$ while keeping $\epsilon,D$ fixed.
Partition $k$ ordinary atoms into digits indexed from low to high,
with $1\le b_j\le(2-\epsilon)r$ atoms at position $j$. In each of
$D$ layers choose arbitrary integer radices $R_{d,j}\ge2$ and write
$$
 P_{d,j}=\prod_{l<j} R_{d,l},\qquad P_d=\prod_j R_{d,j}.
$$
The grouping and order of the digits are the same in all layers.
Choose positive integers $B_1,\ldots,B_D$ with $B_1=1$ and
$B_{d+1}\ge B_d P_d$. An ordinary atom $a$ in digit $j$ has weight
$$
           \sum_{d=1}^D B_d P_{d,j} w_{d,a},
          \qquad w_{d,a}\in\mathbb Z,\quad |w_{d,a}|\le C R_{d,j}.
$$
Adjoin $s=o(k)$ arbitrary extra real weights. Require that the
resulting weights be positive with distinct subset sums.

Write $M$ for the number of runs of $r$ consecutive subsets which
are pairwise disjoint. For this class we have
$$
     \limsup_{k\to\infty}\frac{\log\max(1,M)}k
                     \le\frac{\log r+o(1)}r,                   \tag{1}
$$
where the $o(1)$ tends to zero as $r\to\infty$. As in [strings.md](strings.md),
the limits are in the indicated order. The argument is for integer
orders admitting the displayed description, including their realization
by prime logarithms. It gives no such description for general weights.

In [strings.md](strings.md) take $b=r+1$ at every digit. The three
layers are the binary tie order with radix $2^b$, the base-$b$ digit
with radix $b$ and the group sizes with radix $b+1$. Use indices for
the binary perturbations that enumerate ordinary atoms digit by
digit from low to high, then the special atoms. With $t$ digits the
layer multipliers are $1,2^{bt+r},2^{bt+r}(1+\binom b2 L)$,
where $L=\sum_{j<t}b^j$ and $1+\binom b2 L\ge b^t$.
The $r$ special atoms count as extras. Thus this class attains the
right side of (1) to the stated precision.

## 2. Simultaneous translations

Temporarily ignore $B_d$ and the extras. Define
$$
          V_d(A)=\sum_j P_{d,j}\sum_{a\in A\text{ in digit }j}w_{d,a}.
$$
For arbitrary fixed integer vectors $T_1,\ldots,T_r$ in dimension $D$
let $N$ count integer vectors $X$ such that $X+T_i=V(A_i)$ for
pairwise disjoint subsets $A_i$ of the ordinary atoms. No uniqueness
of representations or constraints on the $T_i$ are needed. We bound
$\log N$ uniformly in the shifts, including when some local weights
have been set to zero.

Combine consecutive digits, stopping each time the accumulated atom
count first reaches $\epsilon r/2$. Every combined digit except a
possible last one has
$$
                  \alpha r\le b\le(2-\alpha)r,\qquad
                  \alpha=\epsilon/2.
$$
In each layer its radix is the product of the constituent radices
in that layer. The new local weight of any atom is its old one
multiplied by the product of the lower constituent radices, so its
absolute value is still bounded by $C$ times the new radix.

Suppose $N>0$. Choose $X$ uniformly and fix one representing tuple
for each $X$. At the current digit let $x$ be the vector of digits
of $X$, taken in each layer modulo the full product of the radices,
even for negative coordinates. Fix a prefix $U$ of lower digits.
At endpoint $i$ the digit of $X+T_i$ in layer $d$ is
$(x_d+t_{i,d})\bmod R_d$ for an integer $t_{i,d}$ fixed by $U$,
where $R_d$ is the current radix. For this calculation use $A_i$
for just the local subset at endpoint $i$. The incoming and
outgoing representation carries satisfy
$$
     \sum_{a\in A_i}w_{d,a}+c_{i,d}
           =((x_d+t_{i,d})\bmod R_d)+R_d c'_{i,d}.             \tag{2}
$$
Start with zero carries. Throughout every path,
$$
                    \sum_i |c_{i,d}|\le6Cr
$$
since $\sum_i |c'_{i,d}|\le C b+(\sum_i |c_{i,d}|)/2+r$ by
disjointness.

For an independent uniform endpoint $I$, the entropy of its vector of
carries $c_I$, conditional on $I$ and the fixed prefix, is at most
$J=D(\log 2+1+\log(1+6C))$. Indeed, record the signs and use
subadditivity with the bound
$$
     H(V)\le g(t)=(1+t)\log(1+t)-t\log t\le 1+\log(1+t)
$$
for a nonnegative integer variable of mean at most $t$, obtained by
comparison with the geometric law of mean $t$. The case $t=0$ is
interpreted by continuity. In this note $H$ denotes entropy in nats.

Write
$$
       \Phi(U)=\frac1r\sum_{i=1}^r H(c_i\mid U),\qquad
       \Phi'=\frac1r\sum_{i=1}^r H(c'_i\mid x,U)
$$
at the fixed prefix, so $\Phi'$ is the conditional expectation of
the potential at the next prefix. Knowing $A_i,c_i,U$ determines
$x,c'_i$ by (2). The entropy chain rule gives
$$
 H(x\mid U)+\Phi'-\Phi(U)
          \le\frac1r\sum_i H(A_i\mid U)
          \le H(n\mid U)+q\log b,                             \tag{3}
$$
where $n=|A_I|$, $q=b/r$ and $\mathbb E(n\mid U)\le q$.
For the last step, a subset of size $n$ has at most $b^n$ choices.

### The empty subset costs a digit

For every feasible $x$, at least $r-b/2\ge\alpha r/2$ of the
subsets $A_i$ have size at most one. At least $\alpha r/4$ of these
also have $\sum_d|c_{i,d}|\le24CD/\alpha$. For each position, small carry and
subset of size at most one, (2) determines $x$. Thus the number of
possible $x$ is at most
$$
 \frac{4}{\alpha}(1+48CD/\alpha)^D(b+1)\le Kr,\qquad
                  K=\frac{12}{\alpha}(1+48CD/\alpha)^D.
$$
This count concerns possible letters, even when a single letter
can have many different next carries.

Let $e=\Pr(n=0\mid U)$. Since $I$ is independent, we can condition
on $I$, the incoming carry $c_I$ and the event $n=0$, at entropy
cost at most $J+\log2$. On that event $x$ is determined. Hence
$$
       H(x\mid U)+\Phi'-\Phi(U)
                  \le (1-e)\log r+2J+\log(2K).                 \tag{4}
$$

Set $\eta=\sqrt{(1+J+\log K)/\log r}=o(1)$. We bound the left
side of (3) for each full combined digit.

* If $q\ge1+\eta$, (4) is at most $q\log r$ for large $r$.
* If $q\le1-\eta$, every path has at least $\eta r$ empty
  positions, at least $\eta r/2$ of those with $\sum_d|c_{i,d}|\le12CD/\eta$.
  Counting as above gives at most $2(1+24CD/\eta)^D/\eta$ possible
  digits. Their log count plus $J$ is $o(\log r)$, below
  $q\log r$ since $q\ge\alpha$.
* For $|q-1|<\eta$ and $e\ge2\eta$, again (4) is at most
  $q\log r$ for large $r$.
* In the remaining case $\mathbb E(|n-1|\mid U)\le q-1+2e\le5\eta$.
  Consequently $H(n\mid U)\le g(5\eta)+5\eta\log2=o(1)$, by first
  recording $|n-1|$ and then its sign when nonzero. In (3) we
  now have $q\log b=q\log r+o(1)$.

Take expectations and sum over the digits. The potentials telescope
with initial value zero and a nonnegative final value. There are
at most $k/(\alpha r)$ full combined digits. The possible last
short one has entropy at most $\log(Kr)$ and costs at most another
$J$ in the potential estimate. Finally the digit string determines
$X$ modulo $P_d$ in every layer. The terminal carries at
the first endpoint, each bounded in absolute value by $6Cr$,
determine the missing quotients using $X+T_1$. Thus
$$
       \log N\le\frac{k}{r}(\log r+o(1))+O_{C,\epsilon,r,D}(1).
                                                                  \tag{5}
$$

## 3. From translations to all runs

Group the runs by their starting index modulo $r$, by the memberships
of the $s$ extra atoms and by the dyadic interval $[h,2h)$ of the
span from first to last. Runs in one group are disjoint as intervals.
The first two grouping costs are at most $r(r+1)^s$. The number of
occupied span intervals is $O((k+s)\log(2+k+s))$. Indeed choose
one span from each occupied interval with even index. Each exceeds
the sum of all previous chosen spans, so $m$ such spans have $2^m$
distinct subset sums. They are signed sums of the $k+s$ weights,
hence $2^m\le(2m+1)^{k+s}$. Repeat with odd indices.

In one group, truncate the layers on the scale $h$. Retain in layer
$d$ precisely the digits $j$ with $B_d P_{d,j}\ge h$. Write
$\widehat V$ for $V$ using only these retained digits. The goal is
to apply (5) to $X=\widehat V(A_1)$, now writing $A_i$ for the
entire ordinary subset in position $i$.

The sum of the absolute contributions from places preceding any
place of value $P=B_dP_{d,j}$ is at most $4CrP$. Indeed at most
$2r$ atoms occur at any place, each contributing at most $C$
times the next place value, and the ordered place values at least
double both within and across layers.

Starting with the highest retained layer and going down, fix the
differences $\widehat V_d(A_i)-\widehat V_d(A_1)$ for all $i$.
To bound the number of choices, let $B_d P_{d,j}=P$ be the first
retained place in this layer. The contribution of that layer's
retained part to the difference of total sums is an integer multiple
of $P$. All higher layers and the contributions of the extras have
already been fixed in the difference. Lower places in both endpoints
together contribute at most $8Cr P$ in absolute value, and the
span is less than $2h\le2P$. Hence there are $O(Cr)$ possibilities
per difference. The total cost of this grouping is bounded solely
in terms of $r,C,D$.

For each resulting list of differences, (5) bounds the number of
vectors $X$. For a fixed $X$, the first endpoint receives a fixed
sum from all retained digits and all extras. If every place was
retained this already determines the first endpoint by distinctness.
Otherwise, fix also its local subset in the very last discarded
place, at cost at most $2^{2r}$. If its place value is $P<h$, the
remaining lower places contribute at most $4CrP$ in absolute value.
Since the first endpoints in the group are spaced by at least $h$,
this allows at most $1+8Cr$ choices. This argument also covers the
case of no retained places.

All costs besides (5) have logarithm $o(k)$ for fixed $r,C,D,\epsilon$,
which proves (1).
