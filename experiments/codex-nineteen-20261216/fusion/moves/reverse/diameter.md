# A partner construction for every spanning tree of diameter four

At order 19 there are 367 unlabelled trees of diameter exactly four. **Each of the 367 can head a family allowing every odd request through 17 and every order through 11.** The family may impose conditions on orders 18, 16, 14 and 12. The permitted sets at those orders combine freely, and each contains a nonstar. Most spanning shapes need fewer of these conditions.

| Spanning order | Shapes | Strict | One donor | Two donors | Three donors | Four donors |
|---|---:|---:|---:|---:|---:|---:|
| 19 | 367 | 189 | 101 | 69 | 7 | 1 |
| 20 | 471 | 234 | 122 | 101 | 13 | 1 |

A donor is one of the prescribed trees in the [cycle construction](several.md), starting at the order just below the spanning order and counting down by two. The strict column is separate. At 19 it has completely arbitrary smaller requests. At 20 it uses a [strict](../../../../codex-tree-lab-20261216/packing/chain.md) choice for order 19, for example the path, and allows every order through 18. In the donor columns at 20 the only possible restrictions are on orders 19, 17, 15 and 13. The counts concern this construction and can overlap other arguments. They do not resolve unrestricted tree packing.

### Two examples

* At order 19 the unique four-donor case has six hubs with two leaves apiece. Start the [cycle](several.md) with $r=5$, additional loads $(2,1,1)$ and gains $(2,1,1,2)$. The five initial neighbor loads $0,1,1,0,2$ become $2,2,2,2,2$. The large branch keeps two leaves too. The numbers of choices for the four donors are $1,14,6,2$. This version leaves order 10 arbitrary. The [star transfers](../stars/README.md) give another product of choices.
* For hub loads $(3,3,3,2,2)$ or $(3,3,3,3,1)$, use $r=4$ and gains $(3,2,2)$. The initial additional loads are $(2,1)$ and $(1,1,1)$ respectively. The same $3\cdot9\cdot2=54$ triples at orders 18, 16 and 14 work for both.

## Statement at arbitrary orders

Take a spanning tree of diameter four on $N+1$ vertices. One can choose an integer $m\ge0$ and, when $m>0$, nonempty sets of nonstar trees at orders

$$
                     N,\ N-2,\ \ldots,\ N-2m+2
$$

so every combination packs with the spanning tree under the following lower hypothesis. The requests at orders $N-1,N-3,\ldots$ must pack in $H_{N-1}$ and those at orders $N-2m,N-2m-2,\ldots$ must pack in $H_{N-2m}$. Here $H_j$ joins distinct labels with sum below $j$ on $0,\ldots,j-1$. Ignore order one. For $N\ge12$ we can take

$$
                             m\le \lfloor N/3\rfloor-2 .
$$

For $m=0$ the second host is $H_N$ itself. To avoid relying on a general theorem for that host one may first peel a path of order $N$ and use the lower hypothesis for $H_{N-2}$ instead. The path uses precisely the edges with sums $N-2,N-1$, alternating between the two ends of the label interval. This explains the strict column at order 20. With this convention all the half-graph premises in the opening table follow from the [finite certificate through 18](../../../../../certificates/erdos-743-parity/README.md).

## Choosing the parameters

Let the center of the spanning tree have $q\ge2$ neighbors with positive loads and $e$ direct leaves. Write $r=q+e-1$. Put aside a largest load $b$, and write the remaining $q-1$ positive loads as $p_1,\ldots,p_{q-1}$ in increasing order. The excess of a load $p$ is $p-1$.

If $\sum(p_i-1)\le e$, then $\sum p_i\le r$. This is the [strict case](../../../../codex-tree-lab-20261216/packing/chain.md#two-consequences) and we take $m=0$. One suitable composition is $(p_1,\ldots,p_{q-1},b,r)$.

Otherwise, use the following procedure.

1. Take the longest initial segment $F$ of the $p_i$ whose total excess is at most $e$. Write $P$ for its ordinary sum and $\sigma$ for its unused excess allowance. Let $u$ be the first load outside $F$. We have $\sigma<u-1\le b-1$, so $\sigma\le b-2$. Every remaining load is at least two.
2. Let $m_0$ be the number of remaining loads. If $m_0\ge2$ and $P+u\le r-1$, append $u$ to $F$ and set $m=m_0-1$, $w=\max(0,m-u)$. Otherwise keep $F$ unchanged and put $m=m_0$, $w=m-1$.
3. Use the updated $F$ in its current order followed by $w$ ones as the list $c_1,\ldots,c_t$ of the [cycle construction](several.md). Write $g_1,\ldots,g_m$ for the still unassigned loads in decreasing order. Use gains $a_1=g_1$ and $a_j=g_j-\mathbf1_{j\le w+1}$ for $2\le j\le m$.

**Checking the loads.** With no append, the total $C$ of the initial list is $P+m_0-1=r-1-\sigma$. With the append it is $P+\max(u,m)$, between $r-1-\sigma$ and $r-1$. Thus the initial list fits, and the parameter $B$ of the cycle satisfies

$$
                   B=b+C-r+1\ge b-\sigma\ge2.
$$

To check the identity, the initial loads and the gains together have sum $\sum p_i$, since each of the $w$ initial ones is subtracted once in forming the gains. Now use $N=r+1+b+\sum p_i$ and $B=N-2r-\sum a_i$.

The $w$ ones start in positions 1 through $w$, counting from zero as in the cycle construction. Every other member of the initial list starts at a position at least $m$. In the append case this follows from $u+w\ge m$, and otherwise from $w=m-1$. The gains act on positions 0 through $m-1$, creating exactly the loads $g_j$. All remaining positions without an assigned load are direct leaves. The conditions of the cycle construction hold and the large branch retains exactly $b$.

## How many donors?

Before the possible append, each of the $m_0$ remaining loads and the largest load $b$ is at least two. Including the hub itself, each such branch uses at least three vertices, so $3(m_0+1)\le N$. For $N\ge12$, the only way to exceed the claimed bound would be to have $m_0=\lfloor N/3\rfloor-1$ with no append. Then $m_0\ge3$ and $N\le3(m_0+1)+2$. If $u\ge3$, the same branches would need at least $4(m_0+1)$ vertices, a contradiction. So $u=2$ and $P+u\le P+m_0-1\le r-1$. The append is possible after all.

This bound is sharp **within the gain construction** when $N=3q$ and every one of $q\ge4$ hubs carries two leaves. More generally the procedure minimizes $m$ among representations by the given positive gains and initial suffix-sum positions in the non-strict case. Indeed, all $m$ gain positions end up with positive loads. Suppose $h$ other positive loads besides the large branch are left unchanged. Then $h=q-1-m$. Their positions are all at least $m$. If $h>0$, all but the one at the smallest such position have total load at most $r-1-m$ by subtracting suffix sums. Their total excess is at most $r-1-m-(h-1)=e$. Thus at most one more load than the original $F$ can stay unchanged. Even this requires their sum to fit in $r-1$, hence $P+u\le r-1$, and at least one gain must remain. These are exactly the append tests. This argument also applies if a smaller load is chosen as the large branch, since our original $F$ used the smallest loads available. In the equal-two case $F$ is empty before the append, forcing $m\ge q-2$.

## Check the table

Run `python3 -IB diameter.py` here. It uses the [cycle checker](several.py) and [graph operations](check.py). It generates every partition of $N$ into branch sizes with at least two parts of size at least two. There are $p(N)-N$ such partitions, with $p$ the partition number. The center is unique, so each gives a different tree.

The [calculation](diameter.py) checks the actual spanning shape from each parameter assignment. For strict rows it subtracts the lower host. In the remaining cases it exercises the edge construction varying one donor slot at a time, with 2,874 checks at order 19 and 4,514 at order 20. The full products and arbitrary-order assertion use the proof of the cycle construction.
