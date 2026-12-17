# Two further families of upper pairs

[These 55 pairs](mixed55.xz.txt) use the [same placement search and
decoder](MIXED.md). Their successful edge partitions of the order-19
half graph allow arbitrary smaller odd trees. The two groups do not
overlap with each other or with the 634 pairs in the mixed supplement.

**Maximum degree three and at most five leaves.** In 12 of the pairs,
the order-19 tree has maximum degree at most three and the order-17
tree has at most five leaves. Three more pairs reverse the roles.

**At most five nonleaves in each tree.** The remaining 40 pairs have
the following counts of vertices of degree at least two.

| Nonleaves at order 19 | Nonleaves at order 17 | Pairs |
|---:|---:|---:|
| 5 | 5 | 20 |
| 5 | 4 | 5 |
| 5 | 3 | 11 |
| 4 | 5 | 2 |
| 4 | 3 | 2 |

The first search solved 54 pairs. The wider retry solved the single
remaining pair $(3752,14)$. This supplement uses the `MIX01` format.
It stores every list of order-11 references explicitly. The
decoder ignores `--children` for this file.

Ten pairs have a [missing edge among the forced centres](PREFIX.md)
after any 15-path on any of the recorded destinations. The first
recorded placement in each of the 55 cases supports every descending
sequence of path or star requests, [one at a time](PREFIX.md#choosing-without-lookahead).

Run the [mixed replay](MIXED.md#replay) with `mixed55.xz.txt`
instead of `mixed.xz.txt`. To list the pairs, run
`python3 -IB mixed.py --pairs mixed55.xz.txt`.

## Replay record

The independent reader accepted all 55 pairs with 1,647
upper placements and 1,209 labelled destinations, in addition to
the common universal destination. It checked 36,603 graph
blocks and 7,813,805 injections. The pair IDs are canonical decimals
and the accepted pair list agrees exactly with the input list.

| Stage | Bytes | SHA-256 |
|---|---:|---|
| Printable supplement | 141,988 | `32a486b0e74492af0fe4d97198992715855d001323393d640bc4e0207a6795f6` |
| Recovered `WEAVE1` | 712,515 | `69dd72fba2d00945f5db59e1c11b13ec5a5303f2696be6f9b2b0b92817c4e8fd` |
| Working instructions after pruning | 2,288,250 | `8f68f8ca635e88a034c292600808221a8720934492655b6d7a880bcd56351d0f` |
