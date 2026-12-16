# Unequal numbers of leaves at the marks

The [triangular assignment](rooted-blocks.md) works with arbitrary
batches of orders. This makes the numbers of leaves on the arms
unequal. It also gives a direct recognition algorithm and a count of
different **rooted lists**, even if we forget the extra columns.

Keep $n=dB$, $d\ge2$, and the rooted stars of orders $1,\dots,d$ as
before. Write the orders $d+1,\ldots,n$ in **any** permutation,
in batches of $d$ with each batch written in decreasing order.

For each order $i>d$ and column $h=1,\dots,d$ define
$$
 a_{i,h}=\#\{\text{earlier batches whose }h\text{th order is below }i\},
 \qquad b_i=i-\sum_{h=1}^d a_{i,h}.
$$
Then $b_i\ge d+1$, since at most $i-d-1$ smaller orders occur in the
permutation. Start with a star of order $b_i$, root it anywhere and
choose $d-1$ other leaves for marks $2,\dots,d$. Attach $a_{i,h}$ new
leaves to mark $h$ for each $h$, including the root at $h=1$.

**Theorem.** These lists have packings with distinct labels in each
column and nested sets of unused labels. In particular all the roots
are distinct and the [extension to $d$ common vertices](rooted-blocks.md)
applies.

For example, if $d=3$ and $n=15$, take the batches
$$
 (15,9,4),\quad (14,8,5),\quad (13,10,7),\quad (12,11,6).
$$
Order 10 has counts $(0,2,2)$ and order 6 has counts $(0,0,2)$.
More generally, any one nondecreasing list of $d$ nonnegative numbers
can occur as a row, allowing $n$ to vary. For desired last count $M$
use $M$ earlier batches. Give batch $j$ an entry below $i$ precisely
in columns with desired count at least $j$, a suffix. Choose
$i=d+1+\sum_h a_{i,h}$ and $n=d(M+2)$. There are exactly enough smaller
entries and the $d-1$ surplus larger entries finish the batch of $i$.

## Proof

The first batch consists of stars. Write its entries $k_1>\dots>k_d$.
Set them aside. In every other row $i>d$ remove one new leaf at each
mark $h$ with $i>k_h$. Reduce the order of each such row by the number
removed. Equivalently, delete the first batch and relabel the surviving
orders increasingly as $1,\ldots,n-d$. Each remaining batch is still
decreasing and its updated counts agree with the removals. The base
stars have not changed. Induct from the first $d$ orders as in the
[block proof](rooted-blocks.md).

For the restoration add $x_1,\dots,x_d$ and restore the leaves at mark
$h$ at $x_h$. There are $n-k_h-(h-1)$ such edges at $x_h$, one for
each larger order outside the first batch. The available old edges at
$x_h$ thus number
$$
              n-d-(n-k_h-h+1)=k_h-1-(d-h).
$$
They include all the edges to the $h$ old spare labels in column $h$.
Add the $d-h$ edges to later fresh vertices to obtain the star of
order $k_h$. The triangular assignment now applies unchanged. Each
new star has order at least $d+1$ and all $d$ marks are available.

## Recognition and counting

An array of prescribed counts $a_{i,h}$ comes from **at most one**
batch permutation. Its row sum $i-b_i$ counts all smaller entries
preceding $i$, since the entries before it in its own batch are larger.
Insert $i=d+1,\dots,n$ in increasing order, placing it after exactly
$i-b_i$ entries each time. Reject impossible insertions. Check that the
result is decreasing within each batch and recompute all column counts.
This is a necessary and sufficient test for membership in the construction.
It makes no claim about packing lists outside the construction.

Consequently there are exactly
$$
                   \frac{(n-d)!}{(d!)^{B-1}}
$$
different arrays. Even requiring **every initial root to be a leaf**
and forgetting the other marks leaves that many distinct rooted lists
up to isomorphism. Indeed $a_{i,1}\le\dots\le a_{i,d}$.
With at least two positive counts the tree has diameter four, whose
unique central vertex is the base-star center. The positive counts
are the numbers of leaves at its nonleaf neighbors. With just one
positive count the tree is a double star, and the original root is
still a leaf adjacent to the base-star center because $a_{i,1}=0$.
The opposite side gives the positive count. A star has only zeros.
Sorting and padding with zeros therefore recovers every row.

## Checks

`python3 -IB rooted_batches.py` [constructs and checks](rooted_batches.py) every
batch permutation at $(d,n)=(2,10),(3,12),(4,12)$, respectively $2,520$,
$1,680$ and $70$ permutations. Each is tried with all roots initially
leaves and again with individually chosen fixed-seed root positions.
The checks include the inverse, a perturbed count rejection, independent
edge counts, arm sizes and all unused label sets.

## Variable batch sizes and arbitrary final orders

The same construction works for every $n\ge d$. Allow the successive
batches to have **any** lengths $1\le q\le d$, keeping their entries
decreasing. Place a batch of length $q$ in columns $d-q+1,\dots,d$.
Count only present entries below $i$ in the formula for $a_{i,h}$.
The insertion rule still recovers the permutation. Batch boundaries now
form part of the input.

For the first batch $k_1>\dots>k_q$ omit its $q$ rows and for $i>k_j$
remove one leaf at mark $d-q+j$ in each surviving row. Induction
retains the same $d$ columns. On restoration at fresh $x_j$, we have
$k_j-1-(q-j)$ available edges to old labels, including all of
$S_{d-q+j}$. Use these together with the $q-j$ later fresh labels as
leaves. Assign the roots $r_q,\dots,r_1$ as before, starting at $s_1$
and ending with singleton $s'$. The auxiliary marks in row $j$ take
$$
                  r_{j+1},\dots,r_q,\ s_2,\dots,s_{d-q+j}.
$$
For $h\le q$ the unused set is $\{s',r_1,\dots,r_{h-1}\}$ as before.
For $h>q$ the new stars use only $s_{h-q+1},\dots,s_h$ in column $h$,
leaving spare $x_1,\dots,x_q,s_1,\dots,s_{h-q}$. These sets are nested
since $\{s',r_1,\dots,r_q\}=\{x_1,\dots,x_q,s_1\}$.

In particular take singleton batches and $d=2$. Each $a_{i,1}=0$ and
$a_{i,2}$ is any prescribed integer in $0,\dots,i-3$, independently by
the insertion algorithm. This recovers [all arbitrarily rooted double
stars and stars](rooted-double.md). The case $d=2$ with both batch sizes
also permits some rows with leaves at **both** marks.

The same verifier runs $468$ additional fixed-seed placements with
variable batch sizes, including nonmultiples of $d$.
