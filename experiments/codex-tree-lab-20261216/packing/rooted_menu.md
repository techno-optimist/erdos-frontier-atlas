# A small menu of rooted packings

[Rooted question](rooted.md) · [Forced exchanges](rooted-distance.md) · [Verifier and constructor](rooted_menu.cpp)

**Finite computation for review.** Give each of $T_1,\ldots,T_n$ a root, with $T_i$ a tree on $i$ vertices. Through order nine, every such request packs in $K_n$ with all root images distinct. Equivalently, put a loop at each root and partition the complete graph with one loop at each vertex. Permuting the labels can send the distinct roots to any prescribed distinct positions.

Start with the graph $H_n$ on $0,\ldots,n-1$ in which $ij$ is an edge precisely when $i\ne j$ and $i+j<n$. Put the trees of orders $n,n-2,\ldots$ in this graph and the other trees in its complement. An exchange swaps one edge of each part with the other part. We may choose the split after seeing the rooted trees.

The [centered path](rooted-distance.md) and its extension by a star force at least $\lfloor(n-3)/2\rfloor$ exchanges for $n\ge3$. The menus here attain this worst-case bound through nine. The sizes of the menus are upper bounds.

| $n$ | Rooted requests | Missed by $H_n$ | Missed with at most one exchange | Splits in menu | Maximum exchanges used |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 1 | 0 |
| 2 | 1 | 0 | 0 | 1 | 0 |
| 3 | 2 | 0 | 0 | 1 | 0 |
| 4 | 8 | 0 | 0 | 1 | 0 |
| 5 | 72 | 3 | 0 | 2 | 1 |
| 6 | 1,440 | 43 | 0 | 3 | 1 |
| 7 | 69,120 | 826 | 1 | 6 | 2 |
| 8 | 7,948,800 | 22,069 | 5 | 11 | 2 |
| 9 | 2,273,356,800 | 461,820 | 69 | 21 | 3 |

At order nine the menu contains the standard split, twelve single exchanges, seven doubles and one triple. The last split removes $03,07,08$ from $H_9$ and inserts $45,67,78$. The source spells this `030708/456778`. Each token acts on the standard split separately.

## How to check all the requests

The rooted catalogue starts with a singleton. Attach a new leaf at every possible vertex while keeping the old root. Every larger rooted tree arises, since some leaf differs from the root. A rooted tree is identified by matching parentheses around the sorted words of its children. The [integer implementation](../../../certificates/erdos-743-parity/trees.hpp) gives 1, 1, 2, 4, 9, 20, 48, 115 and 286 types.

Keep $T_1$ aside. For a fixed half and a request on its orders, record every possible **set of root labels**. Start with the empty set on an empty graph. On removing the tree of order $k$, try each subset of $k-1$ edges. Require exactly $k$ incident vertices and connectivity. For each possible root $v$ in this tree, identify its rooted type. For each recorded set on the remaining edges, add $v$ if it is absent. This is exact by induction. A packing gives one of these choices, and each allowed extension is a packing with distinct roots.

Each half has at most four nonsingleton orders. The two smallest orders give at most $9\cdot2=18$ requests. A bit mask stores these simultaneously. Adding a third and then a fourth tree keeps the mask and adds columns indexed by their rooted types. Finally transpose the table. A request now has a list of attainable root sets, encoded in at most $\binom94=126$ bits.

Two half requests work together exactly when they admit disjoint root sets. Their edges already partition $K_n$. The only unused root label goes to $T_1$. At order nine the two tables have 247,104 and 9,200 requests. For the standard split, group requests with identical lists of possible partners. Expand the failed group pairs to the 461,820 individual gaps. For each new split remove a gap only when that split supplies compatible root sets for both halves. No successful half is combined with the complement of a different split.

## Search and replay

Trying just the standard split fails already at five. We next tried all single exchanges, identifying isomorphic graphs by degree order and then all permutations within ties. The same permutation takes their complements to one another. At nine this left 69 requests out of reach. A separate search with root labels fixed found candidate splits for these exceptional requests. The midpoint-rooted path with all smaller stars rooted at leaves led to the triple exchange. The checker needs only the short list of splits. It reconstructs all their feasible requests.

Run here with C++17 and GCC or Clang.

~~~sh
c++ -O3 -std=c++17 -I../../../certificates/erdos-743-parity rooted_menu.cpp -o /tmp/rooted_menu
/tmp/rooted_menu
/tmp/rooted_menu --one
/tmp/rooted_menu --example 9
~~~

The first run checks the small menus. The second checks the one-exchange column, including all 154 classes at nine. The third builds the centered path example.

For a custom request give one quoted parenthesis word for each order starting at two. A leaf is `()` and a vertex wraps its child words in parentheses. Sibling order is free. Here is an example through five.

~~~sh
/tmp/rooted_menu --pack '(())' '((()))' '(()()())' '(()(()()))'
~~~

This mode searches the same splits for actual edges. It checks the rooted shapes, distinct roots and exact edge coverage before reporting success. The result is finite. For the next order, the [ten-vertex calculation](rooted_ten.md) adds star extensions and direct packings. The sharp exchange count at ten remains open in this notebook.
