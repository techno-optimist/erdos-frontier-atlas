# Many prescribed leaf positions from a triangular assignment

Fix $d\ge2$. In a list with one tree $T_i$ of each order $1\le i\le n$,
give every tree of order $i\ge2$ a root and call it mark 1.
Also give it distinct marks $2,\ldots,\min(d,i-1)$, all different
from the root. We call the marks with number $h$ a column.
The singleton is set aside.

We seek an edge partition of $K_n$ in which the labels used within
each column are distinct. In fact we will arrange that the sets of
unused labels in the columns satisfy
$$
      S_1\subset S_2\subset\cdots\subset S_d,\qquad |S_h|=h,
$$
with $S_1$ the label of the singleton. This includes a [rooted
packing](rooted.md) and strengthens the [two-mark requirement](rooted-double.md)
to any number of columns.

## A family with arbitrarily many internal vertices

Suppose $n$ is a multiple of $d$ and group the orders in consecutive
blocks of $d$, starting with $1,\dots,d$.

* The first block consists of stars. Give each an arbitrary root
  and choose its remaining marks at distinct leaves other than
  the root.
* In each block $b\ge2$ choose any one integer $0\le a\le b-2$,
  common to that block. To form the tree of order $i$ in that block,
  start with a star on $i-da\ge d+1$ vertices. Mark the root anywhere
  and the other $d-1$ marks at distinct leaves other than the root.
  Attach $a$ new leaves at **each** of the $d$ marks.

**Theorem.** Every such list has a packing with the nested unused
sets above. The number of blocks and the parameter $d$ are unrestricted.

For example, take the root to be a leaf in the initial star, choose
$d-1$ other leaves, and attach $a>0$ leaves at each marked vertex.
The resulting tree has diameter four and $d+1$ nonleaves. The
root may be any of the $d$ equivalent outer nonleaves.

## Proof

In the first block alone take host labels $x_1,\dots,x_d$. Place the
star of order $d-j+1$ at $x_j$ with all later labels as leaves.
Assign its root $r_j$ in the order $j=d-1,\dots,1$. Begin with
$x_d$ available. A center root takes $x_j$ and leaves the available
label unchanged. A leaf root takes the available label, making
$x_j$ available. At the end give the remaining label $s'$ to the
singleton. In row $j$, give mark $h\ge2$ the label $r_{j+h-1}$
whenever $h\le d-j$. These labels are distinct leaves in their row,
different from its root. The unused sets are
$\{s',r_1,\dots,r_{h-1}\}$.

For the induction step take the **highest block with $a=0$**.
It exists beyond the first block since $b=2$ forces $a=0$.
Write $k$ for its largest order. Omit that block and, in each larger
tree, remove one leaf at each mark. No marked vertex is deleted.
The remaining list has $n-d$ rows of the stated kind. Each block
above the cut moves down one block and its parameter drops by one.

Pack the smaller list by induction. Write its nested unused sets as
$S_h=\{s_1,\dots,s_h\}$. Introduce $d$ fresh vertices $x_1,\dots,x_d$.
Restore each deleted leaf at mark $j$ at the vertex $x_j$. These
edges are distinct by the column condition.

For each $j=1,\dots,d$, the remaining edges from $x_j$ to old labels
number $(n-d)-(n-k)=k-d$. They include all edges from $x_j$ to
$S_j$. Give these edges and the edges $x_jx_\ell$ for $\ell>j$ to
the star of order $k-j+1$ centered at $x_j$. This partitions the
edges correctly. It remains to assign the marks.

Use the same root algorithm as before, now starting with $s_1$ and
running $j=d,\dots,1$. The available label is always $s_1$ or a later
fresh label, hence always an available leaf. Call the roots $r_j$
and the final singleton label $s'$. For row $j$, assign its remaining
marks $2,\ldots,d$ in order along the following list of $d-1$ labels:
$$
                   r_{j+1},\ldots,r_d,\ s_2,\ldots,s_j .
$$
Every label in the list is a leaf of that star. None is its own
root. Reading vertically, column $h\ge2$ uses
$$
                   r_h,\dots,r_d,\ s_2,\dots,s_h .
$$
They are all distinct and the old labels among them belonged to
$S_h$, since the new roots lie in $\{x_1,\dots,x_d,s_1\}$.
The new unused sets are again $\{s',r_1,\dots,r_{h-1}\}$.
This proves the theorem.

## Prescribing $d$ common vertices

Add one leaf at every marked vertex of every original tree.
For each $h$, require that the leaves added at mark $h$ all land at a
single common vertex $y_h$, with the $d$ vertices $y_h$ distinct.
The column condition gives this simultaneously. For the small orders
$i\le d$ we have obtained sizes $2i-1$, while for $i>d$ the new sizes
are $i+d$. Exactly the even orders $2,4,\dots,2d$ are missing.
Fill order $2h$ by a star at $y_h$ with leaves the $h$ labels in $S_h$
and the $h-1$ earlier vertices $y_1,\ldots,y_{h-1}$. All and only
the remaining edges are used.

## Checks

Run `python3 -IB rooted_blocks.py` to [build and verify the lists](rooted_blocks.py).
The checks cover all parameter and root choices at $(d,n)=(2,10),(3,12),(4,12)$,
counting the order-two edge just once. There are $14,336$ such lists of
choices. An additional $405$ fixed-seed tests reach $d=10$ and $n=90$.
They check every original edge, the nested spare sets, the placement of
all marks, and every edge after adding the $d$ common vertices.
