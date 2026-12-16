# Brooms that force a change of destination

Use the [changed host](../escape2/README.md) $E(n)$ at even order $n=2r$. Take labels $0,\ldots,n$ and join distinct labels summing to less than $n$. Remove $\{1,n-2\}$ and add $\{1,n\}$. Thus the first $r+1$ labels form a clique. Two leaves $n-2,n-1$ see only 0, and a third leaf $n$ sees only 1.

Let $A$ have a center $x$ of degree $d\ge7$, with $d-1$ leaves attached there and one arm of length $m=n-d\ge8$. Write $a_1,\ldots,a_m$ for the arm vertices in order away from $x$.

**Claim.** Suppose the edges of $E(n)$ partition into $A$, an $(n-2)$-vertex tree $B$, and a graph $U$ on the same host labels with the following property. Some $r-2$ vertices form a clique $S$ in $U$, and the remaining vertices form an independent set $L$ in $U$. Allow arbitrary edges between the two sets and isolated vertices in $L$. Then

$$
                 \Delta(B)\ \ge\ \left\lfloor\frac{m-2}{2}\right\rfloor.
$$

At order 18 all [920 destinations](../../codex-tree-lab-20261216/packing/destinations.md) have this form. Thus a strategy requiring one of them after the first two removals cannot finish the changed host. The proof leaves open other destinations or a choice of placements depending on the smaller requests.

## Proof

Use the same letters for tree vertices and their images. The tree $A$ omits exactly one host label. It must use at least two of the three host leaves, and these are leaves of the tree. At most one can be the long tip $a_m$, so $x$ is 0 or 1. If all three host leaves occur in $A$, then $x=0$ and $a_m=n$. None of the host leaves can be in $S$.

The vertices of $A$ in $S$ are independent in $A$, since every edge there belongs to $U$. In contrast, some edge of $A$ must lie in $L$. Indeed the $(r+1)$-vertex clique of the host contains at least three vertices of $L$. Their triangle cannot all belong to the tree $B$.

Suppose first that $x$ lies in $S$. Of the $r-3$ other positions in $S$, those used by $A$ must be independent vertices of the path $a_2,\ldots,a_m$. There are at most $\lfloor m/2\rfloor\le r-4$. So the omitted label belongs to $S$, all host leaves occur in $A$, and $a_m=n$ is unavailable. We now need $r-4$ independent positions on the shorter path $a_2,\ldots,a_{m-1}$. For $d\ge8$ there are at most $r-5$. For $d=7$ the shorter path has $2(r-4)-1$ vertices, so the only possible choice is $a_2,a_4,\ldots,a_{m-1}$. This puts an endpoint of every edge of $A$ in $S$, contradicting the required edge in $L$.

Thus $x$ lies in $L$. Its neighbors in $U$ all belong to $S$. Apart from the possible omitted label, they form an independent subset of $a_2,\ldots,a_m$.

* If $x=1$, one of $n-2,n-1$ is omitted and the other is $a_m$. Neither can be in $S$. Thus $d_U(x)\le\lceil(m-2)/2\rceil$.
* If $x=0$ and the omitted label belongs to $S$, again $a_m$ is unavailable. Thus $d_U(x)\le 1+\lceil(m-2)/2\rceil$.
* If $x=0$ and the omitted label lies outside $S$, then $d_U(x)\le\lceil(m-1)/2\rceil$.

The host degree is $n-2$ at 1 and $n-1$ at 0. Subtracting $d$ and the bound on $d_U(x)$ gives $d_B(x)\ge\lfloor(m-2)/2\rfloor$ in each case.

## Counting the excluded pairs

At order 18 there are **4,822** pairs in this family. Shape indices start at zero in the [leaf-extension catalogue](../../../certificates/erdos-743-parity/trees.hpp).

| Broom degree | Arm length | Broom index | Companion trees excluded | Count |
|---:|---:|---:|---|---:|
| 7 | 11 | 10128 | Maximum degree at most three | 2,410 |
| 8 | 10 | 3792 | Maximum degree at most three | 2,410 |
| 9 | 9 | 1423 | The path | 1 |
| 10 | 8 | 534 | The path | 1 |

The argument above concerns the construction using one destination. A successful packing of the same pair by another method would be consistent with this result. To check the indices and counts from the repository root use C++17.

~~~sh
c++ -std=c++17 -O3 -Icertificates/erdos-743-parity experiments/codex-nineteen-20261216/escape3/brooms.cpp -o /tmp/changed_brooms
/tmp/changed_brooms
~~~
