# 920 ways to finish the even orders from fourteen down

Take any choice of one unlabelled tree for each even order from 2 through 14. They have 49 edges altogether. A **destination** here is a graph admitting a partition into any such sequence, with all choices made before play. The half-complete graph $H_{14}$ is one example. If we find a copy of any destination left over after placing the top two even trees in $H_{18}$, every smaller request is free.

**Finite result for review.** The attached certificate gives 920 pairwise nonisomorphic destinations. Each handles all 50,923,256,904 sequences. Forty have fourteen vertices, 775 have fifteen vertices and 105 have sixteen. These are lower bounds on the number of destinations. The search concentrated on graphs with a large clique.

## What they look like

All 920 have an ordered clique of seven vertices with degrees
$$
                      13,\ 12,\ 11,\ 10,\ 9,\ 8,\ 7.
$$

The remaining vertices are independent. So one can record each graph simply by sorting the neighborhoods of these remaining vertices in the clique. The first six clique vertices are unique by degree. A remaining vertex of degree seven must see the whole clique, and there can be at most one, since the seventh clique vertex has only one neighbor outside. If present the two degree-seven vertices are adjacent and interchangeable. Thus distinct sorted lists really give distinct isomorphism types.

## How to check them

From this directory, run

~~~sh
python3 -IB destinations.py
~~~

Use Python 3.9 or later and a C++17 compiler. Allow several minutes. The [checker](destinations.py) extends the [order-16 proof](../../../certificates/erdos-743-parity/FORMAT.md). The extra [instructions](destinations.txt) give a level, a flag, adjacency masks, a colon and possible destinations two levels below. The C++ program finds actual placements. The Python verifier checks the injections, recognizes each leftover tree from its edges and checks the continuations. The stream goes through a pipe.

There are 68 additional partial graphs at level eight and 417 requested universal graphs at level ten. At twelve there are 3,479 more requested universal graphs and 523 partial ones. At fourteen there are 919 new graphs. The existing proof supplies $H_{14}$. The recorded replay checks 38,355 blocks and 9,604,720 moves. The final list is extracted by **testing** which graphs accept every suffix, independently of the declared flags. The checker also verifies the structure and distinctness argument above.

## How the search changed

We started by reversing star deletions. A universal host must admit the largest star together with all the smaller stars. Starting with a smaller host, insert a center, choose its neighbors and retain graphs with a small number of extra vertices. For speed we tried difficult tree shapes first. The single-star condition alone is insufficient, as illustrated by the [odd-order census](probes/THIRTEEN.md).

Requiring a universal next graph for each placement gave a first list of 268 including $H_{14}$. We widened the search and also kept level-twelve graphs missing a small list of first requests. For a fixed tree of order fourteen, different placements can leave different such lists. If their intersection is empty, any twelve-vertex request is possible via at least one placement. The remaining orders still require a certificate. In building this list we used combinations of placements for 261 order-fourteen requests across the 919 new hosts after direct placements into the chosen universal graphs fell short.

The full [continuation test](../../../certificates/erdos-743-parity/FORMAT.md) deals with arbitrary suffixes and is the basis for the result. Neither the difficulty ordering nor a claim of exhaustive search over graphs is needed.
