# Two sets of distinct representatives for double stars

A **double star** has an edge joining two centers with one or more
leaves at each center. A side consists of a center and all its leaves.
Stars and double stars are precisely the trees of diameter at most
three. Consider one tree $T_i$ of each order $1\le i\le n$, with an
arbitrary root in each.

**Theorem.** If every $T_i$ has diameter at most three, the list has
a [rooted packing](rooted.md) in $K_n$. The roots may be centers
or leaves in any combination.

In fact, mark a second vertex $p_i$ in each tree of order $i\ge3$.
In a double star use the center on the side opposite the root. In a
star use any leaf other than the root. The packing can meet all three
conditions simultaneously.

1. The $n$ root images are distinct.
2. The $n-2$ second marks for $n\ge2$ have distinct images.
3. None of the second marks lands at the image of the singleton $T_1$.

A second mark may coincide in the host with another tree's root.
These additional marks let us attach all required leaves in parallel.

## Construction

For $n\le2$ the claim is immediate. Take $n\ge3$ and let $k$ be
the largest order of a star in the list. In particular $k\ge3$.
Set $T_k$ aside. In each $T_i$ with $i>k$ delete one leaf attached
at $p_i$. The root survives since it lies on the other side. If this
deletes the last leaf on the marked side, $p_i$ itself becomes a
nonroot leaf of the resulting star. In every case the two specified
vertices are still valid for the reduced tree. We now have a list
of orders $1,\ldots,n-1$.

Apply induction. The old host has $n-1$ labels and $n-3$ distinct
second-mark images. The two unused labels in that column are the
singleton label $s$ and one other label $t$.

Add a fresh host vertex $x$ and restore all deleted leaves there.
Their attachment edges are distinct by the second-mark condition.
The $n-1-(n-k)=k-1$ edges at $x$ still available include both $xs$
and $xt$. Put $T_k$ on these edges with center $x$. If its root is
the center, leave the singleton at $s$. If its root is a leaf, put
that leaf at $s$ and move the singleton to $x$. In both cases put
$p_k$ at $t$. All three requirements are preserved. This completes
the induction.

## Consequence for prescribing a common leaf

Take one tree of each order $2,\ldots,n+1$ and choose one leaf in
each. If deleting each chosen leaf leaves diameter at most three,
all the chosen leaves can simultaneously land at one common vertex
of $K_{n+1}$. This follows by rooting at their former neighbors
and [reattaching](rooted.md).

The conclusion allows every choice of leaves for any list of stars
and double stars. It also permits diameter four. For instance, start
with a path on three vertices, hang positive numbers of leaves at
both ends and any number at the middle, and require exactly one
leaf at one of the ends. Mark that sole leaf. Every order large
enough can use such a tree.

The second-mark avoidance condition explains why the proof skips
order two. For a spanning star rooted at a leaf, its center must
be the singleton label, since every smaller nontrivial tree avoids
that center. Even with two labels, putting the second mark of $T_2$
at the endpoint other than the root would force it to be the singleton.

## Two prescribed leaf positions

One can also increase **each** order by two and prescribe two common
leaf positions. For every $i\ge3$, extend $T_i$ by a red leaf at its
root and a blue leaf at $p_i$. Add trees $T'_2,T'_3,T'_4$ equal to an
edge, a three-vertex path and a four-vertex path respectively. Then the
resulting list of orders $2,\ldots,n+2$ packs with **all red leaves at
one host vertex $x$ and all blue leaves at a different vertex $y$**.

Indeed, add $x,y$ to the packing of order $n\ge3$. Use the indicated
edges for orders five and up. Write $s$ for the singleton label and
$a,b$ for the images of the root and other endpoint of $T_2$.
Among old labels the two unused second marks are $s,t$. All remaining
edges, including the original edge $ab$, partition exactly as
$$
                 T'_4=b-a-x-y,\qquad T'_3=x-s-y,\qquad T'_2=y-t.
$$
Coincidences between $t$ and $a,b$ are harmless. This two-position
form includes lists of double stars of every order from five onward
with a designated red and a designated blue leaf on opposite sides,
provided the red side has at least two leaves. Deleting the two leaves
then gives the permitted two marks, even if the blue side had just one
leaf.

## Finite check

Run `python3 -IB rooted_double.py` for [the constructor and verifier](rooted_double.py).
For each order $i\ge3$ there are $2(i-2)$ rooted inputs up to isomorphism.
Specify the number $0,\ldots,i-3$ of leaves on the opposite side, using
zero for a star with its second mark counted separately, and choose
whether the root is a center or leaf. Testing all lists through final
order eight gives $50,363$ cases including the base at order two.
The verifier checks the edges, root locations and the second marks.
