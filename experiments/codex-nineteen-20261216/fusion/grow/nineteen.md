# Three hubs with loads 10, 3 and 2

**Claim for review.** Every decomposition of $K_{18}$ into trees of
orders 2 through 18 can be changed into a decomposition of $K_{19}$
keeping their shapes and adding the following spanning tree. Give the
centre three neighbours carrying 10, 3 and 2 leaves respectively.
The [order-18 result](../../../../certificates/erdos-743-parity/README.md)
supplies the initial decomposition for arbitrary smaller requests.

The [general lift](README.md) gives the moves and a forest count used
here. We need a sharper argument for the two small loads, one of which
is odd. We will be free to decide which of the two old hubs gets two
leaves first.

## The first two spokes

Let $p(v)$ count the old colours at $v$, and call the set of labels
with $p(v)\ge8$ the set $H$. An old edge $ab$ has a unique colour
$c(ab)$. Use three distinct labels $y,v,w\in H$. Require $y$ to
supply the two edges $yv,yw$ in the sense of the general lift. Thus
$y$ is either a leaf in each of two different colours or has exactly
these two edges in one colour. Set

$$
A=c(yv),\qquad B=c(yw),\qquad C=c(vw).
$$

Introduce the new star at $x$ and relabel $y$ as $x$ in the supplying
colours. The new tree has $xy,yv,yw$, with all 15 other leaves at
$x$. The edges $xv,xw,vw$ now have colours $A,B,C$ respectively.

Before moving any leaves, form a list at $v$ and one at $w$.
At $v$ group $B,C$ and count the edges from $v$ to the 15 leaves
in each group. Call the group containing $B,C$ marked, even if it
has zero weight. At $w$ group $A,C$ instead and mark that group.
All other groups are single colours. Each list has total 15.

Call the choice **good** if both lists have at least seven positive
weights. At $v$ the general count gives at least $p(v)-2$.
To get the list from the original degrees, subtract one from $A$ for
$yv$, then subtract one from $C$ for $vw$ and group $C$ with $B$.
The first subtraction costs nothing in positive length if $v$ has
degree at least two in $A$. The same statement applies at $w$ with
$B$.

## A good choice exists

Suppose all choices fail. Distinguish the exceptional situation where
the order-two edge is internal to $H$ and at least one of its endpoints
has $p=8$.

* Two leaf occurrences of $y$ with neighbours in $H$ yield a good
  choice unless one uses the order-two edge and its other endpoint has
  $p=8$. Indeed a leaf's neighbour has degree at least two in a larger
  tree. Hence in the [forest count](README.md#counting-possible-centres)
  we have $F\le h$, or $F\le h+2$ in the exceptional situation, where
  $h=|H|$. Only the two endpoints of that edge can contribute extra.
* Consider an occurrence counted by $Q$. Here $A=B$, and $C\ne A$
  since a colour is a tree. If $v$ fails to have seven groups then
  $p(v)=8$ and $v$ is a leaf in both $A$ and $C$. Indeed if the
  first subtraction empties $A$, the second can lose a group only by
  emptying $C$. The roles of $v,w$ are interchangeable.
  Now take $v$ as centre, supplying the edges to $y,w$ as two leaves.
  This succeeds unless $C$ is the order-two colour and $p(w)=8$.
  Even then, if $w$ is internal in $A$, it succeeds. At $w$ the first
  subtraction empties $C$ but the second subtracts from $A$ and joins
  it to itself, leaving it positive. Thus failure requires both
  $v,w$ leaves of $A$, so $A$ is the unique order-three colour.
  Consequently $Q=0$ outside the exceptional situation and $Q\le1$
  in it.

Write $l=18-h$, $P=\sum_{v\in H}p(v)$, and use $\Phi$ from the
forest count. We have $P\ge170-7l=44+7h$, since the total number of
occurrences is 170. In particular $h\ge2$. Using (3) there and
$c\ge h/2$ gives

$$
44+7h\le P\le h(18-h)+h(h-2)/4+F+Q/2-\Phi.
$$

In the exceptional situation the endpoint with $p=8$ has $l$ edges
leaving $H$. At most seven can be set aside since one of its eight
occurrences is the order-two tree inside $H$. Thus $\Phi\ge l-7$.
The upper bound minus the lower is at most
$12.5h-3h^2/4-52.5$, whose maximum is $-5/12$.

Otherwise the difference is at most
$11.5h-3h^2/4-44=-(h-8)(3h-22)/4$. Only $h=8$ could work, at
equality. Then $c=4$, so the 28 edges within $H$ split into four
components on eight vertices each. They lie in different colours.
Equality in (3) with $Q=0$ forces $I=Z=0$. Thus each degree in these
components is 1 or 3. At each label the four odd degrees must add to
seven, which is impossible. This proves the existence of a good choice.

## Use two leaves first

Fix a good choice. In either list take a sum of two avoiding the marked
group, by one two or two ones. Such a sum always exists. If there are
at least three ones we can avoid any one of them, and with at most two
ones there must be at least two twos for a list of length at least
seven and total 15. Transpose $x,v$ in the chosen colours if using
the list at $v$, and symmetrically if using $w$.

Suppose we use $v$ first. Avoiding its mark keeps $xw,vw$ unchanged
and $xv$ is fixed as a pair. Thus the grouping $A,C$ at $w$ stays
in effect. For each transferred leaf $s$, subtract one from the
current group of $c(ws)$ and join that group with the group of
$c(vs)$, the new owner of $xs$. Here both colours $c$ refer to the
original edges. This is precisely the grouping for the second move,
since both $xs,ws$ now lie in old colours. A subset sum of three in
the resulting list completes the lift, leaving ten leaves at $x$.
At this second step any groups may be used.

Each subtraction and join loses at most one positive weight and at
most one weight of one. For the latter fact, merging two positive
weights $a,b$ after the subtraction replaces them by $a+b-1$,
including the case where one is 1. If a group is empty or the two
groups coincide there is just a decrement.

The second list now has sum 13 and at least five positive weights.
The only such list missing three is

$$
2,2,2,2,5.
$$

Indeed a one forbids both two and three, and at most two ones are
possible, giving sum at least $2+3\cdot4=14$. Without ones every
part is two or at least four. Six parts would need a three to reach
13. Five parts require a single five.

## Why one order succeeds

Suppose every first move fails in both orders. Then each original
list has exactly seven positive weights, since two operations have
to reduce its length to five. Each has at most two ones because the
final list has none. Moreover, if there are two ones, each operation
must remove a one. With a loss of positive length this simply deletes
a one from the multiset. Indeed the formula $a+b-1$ leaves the
other weight unchanged when one input is 1. The same holds when
a one is decremented to zero with no other positive input.

Each list therefore offers at least three **disjoint** first moves
avoiding the mark. Here disjoint means the candidate moves on that
side use disjoint groups and hence disjoint sets of leaves.

* With two ones the original list must have been $1,1,2,2,2,2,5$.
* With one one the other six weights sum to 14, so at least four are
  twos.
* With no one the list is six twos and one three.

In each case at most one of the twos is marked.

Consider any positive group at $w$ of weight $d$. Among the disjoint
first moves at $v$, at most $d+1$ can touch this group in the two
operations. At most $d$ use one of its leaves on the $w$ side. At
most one other uses a colour belonging to it on the $v$ side. This
last point also holds for the marked group $A,C$ at $w$, since no
first move at $v$ uses $C$. A group untouched in these two ways
retains its weight.

If $w$ has a one, at least one of three moves keeps it untouched,
contradicting the only failing list. By symmetry neither side has
a one. We now have at least **five** disjoint first moves at $v$.
At most four can touch the three at $w$. Keeping that three gives
the final contradiction, and proves the lift.
