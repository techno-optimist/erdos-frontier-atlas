# A spider and a tree of diameter at most four

The [supplement](mixed.xz.txt) deals with **634 pairs** at orders 19 and 17 where one
tree is a spider and the other has diameter at most four. A spider
has at most one vertex of degree greater than two. Either of the
two upper trees can be the spider. The smaller odd requests are
unrestricted.

A separate check of the labelled trees used 154 distinct order-19
trees and 163 distinct order-17 trees. Exactly 538 pairs have a
spider at order 19. Their partners include 513 trees of diameter
four and 25 of diameter three, counting occurrences. In the other
96 pairs a spider at order 17 meets a tree of diameter four.

Tree 60,295 at order 19, a spider with six legs of length three,
appears in 117 pairs. Tree 23,735 at order 17 appears in 109. It
has four neighbours at the centre, each with three leaves.

## How the placements were found

The [spider search](spider-search.md) used the symmetries of a tree
with one branching vertex. To handle a second branching vertex or more,
[the new search](tree_anchor.cpp) roots a tree at its first vertex of
largest degree. Each vertex gets one colour according to its role in a
tentative placement. Read a rooted subtree by writing its root colour,
then its child words in sorted order, then an end marker. Two equal
words describe interchangeable subtrees with the same colours.
This lets the search discard repeated assignments to equal branches.

Keep the same four anchors in the host and allow up to two edges among
the seven distinguished vertices to belong to the upper trees. The
remaining edges give a possible destination at order 15. For each
order-15 tree, pool the order-13 continuations reached from all the
destinations for that pair. Where the known destinations leave a gap,
try simultaneously placing the order-15 tree and the outstanding
order-13 request, aiming to leave a verified universal order-11 graph.
The independent reader checks the resulting choices.

The first search gave 607 pairs. It kept up to 34 candidates per pair
and allowed one missing edge among the seven centres. A wider search
with three traversal orders allowed up to two missing edges and gave
the remaining 27 pairs. The search is bounded. Only a successful
edge partition with enough checked continuations earns credit.

## Why keep several placements?

In a sample of 302 completed searches, the same labelled order-15 graph
with a missing centre edge occurred for 44 different pairs. It was
tempting to try to prove such a graph universal by itself. We tried 36
frequently recurring graphs with missing centre edges, each drawn
from a different pair. Tested on its own against the 6,049 available
order-13 destinations, even the best of them left 739 of 7,741
order-15 requests unresolved. This limited test says nothing about
other possible continuations. Pooling the placements worked better
for the search.

In the final file that same labelled graph occurs for 81 different
pairs. Its 16 adjacency masks in decimal are
`63486 16381 8187 4087 4047 975 447 127 127 63 31 30 7 3 1 1`.
Among all 10,377 distinct labelled destinations used by the upper
placements, 104 have a clique on their first seven vertices, 9,704
lack one edge there and 569 lack two. These counts exclude the
separate universal hinge destination.

For 583 of the 634 pairs every recorded placement leaves a missing
edge among the first seven vertices. For 106 pairs, even removing
a further path on 15 vertices cannot restore a clique vertex cover
of the required size. [The forced centres](PREFIX.md) explain this
restriction and give the counts for further path requests. Other
placements of the two largest trees may give different results.
If every smaller odd request is a path or star, the first listed
placement in each case even supports [online choices](PREFIX.md#choosing-without-lookahead).

## Compact instructions

The printable file holds base64 around an XZ stream in the `MIX02`
format. For this many
pairs it helps to recover the upper permutations from short lists of
positions in deterministic searches. Each search fixes the tree IDs,
two search bounds, the number of candidates retained, the allowed
number of missing edges and a signed seed. Traversal and stopping
depend on counts, so changing processor speed has no effect.

* The header includes the necessary lower additions to the
  [505-destination proof](../destinations/BANK.md) and the universal
  hinge destination.
* Each additional order-13 graph is specified by its lower triangular
  adjacency bits. For shorter child lists the file gives the exact
  indices. For 2,617 longer lists [a helper](mixed_children.cpp) searches
  the supplied order-11 labels, then greedily retains references
  reaching all order-13 tree shapes that it found.
* The instructions identify the order-13 children to try for each
  order-15 destination, which lower choices to keep available for the
  union check, the upper pair IDs, the search run and the positions
  of the successful maps.

[The decoder](mixed.py) reconstructs the usual `WEAVE1` supplement
and checks its digest. The digest tests reproducibility. Every labelled
permutation, edge partition and lower continuation used for coverage
must still pass the [ordinary checker](README.md#replay).

## Replay

From this directory, use a C++17 compiler and Python 3.9 or later.

```sh
parity=../../../certificates/erdos-743-parity
tmp=$(mktemp -d)
c++ -std=c++17 -O3 -I"$parity" tree_anchor.cpp -o "$tmp/anchors"
c++ -std=c++17 -O3 -I"$parity" mixed_children.cpp -o "$tmp/children"
c++ -std=c++17 -O3 -I"$parity" weave_stream.cpp -o "$tmp/weave"
python3 -IB mixed.py "$tmp/anchors" mixed.xz.txt --children "$tmp/children" |
  python3 -IB check_bundle.py "$tmp/weave" "$parity" ../destinations /dev/stdin
```

To list the claimed pairs without checking them, run
`python3 -IB mixed.py --pairs mixed.xz.txt`. This uses zero-based
IDs in the [parity catalogue](../../../certificates/erdos-743-parity/trees.hpp).

## Replay record

The independent reader accepted all 634 pairs with 20,652
upper placements and 10,377 labelled destinations, in addition to
the common universal destination. It checked 78,394 graph
blocks and 24,697,412 injections. The pair IDs are canonical decimals
and the accepted pair list agrees exactly with the input list.

| Stage | Bytes | SHA-256 |
|---|---:|---|
| Printable supplement | 932,296 | `22440ce2dfdcd2c8a46d9eb13d837cec491e293ba3d28c895ea52b7647c03e74` |
| Recovered `WEAVE1` | 7,789,119 | `35f2cf94fae5ee3bbd72fb20422e94e2d77b93ad0c65a6530ded53b2e4a8562d` |
| Working instructions after pruning | 8,793,207 | `036c0dbb936c04416e23b41df79aa55af951bb4b5d16a25e1b1f824fd3e03a53` |
