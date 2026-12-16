# Seven further pairs with a missing centre edge

The [same replay](README.md#replay) handles seven more pairs from the height-two search. Each pair admits arbitrary lower odd requests in the 19-vertex half graph. The even orders pack in its complement by the earlier parity result.

| Order 19 | Order 17 | Upper placements | Additional order-13 records found in the search |
|---:|---:|---:|---:|
| 76893 | 10525 | 54 | 190 |
| 98342 | 9868 | 31 | 11 |
| 40105 | 5631 | 27 | 114 |
| 76895 | 5631 | 48 | 465 |
| 71779 | 5631 | 20 | 200 |
| 76895 | 10525 | 113 | 32 |
| 71822 | 5631 | 91 | 1 |

These are zero-based tree IDs in the parity catalogue. Separate searches can cover some of the same pairs. Each pair counts only once in a union.

## What changed

The first search sampled many destinations by their patterns of missing edges among the seven star centres. Given a pair of trees, it often returned the first compatible graph in each class. We retained the witness, removed just the winning graph from the available set, and searched the same class again. We also combined internal vertices with equal degrees and identical open neighbourhoods in the tree induced by the nonleaves. Their attached leaf sets are interchangeable. Every proposed placement was checked on the original labels.

This was particularly useful for the last two rows. Pooling the enlarged sets of placements brought the number of unresolved 15-vertex requests down from 313 to 13 and from 644 to one. Each remaining request was handled by jointly placing a 15-tree and a 13-tree, using the intervening 13-level graph for additional continuations whenever possible.

The selected witnesses use 384 upper placements and 321 distinct partial destinations. Of these destinations, 49 have 16 live vertices and 272 have 17. Sixty-seven lack one centre edge and 254 lack two.

## Check the extension

Run the previous replay command with `seven.xz.txt` in place of `hinge.xz.txt`. The two packages can be checked separately. The new package repeats the single universal graph and its proof to use the same checker. Its seven upper pairs are disjoint from the fifteen in the first package.

The file adds 44 order-11 blocks, 1,448 order-13 blocks and 322 order-15 blocks to the shared 505-host numbering. The printable file has 113,831 bytes and SHA-256 `cf2232677ab6a830791cf606c6e44fc5329e08f223ff7aaaea188e711360ac62`. The expanded working stream after pruning has 1,655,488 bytes and SHA-256 `ab54056b8c9fd3756fb97fe38537f8e1113549719c0741d42e6ee302a2ebee22`.

The independent reader accepted all seven pairs, checking 33,046 graph blocks and 5,849,855 child injections. It also rechecked the repeated universal host. The supplementary package uses the original checker and numbered destinations unchanged.
