# Eighteen vertices when the sixteen-vertex tree is a star

**Finite result for review.** In the half-complete graph $H_{18}$, any tree on eighteen vertices packs together with the star on sixteen vertices and arbitrary trees on fourteen, twelve, ten, eight, six, four and two vertices. In particular the smaller requests need not be stars. The [other half](../../../certificates/erdos-743-parity/README.md) already handles all odd orders through seventeen.

Together this gives every sequence in $K_{18}$ with $T_{16}$ fixed to the star. This restriction leaves 1,125,955,312,609,846,711,823,054,333,829,720 sequences of unlabelled shapes. It is a single column of the table indexed by the two largest even orders.

## Why two leaves suffice

Use the [star reduction](merge.md) with $n=18$. Recall that distinct labels $i,j$ are adjacent in $H_n$ exactly when $i+j<n$. There are two ways to use a packing in $H_{16}$.

* **A pendant path.** Suppose a leaf of the largest tree has a neighbor of degree two. Delete both, use the remaining tree at order sixteen and pack the smaller even requests in $H_{16}$. Shift the labels up by one. Put the deleted neighbor at 0 and its leaf at 17. Restore the two edges. The fifteen other edges at 0 form the required star. This handles 115,497 shapes.
* **Two leaves.** In a packing in $H_{16}$, attach one new leaf to vertex 0 of the largest tree and another to any vertex $v$ of that tree, possibly also 0. To realize this in $H_{18}$ keep label 0 and shift the other fifteen labels up by one. Put the first new leaf at 17, which only sees 0. Put the second at 1, which sees all sixteen old vertices. All remaining edges form the required star at 1. This handles the remaining 8,370 shapes by the extra check below.

Each move consumes precisely the 17 edges of $H_{18}$ outside the embedded $H_{16}$. For the second move it matters **which** tree vertex is placed at zero. A statement about all unrooted choices in $H_{16}$ is insufficient to deduce this case.

## Replay

Run `python3 -IB leaves18.py` from this directory, with Python 3.9 or later and a C++17 compiler. Allow a few minutes. The [producer](leaves18.cpp) sends witnesses through a pipe. The [checker](leaves18.py) replays the lower certificate with the [parity checker](../../../certificates/erdos-743-parity/stream.py) and verifies the two extensions directly. The checker also rejects invalid attachment indices and non-injective placements.

In the recorded replay the checker accepted 33,187 blocks and 4,540,197 lower moves, then 1,046,727 distinct shape and destination pairs in the two-leaf step. The result covers 6,307,711,062,927,768 even subsequences with the order-16 star.

The lower stream gives the order-16 proof with 238 extra level-14 blocks. In [the input](leaves18.txt), the numbers before the colon give adjacency masks and the numbers after it are candidate level-12 block indices, counting from zero. The producer finds actual injections. Blocks with identical masks may have different lists of continuations. The checker needs no uniqueness assumption.

After the marker `LEAVES` there are two record types.

1. `P word` supplies a parent smaller than the child for vertices 1 through 16. The first fifteen entries build a tree on sixteen vertices. The last entry connects vertex 16 to it. The final vertex 17 connects to 16. This is the pendant path case.
2. `L block image v` gives an injection of a checked level-14 block into $H_{16}$ and an attachment vertex. Subtract the block's 49 edges from the 64 available edges and attach the two leaves. Check that the result is a tree on eighteen vertices. Deleting its two new leaves recovers a tree spanning all sixteen old vertices. The level-14 block is therefore available to pack the remaining requests.

In each case the checker identifies the resulting shape by centroids, using the same complete inventory independently of how the producer numbers the trees. Each symbol in an image or parent word is one digit in `0123456789ABCDEF`. For every shape without a `P` witness the checker takes the union of **all** destinations from its `L` records and requires acceptance of every suffix starting at fourteen. A single destination may be inadequate.

## Where the first attempt failed

With just the level-14 blocks and placements retained by the original order-16 certificate, the two moves left 132 shapes with incomplete coverage. Across them, 31,479 pairs of orders eighteen and fourteen still lacked an arbitrary continuation. This is a limitation of that list. The `P`-case argument has no such dependence.

We tried more ways to put the existing universal level-12 blocks into those same level-14 graphs. This left 48 pairs. To reach those pairs, we tried other intermediate graphs made by reversing star deletions, looking for placements in $H_{16}$ that put a suitable neighbor of a removed leaf at 0. These additional blocks and placements are the small supplement above. The replay checks the positive coverage, without relying on the diagnostics from earlier searches.
