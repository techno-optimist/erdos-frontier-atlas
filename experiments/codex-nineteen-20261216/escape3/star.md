# The last sixteen requests with a 16-star

**Finite result for review.** In the changed host $E_1$ from [move I](../escape2/README.md), all even tree requests through order 18 pack when the 16-tree is a star. In particular, every one of the [6,149 additional spanning shapes](../escape/README.md) for that move works in $K_{19}$ with the 16-star and arbitrary other smaller requests. This result concerns one split and one fixed choice of the 16-tree.

The [short scan](../escape2/stars.cpp) left 16 pairs of orders 18 and 14. The wide scan closed two of them. We handle all 16 here so only the short scan is needed.

## The position of the center

A broom has one center of degree $d$, one long arm of length $b$ edges and $d-1$ other leaves. Its order is $d+b$. In each of the sixteen cases the 18-tree is a broom, and its center degree is 8, 9, 10 or 11.

By the [star criterion](../escape2/README.md#why-a-long-arm-can-be-difficult), it suffices to pack the smaller requests in $H_{16}$ together with a broom of degree $d$, $d-1$ or $d-2$ centered at label 0. Here $H_m$ joins labels $0,\ldots,m-1$ with sum below $m$, excluding loops. In the three cases, the arm in $H_{16}$ has length $16-d$, $17-d$ or $18-d$, respectively. The ability to choose among those lengths matters.

## Two consecutive stars

The pairs $(204,0)$ and $(534,0)$, in [zero-based shape order](../../../certificates/erdos-743-parity/trees.hpp), ask for a second star at order 14. Their 18-tree center degrees are 11 and 10. We can treat both at once.

**One of three brooms suffices.** For any even requests of orders 12 down to 2, a suitable broom centered at 0 with degree 7, 8 or 9 packs with them in $H_{14}$.

To see why this is useful, a broom centered at 0 in $H_{m-2}$ can grow to a broom in $H_m$ while adding the order-$(m-2)$ star. Keep 0 fixed and shift the other labels up by one. Add a leaf at 0 with label $m-1$ and a leaf at either 0 or the tip with label 1. The remaining $m-3$ edges incident to 1 form the star. Thus the center degree can increase by two or one.

For $m=16$, starting from any degree in $7,8,9$, choose the increase to obtain degree 9 or 10. Either of those two degrees works in the preceding reduction for both 18-trees.

### Checking the three-broom assertion

At each order $m$ in the table, try every possible indicated arm from 0. Each successive label must be unused and adjacent to the preceding label. The rest of the broom is forced. In the remainder, look for an injection of $H_{m-4}$ leaving the required $(m-2)$-tree. This leaves all smaller parity requests free by the [lower result](../../../certificates/erdos-743-parity/README.md). Alternatively the smaller half results follow from $H_{18}$ by successively requesting largest stars, which must take the universal vertex each time.

| Host | Arm lengths | Center degrees | Second shapes witnessed | Left to treat |
|---|---|---|---:|---|
| $H_{14}$ | 5–7 | 7–9 | 550 of 551 | 12-star |
| $H_{12}$ | 4–7 | 5–8 | 105 of 106 | 10-star |
| $H_{10}$ | 3–7 | 3–7 | 23 of 23 | none |

Read from the bottom up. When the missing request is a star, the previous extension increases the center degree by one or two. Every degree in a lower row of the table can reach a permitted degree in the row above. This proves the assertion for all suffixes. It allows the choice of broom to depend on the suffix.

## Fourteen direct placements

For each remaining pair, place the shortened broom in $H_{16}$ and reserve one of the 4,432 verified order-12 destinations. Subtract both edge sets. The remaining 13 edges must give a copy of the specified 14-tree. This leaves every smaller request free.

The [fourteen rows](tips.txt) contain, in order, the original 18-tree center degree, the requested 14-tree number, the arm length in $H_{16}$, and the destination number. The next entries give the arm labels in order out from 0, omitting 0. The final entries give the image of each destination vertex in increasing label order. Destinations are numbered from zero among the `12 U` rows of [extra16.txt](../../../certificates/erdos-743-parity/extra16.txt), retaining the input labels. Their verification is part of the lower proof.

For example the first row shortens the degree-11 broom to an arm of length five. In $H_{16}$ use $0,14,1,2,6,4$ as the arm. Reserve destination 3992 on labels $1,3,4,5,6,7,9,2,10,0,11,12,13$. The remaining tree has two adjacent vertices of degree seven with six leaves at each.

For discovery we assigned roles to each label in the broom, the requested tree and a candidate destination. The three degrees must add to the host degree. Restrict the broom center to label 0, group interchangeable leaves and search many destinations with the same six high vertices and degree pattern together. This is the [simultaneous search method](../../codex-tree-lab-20261216/packing/discovery.md#sharing-a-search-across-many-children) with a prescribed center. An earlier search using a sample of broom placements missed these cases. The check depends only on the displayed placements.

## Replay

From the repository root, run the lower proof and the short scan if not already checked on the same inputs. Use Python 3.9+ and a C++17 compiler.

~~~sh
p=experiments/codex-tree-lab-20261216/packing
c=certificates/erdos-743-parity
s=experiments/codex-nineteen-20261216
python3 -IB "$c/verify.py" --through-18
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/escape2/stars.cpp" -o /tmp/changed_stars
/tmp/changed_stars "$c" "$p" "$s/escape2/stars.txt"
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/escape3/finish_star.cpp" -o /tmp/finish_star
/tmp/finish_star "$c/extra16.txt" "$s/escape3/tips.txt"
~~~

The [last checker](finish_star.cpp) confirms the three rows of the table, the 14 placements and the full list of 16 pairs. Compare that list to the gaps printed by the short scan. The computations share the parity tree catalogue and graph operations. Independent review would be useful. The argument leaves a separate question of how many other 16-trees can replace the star in this fixed host.
