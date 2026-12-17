# What remains after removing the overlaps

**Conditional count.** Both readers agree on the total after the 505-host calculation. The full check of the identities of its 190,615 gaps is still running. This table assumes the [listed digest](after.md#digests) for that starting set.

**15,461,792,693 of 15,461,833,695 pairs** after combining the proofs. There are 302,712 complete rows and 42,968 complete columns. The remaining **41,002 pairs** have no witness in this count.

The [map](frontier/index.html) groups the remaining pairs by maximum degree, leaf count or diameter. Every square with gaps shows an actual pair from the list. These are gaps in the proofs used here. They give no evidence of a counterexample.

## What is counted

A row is one free tree of order 19. A column is one free tree of order 17. Mark a cell only if **every** choice of the other seventeen trees is permitted. In particular, an argument that needs a particular 18-tree cannot mark a cell. Every entry in the table below counts unlabelled shapes. There is no weighting by the number of labelings.

The [combiner](union.py) starts with the exact complement of the [product calculation](after.md). It checks the conversion between the two catalogues in both directions and reconstructs the trees from the centroid ranks. All tests apply to those reconstructed shapes or to binding lists of pairs. It deletes a pair the first time a proof applies. The order of the tests affects how much credit each gets and leaves their union unchanged.

The column headed “Applies to” counts only the starting set of 43,214 pairs.

| Proof | Applies to | Newly counted | Remaining |
|---|---:|---:|---:|
| Unrestricted columns | 417 | 417 | 42,797 |
| At most three nonleaves in the 19-tree | 236 | 236 | 42,561 |
| Distance three | 37 | 37 | 42,524 |
| Three hubs with loads 2, 3, 10 | 4 | 3 | 42,521 |
| Both subcubic | 36 | 36 | 42,485 |
| Both with at most five leaves | 7 | 6 | 42,479 |
| Both spiders | 121 | 121 | 42,358 |
| Both of diameter at most four | 575 | 458 | 41,900 |
| Individual placements | 53 | 19 | 41,881 |
| Width four | 8 | 8 | 41,873 |
| One donor | 47 | 6 | 41,867 |
| The changed 17-host | 873 | 865 | 41,002 |

The final list has SHA-256 `30e04f1dacb431f3c3056ce233a134eba27267f5fbec479d9c8bc01b03f2f26d`.

## Proofs used

* **Columns.** [High degree](../../codex-tree-lab-20261216/packing/branches19.md), [double stars](../double.md) and [two branches](../arms/README.md) together give nineteen unrestricted columns.
* **Rows.** The [at-most-three-nonleaves proof](../three/README.md) handles 73 spanning shapes. For the [distance-three family](../four/README.md), diameter five with exactly four nonleaves forces a path on those four nonleaves. Requiring the two centers to have degree two puts every pendant edge at an end of that path. There are seven positive splits. Add [one particular three-hub shape](../fusion/grow/nineteen.md).
* **Restricted pairs.** Use the separate proofs for [degree at most three](limited/subcubic.md), [at most five leaves](limited/README.md), [spiders](limited/spiders.md) and [diameter at most four](../radial/diameter/README.md). Each of these four proofs imposes the same condition on both trees.
* **Individual placements.** [The direct list](singles.txt) has 452 pairs. The check fixes its digest and uses the pair indices. The actual edge check is `python3 -IB singles.py`.
* **Different hosts.** [The width-four proof](../escape/extended.md) gives 6,468 additional spanning shapes outside the ordinary strict list. [Moving an edge at order 17](../side/README.md) gives 134 specified columns and 11,979 spanning shapes outside the two strict lists. For both calculations we match trees by the sorted parenthesis encoding at a center, taking the smaller code if there are two centers. For the 134 columns we also check the digest of the row-to-centroid correspondence returned by the independent reader.
* **One donor.** Apply [the replacement criterion](../fusion/README.md) with the tree of order 17 as donor. For a non-star spanning tree, use a vertex of degree $d$ with a leaf neighbor and ask for degree $18-d$ somewhere in the 17-tree. The other inequality in that criterion is exactly the requirement of a leaf neighbor. The spanning star is already covered.

We also tried the [two-copy construction](../fusion/multi.md#turning-the-construction-around). [The comparison](compare_twins.py) found **zero** of its 334,716 pairs among the 53,032 gaps after the first two additional searches. All later gap lists are subsets of that one. Run `python3 -IB compare_twins.py remaining.xz` on a later list to check it directly. This is a calculation about overlap, without an impossibility implication.

## Reproduce the count

Work in this directory. Check the cited results first, including the prerequisites in the individual proof notes. Use a C++17 compiler, Python 3.9 or later and Node. The following commands assume that the proofs listed above have been checked. The first command rebuilds the full product calculation, including its lower graphs.

~~~sh
python3 -IB after.py --threads 4 --write-final remaining.xz
python3 -IB count_classes.py
python3 -IB union.py remaining.xz --inventory --write-final left.xz
python3 -IB frontier/generate.py left.xz --check
~~~

The input checkpoint and the final list use the same compressed, lexicographically sorted two-column format as [the sparse replay](after.md#digests). The SHA-256 values refer to the uncompressed bytes. Use fresh filenames for outputs. The optional `--inventory` enumerates all 317,955 and 48,629 shapes to count the three larger classes and their intersections separately. This census does not certify their packings.
