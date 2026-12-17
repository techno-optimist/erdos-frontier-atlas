# Give order 17 another home

**For 134 specified 17-trees, every smaller odd request fits in the following changed graph.** In $H_{17}$ add a spare label 17. Move the edge $0,14$ to $0,17$. Call this graph $J$. It has 72 edges on 18 vertices. The [list](rows.txt) includes tree 23735 with four branches of three leaves each, the tree called `3333` in the [diameter study](../radial/diameter/README.md).

The change matters at order 19. A tree of order 19 can leave $J$ in **27,496** ways up to the shape of that tree, when we allow either of two hosts. Thus there are **3,684,464 pairs** in this construction with all other requests arbitrary. This count can overlap other methods. In particular, 11,979 of the spanning shapes, giving 1,605,186 pairs here, are outside both lists obtained by leaving the ordinary $H_{17}$ in those same two hosts. We do not claim that $J$ works for all choices of the 17-tree.

## How to use it

As usual $H_k$ has edges between distinct labels of sum less than $k$. Place the 19-tree in $H_{19}$ or in $F_{19}$, which replaces edge $0,17$ by $2,17$. Its complement in the chosen host must be isomorphic to $J$ plus one isolate. Pack the smaller odd trees in this copy of $J$. Use the [ordinary parity proof](../../../certificates/erdos-743-parity/README.md) or [changed even proof](../escape3/finish.md) for the even orders, according to which host was chosen.

In the [four-row description](../escape/windows.js), look at neighbors among $0,1,2$ of vertices $17,16,15,14$ in $J$. The masks are $1,1,3,6$, replacing $0,1,3,7$. That gives the signature `1136`. The two options on the even side have signatures `0137` and `1127`. Sorting the latter swaps labels 0 and 2 in the complement, which gives an isomorphic copy of $F_{19}$. The two hosts can be relabeled independently. The search embeds the indicated odd graph inside the complement of the even graph, keeps a difference only when connected and counts canonical tree shapes. The difference has 18 edges, so connectivity suffices.

| Odd remainder | In ordinary host | In changed host | Union |
|---|---:|---:|---:|
| $J$ and one isolate | 24,878 | 6,358 | 27,496 |

## Checking the 134 rows

There are 7,741 possible requests at order 15. For each of the 1,037,294 pairs, remove the two requested trees in either order. Leave a graph that accepts all smaller odd trees. A copy of the ordinary $H_{15}$ after the first removal is also enough.

The [producer](emit.cpp) starts with the [earlier rectangle instructions](../../../certificates/erdos-743-parity/rectangles.txt), recomputing the embeddings in $J$. It tries only to certify the selected rows. A common intermediate graph allows any first placement to combine with any second placement there. Each completed placement is checked by edge subtraction.

| Products | First injections | Second injections | Individual pairs still needed |
|---:|---:|---:|---:|
| 3,821 | 8,556 | 690,388 | 2,646 |

[These remaining placements](extra.txt) give the two tree indices, a level-13 index in the parity proof, then three permutations. In order they give the destination, 17-tree and 15-tree labels at each vertex of $J$. The words use A through R for labels zero through seventeen, padding with isolates. The producer inverts the words and tests the exact edge partition.

The [independent reader](read.py) checks the smaller proof with 22,841 blocks and 2,264,947 injections. It reads graphs and injections, computes free-tree identities with the centroid catalogue, and checks that every one of 134 distinct trees is paired with every 15-tree. The SHA-256 of the correspondence between the selected row IDs and centroid ranks is `7bf7e162623acc875576e2b96192278780d77a060bdeaf66bb9e0bb8de2a8910`. The script uses the actual 17-trees in the stream to derive that correspondence and requires the digest to match before accepting.

## Replay

Use a C++17 compiler, Python 3 and Node. These commands run in this folder. The large witness stream stays in a pipe.

~~~sh
p=../../../certificates/erdos-743-parity
c++ -O3 -std=c++17 emit.cpp -o /tmp/atlas-side17
/tmp/atlas-side17 "$p/hosts15.txt" "$p/extra17.txt" "$p/rectangles.txt" rows.txt extra.txt | python3 -IB read.py
node place.js
~~~

Check that both programs in the pipe exit successfully. The [upper calculation](place.js) also takes `--list` to print the 11,979 additional shapes as balanced-parenthesis codes rooted at a center.

## How the rows were found

We looked at 196 different 17-trees paired with spanning trees able to leave $J$ in the [53,032-pair search list](../products/after.md). We tried the 165 with at most 350 smaller requests still to handle after the initial rectangle search. The follow-up simultaneously placed both trees and one of 775 complete lower graphs, using the same idea as the [simultaneous search](../hinge/spider-search.md). It completed 134 rows. The other 31 trials were incomplete, and 31 more were above the cutoff. These are search limits. Neither this choice of rows nor the search list is needed for the proof.
