# A forced order on the smaller stars

Here is a stronger obstruction to the [common-leaf induction](middle.md) in half-complete tree packing. Let $H_{2m}$ have labels $0,\ldots,2m-1$, with distinct labels adjacent if their sum is less than $2m$. We want a partition into an arbitrary tree $T$ on $2m$ vertices and stars on $2m-2,2m-4,\ldots,2$ vertices. Requiring one vertex to be a leaf in every tree is exactly the restriction imposed by extending a packing in $H_{2m-1}$ by one common vertex.

**Theorem.** Suppose $T$ has a branch vertex, meaning a vertex of degree at least three. Suppose one class of its bipartition contains all its leaves, the other contains all its branch vertices, and every leaf has a degree-two neighbor. Then there is no common-leaf packing.

The obstruction applies, for example, to any odd number of odd-length arms at one hub when each length is at least three. It also permits several hubs, as long as the paths between hubs have even length and the terminal paths have odd length at least three.

## A tight count

Let $z$ be the common leaf. The $m$ incident edges used by the trees are all the host edges there. Thus $z$ has label $m$ or $m-1$, which are interchangeable. Use label $m$. The clique $C$ consists of labels $0,\ldots,m-1$. The independent set $L$ consists of the low vertices of ranks $r=1,\ldots,m$, with labels $2m-r$. Rank $r$ sees precisely the first $r$ clique vertices.

Write $w$ for the neighbor of $z$ in $T$. Each smaller star needs a different center in $C$, since each takes a different edge from $z$. For the two-vertex star count the other endpoint as center. The centers therefore exhaust $C\setminus\{w\}$.

Take the $k$ largest smaller stars, with centers $S$, where $0\le k\le m-1$. Let $t$ be the first clique label absent from $S$. When $S$ is deleted, any surviving edge of $T$ lies among the $m-k$ remaining clique vertices and the $m-t$ low vertices of ranks greater than $t$. These vertices induce a forest, so there are at most $2m-k-t-1$ such edges. Thus $T$ uses at least $k+t$ edges incident to $S$. Now count all available edges incident to $S$, with internal clique edges counted once. The sizes of the stars imply

$$
 k(2m-2-k)\ \le\
 k(2m-1)-\sum_{v\in S}v-\binom{k}{2}-k-t .
$$

This gives $\sum_{v\in S}v\le \binom{k+1}{2}-t$. The smallest sum possible for $k$ labels missing $t$ is already $\binom{k+1}{2}-t$, so there is equality throughout. In particular,

1. $S=\{0,\ldots,k\}\setminus\{t\}$.
2. The surviving tree induced on $C\setminus S$ and the low ranks greater than $t$ is connected.
3. The first $k$ stars consume every available edge incident to $S$.

The last conclusion allows stars of all possible orientations in the initial argument. It emerges from the count.

## Reading off the deletions

Consider the surviving tree in item 2 as the centers are added one at a time. At a step with $k$ centers used and first omitted label $t$, there are just two choices.

* Take label $k+1$. The omitted label stays $t$. We delete just one clique vertex from the surviving tree, so that vertex must be a leaf.
* Take label $t$. The omitted label becomes $k+1$. Besides this clique vertex we lose the $q=k+1-t$ low vertices of ranks $t+1$ through $k+1$. In the current tree each is a leaf at $t$, since no other remaining clique vertex can meet it. Label $t$ has just one further neighbor, connecting it to the surviving tree.

A **block** starts when $k=t$ and ends at the next step of the second kind. It removes $q-1$ successive leaves, then a vertex with $q$ leaf children and one edge toward $z$. Thus it removes $2q$ vertices. In particular a block with $q\ge2$ ends at a branch vertex of the original tree.

After all $m-1$ stars there might at first seem to be a final string of steps of the first kind. The remaining tree is a star at $w$, with the low ranks greater than the final $t$. If $w$ has degree two in $T$, there are at most two such ranks. Two would mean $t=m-2$ and the last step deleted clique label $m-1$ as a leaf. That vertex could have met only $w$ or $z$ in the tree just before that step. But $w$ still has its two low neighbors after the step, and $z$ is a leaf at $w$. This rules out both possibilities. Therefore under the theorem's hypotheses all steps occur in complete blocks and only the edge $wz$ remains.

## The obstruction

Root $T$ at $z$. All deletions in the blocks go from children toward their parents. Write $A$ for the class containing every branch vertex and $B$ for the class containing every leaf. Let $c$ be the nearest branch vertex to $z$. Its distance from $z$ is odd and at least three. Every other vertex of the path from $c$ to $z$, apart from $z$, has degree two.

First suppose $c$ is in the clique. It cannot be one of the successive leaves deleted at the start of a block. Once it is gone, only the path toward $z$ can remain, and there is no branch vertex to end that block of size at least four. So $c$ must end a block. Up through that block the deleted vertices are exactly the rooted subtree at $c$. Indeed, while $c$ is present none of its ancestors can be removed, and deleting it requires all its descendants to be gone. The number of deleted vertices would be $2m-\operatorname{dist}(z,c)$, which is odd, contradicting the even block sizes.

Thus $c$ must be low. If there is a last block with $q\ge2$, its final vertex $d$ lies in $A$, belongs to the clique and is a strict descendant of $c$. Consider the tree immediately after this block. The path from $c$ to the parent of $d$ is still present. Every remaining clique vertex other than $w$ must eventually be removed in a block with $q=1$, so it needs at least one low child.

Follow the path from $c$ toward the parent of $d$. From a low vertex in $A$ the next vertex lies in $B$ and must be in the clique. It has degree at most two in the original tree, so its required low child must be its unique child. This alternation forces the parent of $d$, a vertex in $B$, to be a clique vertex needing a low child. It has already lost its only child, a contradiction.

If there is no block with $q\ge2$, apply the same argument in the original tree, following any path from $c$ down to a leaf. Its terminal vertex is in $B$ and would have to be a clique vertex with a low child. This is again impossible.

## The converse for the deletion rule

Here is an exact recursive test with $z$ fixed as a leaf of the largest tree. At each recursive call use $2m$ for the current order and $w$ for the neighbor of $z$.

1. An edge succeeds. For larger orders the test also succeeds if $d_T(w)\ge m+1$.
2. Otherwise try any $1\le q<m$. Delete $q-1$ successive leaves, preserving $z$. Then delete a vertex $v\ne w$ with $q$ leaf children and just one further neighbor toward $z$, together with those children. The test succeeds if some such choice leaves a successful smaller instance.

Throughout, children are defined by rooting at $z$. The second rule is precisely a complete block. To see why the first rule is necessary when there is no complete block, the first omitted label stays zero throughout, so $w$ is label zero. Its $m$ low neighbors must all be tree neighbors. When $m>1$, the last deleted clique vertex, label $m-1$, is a leaf in the remaining tree and can attach only to $w$ or $z$. It cannot attach to $z$, so it supplies one more neighbor of $w$.

For sufficiency, suppose first that a complete block precedes a successful packing. Label $v$ by zero and the $q-1$ successively deleted leaves by $1,\ldots,q-1$ in deletion order. Add $q$ to the labels in the smaller packing. This embeds its host as the induced interval $q,\ldots,2m-q-1$ and puts $z$ at label $m$.

Assign the $q$ leaf children of $v$ to low ranks $1,\ldots,q$. If a child has neighbors among the successively deleted vertices, let $i$ be the last such neighbor's label. Give the child rank $i+1$. These requests are distinct, since each successively deleted vertex had just one neighbor left when deleted. Complete the assignment in any order. All tree edges fit. Indeed the only rank constraints come from the successively deleted vertices meeting these $q$ children, and the given ranks satisfy them.

For $i=1,\ldots,q-1$, use every still available edge at $i$ as a star. There are $2m-1-i$ host edges at $i$, of which $i-1$ go to previously processed vertices and one further edge belongs to the tree. This gives the correct size $2m-1-2i$. At label zero the number left is $2m-1-(q-1)-(q+1)=2m-2q-1$. Each new star meets the common leaf $z$.

For the terminal rule $d_T(w)\ge m+1$, retain $m+1$ neighbors of $w$ including $z$. Successively delete all other vertices except $w$ as leaves, going from descendants toward ancestors. Delete one retained neighbor other than $z$ last. This makes $m-1$ successive deletions. Put $w$ at zero, label the deleted vertices in order by $1,\ldots,m-1$, and assign the remaining $m$ neighbors to low ranks. Give $z$ rank $m$. The same rank rule as above works because the last deleted vertex attached to $w$. The stars at $1,\ldots,m-1$ now suffice. For $m=1$ there is only the edge.

### Searching without trying permutations

For a prospective block center $v$, let $s$ count the vertices in its current rooted subtree and let $k$ count its children. Choose
$$
 \lceil s/2\rceil\le q\le \min(k,m-1).
$$
Keep any $q$ children for the final part of the block. Exactly $s-q-1$ descendants have to be removed beforehand, which can always be done in reverse tree order. The other $2q-s$ preliminary deletions must be outside this subtree and off the path from $v$ to $z$. Conversely any successive leaf deletions there are compatible. Their order can also be taken from descendants toward ancestors. The choice of retained children does not affect the remaining tree. This justifies the search used by [pruning.py](pruning.py), which records and verifies actual edge partitions for successful instances.

## A further obstruction on 22 vertices

The bipartition condition in the theorem is sufficient for failure. It is not necessary.

Join a central vertex $d$ to three vertices $c_1,c_2,c_3$, and attach two paths of length three at each $c_i$, all disjoint away from their starting vertices. The resulting tree has $1+3+6\cdot3=22$ vertices. The adjacent branch vertices $d,c_i$ preclude the theorem's bipartition condition.

Suppose a common leaf $z$ lies on an arm at $c_1$. Its neighbor has degree two. The argument showing that the nearest branch must be low applies unchanged, since the distance from $z$ to $c_1$ is three. Thus $c_1$ is low, so $d$ lies in the clique. With the tree rooted at $z$, the children of $d$ are $c_2,c_3$.

Every block with $q\ge2$ has $q=2$ here, since all branch vertices have degree three. Such a block has a single preliminary leaf deletion and its final vertex is one of $d,c_2,c_3$. The clique vertex $d$ cannot itself be a preliminary deletion. When it becomes a leaf its descendants are gone, leaving no possible vertex to end that block. Thus $d$ ends a block and at least one of $c_2,c_3$, say $c_2$, must be its low leaf child.

Both length-three arms at $c_2$ have to disappear before that final step. Each such arm needs at least one preliminary leaf deletion, because all other deletions on the arm remove pairs, and its endpoint $c_2$ must survive. If $d$ ends a block with $q=1$, only $c_3$ can supply a preliminary deletion. If $d$ ends a block with $q=2$, both $c_2,c_3$ are low and only $d$ can supply one. Either way there are fewer than the two deletions required.

The same counting argument works for any six odd arm lengths at least three.

## A triangle inequality for the arm counts

In fact this family has an exact boundary. Join a central vertex $d$ directly to $k\ge3$ vertices $c_1,\ldots,c_k$. At $c_i$ attach $a_i\ge2$ disjoint terminal paths, each of odd length at least three. Assume the tree has even order. Set
$$
 b_i=a_i-1,\qquad S=\sum_i b_i .
$$
Then $S$ is odd, since the order has parity $1+k+\sum_i a_i$.

**Proposition.** For a specified common leaf $z$ on an arm at $c_j$, a packing exists exactly when there is some $r\ne j$ with
$$
 2(b_j+b_r)+1\le S. \tag{3}
$$
With a free choice of common leaf, failure occurs exactly when $k=3$ and the three arm counts satisfy the strict triangle inequalities.

Root at $z$. As above, $c_j$ is low and $d$ is in the clique. The vertex $d$ must end a block, since no other potential center of a block of size at least four survives once it is deleted. Write $R$ for the nonempty set of indices of its low children in that block, and $q=|R|$. The only possible sources of preliminary deletions are this block, with $q-1$ such deletions, and blocks centered at the other $c_i$ with $i\notin R\cup\{j\}$, each offering at most $a_i-1$.

Each arm at a low $c_i$ except the arm containing $z$ requires a preliminary deletion, by the same parity argument as in the example. Thus
$$
 a_j-1+\sum_{i\in R}a_i
 \ \le\ q-1+\sum_{i\notin R\cup\{j\}} (a_i-1).
$$
Equivalently $2(b_j+\sum_{i\in R}b_i)+1\le S$, which implies (3) for any $r\in R$.

Conversely, assume (3). Reduce each arm other than the arm containing $z$ to a single leaf by removing pairs from its tip. Keep $c_r$ for a final pair with $d$. We need to remove $p=a_j-1+a_r$ leaves at $c_j,c_r$ while clearing all the other groups, each consisting of $c_i$ and its $a_i$ leaves, $i\notin\{j,r\}$. Condition (3) gives
$$
 p\le \sum_{i\notin\{j,r\}}(a_i-1).
$$
The two sides have the same parity because $S$ is odd.

A group with $h$ leaves can be cleared along with any $s$ outside leaves if $0\le s\le h-1$ and $s\equiv h-1\pmod 2$. Use $q=(h+s+1)/2$, with $h-q$ of its own leaves and the $s$ outside leaves deleted first. While $p\ge h-1$, clear a group using $h-1$ of the required leaves and decrease $p$ accordingly. This preserves the inequality and parity for the groups left.

If $0<p<h-1$, use all $p$ required leaves with this group if the parity fits. Otherwise use those $p$ and one leaf from another group. Such a group must exist by the parity condition, and it has at least two leaves before this step. Now $p=0$. The remaining groups have even total order, so those with even numbers of leaves occur in pairs. Remove groups with odd numbers of leaves separately. For each pair, remove one group with one leaf from the other, then remove the other group. This clears all required leaves and groups. Finish with the pair $d,c_r$ and the even path from $c_j$ to $z$.

For the final assertion take the two smallest $b_i$. If $k\ge4$, their sum is at most $S/2$, and the oddness of $S$ gives (3). If $k=3$ and $a_1\le a_2\le a_3$, condition (3) for the two smallest counts is $a_1+a_2\le a_3$. This proves the boundary.
