# What can the 17-tree own in the last four rows?

**183 specified pairs of trees of orders 19 and 17 pack with all smaller orders free.** The [list](shape3.txt) contains 110 different spanning shapes and 25 different 17-trees. These pairs are outside the three fixed lists in [the preceding calculation](rows3.md), in which the odd host remained unchanged. There can be overlaps with other methods.

Use the width-four [window construction](../escape/README.md#changing-both-lower-hosts) in an arbitrary packing of the odd orders through 17 in $H_{17}$. The even orders can use any one of the three certified hosts. We can choose which after inspecting the odd packing.

On the odd side the rows are the spare label 17 followed by labels 16, 15, 14 and 13. All their neighbors are among the four columns 0 through 3. In this order their adjacency masks are 0, 1, 3, 7 and 15. Let $A$ be the part used by the 17-tree. It is a forest and meets all four nonempty rows.

Now use its shape. In the requested 17-tree choose four distinct, pairwise nonadjacent vertices with respective degrees at most 1, 2, 3 and 4. Their combined neighbor set must have at most four members. For each such neighbor, record the subset of the four chosen vertices adjacent to it. Pad these subsets to four with empty sets, and sort them. This multiset is exactly the column information up to renaming.

Keep a pattern $A$ only if its columns give one of these multisets. Every actual placement survives, since all edges of the 17-tree at those four vertices must go to the columns. In particular the filter does not assume that the smaller trees can be placed after an arbitrary choice of $A$.

If the remaining displayed edges form a forest, group their owners together. Otherwise consider every possible part belonging to the 15-tree. It too is a forest and meets at least two of the four rows, since the tree can omit only two labels of $H_{17}$. Group all remaining owners together. There are 1,036 cases before filtering by the 17-tree.

For every surviving case, permute the rows independently in each group and require disjoint edge sets. The 17-tree's permutation can be fixed by relabeling. Each successful permutation preserves the trees in the existing packing. Across the cases this gives 34 odd signatures. The test requires **every surviving case** to offer a signature which, with one of the three even hosts, leaves the requested spanning shape by [direct injection](../escape/windows.js).

## Replay

First verify the prerequisites in [the three-host calculation](rows3.md). From the repository root, use C++17 and Node.js 18 or later.

~~~sh
s=experiments/codex-nineteen-20261216/escape3
c++ -std=c++17 -O3 -Icertificates/erdos-743-parity "$s/pairrows.cpp" -o /tmp/window_pairs
/tmp/window_pairs < "$s/shape3.txt" | node "$s/window17.js"
~~~

The [catalogue reader](pairrows.cpp) expands the two zero-based indices to a centered parenthesis word and 17 adjacency masks. The [checker](window17.js) rejects duplicate pairs or empty sets of cases. The expected output is `PASS 183 pairs, 110 spanning shapes, 25 order-17 shapes`. Adding `--filter` to the Node command instead prints just the successful pairs outside the three fixed lists when testing a different list. A failure to pass is inconclusive.
