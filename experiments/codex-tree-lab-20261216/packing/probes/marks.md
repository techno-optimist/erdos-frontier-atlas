# Testing all potential common leaves in linear time

The [block rule](pruning.md) for packing an even-order tree together with all smaller even stars in a half-complete graph involves trying many possible deletions. Here is an equivalent test using only constant-size tables at each vertex. It decides every possible common leaf in linear time overall. This bound is in the usual model with unit-cost operations on integers of order at most the input size.

For the edge or a common leaf next to a branch, the [positive proposition](middle.md) suffices. Otherwise root at the prescribed leaf $z$ and let $w$ be its degree-two neighbor. The block rule leaves exactly the edge $wz$. Delete that edge and its endpoints in advance, preserving the orientation from $z$. What remains must be cleared entirely by complete blocks. We will treat any even-order rooted forest $F$ in this situation. Each component root is understood to have a parent outside the forest that will be kept.

A block removes $q-1$ successive leaves, followed by a vertex with exactly $q$ children, all leaves, together with those children. Here a leaf means a vertex with no children, so a component root may itself become a leaf. All blocks have $q\ge1$.

## The criterion

Mark an independent set avoiding all roots of $F$. For each unmarked vertex $v$ let $h(v)$ count its marked children.

**Theorem.** Complete clearing is possible exactly when there is such a marking with at least $|F|/2$ marks and one of the following properties.

1. Every unmarked vertex has $h(v)=1$.
2. Some unmarked $d$ has $h(d)\ge2$, and every unmarked strict ancestor of $d$ has $h(v)\ge1$.

For necessity, mark the $q$ final children of the center in each block. This gives exactly half the vertices. Marked vertices have unmarked parents. If there are no preliminary deletions we get the first property. Otherwise take the center $d$ of the last block with $q\ge2$. Its ancestors cannot have been preliminary deletions, since they must outlast $d$ and all later blocks have $q=1$. This proves the second property.

The converse requires care because a preliminary deletion cannot take a vertex that still has descendants. We first handle the case with no unmarked vertex of zero marked children.

## Forests where every unmarked vertex has a marked child

Call such a marked forest supported, still requiring independent marks and unmarked roots. Define its surplus
$$
 s=\sum_{v\text{ unmarked}} (h(v)-1)
   =2\,\#\{\text{marks}\}-|F| .
$$
The equality holds because each mark has one unmarked parent.

**Leaf removal.** If $s>0$, we can remove one leaf and adjust the marks to keep the forest supported with surplus $s-1$. We can even avoid any one specified vertex and all its ancestors when choosing the leaf.

Indeed, take a deepest unmarked vertex with at least two marked children. Choose one of those children whose subtree avoids the specified vertex. Descend from this child along an alternating path until reaching a marked leaf. At marked vertices with children we may choose any child. At intervening unmarked vertices there is a unique marked child by the depth choice. Remove the final leaf and reverse the marks on the rest of the path starting at the chosen child, excluding the initial unmarked vertex. That initial vertex still has a marked child. Each formerly marked vertex on the remaining path has gained a marked child, and the newly marked vertices have no marked neighbor. The number of marks drops by one, as claimed.

**Clearing lemma.** A supported forest can be cleared together with any $r$ additional loose leaves outside it, where $0\le r\le s$ and $r\equiv s\pmod2$. The loose leaves have no descendants and their parents are kept. They are used only as preliminary deletions.

Prove this by induction on the forest order. The empty case is immediate. For at least two components, assign the $r$ leaves greedily up to each component's surplus. At most one component receives a positive number less than its surplus. The number of components with an assignment of parity different from their surplus is even. Pair these components. In each pair one has zero assigned and odd surplus. Use the leaf removal just proved there, supplying that leaf as one more preliminary deletion to the other component. The new assignments satisfy both the bounds and the parity conditions. Apply induction within the components, clearing the recipient of any such leaf before the remainder of the donating component.

For a single tree let its root have $h\ge1$ marked children. On removing the root and those children from consideration temporarily we have a supported forest $G$ of surplus $s'=s-(h-1)$. After clearing $G$ we may clear the root and its $h$ leaf children with any $b$ loose leaves satisfying $0\le b\le h-1$ and $b\equiv h-1\pmod2$. Use $q=(h+b+1)/2$ and delete $h-q$ children and the $b$ loose leaves first.

Split the $r$ leaves between $G$ and the root with bounds $s'$ and $h-1$ and their corresponding parities. These possible sums run by twos from the sum of the two parity bits to $s$. Thus this works except when $r=0$ and both bounds are odd. In that exception $h\ge2$. Choose one odd-surplus component of $G$. Clear the rest of $G$ by induction, since its total surplus is even. At least one marked child of the root is now a leaf outside the chosen component and is not its ancestor. Use this leaf to clear the chosen component by induction. The root now has $h-1$ leaf children, an odd number, and can be cleared. This proves the lemma and also suffices for property 1.

## Making use of the path in property 2

Keep the marks on the path from a component root down to $d$, and on all children of path vertices. Every marked child off the path has only unmarked children. Retain the path and its marked children as the beginning of a supported forest $G_0$. Every component still outside this part has an unmarked root, including the components originally disjoint from the path.

Inside each outside component maximize the number of marks subject to the root being unmarked. This cannot decrease the total. Here is a useful way to do it. Starting at the leaves, provisionally mark a vertex exactly when it has no provisionally marked child. Then erase the root mark, if present. This gives a maximum independent set under the restriction. Indeed, for each subtree let the gain be the difference in maximum sizes between allowing and forbidding its root. The gain equals the positive part of one minus the sum of child gains, hence is zero or one. Provisional marks are exactly the vertices of gain one. Taking all of them except the component root gives the optimum, as can also be seen by summing the gains at all nonroot vertices.

Every unmarked vertex in these components now has a marked child except possibly a component root. Join the supported components to $G_0$ in their original positions. The result is supported, of surplus $s_0\ge1$ thanks to $d$. Each exceptional root $x_i$, $1\le i\le t$, has a supported forest $G_i$ of proper descendants with surplus $s_i\ge0$. Each $x_i$ is either a root of the original forest or attached directly to the retained path or one of its marked children. The total number of marks gives
$$
 s_0+\sum_{i=1}^t s_i-t\ \ge\ 0,
 \qquad s_0+\sum_{i=1}^t s_i-t\ \equiv\ 0\pmod 2.
$$

Write $B$ for the path and its marked children, and $W$ for the other supported components of $G_0$ before they were joined to $B$. Thus $s_0=s_B+s_W$, with $s_B\ge1$. The roots $x_i$ are attached to $B$ or are roots of the original forest. None is attached to $W$. We first clear the $G_i$ for $i>0$, accumulating loose leaves $x_i$.

First take the $G_i$ of zero surplus. They clear without loose leaves. At each further step write $p$ for the loose leaves accumulated so far. Use as many of them as possible up to $s_i$ with the parity of $s_i$ to clear $G_i$. Then $x_i$ becomes one new loose leaf.

The only problem in taking that step is $p=0$ and $s_i$ odd, which can occur only at the very start. If another positive-surplus $G_j$ remains, take one leaf there by the leaf removal rule, reducing its surplus by one. Use that leaf to clear $G_i$, and process $G_j$ next if it now has zero surplus. If there is no other $G_j$, we have $t=1$ and $s_0$ is positive and even. If $W$ has positive surplus, use one leaf from $W$ by the same rule to clear $G_i$. If $W$ has zero surplus, clear it independently first. In that case one of the at least two marked children of $d$ avoids the attachment of $x_i$ and is a leaf. Use that leaf to clear $G_i$ instead. In either case the remaining $G_0$ still has surplus at least one.

To verify the count, when $p\ge s_i$ the new number is $p+1-s_i$. Otherwise it is at most two. Once it is at most two in the positive-surplus phase, it stays at most two, including the possible single newly zero surplus immediately after borrowing a leaf. Thus at the end either all steps used their entire surplus normally, leaving $p=t-\sum_{i>0}s_i\le s_0$, or $p\le2$. In all cases $p$ has the parity of the remaining surplus of $G_0$, since every block removes an even number of vertices. This surplus is positive, so the parity also gives the required upper bound in the $p\le2$ case.

Next clear $W$. All $p$ loose leaves are external to it. Use as many as possible up to $s_W$ with the correct parity. If $p\ge s_W$, this leaves $p-s_W\le s_B$ loose leaves. Otherwise it leaves zero or one, which also suffices since $s_B\ge1$.

The exception is $p=0$ with $s_W$ odd. In this case $d$ still has at least two marked children, because a previous use of such a leaf required clearing $W$ entirely. Clear all of $W$ except one component of odd surplus. One of those marked children is now a leaf outside and not above that component. Use it to clear that component. This leaves $B$ supported with even surplus, so it clears by the lemma.

## Leaves attached to the path

It remains to handle $B$ with $p\le s_B$ loose leaves of the same parity as $s_B$. Their parents can be in $B$, so we cannot simply invoke the clearing lemma with all of them as external leaves.

Process the unmarked vertices along the path from the bottom upward. Each such vertex $v$ and its $h\ge1$ marked children form one group. We keep the invariant that the number of loose leaves is at most the sum of the remaining $h-1$ and of the same parity. At a step call the number of loose leaves $p$. Mark every loose leaf attached directly to the current unmarked center $v$ and add it to its group, increasing $h$ while reducing $p$ by the same amount. This preserves the invariant. Let $a$ be the number of loose leaves below the marked children of $v$. Its group is the lowest one remaining, so each of these leaves is attached directly to a marked child.

* If $a\le h-1$, use the largest $b\le\min(p,h-1)$ with $b\equiv h-1\pmod2$, taking all $a$ internal leaves first and then $b-a$ others. After deleting these $b$ leaves, all $h$ children are leaves. Clear the group in that same block by taking $q=(h+b+1)/2$ and deleting $h-q$ children as the remaining preliminary deletions. The remaining count is either $p-(h-1)$ or at most one and has the required parity, so the invariant persists. The only difficulty is when $p=a<h-1$ with the wrong parity, so that no such $b\ge a$ exists. In this case use $b=a+1$, borrowing one marked leaf from above as explained below.
* If $a\ge h$, keep $v$ as one new loose leaf. Clear all its children and their leaves, using one extra outside leaf if $a-h$ is odd. To see why this is possible, let $j$ children have positive numbers of leaves. They and their leaves form a supported forest of stars, with the children as unmarked roots and the leaves marked, of surplus $a-j$. The other $h-j$ children are loose leaves. Their number plus the possible extra leaf is at most $a-j$ and has the correct parity. Apply the clearing lemma. If no outside loose leaf is available for the required extra leaf, borrow a marked leaf from above.

For the second case write $e\in\{0,1\}$ for the parity of $a-h$. With no borrowing the new count is $p-a-e+1\le p-(h-1)$. With borrowing it is $p-a+1$, and one unit of surplus above is spent as well. This is allowed since borrowing requires $a\ge h+1$. Parity is preserved in either case.

Borrowing in both cases occurs only when $p=a$, so there are no loose leaves elsewhere. In the first case the sum of the $h'-1$ above is odd by the invariant. In the second it is at least $a-(h-1)\ge2$. Thus some higher group has $h'\ge2$. One of its marked children lies off the path toward $v$ and is a genuine leaf. Using it decreases that group's size and surplus by one while leaving it supported. In the first case all loose leaves disappear and the surplus above becomes even. This justifies both uses of borrowing.

After the last group the invariant leaves no loose leaves. This finishes the proof.

## Implementation

At each subtree store its maximum mark count for each pair of bits recording the root mark and whether a path as in property 2 can start there. In the latter flag a marked root is permitted, since the path condition restricts only unmarked ancestors. Combine child tables while retaining the marked-child count capped at two and the logical OR of the child path flags. A vertex transmits a child's path if marked or if it has a marked child. An unmarked vertex with two or more marked children can start a witness itself. Keep separate feasibility bits for property 1. At forest roots require unmarked vertices.

For all anchors at once, put one table on each directed edge $x\to w$. It describes the component rooted at $x$ when $xw$ is cut. Starting with any temporary rooting of the tree, compute the tables toward the root in reverse order. Then handle each vertex in forward order, when all incoming tables are available. Combining children's information is associative. Add counts capped at two, take the OR of the path flags, and maximize the sum of scores for each resulting pair. The analogous combination for property 1 keeps the possible counts up to one. Thus prefix and suffix tables along a vertex's neighbor list give the combined information excluding any one neighbor, using only linear work in the degree for all exclusions. Adding the vertex itself gives the outgoing tables.

When the leaf $z$ has degree-two neighbor $w$ and $x$ is the other neighbor of $w$, use the single table $x\to w$. Its tree has $|F|=n-2$ vertices and the root must be unmarked. The sum of degrees is $2n-2$, so the two passes take linear time and space.

[marks.py](marks.py) implements this test. Run `python3 -IB marks.py` for comparison with the [explicit block search](pruning.py) at every leaf of each unlabelled tree of even order through 16.

A [separate check](forest_check.md) enumerates rooted forests directly. Try the [interactive editor](leaf.html) to move a tip, or run `node leaf_check.js` for its [edge replay](leaf_check.js). The editor rebuilds the decision table for each selected root. Its separate block search constructs actual placements and can cost more time than the decision alone.

## A third obstruction at order 36

The [two explicit families](pruning.md) do not exhaust the possibilities. Start with edges $01,02,03,34,45$. At each of vertices $1,2$ attach three paths of length three. At each of $3,5$ attach two paths of length three. All ten paths use fresh vertices. This gives $6+30=36$ vertices. Adjacent branch vertices rule out the bipartition condition, and the five branch vertices rule out the three-way triangle condition. Both the marking test and the original block search find no common leaf. The ordinary packing is verified separately in the same replay.

Run `python3 -IB marks.py --through36` to include the next two orders of the [compressed census](middle.md), using the marking test for the candidates. At order 34, 14,906 candidates yield 1,552 bipartition failures and 41 triangle failures, with no others. At order 36, 40,036 candidates yield 3,294 bipartition failures and 68 triangle failures, with one other. Thus the example is the first additional obstruction by order and is unique at its order up to isomorphism.
