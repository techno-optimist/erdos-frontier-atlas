# Three choices for the even trees

**53,350 spanning shapes with every smaller request free.** We can now choose a packing of the even orders in the ordinary host, [move I](finish.md) or [move III](finish3.md). Their [width-four signatures](../escape/README.md#changing-both-lower-hosts) are `0137f`, `1127f` and `1235f`.

For each of the 34 minimal sets of odd signatures, take the union of spanning shapes obtainable with any member and any of these three even choices. Intersect those 34 unions. An actual odd packing determines a set containing at least one of the minimal sets. We may choose the even host after seeing that set.

* With the odd host fixed at the ordinary signature, 14,645 shapes work outside the 38,329 ordinary strict removals.
* Allowing the odd permutations gives 15,021 shapes outside the strict list. This includes 235 beyond the [previous calculation](../escape/extended.md) combined with the fixed move III list.

Would permuting rows of the three even packings as well help in this test? The following patterns pass the window conditions and leave no further option. Each column of masks describes one group. Each digit describes one row, in hexadecimal.

| Host | Largest tree | Second tree | All smaller | Available signatures |
|---|---|---|---|---|
| Ordinary | 0122f | 00150 | 00000 | All three |
| I | 11242 | 0003d | 00000 | I only |
| III | 12258 | 00107 | 00000 | III only |

In each pattern both trees induce forests on the displayed edges. The first meets at least four rows and the second at least two, as required on 19 labels. The second has just two nonempty rows, so test all 20 ordered placements of those two rows relative to the first. This shows a limitation of these necessary tests applied independently. We do not require that the same trees actually realize all three patterns.

## Replay

Verify the three host results and [window calculation](../escape/README.md#replay) first. With Node.js 18 or later run `node rows3.js --compare` in this directory. The [script](rows3.js) reuses the earlier placement code. Add `--list` to print the 15,021 non-strict tree codes.
