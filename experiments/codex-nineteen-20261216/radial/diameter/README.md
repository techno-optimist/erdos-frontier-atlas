# Two trees of diameter four

**The two largest odd trees can both have diameter at most four.** Take one tree on each of 1 through 19 vertices. Impose conditions only on the trees of orders 19 and 17. If both have diameter at most four, the trees partition the edges of the complete graph on 19 vertices. This is a finite certificate for independent review.

[Open the offline pair map](index.html) to choose two shapes, inspect the branches and jump to the argument for that pair. Keep [map.js](map.js) and [explore.js](explore.js) beside the page.

[Same count, different trees](../../partitions/index.html) pairs these trees with spiders. Its [inverse construction](../../partitions/README.md) also gives the exact overlap.

A smaller instance appears in [Uyar's Lean verification at order 15](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/), with the diameter condition on the trees at orders 15 and 13. Here the host has order 19 and the restrictions are on the 19-tree and 17-tree. The Atlas calculation uses finite placement certificates with Python and C++ replay.

## Where the zeros matter

The center of a tree of diameter four is unique. Delete it. The remaining components are stars rooted at neighbors of the center, including isolated vertices. At least two of the stars have an edge. Conversely any such collection gives exactly one shape. Thus the partitions of $n-1$ with at least two parts greater than one count this family. They give 367 shapes for $n=19$ and 215 for $n=17$.

Write each part minus one in hexadecimal, in decreasing order. The positive digits are the numbers of leaves on the branches. **Each zero is a leaf directly at the center.** The first [4,698-pair calculation](../README.md) treated the case with no zeros on either side.

The counts below are disjoint. For each pair credit the first applicable line.

| Reason | Pairs added |
|---|---:|
| [Strict removal](#checking-the-chain) of the spanning tree | 40,635 |
| [At most three nonleaves](../../three/README.md) in the spanning tree | 4,085 |
| [Maximum degree at least 13](../../../codex-tree-lab-20261216/packing/branches19.md) in the 17-tree | 954 |
| [Two branches](../../arms/README.md) with loads $(2,2),(4,1),(4,2)$ in the 17-tree | 477 |
| [Neither tree has leaves at the center](../README.md) | 3,744 |
| [Direct placements](direct.xz.txt) in the usual odd half | 28,831 |
| [Adaptive placements](#adaptive-placements) | 179 |
| **Diameter exactly four** | **78,905** |

For **diameter at most four** include one star and eight double stars at order 19, one star and seven double stars at order 17. The extra pairs follow from the argument for at most three nonleaves, the high-degree result and the [double-star proof](../../double.md). This gives a rectangle of $376\cdot223=83,848$ pairs with no gaps. These counts can overlap the [product calculation](../../products/README.md).

## Checking the chain

Let $d$ be the number of digits including zeros. Sum **all but the largest** digit. The [chain test](../../../codex-tree-lab-20261216/packing/chain.md) predicts strict removal precisely when that sum is at most $d-1$. This gives 189 rows, which explains the first line of the table.

The [189 masks](chains.txt) also give explicit witnesses. Bit $i-1$ selects partial sum $i$ for $1\le i\le16$. Start a chain at 0, append each selected $i$ in order, adding one to the label if $i>8$, and finish at 18. Send each label in the chain to its successor, fixing all others including 18. The values 1 through 17 now occur once apiece. Keep edges of the odd half whose endpoint images add to less than 19. These are exactly a copy of $H_{17}$, by shifting the image labels down by one. The checker verifies containment and the entire removed tree, including its shape. The [parity result](../../../../certificates/erdos-743-parity/README.md) applies to the remaining orders.

## Searching the remaining pairs

Of 29,010 new cases, the [joint search](../../products/direct.cpp) found 27,797 placements with a budget of 21,000 nodes per pair and 1,034 more with 600,000. The archive is Base64 of XZ. Its decoded text uses the same [two parent words](../README.md#direct-removal) per pair. The checker reconstructs the two trees on shared labels and identifies the remainder among the [505 verified destinations](../../destinations/BANK.md). A search budget never certifies a negative answer.

## Adaptive placements

For the last **179** pairs the proof can use different placements of the two trees for different smaller requests. Each [record](extra.txt) gives the two branch codes and the two parent words. Removing both trees from the odd half leaves exactly 56 edges. Each record corresponds in order to a graph and a list of child graphs in the [continuation file](extra.xz.txt).

The checker verifies the two shapes, subtracts their 34 edges and compares the remainder with the recorded graph, up to relabeling. It uses the [same test as in the smaller family](../README.md) to check the lower choices. Start with all the graphs for that pair. For **each** tree on 15 vertices collect **all** verified child graphs reached by removing that tree. Repeat with those available children for every request at 13, then 11 and so on. A successful path can be chosen after the entire list is known. This order of the quantifiers matters. An early choice can depend on the later trees. All even requests still fit in the other half.

The last batch replays **40,253 blocks and 13,579,466 injections**. For 134 of the 179 pairs, at least one request at order 15 uses a union in the replay. Counting once for each pair and 15-tree gives 705 such instances. The regenerated map matches the checked-in data byte for byte.

For example, try [`33331` and `2221110`](edges.html#33331/2221110). The first search kept 27 possible remainders. Its initial test left 27 of the 7,741 trees at order 15 unresolved. Considering the 13-tree together with the 15-tree lowered this to six. Searching a longer list of 235 remainders left one case, which the joint test closed. There are 34 retained layouts for this pair. The counts describe that search, with no claim of minimality.

[Who gets the edge?](edges.html) follows one of the 90 edges through the upper placements. The page groups the 4,061 records into 4,054 distinct labeled layouts. Seven layouts occur twice with different continuations, so the proof reader keeps both copies. The diagram checks the edge sets and branch loads. The continuation test runs separately in Python.

The [branch transfers](../../fusion/moves/reverse/diameter.md) give a different result for every spanning shape on this page. Under conditions on at most four even orders they allow the 17-tree to have **any** diameter.

## Replay

Run the [checker](check.py) here with Python 3.9 or later, LZMA and a C++17 compiler. The quick command skips all adaptive cases, so it counts 78,468 pairs. The second checks only the final batch of 179. The full command includes all batches and verifies the disjoint assignment to the 78,905 pairs. The linked lower and earlier proofs are inputs to these counts.

~~~sh
python3 -IB check.py --quick
python3 -IB check.py --extra
python3 -IB check.py
~~~

[The generator](table.py) repeats the full replay before writing the map data. [layouts.py](layouts.py) prepares [layouts.js](layouts.js) directly from the upper records for [the edge explorer](edges.html). Keep [edges.css](edges.css) and [edges.js](edges.js) in the same directory. The [offline browser test](test_browser.py) needs Playwright with Chromium. Set `CHROMIUM_PATH` if using a separate Chromium executable.

~~~sh
python3 -IB table.py replay.js
cmp replay.js map.js
python3 -IB layouts.py | cmp - layouts.js
python3 -B test_browser.py
~~~
