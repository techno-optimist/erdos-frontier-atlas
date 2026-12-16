# When forgetting child order changes the answer

Consider Poisson(1) offspring conditioned on tree size $N$. Write $S$
for ordered multiplicity, $M$ for the largest root-preserving orbit
and $M_F$ for the largest free orbit, as in the
[orbit theorem](rooted-orbits.md). All three have the same first-order
growth. Does it matter which we measure on the **same** tree?

**Theorem.** With probability tending to one, $M=M_F$. But along
a sequence of sizes there is a probability **above 2.3%** that
$M-S$ is at least a constant times $\sqrt{\log N}$.
This differs from [uniform plane trees](rooted-plane.md), where
all three agree with high probability.

More precisely, set
$$
              C=(4+\log 24)/3,\qquad y=4^j,\qquad
              N=\lfloor c e^{Cy}\rfloor .
$$
For every fixed $c>0$ as $j\to\infty$ and a sufficiently small
constant $\kappa>0$,
$$
 \Pr(S<y-\kappa\sqrt y,\ M=y)
        \longrightarrow \exp(-c L_S)-\exp(-c L_M),                     \tag{1}
$$
where
$$
       18.467<L_S<18.469,\qquad 19.669<L_M<19.671 .
$$
Use $c=1/19$ for the percentage above.

We derive a more general formula. It evaluates the
[distribution exponents](rooted-law.md) on the scale $e^{-Ch}$,
explaining when a fixed integer threshold near $(\log N)/C$ matters.

## 1. A sum over finite prefixes

Use $X=S$ or $M$ throughout, retaining child order only for $S$.
Let $w(V)$ be the corresponding rooted weight in the first two
rows of [the distribution formulas](rooted-law.md). In particular
$\sum_V w(V)=1$, and $\rho=e^{-1}$.
Write $d(V)$ for the number of children of the root.

For $Q\ge2,\ b\ge0$, define
$$
 \begin{aligned}
 Z_{Q,b}&=\sum_V w(V)^Q
           \begin{cases}
              \binom{d(V)+b}{b}^{1-Q}&X=S,\\
              1&X=M,
           \end{cases}\\
 D_{Q,b}&=\frac{Z_{Q,b}}{\rho^Q(1-Z_{Q,1})}.
 \end{aligned}                                                        \tag{2}
$$
In each sampling law the weights at size $s$ sum to
$\rho^s s^{s-1}/s!$ by the Cayley count.
Since $s^{s-1}/s!\le e^{s-1}$ (use $s!\ge(s/e)^s$ for $s\ge3$),
$$
       1\le \frac{Z_{Q,b}}{\rho^Q}\le\sum_{s\ge1}e^{(1-Q)(s-1)},
       \qquad
       1\le D_{Q,b}\le \frac1{1-4e^{-Q}}\le \exp(9e^{-Q}).
                                                                         \tag{3}
$$
The single vertex gives the lower bound. The upper bound first uses
$w(V)\le\rho^s$ and then $1+e<4$.

For an integer $t\ge1$ let $u(t)$ be the result of removing all
factors of 4. Given $q\ge1$ not divisible by 4, consider the following
finite lists.

* Take a list of integers at least two, of product $v$ with $u(v)=q$.
  If nonempty, its last entry must differ from four.
* The empty list is allowed for $q=1$ and has $v=1$.

Append an infinite sequence of fours to a list, writing
$b_i$ for the entries and $Q_i$ for their successive products, $Q_0=1$.
Use $\delta(b)=b+\log b!-C(b-1)$ from the
[fluctuations proof](rooted-scales.md), with $\delta(4)=0$ and
$\delta(b)\ge\eta b$ otherwise for some $\eta>0$.
Set
$$
 K_X(q)=\sum_{\text{lists}}
       \exp\left(-\sum_{i\ge1} Q_{i-1}\delta(b_i)\right)
           \prod_{i\ge1}D_{Q_i,b_{i+1}} .                               \tag{4}
$$
The product is uniformly bounded by $\exp(9\sum_{j\ge2}e^{-j})<9$.
The exponential factor is at most $e^{-\eta v}$ for a nonempty list.
There are at most $v^2$ ordered factorizations at product $v$, by
induction using $\sum_{i\ge2}i^{-2}<1$. Thus $K_X(q)$ is positive,
bounded and exponentially decreasing in the sense $O(e^{-\eta q/2})$.

Writing $J_{X,h}$ for (1) of [the distribution formulas](rooted-law.md)
in the appropriate model, we claim
$$
          e^{Ch}J_{X,h} =
              e^C\sum_{j\ge0} e^{-Cj} K_X(u(h+j))+o(1).                 \tag{5}
$$
The error on this scale is **additive**. In particular the formula
need not be relatively accurate at an arithmetically unfavorable $h$.

## 2. The counting argument

In the sum for $J_{X,h}$ each rooted shape $U$ has multiplicity
$a=m(U)<h$ and receives a threshold $b_1=\lceil h/a\rceil\ge2$.
Write $t=b_1 a$. The corresponding Poisson probability of at least
$b_1$ copies lies between $e^{-w(U)}w(U)^{b_1}/b_1!$ and
$w(U)^{b_1}/b_1!$. First use the upper mass
$$
                          w(U)^{b_1}/b_1!.                              \tag{6}
$$
The logarithms replacing the probabilities in $J_{X,h}$ have
relative cost $1+o(1)$ uniformly, since the sum tends to zero.

### The upper count at fixed $t$

Choose a largest class of vertices in $U$. Work along its route
from the root. At each step take the child shape through which the
class runs and record the number of its copies. This gives
$b_2,\ldots,b_s$, including ones, with $b_2\cdots b_s=a$ by
the multiplicity recursion. At level $i$ retain a residual rooted
shape $V_i$ by deleting the $b_{i+1}$ copies leading on.
At the last level $V_s$ is the entire shape below the chosen vertex.
Again $Q_i=b_1\cdots b_i$, now with $Q_s=t$.

In the unordered case the local factor at level $i<s$ in (6) is
$$
                   w(V_i)^{Q_i}/(b_{i+1}!)^{Q_i}.
$$
Reinserting the copies gives precisely this factor by the symmetry
of identical branches. In the ordered case put
$B=\binom{d(V_i)+b_{i+1}}{b_{i+1}}$. There are $B$ ways to interleave
the copies with the residual children. The factorial of the new root
degree gives an extra divisor $B^{Q_i}$ in the weight, so the ratio
is $B^{1-Q_i}$ after summing the choices. The same choice must be
made in every repeated copy. The last level contributes $w(V_s)^t$,
and there is the top factor $1/b_1!$.

Ignore now the requirement that the residual have no identical child
and that the class be a largest one. Summing residual choices thus
gives an upper bound with factors $Z_{Q_i,b_{i+1}}$, using $b_{s+1}=0$
at the last level. At each fixed product $Q$ summing over any number
of intervening multiplicities one gives the ratio $Z_{Q,1}$ of
a geometric series. Thus, renumbering to keep only the non-one
factors $b_1,\ldots,b_k$, the upper sum at $t$ is bounded by
$$
 e^{-C(t-1)}
 \sum_{b_1\cdots b_k=t}
       \exp\left(-\sum_{i=1}^k Q_{i-1}\delta(b_i)\right)
       \prod_{i=1}^k D_{Q_i,b_{i+1}},
             \qquad b_{k+1}=0.                                       \tag{7}
$$
Indeed the extracted factors from (2) are
$\rho^{Q_i}/(b_i!)^{Q_{i-1}}$ at the successive non-one levels.
We also dropped the restriction $b_1=\lceil h/a\rceil$ for this
bound. The sum in (7) satisfies the same uniform exponential bound
in $u(t)$ as (4), by cutting after the last non-four factor.

### Why the upper count is asymptotically attained

Fix $j=t-h\ge0$. First take $t=q4^\ell$ with $q$ fixed, $4\nmid q$,
and $\ell\to\infty$. Each factorization in (7) has a unique prefix
from (4), the rest being fours. Conversely, each fixed prefix occurs
for all sufficiently large $\ell$. For that prefix the product in
(7) converges to the product in (4), since by (3) its tail and the
changed terminal factor tend uniformly to 1. The summable bounds
prove convergence of the normalized upper sum to $K_X(q)$.

For the matching lower bound, fix a prefix and unpack the first
finitely many factors $D$ using (2). For each such factor take an
arbitrary finite collection of choices of intervening ones, residual
shapes and interleavings as in the upper count. At all later levels
use no ones and single-vertex residuals, contributing normalized
factor 1. These choices give actual, distinct summands for large
$\ell$. Here are the details.

1. Outside a fixed initial segment the constructed shape uses a
   complete quaternary subtree. At each level in the initial segment
   the continuing child has size tending to infinity. Thus it cannot
   coincide with a child of the fixed residual. Every indicated
   multiplicity and interleaving is valid.
2. The marked class has size $a=t/b_1$. The whole shape $U$ has
   size $(4/3)a+O(1)$ by counting the complete quaternary subtrees
   below the initial segment and the bounded remainder.
   Therefore the marked class is uniquely largest, since its size
   exceeds $|U|/2$. It determines the full route and all residual
   data, including the positions of the continuing children in an
   ordered shape. This proves distinctness for any finite collection
   of the descriptions, padding the initial segments to a common
   length if necessary.
3. Since $j$ is fixed, $a<h$ and $\lceil h/a\rceil=b_1$ eventually.
   Also $w(U)\to0$, so the lower Poisson bound gives (6) to relative
   error $o(1)$.

Increasing the finite truncations approaches (4) by nonnegative
summation. Consequently the sum of Poisson probabilities at $t$,
multiplied by $e^{C(t-1)}$, tends to $K_X(q)$.

When $u(t)$ tends to infinity, both this normalized sum and
$K_X(u(t))$ tend to zero by the uniform bound. These cases suffice
by taking subsequences at each fixed $j$. Summing with the summable
weights $e^{-Cj}$ proves (5).

## 3. Separation on one conditioned tree

For every $q$, $K_S(q)<K_M(q)$. Indeed the unordered weight of a
rooted shape equals the sum of the ordered weights obtained from
it. Taking the $Q$th power after summing can only increase (2).
For $b>0$ even the two-vertex chain gives strictness from its binomial
factor. This gives termwise strictness of the products in (4).

Take $y,N$ as in (1) and $L_X=e^C K_X(1)$. For $t=y+j$ with $j\ge1$
fixed we have $u(t)\to\infty$. Thus (5) at $h=y$ gives
$N J_{X,y}\to c L_X$. In fact the same limit holds at
$h=\lceil y-\kappa\sqrt y\rceil$ for sufficiently small $\kappa$.
To see this, set $m=4^{\lfloor(\log_4 y)/2\rfloor}$.
For $h\le t<y$ we have $u(t)\ge m\ge\sqrt y/2$, since $m$ divides
$y$ and cannot divide $t$ if $\kappa<1/2$.
By (7) the contribution of all these $t$ after multiplication by
$N$ is $O(\sqrt y\,e^{(C\kappa-\eta/4)\sqrt y})=o(1)$ for small
$\kappa$. At $t=y$ the lower count in §2 still works because
$t-h=o(y)$ suffices when the prefix is fixed. The upper count
is unchanged. For $t>y$ use the same summable bound as before.
At $h=y+1$ only these latter terms remain, so $N J_{X,y+1}\to0$.

By [the distribution formulas](rooted-law.md), each $X$ therefore
has vanishing probability in $[y-\kappa\sqrt y,y)$ and above $y$,
and $\Pr(X<y)\to\exp(-c L_X)$. On the same conditioned tree
$S\le M$, so subtracting proves (1).

Finally $M=M_F$ with high probability even off these sequences.
Apply the witness bound in §3 of the distribution proof. For any
$h\to\infty$, if $M_F\ge h$ yet $M<M_F$, a witness for the full
value $M_F$ has its repeated copies containing the distinguished
root, apart from exponentially rare cases. The same $o(1)$ bound
there covers all such witnesses with total copy size at least $h$.
Take $h=\lfloor\sqrt{\log N}\rfloor$, using the leading term to
exclude $M_F<h$.

## 4. Numerical enclosure

[The exact replay](rooted_contrast.py) evaluates the constants
at $q=1$. All non-one factors here are powers of two.
For such $b\ne4$, $\delta(b)>.15 b$. Check $b=2,8$ directly.
At $b\ge8$ the successive increments of $\delta(b)-.15b$ are
$.85+\log(b+1)-C>0$. Hence the tail from prefix products $v\ge256$ in
$K_X(1)$ is at most
$$
          9\sum_{v\ge256}v^2 e^{-.15v}<10^{-10}.
$$
For $v=1,4,16,64$ the script enumerates all prefixes. It evaluates
the factors (2) for $Q\le32$ by listing trees through size 11.
For $Z_{Q,b}/\rho^Q$ the discarded tail is at most
$e^{11(1-Q)}/(1-e^{1-Q})$ by (3). The product for $Q>32$ lies
between 1 and $1+10^{-12}$, again by (3).

Run `python3 -IB rooted_contrast.py` with [rooted.py](rooted.py),
[rooted_orbits.py](rooted_orbits.py), [rooted_scales.py](rooted_scales.py)
and [rooted_plane.py](rooted_plane.py) alongside. The script encloses
$e$ by the factorial series, and $e^C$ by cubing rational endpoints
and comparing to $24e^4$. It uses rational arithmetic with outward
rounding. An alternating Taylor estimate for the exponentials in (1)
certifies the lower probability bound.
