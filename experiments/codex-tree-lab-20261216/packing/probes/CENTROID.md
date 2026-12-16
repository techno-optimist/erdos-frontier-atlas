# When the root is prescribed

The [forest ordering lemma](HOLES.md) permits an arbitrary tree $F$ with $t$ edges as the second exception on the odd side. The even side adds a single leaf at a prescribed root after subdividing all edges of $F$. We investigate the resulting ordering problem, using ranks $0,\ldots,t$ in the checkers.

For each $0\le i<t$ we may forbid one higher rank below $t$ as its parent. The question is whether there is a bijection with the vertices of $F$ that puts the prescribed root at $t$ and increases toward it while avoiding all forbidden pairs. Call a rooted tree **universal for these orders** if it works for every forbidden list.

**Finite result.** For $1\le t\le15$, it suffices that the root is a centroid adjacent to a leaf. In other words, at least one component after deleting the root is a single vertex and every component has size at most $(t+1)/2$. Thus the corresponding second even exception is always available at orders through 32, regardless of how large the initial half was. This concerns a restricted family of trees.

Being adjacent to a leaf is necessary at every size. Forbid rank $t-1$ at every lower rank. Then $t-1$ must be a leaf at the root. Being a centroid is only a sufficient extra condition here. The extension to all $t$ is an open question for this note.

## First check by whole components

It suffices to treat a forbidden list as long as possible. The ranks $0,\ldots,t-2$ each forbid one higher rank among $0,\ldots,t-1$. These edges form a tree $G$ on $t$ ranks. Each route upward in $G$ ends at $t-1$.

Generate the unrooted shapes of $G$ by successively adding one leaf to all smaller trees at every vertex, deduplicating by the least rooted parenthesis code over all choices of root. This is exhaustive by deleting a leaf. A rooted code is the sorted tuple of the codes of the descendant subtrees, so equality of codes is equivalent to rooted isomorphism by induction.

For the sizes of the branches of $F$ choose the singleton first, then any partition of $t-1$ with largest part at most $(t+1)/2$. If $G$ can be partitioned into independent sets of the prescribed sizes, any numbering of its vertices works. Within each set simply give its largest available ranks to vertices nearest the root first.

1. Delete each candidate singleton in $G$ and bipartition the remaining forest. In each component either side can be the first color, so a sum of one size per component gives exactly the possible first-color sizes. Test for equality with a subset sum of the branch sizes other than the singleton.
2. If this fails, directly color $G$ with one independent class per branch of the specified size. At each vertex try all classes with remaining space and no neighbor already inside.

The first test suffices for all but 926 of 379,758 pairs of forbidden shapes and size partitions through $t=14$. The coloring search leaves exactly two pairs unresolved. Both have $t=13$ and sizes $6,6,1$. At $t=15$ the same two tests leave twelve pairs, all with sizes $7,7,1$.

For example, take a vertex joined to three hubs, each with three more leaves. No single vertex deletion gives a balanced bipartition on the remaining twelve vertices. Removing the center leaves three stars each with imbalance two. Removing one hub leaves three isolated vertices and a tree with imbalance five. Removing a leaf leaves a tree with imbalance six. Thus the two sets of size six cannot both be independent here. The ordering problem requires only that the actual tree edges avoid the forbidden pairs.

## Direct orders in the exceptional cases

To generate the relevant numberings of each exceptional $G$, give $t-1$ to any vertex, then assign decreasing ranks to any child of an already labeled vertex. This gives exactly the increasing numberings toward $t-1$. At the first step try one representative of each rooted shape. Later, children of the same assigned parent carrying identical rooted subtrees can be interchanged without affecting any forbidden list.

**Thirteen ranks.** There are 16,170 and 15,400 lists respectively for the two trees. The rooted branches of size six have 20 shapes and thus 210 unordered pairs. For each pair keep a bit per list still needing a solution. Try disjoint sets of six ranks each. Give each branch its set in a fixed decreasing order with parents first. Clear the bits where all ten internal branch edges are allowed. The unused rank is the direct leaf and edges to the fresh root are always allowed. Every bit clears.

**Fifteen ranks.** The twelve trees give 17,720,962 lists in total. Here an even smaller witness suffices. Find seven vertices $U$ of $G$ inducing just one edge with the property that deleting one more vertex from the remaining eight leaves an independent set of seven. To test the latter condition, intersect the endpoints of all edges among the eight. Any vertex left in the intersection can be the singleton.

Within $U$ record the two local ranks of the forbidden edge, numbered 0 through 6 in increasing order. For each such pair precompute the rooted shapes on seven vertices that can avoid this edge by an increasing order. Enumerating all $6!=720$ choices of higher parents inside a branch covers every such order and produces 48 shapes. Store the successful shapes as a bit mask. The only possible internal clash in $U$ is the recorded edge.

For every list, taking the union of the masks over admissible $U$ gives all 48 shapes. Thus an arbitrary first branch fits some $U$, and the second can always use the other independent seven. This covers all 1,176 unordered pairs of rooted branches. The code verifies the number of lists independently for each tree. For a fixed root it equals

$$
 \frac{t!}{\displaystyle\prod_v |\operatorname{subtree}(v)|
          \prod_v\prod_C m_{v,C}!},
$$

where $m_{v,C}$ is the multiplicity of child shape $C$ at $v$. This follows by interleaving the child orders and dividing by permutations of identical children. Sum over distinct rooted shapes.

## Independent small classification

The [direct classifier](rooted.py) represents all $(t-1)!$ maximal forbidden lists as bits. Enumerate all $t!$ higher-parent choices for $F$ with root $t$. Intersect the allowed-list masks for its edges. Union those results over all labelings with the same rooted shape. A complete mask is equivalent to universality. Every rooted shape occurs by assigning increasing ranks toward its root. Trees without a direct leaf can be skipped after counting their shape by the necessary condition above.

| $t$ | Rooted shapes | Universal for these orders | Centroid with a leaf |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 1 | 1 |
| 3 | 4 | 2 | 2 |
| 4 | 9 | 2 | 2 |
| 5 | 20 | 5 | 5 |
| 6 | 48 | 9 | 7 |
| 7 | 115 | 23 | 19 |
| 8 | 286 | 51 | 29 |
| 9 | 719 | 134 | 83 |
| 10 | 1,842 | 330 | 142 |

The checker also tests inclusion shape by shape.

## Replay

Keep the files in this directory together. Use Python 3.9 or newer and a C++17 compiler with GCC or Clang builtins.

```sh
python3 -IBO rooted.py --ten
python3 -IBO centroid.py
c++ -std=c++17 -O3 branches15.cpp -o branches15
python3 -IBO cases15.py | ./branches15
```

The first command is the optional small classification. The [second](centroid.py) handles every size through fourteen. At fifteen, the [Python generator](cases15.py) and [C++ check](branches15.cpp) communicate just the twelve trees and expected counts. The [packing implementation](holes.py) can construct a particular order directly by trying all exposed subtrees, without these tables. No generated catalog files are needed.
