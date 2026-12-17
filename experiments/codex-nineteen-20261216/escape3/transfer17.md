# Place the 17-tree again in a different graph

**28 pairs with all smaller orders free.** The [list](transfer17.txt) involves 19 distinct spanning shapes and 14 shapes of the 17-tree. It is disjoint from both [the first window list](window17.md) and [the fifth-row list](fifth.md).

For a pair $(R,A)$ of orders 19 and 17, consider a third request $B$ of order 15. The graph available for $A$ may now depend on $B$. This lets us reuse parts of the [odd half proof](../../../certificates/erdos-743-parity/PAIRS.md).

1. Take the complement in $K_{19}$ of any one of the [three verified even hosts](rows3.md). Let $J$ be a 72-edge graph with the adjacencies of $H_{17}$ on 0 through 12. The rows 17 through 13 have neighbors only among columns 0 through 3, given by the hexadecimal digits of its signature in order. Label 18 is unused. Place $J$ so the difference is $R$.
2. From the [rectangle instructions](../../../certificates/erdos-743-parity/rectangles.txt) take a graph $G$ with 56 edges. Place it in $J$ so the difference is $A$. This step needs a fresh injection because the original host was $H_{17}$.
3. Place an indicated 42-edge destination in $G$ so the difference is $B$. Each destination used here is a verified universal graph for all odd requests of orders 13 through 3.

The injections compose. The whole packing uses $18+16+14+42=90$ edges on the odd side and 81 on the even side. We require these placements separately for **every** one of the 7,741 choices of $B$ for the same pair $(R,A)$. Choices at all other orders remain arbitrary. We make no claim that $J$ itself is universal.

## Replay

Verify the [three even hosts](rows3.md) and [order-17 proof](../../../certificates/erdos-743-parity/README.md) first. From the repository root run

~~~sh
s=experiments/codex-nineteen-20261216/escape3
c=certificates/erdos-743-parity
c++ -O3 -std=c++17 -I"$c" "$s/transfer17.cpp" -o /tmp/transfer17
/tmp/transfer17 "$c" "$s/transfer17.txt" "$s/schedule17.txt"
~~~

The [reader](transfer17.cpp) searches for the first placements, then follows the [schedule](schedule17.txt). Each line gives a one-based line number in the rectangle file and a zero-based index in the reader's signature list. The child numbers on the rectangle line index order-13 hosts, first in [hosts15.txt](../../../certificates/erdos-743-parity/hosts15.txt) and then [extra17.txt](../../../certificates/erdos-743-parity/extra17.txt). The reader uses only entries marked U, relying on the earlier verification of all those entries. Every placement still needs its injection and difference checked. Omitting the schedule in favor of `--search` as the final argument prints a new schedule to standard output and takes longer.

The list uses zero-based [catalogue](../../../certificates/erdos-743-parity/trees.hpp) indices. Its SHA-256 is `e069fb1e64f7eb8b36a7239d5835efdb3c52d8246c50b7a7b64e23eac3e0a255`.

The scheduled replay took about 4.4 CPU seconds. It gave `PASS 28 pairs, 476 steps`. Removing the last step in a test copy left an open pair and caused rejection. The initial scan had used the [window search](../escape/windows.js) to match the 19-trees. The replay reconstructs those matches in C++. Both calculations use the parity embedding and shape routines at the lower orders.
