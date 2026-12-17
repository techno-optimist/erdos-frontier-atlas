# Four destinations on a difficult sample

The [hinge](README.md), [two-transfer](TEN.md), [score-nine](NINE.md) and [profile-collision](COLLISION.md) graphs each have an independent continuation proof. Here are **378 distinct pairs** of order-19 and order-17 trees that can reach one of them. The rows involve 298 different order-19 trees and 288 different order-17 trees.

## Replay

First replay the four universal certificates with the [existing checker](README.md#replay). Use `hinge.xz.txt`, `ten0.xz.txt`, `nine.xz.txt` and `break0.xz.txt` in turn as the final argument. Then run the following in this directory with the same compiled helper.

```sh
python3 -IB check_sample.py "$tmp/weave"
```

The sample check reads the universal destinations straight from those four files. It independently checks the tree identities, the three permutations for every row, absence of shared edges and exact coverage of the 90 edges in the order-19 half graph. Each positive row therefore works with all smaller odd requests. Even requests continue to use the parity construction.

The printable file `sample378.xz.txt` has 17,232 bytes and SHA-256 `d66214bcd2c654ad2322c5df78e2aed184fc800d30c0e201650a0f46f78a08e5`. The decoded rows contain two zero-based tree IDs, a zero-based destination ID in the order listed above, and three 19-letter permutations using A through S. Each permutation maps a host label to the corresponding label in the destination, the red tree or the blue tree, respectively.

## How the examples were found

At one stage of a separate search 190,615 pairs remained. We drew one pair from each of 1,800 sampled nonempty rows, fifteen pairs from each of the 200 largest columns, and fifteen from each of the 200 largest rows. After duplicates were removed this gave 7,744 pairs. Each destination had its own search with a budget of 1,200 nodes per pair.

| Destination | Hits during search | Retained after removing overlap |
|---|---:|---:|
| Hinge | 111 | 111 |
| Two transfers | 85 | 80 |
| Score nine | 49 | 46 |
| Profile collision | 153 | 141 |
| Total retained | | 378 |

The hit counts describe that search run. Only the retained positive rows enter the certificate. This was a deliberately uneven sample. The 378 cannot be added to another coverage count without checking intersections.

For the hinge, the seven distinguished vertices lack one edge. The complementary twelve vertices are still independent. The [four-anchor argument](../fusion/cut/README.md#why-this-small-enumeration-suffices) uses only this independence to force either a four-clique or a diamond on the anchors. One upper tree must contain the edge missing between the seven distinguished vertices. Of the 111 retained hinge placements, 109 use the diamond. Red contains the missing edge in 49 cases and blue in 62. This describes the exhibited placements and does not rule out others.
