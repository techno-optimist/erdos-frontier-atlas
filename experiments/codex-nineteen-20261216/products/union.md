# What remains after removing the overlaps

**15,461,815,096 of 15,461,833,695 pairs** after combining the proofs. There are 309,327 complete rows and 44,924 complete columns. The remaining **18,599 pairs** have no witness in this count.

The [map](frontier/index.html) groups the remaining pairs by maximum degree, leaf count or diameter. Every square with gaps shows an actual pair from the list. These are gaps in the proofs used here. They give no evidence of a counterexample.

## What is counted

A row is one free tree of order 19. A column is one free tree of order 17. Mark a cell only if **every** choice of the other seventeen trees is permitted. In particular, an argument that needs a particular 18-tree cannot mark a cell. Every entry in the table below counts unlabelled shapes. There is no weighting by the number of labelings.

The [combiner](union.py) starts with the exact complement of the [product calculation](after.md). It checks the conversion between the two catalogues in both directions and reconstructs the trees from the centroid ranks. All tests apply to those reconstructed shapes or to binding lists of pairs. It deletes a pair the first time a proof applies. The order of the tests affects how much credit each gets and leaves their union unchanged.

The column headed “Applies to” counts only the starting set of 20,938 pairs.

| Proof | Applies to | Newly counted | Remaining |
|---|---:|---:|---:|
| Unrestricted columns | 376 | 376 | 20,562 |
| At most three nonleaves in the 19-tree | 223 | 223 | 20,339 |
| Distance three | 36 | 36 | 20,303 |
| Three hubs with loads 2, 3, 10 | 3 | 2 | 20,301 |
| Both subcubic | 21 | 21 | 20,280 |
| Both with at most five leaves | 2 | 2 | 20,278 |
| Both spiders | 84 | 84 | 20,194 |
| Both of diameter at most four | 548 | 432 | 19,762 |
| Individual placements | 12 | 0 | 19,762 |
| Width four | 6 | 6 | 19,756 |
| Window with the actual 17-tree | 126 | 126 | 19,630 |
| Five rows | 45 | 45 | 19,585 |
| Transferred placements at orders 17 and 15 | 21 | 21 | 19,564 |
| One donor | 43 | 4 | 19,560 |
| The changed 17-host | 555 | 549 | 19,011 |
| Mixed supplement | 439 | 366 | 18,645 |
| Second supplement | 46 | 46 | 18,599 |

The final list has SHA-256 `93aac62e5d8e77e1c6209a540284cdb7a11d1e9ae49da7d68b093e444683d80a`.

## Proofs used

* **Columns.** [High degree](../../codex-tree-lab-20261216/packing/branches19.md), [double stars](../double.md) and [two branches](../arms/README.md) together give nineteen unrestricted columns.
* **Rows.** The [at-most-three-nonleaves proof](../three/README.md) handles 73 spanning shapes. For the [distance-three family](../four/README.md), diameter five with exactly four nonleaves forces a path on those four nonleaves. Requiring the two centers to have degree two puts every pendant edge at an end of that path. There are seven positive splits. Add [one particular three-hub shape](../fusion/grow/nineteen.md).
* **Restricted pairs.** Use the separate proofs for [degree at most three](limited/subcubic.md), [at most five leaves](limited/README.md), [spiders](limited/spiders.md) and [diameter at most four](../radial/diameter/README.md). Each of these four proofs imposes the same condition on both trees.
* **Individual placements.** [The direct list](singles.txt) has 452 pairs. The check fixes its digest and uses the pair indices. The actual edge check is `python3 -IB singles.py`.
* **Different hosts.** [The three-host width-four proof](../escape3/rows3.md) gives 15,021 additional spanning shapes outside the ordinary strict list. [Moving an edge at order 17](../side/README.md) gives 134 specified columns and 11,979 spanning shapes outside the two strict lists. For both calculations we match trees by the sorted parenthesis encoding at a center, taking the smaller code if there are two centers. For the 134 columns we also check the digest of the row-to-centroid correspondence returned by the independent reader.
* **With both shapes known.** [The four-row test](../escape3/window17.md), [five rows](../escape3/fifth.md) and [transferring placements](../escape3/transfer17.md) have their own checks for 183, 45 and 28 specified pairs respectively. The combiner binds their exact lists by digest.
* **One donor.** Apply [the replacement criterion](../fusion/README.md) with the tree of order 17 as donor. For a non-star spanning tree, use a vertex of degree $d$ with a leaf neighbor and ask for degree $18-d$ somewhere in the 17-tree. The other inequality in that criterion is exactly the requirement of a leaf neighbor. The spanning star is already covered.

We also tried the [two-copy construction](../fusion/multi.md#turning-the-construction-around). [The comparison](compare_twins.py) found **zero** of its 334,716 pairs among the 53,032 gaps after the first two additional searches. All later gap lists are subsets of that one. Run `python3 -IB compare_twins.py remaining.xz` on a later list to check it directly. This is a calculation about overlap, without an impossibility implication.

## Larger classes by combining proofs

For each line choose the two trees **independently** under its condition. For example, the first tree in the second line can have ten leaves if its maximum degree is three, and the second can have degree four if it has at most five leaves.

| Condition on each tree | Order 19 | Order 17 | Pairs |
|---|---:|---:|---:|
| A spider or diameter at most four | 741 | 436 | 323,076 |
| Maximum degree at most three or at most five leaves | 24,880 | 5,658 | 140,771,040 |
| At most five nonleaves | 2,257 | 1,290 | 2,911,530 |

The first line shares 12,276 pairs with the second and 50,325 with the third. The second and third share none. Together these three rows give **143,943,045 distinct pairs**. That number is a subset of the full coverage. The proof tests the complement for any remaining member of each class.

For the first line the [bijection](../partitions/README.md) also describes the intersection. The other two lines have a [separate count](count_classes.py) without using the tree catalogue. At odd order $n$ the unique centroid is determined by the condition that each branch has at most $\lfloor n/2\rfloor$ vertices. Build an unordered multiset of rooted branches within this limit. A branch root already has a parent. With degree bound $D$ it takes at most $D-1$ children and contributes a leaf exactly when it takes none. The centroid can take $D$ children. It must have at least two, so its contribution to the leaf count is zero.

For $c$ branch types of a given size and leaf count, choosing $k$ of them with repetition has $\binom{c+k-1}k$ outcomes. Keeping track of vertices, leaves and the number of branch roots gives the table below. The last line of the first table uses the coefficients where the number of leaves is at least $n-5$.

| Order | Maximum degree three or less | Five leaves or fewer | Both | Either |
|---|---:|---:|---:|---:|
| 19 | 23,846 | 3,712 | 2,678 | 24,880 |
| 17 | 5,098 | 1,782 | 1,222 | 5,658 |

The [mixed supplement](../hinge/MIXED.md) supplies 634 upper pairs. The [second supplement](../hinge/MIXED55.md) supplies 55. The table above credits only those still outstanding when the extra proofs are applied. Both use several placements for a pair where necessary. The smaller trees can be arbitrary.

## Reproduce the count

Work in this directory. Check the cited results first, including the prerequisites in the individual proof notes. Use a C++17 compiler, Python 3.9 or later and Node. First follow the [mixed replay](../hinge/MIXED.md#replay) and repeat it with `mixed55.xz.txt` in place of `mixed.xz.txt`. Save standard output of the final pipeline in this directory as `mixed.pass` and `mixed55.pass`, respectively. Only use the reports of successful runs. The combiner checks their pair lists against fixed digests. The following commands assume that the proofs listed above have been checked. The first command rebuilds the full product calculation, including its lower graphs.

~~~sh
python3 -IB after.py --threads 4 --write-final remaining.xz
python3 -IB count_classes.py
python3 -IB union.py remaining.xz --mixed mixed.pass --other mixed55.pass --inventory --write-final left.xz
python3 -IB frontier/generate.py left.xz --check
~~~

The input checkpoint and the final list use the same compressed, lexicographically sorted two-column format as [the sparse replay](after.md#digests). The SHA-256 values refer to the uncompressed bytes. Use fresh filenames for outputs. The optional `--inventory` enumerates all 317,955 and 48,629 shapes to count the three larger classes and their intersections separately. This census does not certify their packings.
