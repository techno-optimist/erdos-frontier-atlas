# Searching the open pairs in move III

**Finite lower bound for review.** The changed host $E_3$ now accepts at least **2,393,107,225 of 2,393,110,440** pairs of the two largest even trees with **all smaller requests unrestricted**. At least 123,063 of the order-18 shapes and 18,153 of the order-16 shapes individually impose no condition on the other orders. The 3,215 remaining pairs concern this computation. They do not establish an obstruction.

In particular, choose any of the 11,090 additional spanning shapes of [move III](../escape/README.md). That tree, arbitrary smaller odd trees, any of the covered even pairs and arbitrary other even trees pack in $K_{19}$. This follows by combining the two complementary hosts.

The [earlier calculation](move3.md) left 109,169 pairs of trees on 18 and 16 vertices without a complete witness in the changed host $E_3$. Continue with the same 920 order-14 destinations. Each destination works for every remaining request, so the two largest even trees can be placed without knowing the others.

## The first two passes

We looked for partitions into both requested trees and an order-14 destination. After finding one, subtract each tree separately. Either choice gives a middle graph. For a fixed middle graph, every first placement in $E_3$ leaving the appropriate tree can be combined with every second placement in that middle graph leaving the other tree. We retained one of the two middle graphs, favoring the one likely to cover more missing pairs.

In both passes we then tried all 920 destinations in that graph. The first 7,286 records of [the combined list](routes3.gz) left 23,321 pairs open during discovery. The next 6,481 records took that down to 6,768.

For discovery, each label of $E_3$ has a role in each requested tree and the lower graph. It can be omitted in some of them. The three degrees have to sum to the host degree. In particular, each of the leaves 17 and 18 has one owner. We tried different owner choices, often asking for one of the leaves to belong to the 16-tree or to the lower graph. The 18-tree can miss at most one.

When assigning a new label, for each tree count the remaining positions that could still be leaves, and the ones that would have to be leaves. Its required count must lie between those numbers. We made the same tests for omitted vertices and for positions in the seven-vertex clique of the lower graph. We grouped vertices within each tree that were interchangeable for the search, delaying the choice of a particular leaf until we had the internal vertices.

In the broad trials we also filtered the second tree by degree data. For example the two endpoint degrees of each edge, in increasing order, give a multiset invariant under relabeling. We used a short hash of this multiset and another of the vertex degrees. If either code was absent from all the missing second requests compatible with the first placement, the candidate could be skipped. The replay uses the full shape test without these filters.

## A narrower pass

We next tried longer searches for individual pairs. For each chosen middle graph we retained just one successful order-14 destination. The [last list](pins3.gz) gives 3,057 such records, with 3,553 more pairs covered by recombining the injections.

| Cumulative evidence | Pairs still open |
|---|---:|
| Earlier lists and reductions | 109,169 |
| Two broad passes | 6,768 |
| Narrow pass | 3,215 |

All three passes use the [23-byte record format](README.md#replay) of the earlier work. An unsuccessful attempt can reflect the choice of lower graphs, an unlucky search order or a budget limit. The replay only uses successful placements.

## Replay

First run the [preceding calculation](move3.md#replay) including its prerequisites. Retain its last checkpoint and the compiled reader. From the repository root run

~~~sh
p=experiments/codex-tree-lab-20261216/packing
s=experiments/codex-nineteen-20261216/escape3
/tmp/move3_more /tmp/move3-base.gz "$p" - /tmp/move3-open.gz \
  B"$s/routes3.gz" N"$s/pins3.gz"
~~~

The dash skips the steps already represented by the base checkpoint. The [reader](relay3.cpp) tries all 920 destinations in each B record and the specified one in each N record. A pair is removed only with both tree identities checked in the differences. The two requested trees can meet at any vertices, and the injections preserve the full remaining order-14 host.

The replay took about 516 CPU seconds and 63 MB. It left 804 incomplete rows and 1,167 incomplete columns. The list of 3,215 pairs agreed entry for entry with the filtered discovery run. The search and replay share graph and catalogue code.
