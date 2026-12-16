# How much can a single donor do?

A single smaller tree is enough for **0.292212%** of all order-19 lists under the [one-donor test](README.md), counting unlabelled trees equally. The spanning star is included. For each such list the [order-18 packing theorem](../../../certificates/erdos-743-parity/README.md) then gives the required decomposition of the complete graph. This count has substantial overlap with other arguments in the notebook.

Every spanning tree has **some** partner at order 17 and at order 18. Indeed choose a neighbor of a leaf in a nonstar. It has degree at least two, and at least one neighbor can be set aside. Thus the complementary degree $d$ lies between 1 and 16, and the required order is at most 17. A broom at either order realizes that degree, including a path endpoint for degree one.

| Donor order | Spanning shapes with a partner | Pairs covered | Pairs available |
|---:|---:|---:|---:|
| 13 | 32,146 | 146,248 | 413,659,455 |
| 14 | 81,033 | 425,827 | 1,004,419,845 |
| 15 | 182,934 | 1,228,341 | 2,461,289,655 |
| 16 | 299,089 | 3,478,187 | 6,142,890,600 |
| 17 | 317,955 | 9,494,294 | 15,461,833,695 |
| 18 | 317,955 | 25,230,599 | 39,384,131,985 |

When the donor order is odd we can also keep the parity split. Choose the new label to be 0 in the half graph. Taking its 18 spokes leaves a half graph on 17 vertices and one isolated label. Request the surrogate among the odd trees in that smaller half and use the first construction on the spokes. The even side is untouched.

## Union over all orders

For a fixed nonstar $R$ let $D_j(R)$ be the set of degrees a donor of order $j$ could use. At each vertex of $R$ get $d$ and $k$ from the criterion and insert $d$ in every set with $j\ge d+k$. For each $j$ count the number $m_j$ of trees whose degrees **avoid** $D_j(R)$. The product of the $m_j$ counts all lists of smaller requests with no possible donor, even if many degrees would have worked. Summing over $R$ and subtracting from the total gives

~~~text
  20211180155594705783498132802542403576988 successful lists
6916620305851088833498749330571848988632000 total lists
~~~

Only four rows have no failure. The direct enumeration gives the following comparison.

| Order | Complete rows | Lists covered | Total lists |
|---:|---:|---:|---:|
| 5 | 3 | 6 | 6 |
| 6 | 5 | 35 | 36 |
| 7 | 5 | 370 | 396 |
| 8 | 4 | 7,479 | 9,108 |
| 9 | 4 | 290,880 | 428,076 |
| 10 | 4 | 23,138,448 | 45,376,056 |
| 11 | 4 | 3,826,806,376 | 10,663,373,160 |

The [asymptotic argument](asymptotic.md) asks how fast this fraction decreases. It also predicts the relative order of a successful donor.

## Replay

The [C++17 producer](census.cpp) uses the earlier tree catalogue. It prints one group per distinct degree set at each donor order and one group per distinct list of required sets at each spanning order. In both kinds of mask the bit at position $d-1$ represents degree $d$. The [Python reader](counts.py) checks the profile totals and monotonicity in $j$, then uses integer arithmetic for all counts. Both files assume the tree catalogue is correct. Run in this directory with Bash or Zsh and Python 3.9+.

~~~sh
set -o pipefail
c++ -std=c++17 -O3 census.cpp -o /tmp/atlas-census
/tmp/atlas-census | python3 -IB counts.py
~~~
