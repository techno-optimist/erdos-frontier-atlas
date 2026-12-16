# A prescribed leaf in every tree

Give each $T_i$ of order $i=1,\dots,n$ an arbitrary root. Can we partition
the edges of $K_n$ into copies of the $T_i$, with **all root images
distinct**? Call this a rooted packing. A global permutation of the host
can then send the roots to any prescribed distinct labels.

Equivalently, in a list of orders $2,\dots,n+1$, mark a leaf in each
tree. Can all the marked leaves land at one common vertex in a packing
of $K_{n+1}$? Delete those leaves and root each remainder at its former
neighbor. Reattaching at one new vertex uses every edge there exactly
once if and only if the root images are distinct. In the reverse direction,
all $n$ edges at the common vertex are already accounted for. Every
rooted input arises this way.

Orienting each tree toward its root and putting a loop there gives
the complete labeling of [Chalise, Clark and Gnang, Definition 1.6
and Theorem 1.9](https://arxiv.org/pdf/2410.13840v2#page=3).
Their claimed general proof was [withdrawn](https://arxiv.org/abs/2410.13840)
for an error in the proof of Lemma 3.10. We do not use it.
[Gyárfás and Lehel, Theorem 1](https://users.renyi.hu/~gyarfas/Cikkek/10_GyarfasLehel_PackingTreesOfDifferentOrderIntoKn.pdf)
prove ordinary packing for lists with at most two nonstars.
Here is a constructive result with the additional root condition.

**Theorem.** Every rooted list with at most one nonstar packs.
In particular, the marked-leaf version holds if all but at most one
of the trees become stars upon deletion of their marked leaf. The latter
allows arbitrarily many subdivided stars with one arm extended by one edge
and its tip marked. The exceptional tree and its marked leaf are arbitrary.
By convention orders one and two count as stars.

## Reducing the order

Whenever $T_n$ is a star, rooted packing is equivalent to the same
question on the smaller list. Introduce a fresh center. If the root is
a leaf, use the singleton's current label for that leaf and move the
singleton to the center. A center root needs no adjustment. Conversely,
after removing the spanning star no other edge can touch its center.
Move the singleton if necessary. This also shows that any failure of the
general rooted question would persist at every larger order.

It suffices to treat arbitrary $T_n=T$ rooted at $r$, with only stars
below it. We can assume $n\ge3$.

## Why the order matters

Order $V(T)$ as $x_1,\ldots,x_n$, with every prefix connected.
Each $x_j$ for $j\ge2$ has exactly one earlier neighbor $p_j$.
For $j\ge3$, put the star of order $j-1$ at $x_j$, with leaves
all earlier vertices except $p_j$. Every edge of $K_n$ is accounted
for by its later endpoint. This also describes all such ordinary
packings up to the singleton. Indeed the center of the star of order
$n-1$ must be a leaf of the spanning tree, using up its last available
edge. Peel it off and repeat. At order two either endpoint can be called
the center.

Use each center-rooted star's own center. Treat the order-two star as
leaf-rooted. List the **free positions**
$$
f_1=1,\quad f_2=2,\quad f_3<\dots<f_m
$$
where the positions from the third onward are exactly the $j$ with a
leaf-rooted star at $x_j$. Write $e_i=x_{f_i}$.
The star at $e_i$ for $i\ge3$ needs a root among the unused earlier
free labels, excluding its parent $p_{f_i}$ and the reserved label $r$.
The singleton gets the final unused label.

Two sufficient conditions on the order will be useful.

* If $r=e_1$, it suffices that consecutive terms in
  $e_2,\ldots,e_m$ be nonadjacent in $T$. Give the star at $e_i$
  the preceding free label $e_{i-1}$.
* If $r=e_k$ with $k\ge3$, require that when $k<m$ the parent of
  $e_{k+1}$ be $r$ and consecutive terms in
  $e_{k+1},\ldots,e_m$ be nonadjacent. For $3\le i\le k$ there
  are always two unused earlier free labels, of which at most one
  is forbidden. Use either allowed one. At $i=k+1$ the single
  remaining earlier choice is legal since its only possible obstruction,
  the parent, was reserved for $T$. Thereafter use $e_{i-1}$.
  When $k=m$ only the two-choice part is needed.

## Choosing the order

Call the components of $T-r$ branches. Within each branch fix any
connected order starting at the neighbor of $r$. Write $L$ for the
largest branch size and $M=n-1-L$ for the total size of the others.
Let $q=m-1$.

**Case $q\le 2M+1$.** Start with $r$. Color the $q$ positions
$f_2,\ldots,f_m$ by branches, with no repeated color in consecutive
terms of this subsequence and using each branch at most its size.
Here are explicit details of the shuffle.

Cap every branch size at $h=\lceil q/2\rceil$. The capped capacities
still sum to at least $q$. If the largest reaches the cap, the others
supply at least $\lfloor q/2\rfloor$ even after capping. Otherwise no
capacity is lost. Take any counts up to the caps totaling $q$.
Sort colors by decreasing count and put their copies in blocks into
subsequence places $1,3,5,\ldots$ then $2,4,6,\ldots$. Adjacent places
are filled $h$ or $h-1$ steps apart. A collision requires a block of
length at least $h$ crossing the odd-even boundary. Every block of
length $h$ comes first and fits wholly on one side of that boundary.

Fill the other positions with remaining branch colors in any order.
Consume each branch in its fixed internal order. Consecutive free labels
from $e_2$ onward lie in different branches and hence are nonadjacent.

**Case $q>2M+1$.** Put $k=m-2M\ge3$ and place $r$ at $f_k$.
Before it put $f_k-1$ vertices of a largest branch $A$ in its fixed
order. This works since $2M$ free positions remain after $r$, giving
$$
 f_k-1\le n-1-2M=L-M.
$$
At the first, third, and subsequent odd-numbered free positions after
$r$, use the $M$ vertices of all other branches, one branch at a time
in its fixed order. Use the remaining vertices of $A$ in order at all
other positions after $r$. Prefixes stay connected. If $M>0$, the first
free vertex after $r$ has parent $r$ and successive free vertices
thereafter alternate between the other branches and $A$. For $M=0$
there is no suffix to check. This proves the theorem.

The implementation [rooted.py](rooted.py) constructs these placements
and checks the edges and designated roots directly. The finite test
illustrates both branches of the proof.
Run `python3 -IB rooted.py` for orders $3\le n\le9$ with every
unlabeled rooted $T_n$ (generated by multisets of rooted subtrees) and
all center/leaf choices at orders $3,\dots,n-1$. The $22,958$ placements
split into $9,244$ in the first case, $4,405$ in the second with $M>0$,
and $9,309$ with $M=0$.
