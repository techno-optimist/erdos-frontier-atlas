# Merging a star in the changed half

Here is a reduction for an arbitrary order, conditional on a smaller packing. Write $E(n)$ for $H_n$ on labels $0,\ldots,n-1$ with a spare label $n$ and edge $\{1,n-2\}$ moved to $\{1,n\}$. Thus $E(18)$ is the [first changed host](../escape2/README.md). Its 0 has degree $n-1$, with the edge to $n$ missing. The labels $1,\ldots,n-3,n$ in that order induce $H_{n-2}$. The other two labels $n-2,n-1$ see only 0.

Consider parity requests at orders $n,n-2,\ldots$ with $n\ge7$. Write $A$ for the largest tree and $B$ for one of the others, of order $m$. Suppose vertices $x\in A$ and $y\in B$ satisfy

$$
    d_A(x)+d_B(y)=n-1,
    \qquad x\text{ has at least } n-1-m\text{ leaf neighbors}.
$$

These are the hypotheses in the [ordinary star merger](../../codex-tree-lab-20261216/packing/merge.md). In the changed half assume also that at least one of the following holds.

1. $m<n-2$.
2. A neighbor of $x$ has degree at least three.
3. The vertex $x$ has at least two leaf neighbors and a neighbor $q$ of degree two whose other neighbor $v$ is not a leaf. Some neighbor $z$ of $y$ has a leaf neighbor $w\ne y$.

**Claim.** We can construct a replacement tree $S$ of order $m$. A packing in $H_{n-2}$ of the smaller requests with $S$ in place of $B$ gives the desired packing in $E(n)$. The lower certificate supplies the smaller packing for all such requests at order 18.

## Constructing the replacement

Call neighbors of the respective centers marked. Remove $x$ from $A$ and reserve $n-1-m$ of its singleton components. Leave them aside. The active components have $m$ vertices, one marked vertex per component, and exactly $b=d_B(y)$ unmarked vertices in all.

Choose an initial component with an unmarked vertex and write $q$ for its marked vertex. Such a component exists since $b>0$. In case 2 use one whose marked vertex $q$ had degree at least three. In case 3 use the one containing $q$. We only need those extra choices when $m=n-2$, so case 3 then leaves at least one unreserved singleton.

Remove $y$ from $B$. Its $b$ branches have $b$ marked roots. Place them on the active vertices, starting with the nonsingleton branches. Put each root on an unused unmarked vertex in a component already reached. Put every other vertex of its branch at the marked vertex of a fresh component. Bring those components into the reached set. Usually choose the largest fresh components first. The $m-1-b$ nonroots consume exactly the components other than the initial one.

For case 3 place the branch of $z$ first, putting $z$ at $v$ and $w$ at the marked vertex of an unreserved singleton. For any remaining nonroots use the usual order. After this first branch at least one unmarked vertex is still available in the initial component, since $v$ has a neighbor other than $q$ there.

There is always a place for the next root. While any fresh component has an unmarked vertex, each ordinary nonsingleton branch adds at least one such vertex. Once all unmarked vertices are in reached components, their remaining count is exactly the number of roots left. Each new branch connects fresh components to the reached ones without creating a cycle. The result is a tree $S$ on the active vertices. All active vertices belong to both trees except the initial marked vertex $q$, which belongs only to $A$.

## The exceptional leaf

Restoring $x,y$ at a common center gives one spoke per active vertex and one per reserved singleton. In an ordinary star all positions are interchangeable. In $E(n)$ one position in the smaller half, namely $n$, cannot receive a spoke.

When $m<n-2$, $S$ cannot use this position. In the smaller packing the largest tree spans $H_{n-2}$ and uses its only edge at $n$. Put the reserved singleton leaves at the remaining neighbors of 0.

When $m=n-2$, the position $n$ is a forced leaf of $S$. We can arrange for it to be shared by $A$ and $B$. In case 2, $q$ still has degree at least two and cannot be that leaf. In case 3, $q$ and the image of $w$ are leaves at the same vertex $v$. If needed, exchange these indistinguishable leaves of $S$.

At a shared leaf exactly one of the two trees supplies the sole edge of $S$ there. The other tree contributes a singleton marked component there, supplying the spoke. Move just that singleton to a new position instead. There are now exactly two positions to fill outside the smaller half, namely $n-2$ and $n-1$. Use one for this singleton and the other for the reserved singleton. The partition uses precisely the required edges of $E(n)$.

The [predicate](join.hpp) records which degree matches meet these sufficient conditions. Failure of the predicate leaves the request undecided.

## Checks and counts

From the repository root compile and run the [construction check](join_check.cpp) with C++17.

~~~sh
c++ -std=c++17 -O3 -Icertificates/erdos-743-parity experiments/codex-nineteen-20261216/escape3/join_check.cpp -o /tmp/changed_join
/tmp/changed_join
~~~

For every pair of free trees satisfying the predicate at orders 7 through 14, the check constructs $S$, then tries every possible leaf in the exceptional position when $S$ is spanning. It tests the two injections literally, requiring their union to be the prescribed star and replacement with no repeated edges. It compares a search for the centers and marked vertices with the degree predicate. There were 65,264 eligible pairs and 350,169 placements.

At order 18 we group trees by the sets of degrees they require or offer, counting each pair once even when more than one merger is available.

| Other order | Eligible pairs of shapes |
|---:|---:|
| 16 | 2,868,236 |
| 14 | 418,397 |
| 12 | 49,503 |
| 10 | 5,730 |
| 8 | 654 |
| 6 | 75 |
| 4 | 9 |
| 2 | 1 |

Different rows can overlap on the same sequence. At order 16 the predicate also overlaps the [earlier rectangle coverage](../escape2/README.md) heavily. It gives 4,389 additional pairs after excluding the already established 16-star column.
