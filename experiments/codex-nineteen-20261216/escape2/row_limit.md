# Four choices are necessary if we keep the given packing

The [four moves](../escape/README.md) change how a complete graph is divided between the parity classes. One of them is always possible in a given packing of the even orders through 18. Can a larger set of permitted relabelings reduce the list of four possible outcomes?

**Theorem.** For $n\ge 7$, take $H_n$ together with any fixed positive number of isolated vertices. Start with a packing of the trees of orders $n,n-2,\ldots$ partitioning its edges. Permit every tree to permute the low vertices and spare isolates independently. Keep the other vertices fixed and require the new placements to be edge-disjoint. The smallest list of alternative graphs that guarantees a choice for **every given packing** has size **four**, counting graphs up to isomorphism and excluding the original graph.

The four moves attain the bound using only the first three low rows and one spare. The lower bound allows the permutations to use **all** low rows and all the spares. It holds even for a list of arbitrary graphs, with no restriction on how far they are from the original.

This concerns reusing an existing packing. We can still seek a better starting packing of the same requested trees. The [rectangle experiment](README.md) does that.

## Names for the rows

Let $h=\lfloor(n-1)/2\rfloor$ and $p=n-h$. The graph $H_n$ has a clique on columns $1,\ldots,p$ and independent rows $u_1,\ldots,u_h$. Row $u_i$ meets exactly $[i]=\{1,\ldots,i\}$. These are the usual labels $j-1$ for column $j$ and $n-i$ for row $u_i$ in the convention where adjacent labels sum to less than $n$.

In each tree, its edges at one row form a set of columns. This set travels intact, and different rows of the same tree travel to different slots. In the union, column $j\le h$ occurs in exactly $h-j+1$ slots. No other column occurs. The multiset of all slot neighborhoods including empty ones determines the graph up to isomorphism. The converse holds too. Columns $1,\ldots,h$ are identified by their distinct degrees $n-1,\ldots,p$. Record the neighbors among these columns of every other vertex and remove $p-h$ copies of $[h]$ for the extra clique vertices. What remains is the multiset of slots.

For the upper bound, the largest tree touches every original row. If the two entries of row 2 have different owners, move the entry in column 2 to a spare slot by swapping these two row labels in its tree. Otherwise the largest tree owns all of row 2. It cannot also own all of row 3 because of the cycle in columns 1 and 2. Some tree then owns exactly one of the entries in row 3. Move this entry to a spare slot by the same procedure. The four possible outcomes are distinct and all change the multiset.

## The last changed row

Consider any proposed alternative. We may discard it if it has the wrong column counts or no such slot representation. Starting at $j=h$ and descending, set aside one exact slot $[j]$ as long as possible. The first failure occurs at some $k\ge2$. Indeed, if we reached 1 the remaining totals would force the ordinary graph. Call $k$ the last changed row. Outside the slots set aside there is exactly one slot containing $k$. It is missing at least one member of $[k-1]$.

Write $A$ for the largest tree. If its rows $i>k$ all contain column $i$, they are forced to occupy the slots $[i]$, in descending order. No other slot containing $i$ is available to that tree when row $i$ is considered. If row $k$ of $A$ contains $k$, it must therefore occupy the unique remaining slot containing $k$.

We will construct actual packings that defeat short lists. The smaller trees can be chosen freely for these examples. A guarantee for every packing has to work for them too.

## Completing the examples

The following observation gives all the smaller trees. Suppose a remainder consists of a clique with $d$ distinguished columns and one or two extra vertices, and independent rows with neighborhoods of sizes $1,\ldots,d$, all in the distinguished columns. The neighborhoods need not be nested. Ignore isolates.

For $d>0$, choose a distinguished column $x$. Take the single edge of the smallest row. For each size $i=2,\ldots,d$ in order, take edges to two columns in different components, including $x$ whenever available. Here components are formed on the $d$ columns by joining the two choices from each earlier pair. At this step we have used $i-2$ pairs and no component has more than $i-1$ columns. Thus a choice exists even when one endpoint is prescribed. The pairs form a tree on the columns. Subdivide its edges by the chosen rows and include the first row as a leaf. Attach each extra clique vertex as a leaf at $x$.

This is a spanning tree of the nonisolated part. In the remainder, $x$ becomes a row of size $d-1$. The old rows of sizes at least three now have sizes $1,\ldots,d-2$ and avoid $x$. The clique loses $x$, so we can repeat. Discard empty rows at every step. At $d=0$ there is at most the final single edge, giving the required last tree if present.

## Blocking one or several different last rows

Use either of these prescriptions for $A$. In each case add the clique edges joining column $h$ to all $p-h$ extra vertices.

* **One chosen parent per row.** Row 1 uses column 1. Each row $i\ge2$ uses $i$ and any $a_i<i$. These pairs join each column to an earlier column, giving a tree after subdivision. If a target has last changed row $k$, take $a_k$ to be a missing member of its slot containing $k$ after the larger slots have been set aside. The placement is impossible by the descending argument. We can do this simultaneously at any number of distinct last rows.
* **One full row.** For a chosen $k$, rows $i<k$ use only $i$, row $k$ uses all of $[k]$, and each row $i>k$ uses $i$ and $k$. This again connects the columns without a cycle. It blocks every alternative whose last changed row is $k$.

Both examples leave rows with positive sizes $1,\ldots,h-2$ and column $h$ as a new row of size $h-1$. The completion observation applies with distinguished columns $1,\ldots,h-1$.

## Blocking two last rows

Fix $2\le l<k\le h$. We need two packings, indexed by $c=k-1$ and $c=k$. Write $B$ for the second largest tree. Use the following rows. A dash means the tree does not use that row.

| Row | $A$ | $B$ |
|---|---|---|
| $1\le i<l$ | $\{i\}$ | $\{1\}$ except at $i=1$, where it is empty |
| $l$ | $[l]$ | — |
| $l<i<k$ | $\{i-1,i\}$ | $\{1\}$ |
| $k$ | $\{c\}$ | $[k]\setminus\{c\}$ |
| $k+1$, if present | $\{1,k+1\}$ | $\{c,2\}$ if $c\ne2$, otherwise $\{2,3\}$ |
| $k+1<i\le h$ | $\{1,i\}$ | $\{2,i-1\}$ |

If $k<h$, join $h$ to $k$ and all extra clique vertices in $A$. Join 1 to $h$ and all extra clique vertices in $B$. If $k=h$, join 1 to $h$ and all extra clique vertices in $A$, and join $h$ to $h-1$ and all extra clique vertices in $B$.

Here is why these are valid. In $A$ the full row and following pairs connect $[k-1]$. The rows above $k$ connect every column greater than $k$ to 1. Column $k$ and the extra vertices are connected by the indicated clique edges. All single-entry rows are leaves. In $B$, row $k$ connects $[k]\setminus\{c\}$. When $k<h$, row $k+1$ brings in $c$, and successive rows connect the remaining columns up to $h-1$. The clique edges complete the tree. When $k=h$, the edge joining $h$ and $h-1$ brings in $c$ instead. Exactly two rows, 1 and $l$, are absent from $B$.

The two trees are disjoint. The surviving original rows of positive degree have sizes $1,\ldots,h-4$ (empty range for $h\le4$). Indeed the rows below $l$ lose two entries except row 1, those strictly between $l$ and $k$ lose three and those above $k$ lose four. Rows $l$ and $k$ disappear. No surviving row touches 1 or $h$. These two columns become rows of sizes $h-2$ and $h-3$, with a zero ignored. Complete on the distinguished columns $2,\ldots,h-1$.

### What each packing rules out

For a target with last change at $l$ or $k$, rows $i>k$ of $A$ occupy the ordinary slots $[i]$ by descent. They each use 1, so row $k$ of $B$, which also uses 1, cannot enter these slots.

**Neither packing allows a last change at $l$.** If $c=k$, continue the descent for $A$ to row $l$, where the full set $[l]$ cannot fit. If $c=k-1$, row $k$ of $B$ has to take slot $[k]$, leaving only $k-1$ free there. Rows $k$ and $k-1$ of $A$ both use $k-1$, and the latter also uses $k-2$. When $l=k-1$, that latter row is the full row and has nowhere to go. Otherwise it must take slot $[k-1]$, forcing row $k$ of $A$ to slot $[k]$. The descent from there again blocks $l$.

Now suppose the last change is at $k$. Disregard the slots $[i]$ for $i>k$. There is one slot using $k$, two using $k-1$ and three using $k-2$.

* If $c=k-1$, row $k$ of $B$ forces the slot of $k$ to be exactly $[k]\setminus\{k-1\}$. The two slots containing $k-1$ must receive rows $k$ and $k-1$ of $A$. They **cannot both contain $k-2$**. Otherwise all three copies of $k-2$ are in those two slots and the slot of $k$, which $B$ fills completely. Row $k-2$ of $A$ would have nowhere to go.
* If $c=k$, row $k$ of $A$ takes the slot of $k$. Row $k$ of $B$ needs all of $[k-1]$, so it must fill a different slot. Row $k-1$ of $A$ needs both $k-1$ and $k-2$ in yet another slot. The two slots using $k-1$ **both contain $k-2$**, and the slot of $k$ omits $k-1$.

Thus the two packings allow disjoint sets of targets with last change at $k$. In either set the slot of $k$ must omit $k-1$.

## Why three alternatives cannot suffice

If all last changed rows are distinct, the chosen-parent construction blocks the list. If all coincide, the full-row construction does so. Otherwise a list of three has just two last changed rows $l<k$.

Both two-tree examples block all changes at $l$. Their permitted sets at $k$ are disjoint, so a successful list must contain two targets at $k$, both omitting $k-1$ from the slot of $k$. The chosen-parent construction now blocks both by setting $a_k=k-1$ and blocks the one remaining target at $l$ by choosing $a_l$ accordingly. This proves the lower bound.

## Checks

Run `python3 -IB row_limit.py` here. The [script](row_limit.py) checks edge partitions, connectivity and support sizes for every parent choice through order 18 and every full-row and two-tree parameter through order 24, starting at 7. It also rejects a damaged placement.

For a smaller direct check at order 18, keep the rows of sizes 4 through 8 unchanged in the final graph and take one spare. The four slots left over have column totals $3,2,1$. Represent a slot by a bit mask with bit $j-1$ for column $j$. Besides $(0,1,3,7)$ and the four alternatives from the upper bound, the only possible sorted list is $(0,3,3,5)$. The script checks four actual packings against all six lists. Each packing permits just the original graph and its own one of the four alternatives, even allowing permutations across all nine low positions in every tree. The proof for arbitrary widths and orders is the argument above.
