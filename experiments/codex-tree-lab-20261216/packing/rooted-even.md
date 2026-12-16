# Prescribe every root of one parity

Consider a list $P_1,\ldots,P_{2m}$ with a prescribed root on each path.
At [odd final orders](path-offsets.md) every choice of roots works.
Here is an infinite family at even final orders.

**Theorem.** Either of the following conditions guarantees a
[rooted packing](rooted.md) into $K_{2m}$.

* Give all even-order paths arbitrary roots. On every odd-order path
  except the singleton put the root at a common distance $p-1$
  from an end, with $p=1,2,3$.
* Give all odd-order paths arbitrary roots. On every even-order path
  put the root at a common distance $p-1$ from an end, with $p=1,2$.

Thus one can prescribe every even-order root even when all odd orders
must use endpoints. There is also a construction with all odd orders
using a neighbor of an endpoint, and another with all using the vertex
two steps from an endpoint. In the third case the order-three path
uses an endpoint.

## 1. Two choices of displacement

For $m\le6$ one can [check the cases directly](even.md). We prove
the first case for larger orders and then reverse the roles. Suppose
$m\ge7$. Use the [projected paths and independent switches](rooted-lifts.md)
with the label $\infty$ deleted. Each of the $m$ Hamilton paths on
$2m$ labels visits the classes
$$
             i+b_1,\dots,i+b_m,\ i+b_m,\dots,i+b_1,
      \qquad b_j=(-1)^{j+1}\lfloor j/2\rfloor\pmod m,
$$
using opposite copies on the reflected half. Positions start at 1.
We can choose the signs as in the lifting construction to partition
all edges of $K_{2m}$.

For $0\le a<m$ cut a Hamilton path after $2a$ edges. The first
fragment has order $2a+1$. For $a>0$ put its root at position $p$,
with displacement $A=b_p$ from the starting class $i$. At $a=0$
the first fragment is discarded. We will use the singleton at the end.

The second fragment has order $2m-2a$. Its prescribed root has an even
distance $2v_a$ from one of its endpoints and an odd distance from
the other, with $0\le v_a\le m-1-a$. Its two possible positions on
the Hamilton path and the resulting displacements are
$$
 \begin{array}{c|c}
 \text{position}&\text{displacement modulo }m\\ \hline
 2m-2v_a & v_a\\
 2a+1+2v_a & v_a+a .
 \end{array}
$$
This follows immediately by folding the position into the first half.
If $p=3,a=1,v_1=0$, require the first option. This avoids the only
possible collision of the two roots at the cut.

## 2. Selecting displacements

Choose one displacement $D_a$ per second fragment so that $\sum_a D_a=0$
modulo $m$.

* For odd $m$, take all first options and adjust the sum by changing
  some to second options. All increments $2,\ldots,m-1$ are available.
  To obtain 1 add the two increments 2 and $m-1$.
* For even $m=2r$ require additionally that at most one of the
  $D_a$ with $a>0$ equal $A+r$ modulo $m$. For $a>0$ outside
  $\{r,r+2,\ldots,2r-1\}$, choose any option avoiding this residue.
  The possible forced choice at $a=1$ is 0 and is safe. For $a\ge r+2$
  neither option can give $A+r$, since $A$ is $-1,0$ or 1 and
  $v_a\le r-3$. Leave both options available also at $a=r$,
  where one hit is allowed. We can now adjust the sum using
  increments $-1,-2,\ldots,-(r-2)$ and $r$ modulo $2r$.
  The first group gives every integer from $-(r-2)(r-1)/2$ to 0.
  The optional $r$ completes all residues since $r\ge4$.

By the [Hall assignment](path-offsets.md), there is a permutation of
starting classes $i_a$ such that the $i_a+D_a$ are distinct.
The $m-1$ first-fragment roots are also in distinct classes $i_a+A$.
Give the former roots sign 0 and the latter sign 1. This would leave
just one unused actual label for the singleton.

## 3. Lifting the signs

It remains to show the signs can be obtained in a decomposition.
When $a>0$ and the two classes agree, the physical positions are distinct
by the cut restriction. They must be the two reflected occurrences, so
the desired relative sign is automatic. Otherwise we need one binary
equation per such row. As in the [lifting proof](rooted-lifts.md)
its support is the interval of projected edges between position $p$
and the folded position of the second root. Row $a=0$ has no equation.
If these intervals are independent over $\mathbb F_2$, the equations
are solvable and initial signs fix the absolute choices.

For even $m$ the only other projected path sharing any one of a path's
edges is its reverse, at displacement $m/2$. Any dependence must contain
two intervals having identical edge sets there. The two prescribed
positions $p$ are reflected across the path, at distinct vertices since
$m$ is even. Hence the common interval has precisely these two vertices
as endpoints. In both rows this would require $D_a=A+m/2$.
We allowed at most one such row.

For odd $m$, order the paths in steps of $1/2$ modulo $m$.
A dependence must have a first path in some consecutive segment,
since at least one path has no equation. Its interval has no
odd-position edge, which would need to be repeated in the preceding path.
Thus the interval is a single even edge. The only such edge incident
to $p\le3$ is edge 2 when $p=2$ or $3$. Its repetition is edge $m-2$
on the following path. This must be the **only** odd-position edge
of that next interval, since the first interval had just one edge.
But $m-2\ge5$ and an interval incident to $p\le3$ reaching that edge
also includes edge 3. This contradiction proves independence and the
first case.

## 4. Arbitrary roots at the odd orders

Use the same cuts. Put the second-fragment roots at position $p$
from the right, so they are all in distinct classes $i+A$.
In each first fragment with $a>0$ let $q_a$ be the position from
the left of the desired root when using the nearer end, so
$1\le q_a\le a+1\le m$. There is no collision at the cut because
the second root has physical position $2m+1-p>m$.

For even $m$ we need at most one first root whose folded position is
$m+1-p$. For $p=1$ this can occur only at $a=m-1$. For $p=2$ it
can occur only at $a=m-2,m-1$. In the latter row, if $q_a=m-1$,
reverse the first fragment. This changes the physical position to
$m+1$, folding to $m$. It is still strictly before the second root.

Use the displacement of each chosen first root, adding one dummy
displacement at $a=0$ to make the sum zero. Hall's assignment makes
all first-root classes distinct. Give them sign 1 and the second
roots sign 0. In all the relative sign equations the intervals are
again incident to position $p$ on the projected path. For even $m$
the adjustment above excludes equal intervals in opposite paths,
and for odd $m$ the same first-interval argument applies. This proves
the second case.

## Construction and replay

Use `python3 -IB rooted_even.py` for [the constructor](rooted_even.py).
For $m\ge7$ the short displacement adjustment, Hall assignment and
binary edge switches take $O(m^2)$ label operations together. The
smaller cases use direct row search. Every output is checked against
all prescribed roots and all edges of $K_{2m}$.

Testing every even-order root up to reversal and each $p$ separately
through $n=14$ gives $17,739$ cases. Reversing the roles of the two
parities adds $11,826$ cases. These counts include coincidences
between $p$ choices in tiny orders. The program tests all $120,960$
displacement lists and $p$ choices at $n=16$, and constructs $540$
additional fixed-seed placements through $n=200$.
