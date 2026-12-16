# Using a star to extend every smaller packing

Suppose there is a star at order $n-2$ and the spanning tree has a leaf
whose neighbor has degree two. Shorten the spanning tree by removing that
leaf and its neighbor. Keep order $n-1$ unchanged. Omit the star.

Take **any** packing of the resulting list in $K_{n-1}$. The shortened
tree has order $n-2$ and misses a label $r$. If $p$ is the attachment
point of the deleted path, restore it as $p,x,r$ using a fresh label
$x$. The other $n-3$ edges at $x$ give the required star.

This avoids a collision that can arise when trying to attach separate
leaves at a common vertex, as in the [rooted problem](rooted.md).
Here is a version for a star much farther down the list. It gives a
conditional reduction to the smaller problem and an exact test for
when the sizes of the available sets alone suffice.

## 1. The extension

Let $1\le k\le n-2$ and let $T_{n-k}$ be a star, where there is
one tree of each order from 1 to $n$. Partition the $k$ larger orders,
in decreasing order, into consecutive blocks of size one or two.
In the first tree of each block delete a pendant path of length
equal to the block size $d$. This means deleting $x_1,\ldots,x_d$
from a path $p,x_1,\ldots,x_d$ ending at a leaf, with any internal
$x_i$ of degree two. The point $p$ stays in the tree. For a pair
keep its second tree unchanged.

The shortened trees and all unchanged trees, with the star set
aside, now have orders $1,\ldots,n-1$ exactly once. Indeed a block
starting at $n-i$ now occupies $n-i-1,\ldots,n-i-d$. Conversely
this block rule is forced if each of the larger orders shrinks by
zero, one or two while giving these target orders. The first must
shrink by at least one. If it shrinks by two, only the second can
fill the intervening slot, by staying unchanged. Repeat.

**Theorem.** Let $h$ be the number of blocks. If each attachment
point after deletion has automorphism orbit size at least $h$,
then every packing of the smaller list extends. We can retain
all old edges in their respective copies.

Indeed in the smaller packing we need distinct representatives for
the following $k$ sets.

* Each block gives a set $P$ of possible images of $p$, the orbit in
  the shortened tree. All are available by composing its embedding
  with an automorphism.
* A pair starting at $n-i$ also gives the set $R$ of labels omitted
  by that shortened tree. This has size $i+1$, and $P\cap R=\varnothing$
  in the same block.

The $j$th pair, counted from 1, gives at least $2j-1$ omitted labels,
even with intervening single blocks. Thus any subfamily of $R$ sets
satisfies Hall's condition. Any subfamily meeting a $P$ set and having
at most $h$ members satisfies it too. A subfamily of $h+s$ sets with
$s>0$ must include both sets in at least $s$ pairs. At least one such
pair has index $j\ge s$, so its two disjoint sets alone have union
size at least $h+2s-1\ge h+s$. This proves Hall's condition.

Take the representatives. For a single block restore an edge
from its representative to $x$. For a pair restore a path from
the $P$ representative through $x$ to the $R$ representative.
The latter was absent, so each tree is embedded injectively.
The $n-k-1$ remaining edges at $x$ form the star.
Any system of distinct representatives gives this extension.

For example, take pairs first and a possible single last. Here
$h=\lceil k/2\rceil$. Only the trees of orders
$n,n-2,n-4,\ldots$ above the star need to be checked.
The intervening trees and every smaller tree are unrestricted.

## 2. Exact test using just the set sizes

The lower bound $h$ is convenient but can be relaxed. For each block
and integer $0\le t<k$ let $f(t)$ be the maximum number of its sets
that fit together in $t$ labels. That is, take as many of its one or two
set sizes as possible with sum at most $t$.

**Criterion.** Distinct representatives exist for **all** arrangements
with these sizes and within-block disjointness if and only if
$$
                 \sum_{\mathrm{blocks}} f(t)\le t
                        \qquad(0\le t<k).                               \tag{1}
$$
In one direction a Hall violation on a union of size $t$ would exhibit
more than $t$ sets fitting together. Conversely, if (1) fails, use the
same $t$ labels in all blocks to fit the indicated sets. Complete each
block independently, which is possible since its total size is at most
$n-1$. There is then a Hall violation.

This addresses a guarantee using set sizes, without exploiting any
edge information. The failing arrangements need not occur together in
an actual packing. In particular, failure here gives no counterexample
to tree packing. For a given layout one can instead test its actual
sets directly by bipartite matching.

## 3. How far below the top can the star sit?

Suppose $k=\lfloor c\log n\rfloor$ for a fixed $c>0$, with natural log.
Take the $k$ trees above the star uniformly at their respective orders
in either of the two models below. Their dependence is arbitrary.
The smaller trees can be chosen adversarially.

There is a threshold $c_*$ for the existence of a partition and pendant
deletions passing (1).

| Sampling of each larger tree | $c_*$ |
|---|---:|
| Uniform labeled tree | $6/(4+\log24)\approx0.836$ |
| Uniform unrooted unlabeled tree | $2/\log(1/\rho)\approx1.845$ |

Here $\rho\approx0.33832$ is the radius for unlabeled rooted trees.
This is a threshold for the **reduction**. It does not assume that
the reduced list packs.

To prove it, write $C=2/c_*$. By the [orbit theorem](rooted-orbits.md),
for $d=1,2$ the largest possible orbit of the attachment point after
a length-$d$ deletion is $(1+o_p(1))(\log n)/C$. This holds
simultaneously for all $k$ trees by its tail bounds and the union
bound, since all orders are $n-O(\log n)$.

* For $c<c_*$ take pairs first and a possible single last. With
  probability tending to one we can meet the common orbit lower
  bound $\lceil k/2\rceil$ in every required row.
* For $c>c_*$, with probability tending to one every possible
  attachment orbit has size less than $\lceil k/2\rceil$. Every
  partition has $h\ge\lceil k/2\rceil$, so all $h$ of its $P$ sets
  can be placed individually inside the same $h-1$ labels. This
  violates (1) at $t=h-1$.

## Checks

[The replay](rooted_spokes.py) exhausts small instances of the
set-size criterion, and builds actual packings from all block patterns
through $k=10$. It verifies the final edge partition and the shapes
obtained by restoring each pendant path.
Run `python3 -IB rooted_spokes.py`. For hosts of orders $3$ to $5$
and $1\le k\le n-2$, it checks $70$ size choices across $2,964$
arrangements against a direct search for distinct labels. The two
families of layouts for the second test give $462$ full extensions.
