# The exponential rate for a single path layout

Let $H_n$ be the largest number of root profiles supported by one
fixed decomposition of $K_n$ into paths of orders $1,\ldots,n$.
As in [the layout bounds](layouts.md), the singleton may move.
Count each root position up to path reversal, so there are
$R_n=\lfloor n/2\rfloor!\lceil n/2\rceil!$ possible profiles.

**Proposed theorem.** For both parities,
$$
 \log H_n=\log(n!)-n+O(\sqrt n\log n).
$$
In particular the exponential rate of the best supported fraction
is exactly
$$
                \lim_{n\to\infty}(H_n/R_n)^{1/n}=2/e.
$$
The [entropy ceiling](layouts.md) gives the upper bound. Here we
construct layouts meeting it to within a subexponential factor.
This concerns the best single layout. The [odd portfolio construction](odd-portfolio.md) instead studies how many layouts suffice to cover a collection of prescribed profiles. The single-layout rate does not show that a
collection of $(e/2)^{n+o(n)}$ layouts covers all profiles.

The idea is to distribute nearby orders evenly around the label
circle, keeping a regular set of allowed roots in each group.
This gives many assignments of distinct labels. The main issue is
then to control how often different assignments prescribe the same
root positions. Reversals that preserve distinctness must follow
cycles. We count those cycles using the row sums and column sums of
the same regular support.

## 1. A layout for both parities

Write $n=N+\epsilon$, $N=2m$ and $\epsilon\in\{0,1\}$. Use the
$N$ finite labels modulo $N$. Take one Walecki Hamilton path
for each starting class modulo $m$. Its label at distance $t$ from
start $x$ is $x+g(t)$, where
$$
               g(2a)=a,\qquad g(2a-1)=-a .
$$
The other end is $x+m$, and starting there gives the reverse order.
Each row exhausts the edges with endpoint sums $2x-1$ and $2x$
modulo $N$, proving edge coverage.

For $1\le j\le m$ take a different starting class $x_j$ and split
its path after $j-1$ edges. Write each piece from its own outer
end toward the common cut. The pieces have finite lengths in
**vertices** $L=j,N+1-j$. A piece starting at $x$ uses the cyclic
interval
$$
             x+[-\lfloor L/2\rfloor,\lfloor(L-1)/2\rfloor].
$$
At odd order prepend the extra vertex $\infty$ to each piece.
The outer ends run over every finite label, so this covers exactly
the additional edges. Use $\infty$ as the singleton at odd order.
At even order the piece with $L=1$ already provides the singleton.

## 2. Spacing the starts

It suffices to treat large $m$. Take the largest odd $b\le\sqrt m$
and write $m=bc+t$ with $0\le t<b$. Then $b\le c\le b+4$ for
$b\ge5$. Use a shorter circle of size $2bc$, embedded into the
finite circle by
$$
   E(z)=\begin{cases} z &0\le z<bc,\\
                       z+t &bc\le z<2bc.
         \end{cases}
$$
This preserves circular order and carries opposite labels to
opposite labels.

Use the $t$ omitted starting classes $bc,\ldots,m-1$ in order
for $j=1,\ldots,t$. For the remaining pairs use
$$
 \begin{aligned}
 j&=t+rb+u+1,           &0\le r<c,\quad 0\le u<b,\\
 x_j&=E(2cu+r).
 \end{aligned}
$$
For each fixed $r$ the starts are evenly spaced on the shorter
circle. Modulo $bc$ they cover every class congruent to $r$
modulo $c$, since $b$ is odd. Thus we have exactly the required
starting classes.

A useful feature of the displayed starts is that **any two distinct
finite labels are reflections of each other in only $O(1)$ of these
pieces**, with an absolute constant. We will not need this property
at the omitted classes because their roots will be fixed.

Indeed two reflected finite positions measured from their finite
outer end have distances summing to $a-1$ where $a=L-\epsilon$.
If $a$ is even their labels differ by $a/2$ up to sign, which
determines $L$. If $a$ is odd their labels $v,w$ satisfy
$$
                 2(v+w)=4x_j\pm a-1\pmod N.
$$
Both identities follow by substituting in $g$. The shift by $m$
at the second outer end does not change the equation. Fix the
choice of piece, sign and branch of $E$. For some $\sigma=\pm1$
the remaining congruence is
$$
           (8c+\sigma)u+(4+\sigma b)r=\text{constant}\pmod N.
$$
The left side ranges over an interval of length $O(N)$, so there
are only a bounded number of integer equations to check.
The common divisor of the coefficients divides
$8(c-b)-31\sigma$, nonzero and bounded. Thus the possible $r$
for each equation are spaced by at least a constant times $c$.
Each determines $u$, proving the claim for the pieces of interest.

## 3. A balanced set of assignments

Fix $R=8$. At the $t$ omitted classes and the first $R$ blocks
$r=0,\ldots,R-1$, fix each root at its finite outer end. Call the
remaining pieces and remaining finite labels active. There are
$M=2b(c-R)$ of each. On the shorter circle the active labels are
all residues except $0,\ldots,R-1$ and $c,\ldots,c+R-1$ modulo $2c$.
Indeed taking the opposite end adds $bc$, or $c$ modulo $2c$.

For a block $r\ge R$, work separately with its $b$ pieces of
each kind, small and large. Let $L_*$ be the least finite vertex
count of that kind in the block and put
$$
                 k=\left\lfloor\frac{L_*-4t}{2c}\right\rfloor .
$$
This is positive for all large $m$, since $L_*\ge t+Rb+1$.
Allow as roots the active labels in the interval of $2ck$ shorter
circle positions
$$
                        y+[-ck,ck-1],
$$
where $E(y)$ is the finite outer end. Embedding increases distance
in either direction by at most $2t$, so all allowed labels are
indeed in the piece.

Each such piece $i$ admits $d_i=2k(c-R)$ labels, and each active
label lies in exactly $k$ intervals of the kind and block being
considered. The latter follows from spacing $2c$ on the shorter
circle. Give each allowed entry of row $i$ weight $1/d_i$.
Every column receives $1/(2(c-R))$ from each of $2(c-R)$ groups.
The resulting $M$-square matrix is doubly stochastic.

For example, at $m=121$ we have $b=c=11$, $t=0$ and $M=66$.
Block $r=8$ uses $89\le j\le99$. In its small pieces $k=4$ and
$d_i=24$, while the large pieces have $k=6$ and $d_i=36$.
Every active label therefore receives $4/24+6/36=1/3$ from
this block, and likewise from each of the other two active blocks.

Uniformly for active rows,
$$
       d_i\asymp L_i,\qquad d_i\ge c_0\sqrt N,\qquad
       \sum_i 1/d_i=O(\log N)
$$
for some $c_0>0$. Indeed $2ck>L_i-b-4t-2c$, $L_i\ge8b$,
$c=b+O(1)$ and $d_i=(1-R/c)2ck$. Thus $L_i-d_i=O(\sqrt N)$
and the sum of the losses $\log(L_i/d_i)$ is
$O(\sqrt N\log N)$. The $O(\sqrt N)$ fixed pieces also cost
at most this much in log product. Since the finite piece sizes
are exactly $1,\ldots,N$, we obtain
$$
       \log\prod_i d_i=\log(N!)-O(\sqrt N\log N).
$$

Write $W$ for the number of assignments of distinct labels on
this restricted support. By the
[permanent lower bound used for layouts](layouts.md),
$$
          W\ge (M!/M^M)\prod_i d_i
            \ge \exp(\log(N!)-N-O(\sqrt N\log N)).                \tag{1}
$$

## 4. What a short specification costs

Choose one of these assignments uniformly. Specify the labels
of $s$ active rows $I$ injectively within their allowed sets,
with $s\le\min_i d_i/2$. In each row $i$ let $b_i$ count the
allowed labels among the specified labels. Column balance gives
$\sum_i b_i/d_i=s$. We claim
$$
  \Pr(\text{specification})\le
     \exp\left(s\sum_{i\in I}\frac1{d_i}+O(\log^2 N)\right)
                      \prod_{i\in I}\frac1{d_i}.                   \tag{2}
$$

To see this, delete the specified rows and columns. By
[Brégman's bound](layouts.md) the logarithm of the number of
completions, when positive, is at most
$$
 \sum_{i\notin I} \big(\log(d_i-b_i)-1\big)+O(\log^2 N).
$$
The error comes from Stirling's estimate, using $d_i-b_i\ge d_i/2$
and the reciprocal sum above. Subtract $\log W$, using the first
bound in (1) and $M!/M^M\ge e^{-M}$. The loss in the retained
rows is at least $\sum_{i\notin I} b_i/d_i$ by
$-\log(1-x)\ge x$. This cancels the $s$ from the missing rows
except for $\sum_{i\in I} b_i/d_i\le s\sum_{i\in I}1/d_i$,
as required.

## 5. Reversals as cycles

Use the [reversal argument](portfolio.md) with the singleton fixed.
For each assigned root label draw an arrow to the reflected
position on its path if that position is different and also
allowed. Every vertex has outdegree at most one. Any other
assignment in the restricted support with the same profile
changes a union of directed cycles, since its changed labels
must be permuted among themselves. Conversely flipping any
set of cycles gives another assignment with that profile.
Thus an assignment with $h$ cycles has multiplicity exactly $2^h$.

For counting possible cycles form a symmetric matrix $A$ on
active labels. Each row $i$ of the support adds $1/d_i$ to
both entries of $A$ for each pair of distinct allowed labels
reflected in that piece. Record the row as the choice of arc
when counting walks. The sums along rows of $A$ are at most
one by column balance in the support. Section 2 bounds the
number of parallel choices by a constant $D$. Hence
$$
           \operatorname{tr}(A^2)=\sum_{v,w}A_{vw}^2
                  \le D\sum_i 1/d_i=O(\log N).
$$
The eigenvalues lie in $[-1,1]$, so
$\operatorname{tr}(A^j)\le\operatorname{tr}(A^2)$ for $j\ge2$.
Give each potential simple directed cycle the product of its arc
weights. Its $j$ rotations appear among the closed walks of length
$j$. Thus the total cycle weight is at most
$$
          \sum_{j=2}^M\frac{\operatorname{tr}(A^j)}j
                    =O(\log^2 N).                                  \tag{3}
$$

We show that at least half the assignments have at most
$K\sqrt N\log N$ cycles, for some constant $K$ and all large $N$.
Write $h_0=K\sqrt N\log N$ and $t_0=\lceil B\log N\rceil$.
If an assignment has at least $h_0$ cycles, at least $h_0/2$
of those have both length at most $4N/h_0$ and reciprocal
sum $\sum_{i\text{ in cycle}}1/d_i$ at most $4C\log N/h_0$,
where $\sum_i1/d_i\le C\log N$. This follows from disjointness.

Count collections of $t_0$ such cycles in the random assignment.
For any compatible collection the cycles specify exactly the
assignments on their rows. Together they use
$s\le4Nt_0/h_0$ rows. By taking $K$ sufficiently large compared
with $B$, this is at most $\min_i d_i/2$. Also
$$
            s\sum_{i\in I}1/d_i
          \le 16CNt_0^2\log N/h_0^2 = O(\log N).
$$
By (2) and (3) the expected number of collections is at most
$$
       e^{C_1\log^2 N}\frac{(C_2\log^2 N)^{t_0}}{t_0!}
$$
with absolute constants, taking $K\ge B$ large enough as above.
On the event in question there are at least
$(h_0/3)^{t_0}/t_0!$ collections. The log probability is therefore
at most
$$
 C_1\log^2 N + t_0\log(3C_2\log^2 N/h_0)
               = (C_1-B/2+o(1))\log^2 N .
$$
Choose $B>2C_1$ and then $K$ as specified. This proves the claim.

Consequently our one layout supports at least $W\,2^{-1-h_0}$
profiles. Equation (1) gives the desired lower bound, since
$n-N\le1$. The matching upper bound on the exponential scale
follows from [the layout estimate](layouts.md).

## 6. Checks and scope

Run `python3 -IB layout_rate.py`. The [checker](layout_rate.py)
reconstructs the paths and allowed sets, verifies the edge
partition, checks the block counts and measures the number of
parallel reflections. Across 26 layouts through order 801 the
largest observed multiplicity among active pieces is four.
A separate enumeration at orders 2 through 11 checks the cycle
multiplicity identity against direct profile counts, with 3,700
assignments in all. These are controls for the construction.
The asymptotic estimates are the proof above.

The [nested prefix construction](rooted-prefixes.md) gives a
smaller family with direct access by index. The counting argument
here does not give efficient indexing of all its profiles.
