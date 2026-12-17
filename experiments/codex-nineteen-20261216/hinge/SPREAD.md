# A second obstruction on twelve vertices

The [score-ten](TEN.md) and [score-nine](NINE.md) graphs show that a universal split destination can indeed score below eleven on the [original test](../fusion/cut/README.md). Do the eight pairs excluded by that test now have a way in?

**None of the eight can reach any of the 507 graphs.** The reason can still be expressed by one small integer inequality, using only degrees on the independent side.

## The replacement inequality

Write $p_d$ for the number of vertices of degree $d$ on the independent side, padding to twelve vertices as before. For each vertex start by counting how far its degree is from the interval 3 through 4. Add one extra point for each vertex of degree 0, 6 or 7.

| Degree | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Points | 4 | 2 | 1 | 0 | 0 | 1 | 3 | 4 |

The 507 verified destinations have 32 different profiles between them. Each satisfies

$$
4p_0+2p_1+p_2+p_5+3p_6+4p_7\ge 24.
$$

The two new examples score 27 and 24 respectively. On the other hand, the same necessary conditions as in the [anchor enumeration](../fusion/cut/README.md#why-this-small-enumeration-suffices) give the following upper bounds for any seven-clique with independent complement left after placing the indicated red and blue trees. These use the enumeration *before* imposing the seven specific clique degrees.

| Red | Blue | Candidate profiles | Maximum points |
|---|---|---:|---:|
| 111111111 | 3333 | 4 | 23 |
| 222222 | 32222 | 75 | 23 |
| 222222 | 3333 | 43 | 22 |
| 222222 | 4332 | 117 | 23 |
| 33322 | 32222 | 115 | 23 |
| 33322 | 3333 | 75 | 22 |
| 33331 | 32222 | 120 | 23 |
| 33331 | 3333 | 49 | 21 |

Each digit counts the leaves on one hub. There are 164 distinct candidate profiles in the union of the eight rows. Actual placements may yield fewer. The strict gap between 23 and 24 suffices for the exclusion.

## Why those weights?

The search tried every vector in $\{0,1,2,3,4\}^8$. Of all 390,625 choices, **only the displayed vector** puts the lowest score on the 32 destination profiles strictly above the highest score on the 164 candidate profiles. The direction of the inequality and the coefficient range are part of this uniqueness claim.

```sh
python3 -IB spread.py --search
```

The script reads the 505 original graphs and the two new labelled destinations, and enumerates the candidate profiles again. Omit `--search` to check just the inequality. The separate continuation replays establish universality.

This argument applies to a specified collection of destinations. A [further example](COLLISION.md) attains 23 and forces a closer look at the anchor records. The eight pairs themselves already have packings by other routes.
