# Why 505 destinations can all miss

The [destination list](../../destinations/BANK.md) has a useful guarantee.
Reaching any one of its 505 graphs after placing the two largest odd
trees takes care of every smaller odd request. **There are at least 26
pairs that cannot reach a single graph on this list**, even with arbitrary
relabelling. The obstruction comes from the degrees left over on an
independent set of twelve vertices.

The [adaptive proof](../../adaptive/README.md) and three earlier arguments cover all 26 pairs with every smaller request allowed. The last section below gives a direct construction for eight of them.

## The test

Use the half graph $H=H_{19}$ on labels 0 through 18, with an edge
between distinct labels of sum less than 19. Its degrees in order are
$18,17,\ldots,9,9,8,\ldots,1$. Place a red tree of order 19 and
a blue tree of order 17 with disjoint edge sets. Give blue two isolated
vertices so that both placements are permutations of the labels. Let $U$
be the graph of the remaining 56 edges.

Each bank graph, padded with isolates to order 19, has a clique $C$ of
size seven with degrees 14 down to 8, and an independent complement $D$.
Record the **profile** $(p_0,\ldots,p_7)$, where $p_i$ counts vertices of
$D$ of degree $i$ in $U$. Include the padding in $p_0$. Define

$$
a=p_0+p_1,\qquad b=p_6+p_7.
$$

The [505 rows](../../destinations/bank505.txt) have just 30 profiles.
Their minimum value of $2a+b$ is **11**. For eight pairs below, every
possible split into a seven-clique and an independent complement forces
$a\le4$ and $b\le2$, giving $2a+b\le10$. For the particularly symmetric
pair 42,087 and 23,735 there is a [proof by hand](symmetric.md).

Here are all exclusions produced by the test on a small family. Join a
centre to at least two hubs and give each hub a positive number of leaves.
The digits give the counts on the hubs in decreasing order, with
`d`, `e`, `f` denoting 13, 14, 15. The centre has no direct leaves.
For example, `222222` has one centre, six hubs and twelve leaves.
The [index pairs](targets) are in the zero-based
[leaf-extension order](../../../../certificates/erdos-743-parity/trees.hpp).

| Red | Blue excluded by bounds | Additional blue excluded by profiles | Further blue excluded using clique degrees |
|---|---|---|---|
| `111111111` | `3333` | | `4332` `4422` `4431` `832` `841` `922` `931` |
| `222222` | `32222` `3333` `4332` | `4422` `4431` | |
| `322221` | | `3333` | |
| `33322` | `32222` `3333` | `4332` | |
| `33331` | `32222` `3333` | | `11111111` |
| `4433` | | | `d1` |
| `4442` | | `d1` | |
| `e2` | | `3333` | |
| `f1` | | `3333` `4332` `4422` | |
| **Pairs** | **8** | **9** | **9** |

## Why this small enumeration suffices

In both trees $C$ has to be independent because all its edges belong to
$U$. Conversely all host edges within $D$ must belong to the two trees.
On any five vertices the two trees together can supply at most eight
edges. Any five labels in $0,\ldots,10$ span at least nine host edges,
since only the edge $9,10$ can be missing. Thus $D$ contains at most
four of those eleven labels. It contains at least four because $|C|=7$.
Call the four labels **anchors**, in increasing order $i,j,c,d$.
All other vertices of $D$ are the eight independent labels
$L=\{11,\ldots,18\}$.

If $c<8$ the anchors form a clique, and 11 meets at least three
anchors. This again gives nine edges on five labels. Consequently
$c\ge8$ and only $i,j$ can have neighbours in $L$. The last two anchors
are either 8 and one of the twins 9, 10, or both twins. The former
choice gives a four-clique and the latter a four-clique missing its last
edge, called a diamond. The twins are interchangeable in the host.
Each tree supplies either two or three of the five or six anchor edges.

The [replay](cut.py) uses this argument as follows.

1. For each tree take every four-vertex subset inducing two or three
   edges. Removing it leaves a forest. Each component has two possible
   assignments of its colour classes to $C$ and $L$, including the two
   choices for an isolated vertex. Try both independently, keeping
   sizes seven and eight. At label 18 red must take the only edge, so
   some blue isolate must belong to $L$.
2. Try every ordering of the chosen four as anchors with no links from
   $c,d$ to $L$. Keep the edges and full degrees on the anchors, the
   multiset of full degrees on $C$, and the multiset on $L$ of full
   degrees paired with the subset of $\{i,j\}$ adjacent in this tree.
   Repeated records are interchangeable for every later test. During
   component assignment, equal partial records for the same chosen four
   and same remaining components can likewise be merged.
3. Pair records with disjoint anchor edges covering precisely the clique
   or diamond. The number of links to $L$ from $i$, added across both
   trees, is $8-i$. The same holds for $j$. This determines both labels.
   Reject impossible orders and compute the residual degrees on the
   anchors by subtracting both tree degrees from the host degrees.
   They must lie in $0,\ldots,7$. A twin in the four-clique case has
   at most six neighbours in $C$ because its other twin is there.
4. Fill the eight slots $19-t$ for $t=1,\ldots,8$ with one unused
   record from each tree. Their two anchor subsets must partition
   $\{v\in\{i,j\}:v<t\}$. Subtract their full degrees from $t$ to
   get a residual degree in $0,\ldots,7$. Try all possibilities, using
   one representative for identical entries. This gives the profiles
   tested in the first two columns.
5. For the last column require also a matching of the two degree
   multisets on $C$ to the seven host labels there. The seven differences
   after subtraction must give every degree 8 through 14 once. This
   check can run before filling the slots, since it uses disjoint data.

These tests discard information about individual edges between $C$ and
$D$. They can admit extra profiles. Every actual decomposition passes
all the necessary tests and produces its actual profile. Disjointness
from the bank profiles therefore proves an exclusion. A surviving
profile leaves the packing question open.

## Replay

From this directory, with Python 3.9 or later, the first command checks
the 26 pairs. The second checks that this test excludes precisely those
pairs across the indicated family. It generates the trees from all
partitions of 18 or 16 edges into at least two parts of size at least
two, subtracting one from each part for the edge to the centre. This
gives $87\times54=4,698$ pairs. Distinct partitions give distinct trees
because the centre is the unique vertex of eccentricity two.

~~~sh
python3 -IB cut.py
python3 -IB cut.py --all
~~~

Both commands check the split and the degrees directly from the bank
rows. Neither requires a lower-order packing certificate or an assumption
about the success of a [placement search](../../products/search.md).
The proof uses the digit descriptions of the trees. The numeric indices
are for locating examples.

## An excluded pair can still pack

For `111111111`, index 3,081, put the centre at 9, the hubs at
$i=0,\ldots,8$ and their leaves at $18-i$. The placement uses all
edges at 9 and all remaining edges of sum 18. Discard isolated labels
9 and 18, then reduce each label above 9 by one. Edges within 0 through
8 are unchanged. Cross edges now have sum less than 17, and the upper
labels remain independent. This leaves precisely $H_{17}$.

The [odd proof through order 17](../../../../certificates/erdos-743-parity/README.md)
handles every blue tree and every smaller odd request there. In
particular all eight pairs in the first row pack. The need to depart
from this specific list of destinations is real even in this easy case.
