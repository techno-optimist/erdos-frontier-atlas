# When the star has nowhere to go

A tempting induction for [tree packing](../README.md) splits a complete graph into two parts. Number the vertices from zero. Give the pairs with sum at least $n-1$ to the trees of the same parity as $n$ and the remaining pairs to the other trees. Reversing the labels on the first $n-1$ vertices makes the second part a smaller copy of the first. Write $H_n$ for the first graph. This is the half-complete graph method of Fishburn, also used in [Uyar, `2](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/).

Suppose we instead place the spanning tree first. Repeatedly remove a leaf from the tree, recording its neighbor. Give all the other edges from that leaf to later vertices to one of two piles, alternating piles. The two piles have the right edge counts. Each can be partitioned into stars of the prescribed orders, centered at the successive leaves in that pile. Does that suffice to fit *every* list of trees of those orders?

## A small obstruction

On vertices 0 through 7 take this pile of twelve edges, grouped by center.

```text
0 — 1 2 3 5 6 7
2 — 3 5 6 7
4 — 6 7
```

To get these rows from leaf removal, choose the parent of 0 and 2 to be 4, and the parent of 4 to be 5. Every other vertex except 7 can take its successor as parent. These choices do form a spanning tree since every chain runs uphill to 7.

Try fitting a seven-vertex tree with two forks joined by a two-edge path, a five-vertex star and a three-vertex path. Each fork has two extra leaves.

Only vertices 0, 2, 6 and 7 have three or more neighbors. A fork at 6 would use 0, 2 and 4 as neighbors. This rules out 0 and 2 as the other fork, since the forks have distance two in the tree. The fork at 7 would have exactly the same three neighbors as 6, whereas the forks must share just one neighbor. The same argument excludes 7.

So the two forks must be at 0 and 2. Using three edges at each reduces their degrees to 3 and 2. All other vertices already had degree at most 3. The four-edge star has nowhere to go.

This obstruction persists at every larger odd order by prepending pairs of vertices and demanding a maximum star at each new stage. The first new vertex connects to every vertex after it except the second new vertex. Its degree is two more than the previous maximum. Every old vertex gains just one neighbor, so the largest star is forced and leaves precisely the previous pile plus isolates.

## Scope and replay

The obstruction rules out trusting a leaf order merely because it handles the stars. The complete graph can use other orders and other partitions. Uyar's single-host examples concern a different restriction, requiring a particular residual after removing the first tree.

Run `python3 -IB obstruction.py` from this directory. The check enumerates all injections of the fork tree and independently derives the pile from its parent list. A change of one parent serves as a positive control.
