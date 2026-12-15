# Many neighbors below a size limit

For $M(x)=\max_{n\le x}\tau_\perp(n)$ we propose
$$
 \liminf_{x\to\infty}\frac{\log M(x)\,\log\log x}{\log x}>0.16222.     \tag{1}
$$
The lower bound still holds when $n$ is required to be squarefree.
We use different ranges of prime sizes to isolate divisors. Two
larger primes then put pairs of isolated divisors next to one another.

The starting point is [Korsky's 2026 construction as reported in the
problem wiki](https://erdosproblems.ai/wiki/problems/divisors/E1100/claims/2026_07_31_korsky).
That report gives a lower constant $0.03648\ldots$ from random primes
in one interval. It credits the strategy of removing divisors between
close pairs to Ross. We still use random small primes and unique
factorization. Here the isolation test is completed **before** looking
for close pairs. The added primes provide two continuous parameters,
up to negligible rounding. A single range of small primes then gives
$0.07296\ldots$ and several ranges improve the result further.
This concerns the size-restricted maximum, a different question from
the number $g(k)$ with a prescribed number of prime factors.

## 1. A finite optimization criterion

All logarithms are natural. Choose a fixed number $m$ of groups,
real numbers $1<A_1<\cdots<A_m$, coefficients $c_i>0$, proportions
$0<b_i<1/2$ and real trial parameters $z_j$. Suppose that
$$
 E_j=\sum_{i\le j} c_i\bigl(\log(1+\exp(-z_j A_i))+z_j A_i b_i\bigr)
             <1-\frac1{A_j}\qquad(1\le j\le m).                \tag{2}
$$
Define
$$
 g(b)=-2b\log b-(1-2b)\log(1-2b),\quad
 G=\sum_i c_i g(b_i),\qquad W=\sum_i c_i A_i.
$$
For $G>1$ the lower limit in (1) is at least $(G-1)/W$.

To prove this, let $k$ be a large integer and $\delta=e^{-k}$.
The number of ordinary primes in group $i$ is $k_i=\lfloor c_i k\rfloor$.
Choose them uniformly without replacement in
$(k^{A_i},2k^{A_i}]$, independently by group, with positions labelled.
For large $k$ the intervals are disjoint and there are
$k^{A_i+o(1)}$ available primes in group $i$, by the prime number theorem.
Write $N$ for the product of all the ordinary primes.
A prescribed subset has exactly $\lfloor b_i k_i\rfloor$ positions in
group $i$, for every $i$. Denote any subset and its product by the same
letter when the meaning is clear.

## 2. Isolate first

A prescribed subset $D$ is good if no other divisor $F$ of $N$ has
$|\log(F/D)|\le 10\delta$. For **each** prescribed set of positions,
the probability of failure is $o(1)$, uniformly in the positions.

Indeed any close $F$ must obey
$$
         \left|\sum_i A_i(|F_i|-|D_i|)\right|=O(k/\log k),       \tag{3}
$$
where the subscripts denote the sets of positions in each group.
This follows by replacing the log of every ordinary prime by
$A_i\log k$, at cost at most $\log2$ per prime.
Allow the same estimate with any fixed larger implicit constant.

For a fixed pair of distinct position sets, if $t$ positions all
occur in $F\setminus D$ or all occur in $D\setminus F$, expose
all primes except these $t$. Closeness restricts their product to
an interval of log length $20\delta$. If the largest possible
product is $<1/(40\delta)$, this interval contains at most one
possible positive integer product, by the mean value theorem for log.
Unique factorization then determines the entire unordered set of
unexposed primes. Conditional on the exposure these sets remain
uniform in their respective groups.

Put $t_j=\lfloor k/(A_j\log k+\log 2+1)\rfloor$. Then
$(2k^{A_j})^{t_j}<1/(40\delta)$ for $k$ large. If there is a group
with at least $t_j$ positions of either difference in that group,
take the largest such $j$. Use $t_j$ of those positions for the last
exposure. If $P_j$ is the size of its prime pool, the conditional
probability is at most
$$
 \binom{P_j-k_j+t_j}{t_j}^{-1}
   \le \exp\bigl(-(1-1/A_j+o(1))k\bigr),                       \tag{4}
$$
by $\binom{P}{t}\ge(P/t)^t$. All choices of exposed positions here
depend only on the two position sets, before any primes are seen.

In groups above $j$, $F$ differs from $D$ in $O(k/\log k)$ places,
giving $\exp(o(k))$ possibilities. In the first $j$ groups (3) gives
$\sum_{i\le j}A_i|F_i|=k\sum_{i\le j}c_i A_i b_i+o(k)$.
Give these subsets weight $\exp(-z_j\sum_{i\le j}A_i|F_i|)$.
Dividing the total weight
$\prod_{i\le j}(1+\exp(-z_j A_i))^{k_i}$ by a lower bound on the
weight of one candidate gives at most $\exp(k E_j+o(k))$ candidates.
By (2) the sum of (4) over them tends to zero.

If no group qualifies, only $\exp(o(k))$ position sets are possible.
If both differences have size less than $t_m$, both residual products
after cancellation are below $1/(40\delta)$. As distinct integers
they cannot be so close. Otherwise leave $t_m$ positions from one
difference unexposed, allowing several groups. If $s_i$ are their
counts in the groups, the probability is at most
$$
 \prod_i\binom{P_i-k_i+s_i}{s_i}^{-1}
     \le \exp\bigl(-((A_1-1)/A_m+o(1))k\bigr).
$$
Here each nonzero $s_i$ is at most $k$ for large $k$ and
$\sum_i s_i=t_m$. This completes the union bound.

By expectation there is a choice of $N$ for which a fraction $1-o(1)$
of the prescribed subsets are good. The number of
ordered pairs of disjoint prescribed subsets is
$$
 \prod_i \frac{k_i!}
 {(\lfloor b_i k_i\rfloor!)^2(k_i-2\lfloor b_i k_i\rfloor)!}
      =\exp((G+o(1))k)
$$
by Stirling's formula. Each endpoint is uniform among the prescribed
sets when a pair is chosen uniformly. Thus both endpoints are good
in a fraction $1-o(1)$ of these pairs.

## 3. Translate twice

Fix this $N$. All prescribed products have logarithms in one interval
of length at most $Bk$, where $B=1+\sum_i c_i$. Draw independent
uniform real numbers $u,v$ in $[10k,(10+4B)k]$. For any disjoint
good pair $(D,E)$ the event
$$
                 \delta< v+\log E-u-\log D<2\delta              \tag{5}
$$
has probability $\gg\delta/k$. Indeed throughout the middle half
of the interval for $u$ the allowed interval of length $\delta$
for $v$ lies in its range. Also require $|u-v|>\delta$.
The latter is automatic because $D,E$ are distinct good divisors.

We will convert the shifts to the logarithms of primes $P,Q$.
The intended neighboring divisors of $NPQ$ are $PD,QE$.
Within the two classes $PF,QF$, goodness already excludes all
intervening divisors for every sufficiently close rounding of the shifts.
We must still exclude $F$ and $PQF$ for $F\mid N$.

Remove outcomes of (5) when, for some $F\mid N$, either $\log F$ or
$u+v+\log F$ is within $4\delta$ of $u+\log D$.
Such an $F$ satisfies (3), with the constant enlarged by a fixed
amount because $u,v=O(k)$. The weight count at $j=m$ gives
at most $\exp(kE_m+o(k))$ candidates. For each $F$ the first
exclusion confines $u$ to length $8\delta$, the second confines $v$
to the same length. In either case (5) confines the other parameter
to length $\delta$. Hence the removed probability is at most
$$
 O((\delta/k)^2)\exp(kE_m+o(k))=o(\delta/k)
$$
by (2). Linearity of expectation now supplies a **single** choice
of $u,v$ for which $\exp((G-1+o(1))k)$ or more pairs survive.

By [Baker, Harman and Pintz (2001)](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=1)
there is a prime in $[X-X^{.525},X]$ for all sufficiently large $X$.
At $X=e^u,e^v$ take such primes $P,Q$. The errors in their logarithms
are $O(e^{-4.75k})=o(\delta)$. They are distinct and exceed all
ordinary primes. For each surviving pair the final log gap lies in
$(\delta/2,3\delta)$, so goodness and the two exclusions rule out
all intervening divisors. Different ordered pairs give distinct
adjacencies, and their endpoints are coprime.

Finally $\log(NPQ)=W k\log k+O(k)$ uniformly. For every sufficiently
large $x$ take $k=\lfloor\log x/(W\log\log x)\rfloor$. The saving from
$\log k=\log\log x-\log\log\log x-\log W+o(1)$ absorbs the $O(k)$.
This proves the criterion, including the lower limit rather than
just an assertion along a sequence.

## 4. Constants

In one group choose $b$ and $z=A^{-1}\log((1-b)/b)$.
The cost in (2) is $c\phi(b)$ for binary entropy $\phi$. Let
$c$ tend up to $(1-1/A)/\phi(b)$. The supremum of $(G-1)/W$
over $A>1$ is obtained at
$A=(1-\sqrt{\phi(b)/g(b)})^{-1}$ when $g(b)>\phi(b)$, by
differentiation. It equals $(\sqrt{g(b)}-\sqrt{\phi(b)})^2$.
At $b=.2368$ it exceeds $.07296$.

For a compact numerical certificate take $m=512$ and $t=j/512$.
Set
$$
 A_j=1+2.82t+2.92t^2,\quad
 b_j=.29-.18t+.23t^2,\quad z_j=.89-.79t+.28t^2 .
$$
We choose $c_j$ from left to right, using as much of (2) as possible
with a strict margin. The laws were fitted after numerically
optimizing the finite criterion. The proof of the lower bound uses
only the following rational checks, independent of the optimization.

Run the two standard-library replays in this directory.

~~~sh
python3 -IB tall.py
python3 -IB tall_check.py
~~~

[The first](tall.py) uses $S=100\cdot512^2\cdot30000$ and represents
all three inputs exactly on the $1/S$ grid. For $x=A_i z_j$ use
the positive Taylor series for $e^x$ through degree 20, rounding
down in Horner's rule. This gives an upper estimate for
$y=1/(2e^x+1)$ by reciprocal and upward rounding. Use
$$
 \log(1+e^{-x})=2\sum_{l\ge0}\frac{y^{2l+1}}{2l+1}.
$$
The upper argument is below $1/3$. The tail from $l=12$ is less
than $2/(25\cdot3^{25}(1-1/9))<1/S$. Round up for the retained
terms and the linear cost $b_i x$. Denote the resulting upper
cost in units of $1/S$ by $U_{ji}$.

The positive integers $n_i=S c_i$ are specified recursively.
Use the largest $n_j$ with
$$
             \sum_{i\le j} n_i U_{ji}
                    <\lfloor S^2(1-1/A_j)\rfloor.
$$
This makes every constraint strict. For $-\log b$ use the same
positive series with argument $(1-b)/(1+b)$ and 40 terms rounded
down. This gives a lower estimate on $G$. The lower estimate and
the exact $W$, in units of $1/S^2$, are respectively
$920756966573466234693790$ and $1863308506510536851160000$.
The resulting ratio is above $.16222846$. The replay also rejects
a target of $.1623$ for these estimates and an increment of the
first coefficient by one grid step. The one-group result uses
rational series bounds on both entropies and two squarings.

[The second calculation](tall_check.py) reconstructs the same $c_i$
and checks all 131,328 upper costs and 512 lower entropies with
different recurrences, series lengths and mesh $10^{-31}$. The
smallest certified slack in (2) is above $4.90\cdot10^{-13}$.
These are fixed constants independent of $x$. The asymptotic
argument supplies no useful starting value of $x$.

## 5. More than two neighbors

[The same translation argument](runs.md) gives runs of any fixed
length $r$ in which **every pair** of divisors is coprime. In this
setting it also yields an explicit asymptotic lower bound on the
coefficient as $r$ grows after taking the lower limit in $x$.
