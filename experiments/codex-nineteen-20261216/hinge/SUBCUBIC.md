# Fifteen pairs with maximum degree three

For each pair below, the two upper trees admit an edge partition of the order-19 half graph together with *every* choice of smaller odd trees. Both upper trees in each pair have maximum degree exactly three. IDs are zero-based in the parity catalogue.

Two trees occur repeatedly. For order 19, tree 294824 has a centre with three neighbours. Two neighbours each lead to two hubs and the third leads to one hub. Each of the five hubs carries two leaves. For order 17, tree 45373 has a four-edge path with two hubs attached at each end. Each hub carries two leaves.

| Order-19 ID | Order-17 ID | Retained upper placements |
|---:|---:|---:|
| 294824 | 43844 | 46 |
| 294824 | 43912 | 81 |
| 294824 | 44802 | 81 |
| 294824 | 45972 | 33 |
| 294824 | 47017 | 30 |
| 294824 | 47888 | 53 |
| 294824 | 47892 | 50 |
| 294824 | 47913 | 66 |
| 294824 | 47938 | 43 |
| 294824 | 47955 | 53 |
| 294824 | 48109 | 50 |
| 294824 | 48626 | 29 |
| 296201 | 45373 | 42 |
| 315774 | 45373 | 50 |
| 317236 | 45373 | 52 |

## How the placements were found

The search extended known order-13 destinations by a new star, allowing one or two missing edges among the seven distinguished vertices. It grouped the candidates by which edges were missing. For each of 115 groups, the first pass tested up to 256 candidates together and kept at most two successful upper placements for each pair. This produced 982 placements.

For every order-15 tree, the search pooled the order-13 continuations available from those placements. Where they did not suffice, it searched for simultaneous placements of the order-15 tree and an outstanding order-13 request. A success left a known universal order-11 graph and supplied a new order-13 record.

The first pass completed eleven pairs. For the four others the first libraries left 142, 175, 270 and 117 order-15 shapes unresolved. The second pass changed the candidate ranking and allowed up to eight hits per group. Combining the 514 further placements with the first ones reduced the unresolved counts to 30, 7, 30 and 2. The simultaneous placement method finished those cases.

## Replay

The final proof uses 759 placements reaching 627 partial destinations. Of those destinations, 88 lack one edge and 539 lack two among the seven distinguished vertices. Twelve use 15 live vertices, 256 use 16 and 359 use 17.

Run the [replay command](README.md#replay) with `subcubic.xz.txt` as the final argument. The supplement repeats the universal hinge proof. It adds 19 records of order 11, 1,657 of order 13 and 628 of order 15, followed by the root marker.

The printable file has 134,224 bytes and SHA-256 `2fed237c02a41f75b839216b2059303a31df5d12eb57d8b0a4ffce1d1758ad59`. The pruned continuation stream has 2,076,074 bytes and SHA-256 `afb1af66b7630e91207a5fa0d339e11e985889b0a0db5464b2807330474ec122`.

The independent reader accepted all fifteen pairs, checking 35,191 graph blocks and 6,854,541 child injections. A separate lookup of the catalogue degrees confirmed maximum degree three for both members of every pair.
