# When a centre has leaves of its own

The non-clique search extends to diameter-four trees whose centres have leaves attached directly. These six pairs were the first test. For each row we ask whether the two trees fit in the order-19 half graph for every possible sequence of smaller odd trees.

| Order-19 ID | Order-17 ID | Leaves at the order-17 centre | Other leaf counts by hub | Upper placements |
|---:|---:|---:|---|---:|
| 15076 | 14 | 2 | 11, 1 | 57 |
| 76893 | 33 | 3 | 10, 1 | 60 |
| 42087 | 34 | 9 | 3, 2 | 61 |
| 40257 | 79 | 8 | 5, 1 | 49 |
| 42087 | 79 | 8 | 5, 1 | 40 |
| 71560 | 79 | 8 | 5, 1 | 54 |

IDs are zero-based in the parity catalogue. The centre of a diameter-four tree is the unique vertex within distance two of every vertex. A hub in the table is a neighbour of that centre with at least one leaf.

## Search and replay

The solver took at most five different destinations from each pattern of one or two missing centre edges. Among the resulting 1,385 upper placements, the lower search retained 321. Those placements reach 272 different 56-edge graphs, of which 189 lack one centre edge and 83 lack two. Nine use 15 live vertices, 143 use 16 and 120 use 17.

For five pairs the available 13-level instructions already sufficed. For pair 42087 and 34, the first pass left a single order-15 shape unresolved. Nine further order-13 blocks finished its continuation test.

Run the [replay command](README.md#replay) with `d4six.xz.txt` as the final argument. The supplement repeats the same universal graph and adds the six new upper pairs. It contains 437 order-13 records including the repeated universal proof, alongside 273 order-15 records and the final root marker.

The printable file has 38,999 bytes and SHA-256 `a3b2259f50e45e69bc7c639ec71fabf500aa1068e7adb2a34541393629185f9e`. The expanded stream after pruning has 756,381 bytes and SHA-256 `d0c8afb16d32e69f31c0146f9ff6bd759026223c08f3d9cf775635b069fdf43f`.

The independent reader accepted all six pairs, checking 27,861 graph blocks and 3,966,423 child injections. In each case the smaller odd trees are unrestricted. The complementary even requests use the earlier parity proof.
