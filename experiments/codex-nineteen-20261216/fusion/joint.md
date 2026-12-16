# How often can we use two old orders?

At order 19 the union of three sufficient tests covers **0.297066261%**
of all lists of unlabelled trees. This counts each list once even
if it passes many tests. For the packing implication we use the
[order-18 result](../../../certificates/erdos-743-parity/README.md).
These are frequencies for individual reductions. Other arguments
can succeed on the same lists.

The tests are the [single-surrogate criterion](README.md) including
the spanning star, the [Hall bound](multi.md) applied to just two
consecutive orders, and the [two-copy construction](multi.md) on
orders 17 and 18. We count the Hall **bound** based on sizes.
A matching after seeing actual placements can succeed more often.
Longer chains, larger jumps and other families of symmetric trees
are outside this count.

| Tests allowed | Lists covered | Share |
|---|---:|---:|
| Single | 20211180155594705783498132802542403576988 | 0.292211792% |
| Single or adjacent | 20424436880675626208266138228161198722852 | 0.295295043% |
| Single or two copies | 20334644449415723532925048495718177612524 | 0.293996830% |
| Any of the three | 20546945321973563359307017412886649949012 | 0.297066261% |

The denominator is 6916620305851088833498749330571848988632000.
The first row agrees with the [one-donor census](census.md).

Run `python3 -B joint.py` in this directory. The [script](joint.py)
imports [twins.py](twins.py) and uses the Python standard library.
It builds its own tree catalogue for the single and adjacent tests.
The local replay took about two minutes and under 100 MB.

## The adjacent-order test

Write $h=n-1$. For a nonstar spanning tree $R$, let $D_j$ be the
set of complementary degrees $d$ from the single-surrogate test.
That is, a vertex of $R$ of degree $h-d$ with $k$ nonleaf neighbors
contributes $d$ to $D_j$ exactly when $j\ge d+k$.

For a tree $U$, write $m(U)$ for the largest possible orbit size
of the parent of a leaf **after** deleting that leaf. Maximize
over the choice of leaf. For a tree $T$, write $b_T(g)$ for the
smallest count of nonleaf neighbors at a degree-$g$ vertex.
For $2\le j\le n-2$ define

$$
B_j(T_j)=\min\left(\{h\} \cup
\{h-g-1 + b_{T_j}(g): g\text{ occurs in }T_j,\; g+1\in D_{j+1}\}\right).
$$

The adjacent test succeeds if $m(T_{j+1})>B_j(T_j)$ for some
$j$. Indeed, choose $d=g+1$ and the corresponding spanning
vertex. The order-$(j+1)$ surrogate has $d-b_{T_j}(g)$ available
labels for one extra spoke. The order-$j$ surrogate has an orbit
of $m(T_{j+1})$ possible parents. Strict inequality forces the
two sets to meet on $h$ old labels.

## Exact count including intersections

The script constructs rooted trees through order nine as multisets
of branches, then unrooted trees through order 19 by their centroids.
A unique centroid has child branches of order less than half the
tree order. In the two-centroid case the two rooted halves have
equal size and form an unordered pair. This generates each
unlabelled tree once. To compute an orbit size after deleting
a leaf, orient the smaller tree outwards from its centroid. The
orbit inside a child subtree can be moved into every isomorphic
sibling subtree. At a bicentroid the two halves can also exchange
places if they are isomorphic. For orders through 11 the program
compares this with trying every possible root of the smaller tree.

Group spanning trees by their entire sequence of sets $D_j$. For
the old requests, group by degree set, the minima $b_T(g)$ and
the number $m(T)$. Keep one spanning group fixed. Count prefixes
of lists avoiding both single and adjacent successes. For each
possible threshold $B$ track the number $z_B$ of such prefixes
whose last tree gives that threshold. Initially the empty prefix
has threshold $h$.

At order $j$, ignore any tree with a degree in $D_j$. For each
remaining group of $c$ trees with common $m$ and outgoing threshold
$B'$, add

$$
c \sum_{B\ge m} z_B
$$

to the new count at $B'$. This checks the one new adjacent pair
and preserves all previous failures. At the last order the
outgoing threshold is irrelevant.

The two-copy test depends only on the pair $(R,T_{17})$.
Use the full unrooted encodings from the two-copy construction
to count its distinct pairs in each combination of spanning and
order-17 groups. At order 17, instead of multiplying by $c$ and
later by the spanning group size, multiply by their product
minus that pair count. This removes precisely the two-copy
successes among lists still avoiding the other tests. All prior
and final factors are constant on the groups. Subtract the
surviving list count from the full product.

## Why the leading frequency stays the same

**Proposed asymptotic extension.** Use the independent uniform
model and notation of the [one-donor argument](asymptotic.md).
For arbitrary order $n$ allow all adjacent pairs. For odd
$n=2l+1$ also allow the exact two-copy construction on rooted
trees of order $l$, reserving the spoke for order $n-1$. These
two additions together have probability

$$
O(n^{7/2}\log n\,\rho^n).
$$

Thus the leading term $K n^{9/2}\rho^n$ for the union is unchanged.
This conclusion concerns only the tests described here.

### Adjacent pairs

First bound the chance of a large parent orbit. For a uniform
$(j+1)$-tree $U$ and $2\le s\le j$,

$$
\Pr(m(U)\ge s) = O(j^{11/2}\rho^{s/2}).
$$

To see this, count possible $j$-trees after leaf deletion. If
the tree has two centers that an automorphism exchanges, it is
determined by one rooted half and there are at most $a_{j/2}$
choices (even $j$). Otherwise fix a center preserved by all
automorphisms and root there. For an orbit of size at least $s$,
take the last common ancestor of its members. This vertex is
fixed. The $q\ge2$ child subtrees meeting the orbit are
isomorphic, say of order $p$, and $qp\ge s$. Removing those
branches leaves a tree rooted at the common ancestor. The
number of choices for given $q,p$ is at most

$$
a_{j-qp} a_p = O(\rho^{-j+(q-1)p})
             = O(\rho^{-j+s/2}).
$$

There are at most $j^2$ pairs of parameters, and the equal-half
case satisfies the same exponential bound. Attach a leaf in at
most $j$ ways and divide by $b_{j+1}$ to obtain the orbit estimate.

For a potential adjacent success, write $g=d-1$ and
$j=d-1+t$, where $d$ is the spanning defect. Here $d\ge2$,
$t\ge1$ and $d+t\le n-1$. The two relevant vertex defects in
$R,T_j$ are $d,t-1$. The unrestricted rooted counts from the
one-donor argument bound their joint probability by

$$
\frac{f_d f_{t-1}}{b_n b_j}
 = O\left(n^{5/2}\rho^n
 \left(\frac{d}{t^{3/2}}+\frac{t}{d^{3/2}}\right)\right).
$$

The sum of the expression in parentheses over the full parameter
range is $O(n^2)$. Independently, $U=T_{j+1}$ must have
$m(U)\ge n-d$. When $n-d>C\log n$, choose the constant $C$
large enough that the orbit estimate is $O(n^{-2})$ uniformly,
taking the probability to be zero if $n-d>j$. This range therefore
contributes $O(n^{5/2}\rho^n)$. For the remaining $O(\log n)$
values of $d$ we have $d\sim n$. The sum in parentheses over
$t\le n$ is then $O(n)$ per value of $d$. This proves the stated
bound by a union bound, without assuming independence across
different adjacent tests.

### Two copies

There are $a_l$ choices of the rooted half and at most $l$
choices of free root. On each of its edges record one of three
states, neither copy blue, first blue, or second blue. Incident
edges cannot have different nonzero states. We can pair off all
but at most one edge into adjacent pairs. Work from the leaves
up. Pair unpaired child edges at each vertex and use its parent
edge with any odd one left. At the root at most one edge remains.
Each pair has only seven allowed assignments. Thus the number of
possible output pairs of trees is at most $3l a_l 7^{l/2}$.
Dividing by $b_n b_{n-2}$ gives

$$
O\left(n^{9/2}\rho^n(\sqrt{7}\,\rho)^l\right).
$$

Since $\sqrt{7}\,\rho<1$, this is exponentially smaller than
the leading frequency. No coverage assumption at higher orders
is needed for either frequency calculation.
