# Let the third tree decide

Computational research for review · 16 December 2026 · [Erdős 743](https://www.erdosproblems.com/743)

The [first two passes](crossing.md) leave 198,852 pairs of requests on $H_{18}$. We can close some of these gaps even when a search for a single placement that handles every continuation fails. Fix a pair of tree shapes $(R,B)$ of orders 18 and 16. We want

$$
 \text{for every 14-tree }T,\quad
 \text{some disjoint placements of }R,B,T
 \text{ leave a graph accepting every smaller request.}
$$

This permits the placements of **both** $R$ and $B$ to depend on $T$. Different pairs get separate tables. Taking the union over different pairs would be an invalid shortcut.

## Third pass

The [new data](deeper.txt) contain three kinds of evidence.

| Records | Meaning |
|---:|---|
| 34,048 | More `X` and `Y` rectangles as in [the earlier replay](crossing.md) |
| 68,621 | Direct `D` placements of both trees leaving a [verified 14-host](destinations.md) |
| 557 | Conditional `C` placements, grouped by the two actual tree shapes into 72 pairs |

The rectangles leave 69,705 requests, including 607 for the order-16 star. After the direct placements and the conditional unions, 11,950 nonstar requests remain. The [separate star construction](leaves18.md) handles all the stars. This gives **2,393,098,490 of 2,393,110,440 pairs** at this checkpoint. The gaps are gaps in this particular collection of witnesses.

### Where the extra freedom matters

Use the zero-based [catalogue](../../../certificates/erdos-743-parity/trees.hpp) indices 408 and 205. Equivalently, vertex $i$ has as parent the $i$th entry of its row, starting with $i=1$.

~~~text
18    0 0 0 0 0 0 0 0 0 0 1 1 11 12 13 14 15
16    0 0 0 0 0 0 0 0 1 1 1 1 1 1 1
~~~

The second tree is a balanced double star. One search generated candidate 49-edge remainders by adding a fourteen-vertex star to graphs known to solve the smaller orders. The selected placements still missed 18 third trees. Holding just one of the two largest trees fixed and changing the other together with the third found placements for all 18. This describes the search. No necessity of the method is claimed.

## How to read a row

List the edges $(i,j)$ of $H_{18}$ in increasing $i$, breaking ties by increasing $j$, with $0\le j<i$ and $i+j<18$. A word of 27 digits colors all 81 edges. The file groups the digits in nines using `+` separators. Each group represents 27 edges. The readers also accept an ungrouped word. Read `a` through `z` as 0 through 25 and `_` as 26. The compact search format uses `.` for the last digit. Expand each digit in base three, most significant trit first, using exactly three trits. Colors 1 and 2 give $R$ and $B$. Color 0 gives the remainder. The checker requires 17, 15 and 49 edges respectively and recognizes both actual trees by connectedness, support size and rooted codes.

* **D** followed by a word certifies that the remainder itself handles every request from order 14 down. It has a seven-vertex clique of distinct prescribed degrees and an independent complement after removing isolates. Ordering the clique by degree and sorting all other neighborhoods identifies the graph up to isomorphism. Its key must occur among the 920 checked destinations.
* **C** followed by a word and a list of integers asks the checker to try leaving each listed 36-edge graph inside the remainder. An integer is a zero-based row number among just the `12 U` lines of [extra16.txt](../../../certificates/erdos-743-parity/extra16.txt). The [bank check](destinations.py) independently verifies that each of the 4,432 graphs accepts every smaller request, including the one at order 12. For each actual injection of a listed graph, subtract its edges and check for a tree on exactly 14 vertices. For each fixed $(R,B)$ require **all 3,159 shapes** among the resulting trees, with no exceptions.

The [checker](after18.hpp) completes each union before crediting it. It records 227,448 third-tree placements at this checkpoint. A separate [Python check](union_check.py) verifies the actual injections using a fresh shape inventory. It shares the C++ injection finder and assumes the verified bank. It does not verify the other kinds of rows.

## From 11,950 gaps to 110

[Two further passes](harder.txt) add 1,734 rectangles, 8,799 direct splits and 1,424 conditional rows. The new conditional choices cover all 3,159 third trees for each of a further 142 pairs. The fourth search reduced the gaps to 981. The fifth, which includes the new conditional rows, left 110. The file merges identical conditional placements and lists their permitted children together. It also sorts the two batches of rectangles together, so the intermediate 981 is a search observation. The fifth-pass count follows directly from replaying the file.

That leaves **2,393,110,330 covered pairs**. The 110 still missing at this checkpoint are targets for the next search. In particular a missing pair might be packable in many ways outside the selected routes.

## Replay

From this directory use Python 3.9+ and C++17 with GCC or Clang. The full replay takes tens of minutes and includes both previous passes, the smaller graphs, the star proof and the controls. To reproduce the coverage of the other half, see the [order-17 certificate](../../../certificates/erdos-743-parity/README.md).

~~~sh
python3 -IB finale.py --controls-only
python3 -IB finale.py --third
python3 -IB finale.py --fifth
python3 -IB union_check.py --cert ../../../certificates/erdos-743-parity --routes deeper.txt
python3 -IB union_check.py --cert ../../../certificates/erdos-743-parity --routes harder.txt
~~~

In particular the [negative tests](finale_controls.cpp) try an absent destination, a malformed color word, an unlisted child and a union covering only some of the required third trees. The checker uses the records directly. It does not need to reconstruct the discovery search.
