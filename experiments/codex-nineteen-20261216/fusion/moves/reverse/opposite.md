# Put all the restrictions on the other side

At order 19, the [first diameter-four construction](diameter.md) can impose conditions on the even orders while allowing all the smaller odd requests. Here is a second way to handle **the same 367 spanning shapes**, leaving every even request arbitrary. In particular **1,341 pairs** of a non-strict spanning tree and a 17-tree work with every other request unrestricted.

| Conditions used at order 19 | Spanning shapes |
|---|---:|
| Strict removal, smaller trees arbitrary | 189 |
| Order 17 only | 131 |
| Orders 17 and 15 | 42 |
| Orders 17, 15 and 13 | 4 |
| Orders 17, 15, 13 and 11 | 1 |

The number of pairs is for the 131 shapes in the second row. The counts describe sufficient conditions and may overlap the [other pair calculations](../../../products/README.md). The two ways of placing restrictions can each be used for a given spanning shape. The existence of the two options does not imply that every list of smaller trees satisfies one of them.

## A different first composition

In this note the spanning order is **$N+2$**. The point of the shift is to keep $N$ as the order of the first donor in the [cycle construction](several.md). We use the notation and proof there for the transfers inside $H_N$, the graph joining distinct labels with sum below $N$.

Give the spanning tree a center with $q\ge2$ positive loads, largest $b$, and also $e$ direct leaves. Let $r=q+e-1$. List the other $q-1$ positive loads as $p_i$ in increasing order. Thus

$$
                         N=r+b+\sum_i p_i.
$$

If $\sum_i(p_i-1)\le e$, use the [strict case](diameter.md#choosing-the-parameters), with no transfers and $m=0$. Otherwise choose the following parameters.

* Take the longest prefix $F$ whose total excess $\sum_{i\in F}(p_i-1)$ is at most $e$. Write $\sigma$ for the remaining allowance and $P$ for the ordinary sum of the loads in $F$. Write $u$ for the next load and $m_0$ for the number of loads after $F$. Then $\sigma<u-1\le b-1$ and $P+m_0=r-\sigma$.
* If $m_0\ge2$ and $P+u\le r$, take $u$ off the remaining list and put it **before** the entries of $F$. Put $m=m_0-1$ and $w=\max(0,m+1-u)$. Otherwise leave $F$ unchanged and take $m=w=m_0$.
* Form a list $c_1,\ldots,c_t$ of $w$ ones **followed by** the updated $F$. Write $g_1,\ldots,g_m$ for the remaining loads in decreasing order. Take gains $a_j=g_j-\mathbf1_{j\le w}$. They are positive since the remaining loads are at least two.

Put $S=\sum a_j$ and $C=\sum c_i$. Now $r-\sigma\le C\le r$ since in the case with $u$ prepended we have $C=P+\max(m+1,u)$. Also $C+S=\sum p_i$. In particular

$$
                       B=N-2r-S=b+C-r\ge b-\sigma\ge2 .
$$

Use the choices of the $m$ donors of orders $N,N-2,\ldots,N-2m+2$ specified in [the partner rule](several.md#the-choices-at-the-top-orders) with exactly these $N,r,a_j$. The bound on $B$ suffices for the rule, including when there are internal edges. As before $m\le\lfloor(N+1)/3\rfloor-2$ when $N+1\ge12$, since the test for keeping one more load in $F$ is at least as permissive as the test in the [first construction](diameter.md#how-many-donors).

**Lower hypothesis.** Require the requests of orders $N+1,N-1,\ldots$ to pack in $H_{N+1}$ and those of orders $N-2m,N-2m-2,\ldots$ to pack in $H_{N-2m}$. Ignore order one. For $m=0$ the latter host is $H_N$. Both hypotheses hold for all smaller requests through **spanning order 19** by the [lower certificate](../../../../../certificates/erdos-743-parity/README.md). At larger orders the stated hypotheses remain. Under these conditions we claim a packing into $K_{N+2}$.

## The first half stays put

Use the complement of $H_{N+2}$ for the copy of $H_{N+1}$ and an isolate. This whole side is finished. In the non-strict case apply the [composition rule](README.md#a-placement-rule) in $H_{N+2}$ to

$$
                          (c_1,\ldots,c_t,b+S,r).
$$

We check the initial tree and the coordinates available to the cycle. All partial sums at most $C$ are unshifted since $C\le r<N/2$. The center is the shifted label $N-r+1$ at the last nonterminal cut. It is adjacent in the difference to all labels 0 through $r$, since its image is $N+1$ and those labels have positive images. These are all its neighbors. The large branch at physical label $C$ has load $b+S$. The other advancing labels give the hubs with the stated $c_i$. All remaining labels have degree one and no two of them are adjacent in the difference, so this is a tree.

For an old label $j$ mapped by $f$ in this composition, its coordinate in the remaining copy of $H_N$ is $f(j)-1$ if present. We have the following precise correspondence.

* The large branch has coordinate $X=N-r$.
* The other $r$ neighbors of the center have coordinates $0,\ldots,r-1$. The initial load $c_i$ occurs at coordinate $c_1+\cdots+c_i-1$. Thus the first $w$ positions have unit loads and the rest of the positive loads start at positions at least $m$. In the case with $u$ prepended, this uses $w+u-1\ge m$.
* Every coordinate $z$ from $r$ through $X-1$ comes from the fixed physical label $z+1$. This label is a leaf at the large branch. Indeed $C+(z+1)<N+2$, whereas $f(C)+f(z+1)=(X+1)+(z+1)\ge N+2$.

These are precisely the data needed for [the transfers and their repair](several.md#the-cycle-and-its-repair). The proof inside $H_N$ uses only the coordinates $X$ and $0,\ldots,m-1$, and the availability of the leaf interval $r,\ldots,X-1$. It does not use the initial loads at the recipients. In particular the different bound $C\le r$ here causes no change inside $H_N$. Perform those transfers. The first $m$ positions now have loads $g_j$, the large branch retains load $b$, and the remaining loads are the updated $F$. This proves the claim.

### The six equal branches

For six hubs carrying two leaves apiece at spanning order 19, take $N=17$, $r=5$. The list $c_i$ is $(1,1,1,2)$ and the gains are $(1,1,1,2)$. The hub loads at the first five coordinates start as $1,1,1,0,2$. After the transfers they are all two. The allowed counts at orders 17, 15, 13 and 11 are respectively $1,3,6,2$. Every combination works.

## Replay

Run `python3 -IB opposite.py` here. The [checker](opposite.py) uses the [same donor choices](several.py), but applies the operations on the new physical labels. It subtracts every moved block from $H_{N+2}$ and checks the actual remaining spanning tree against the requested loads. It varies one donor at a time in 2,055 checks of non-strict shapes at order 19. The proof gives the product across donor choices.

The [output](opposite.txt) includes the counts through spanning order 19 and a list of the non-strict order-19 cases with no direct leaves, using hexadecimal load digits. The 1,341 pairs count all the one-donor rows, including those with direct leaves. Each accepted load partition for a fixed donor degree gives a different free tree by the [center argument](several.md#checks).
