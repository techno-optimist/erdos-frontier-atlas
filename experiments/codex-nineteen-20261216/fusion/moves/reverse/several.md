# Splitting several branches at once

For **every** spanning tree of height two with at least two hubs and no leaves at the center, we give families of smaller requests that pack with it. The conditions are on some of the largest trees of the other parity. At order 19 this gives examples for [all 87 shapes](../../../radial/README.md) with **arbitrary odd requests through order 17**. The conditions on the even trees are essential to the statement.

The [one-branch argument](README.md) swaps a pair of labels throughout a smaller half graph. Here we cycle several labels. Some of the pairs within that cycle may already be edges. The main step is to match the displaced edges with swaps of leaves in previously placed trees.

## Example with six pairs of leaves

Take a center with six hubs carrying two leaves apiece. For the 18-tree use a center of degree 7, with five leaves on each of two hubs and five direct leaves. The construction gives 14 choices for the 16-tree, 6 for the 14-tree, 2 for the 12-tree and 1 for the 10-tree. These choices combine freely, giving 168 tuples with every other order below 19 arbitrary. The [separate star construction](../stars/README.md) gives different conditions on this same spanning shape.

We give the general rule first and return to the actual edges in this example below.

## Input and lower hypothesis

The spanning order is $N+1$. Use the graph $H_j$ on $0,\ldots,j-1$ joining distinct labels whose sum is less than $j$.

Choose $1\le m\le r$. Use positive integer gains $a_1,\ldots,a_m$, and put

$$
 A_i=\sum_{j=i}^m a_j,\qquad A_{m+1}=0,\qquad
 S=A_1,\quad X=N-r,\quad B=N-2r-S.
$$

Require $B\ge1$. We will ask for $B\ge2$ when there are edges among the labels to be cycled. For now take **any** list of positive loads $c_1,\ldots,c_t$ of total $C\le r-1$, allowing the empty list.

The spanning tree has a center of degree $r+1$. Give one neighbor load $b=N-1-r-C-S\ge B$. Number its other neighbors $0,\ldots,r-1$. Initially give them zero loads, then assign load $c_i$ to neighbor $c_i+\cdots+c_t$ for each $i$. Finally add $a_j$ to neighbor $j-1$ for $1\le j\le m$. A positive load counts leaves of a hub, and a zero means a direct leaf of the center.

**Lower hypothesis.** Suppose the requests of orders $N-1,N-3,\ldots$ pack in $H_{N-1}$, and those of orders $N-2m,N-2m-2,\ldots$ pack in $H_{N-2m}$. Ignore order one. Under this hypothesis the top $m$ requests of orders $N,N-2,\ldots,N-2m+2$ can be chosen independently by the rule below. Then the entire list packs in $K_{N+1}$.

**Unconditional range for these families.** Through spanning order 20, both required smaller hosts are covered for all choices by the [parity certificate](../../../../../certificates/erdos-743-parity/README.md). At larger orders we keep the stated hypothesis. At every order the top $m$ requests still have the specified conditions.

### Why this reaches every shape without direct leaves

Write the positive loads as $b\ge a\ge u_1\ge\cdots\ge u_{r-1}\ge1$. Use $r-1$ copies of 1 as the initial list of $c_i$. Use $a$ as the first gain and append $u_i-1$ for each $u_i>1$, in order. Now $B=b$. If $B=1$ all loads are one, so $m=1$ and no internal edge needs repair. Thus the parameters below work for every such shape.

## The choices at the top orders

Put $M=N-2m$. Use the following increasing positions for labels $v_i$ in the last half graph $H_M$.

$$
  \ell_i=X-A_i-m-\mathbf1_{2(r+A_i)\ge N}
  \qquad (1\le i\le m).
$$

Call a pair $i<j$ internal when $\ell_i+\ell_j<M$. If there are internal pairs require $B\ge2$. For each $i$ with a later internal neighbor let $k_i$ be the largest such neighbor. These $i$ form an initial segment $1,\ldots,p$, with $k_1\ge\cdots\ge k_p\ge p+1$.

If there are no internal pairs there are no partners. Otherwise set $k_{p+1}=p+1$ and assign partners to $j=1,\ldots,k_1-1$.

* For $j\le p$ use the later partner $k_j$.
* For $p<j<k_1$ use the unique earlier partner $i$ with $k_{i+1}\le j<k_i$.

For each $j=1,\ldots,m$ form a tree of order $n_j=N-2j+2$. Its center has degree

$$
 d_j=X-A_j-j+1,
$$

and its positive loads form an ordered partition of $L_j=r+A_j-j$. Fill out the degree with direct leaves. The ordering is needed only to witness these rules.

1. The first part is at least $\max(1,2(r+A_j)+1-N)$. No **proper** prefix sums to $A_j$.
2. If $j$ has a later partner, use at least two parts and take the last part at least $r-j+1$.
3. If $j$ has an earlier partner other than 1, use a single part.

The first bound guarantees enough room for the hubs, since it is at least $L_j-d_j+2$. A single part works whenever rule 2 does not apply. Under rule 2 one can always take $(A_j-1,r-j+1)$, since $j<m$, $A_j\ge2$ and $N-2r-A_j\ge B\ge2$.

## The initial placements

Use the [composition rule](README.md#a-placement-rule) from the one-branch proof. For order $n$, turn each partial sum $s$ of a composition of $n-2$, including zero, into the label $s+\mathbf1_{2s>n-2}$. The advancing map $f$ takes each such label to the next and fixes everything else, including the last label. A copy of $H_{n-2}$ has coordinate $f(z)-1$ for old label $z$, dropping the two positions with $f(z)=n-1$. In the removed graph every advancing label has degree one plus its part. Fixed labels have degree one and no two of them are adjacent there.

Use the composition $(r,b+S,c_1,\ldots,c_t)$ in $H_{N+1}$. As in the [initial placement](README.md#the-initial-tree), the removed tree has center 0 next to $r$ and the highest $r$ physical labels. The branch at $r$ has load $b+S$ and its leaves are $C+1,\ldots,N-r$ except $r$. The other $r$ neighbors have the specified initial loads, numbering them by **reverse coordinates** $z=N-\text{physical label}$. In particular the positive ones have reverse coordinates given by the suffix sums of the $c_i$. The first half in the lower hypothesis fills the copy of $H_{N-1}$.

Work now in reverse coordinates on the complementary $H_N$. Write $x=X$ for the large branch and $v_i=i-1$ for the recipient of gain $a_i$. The old leaves available at $x$ include every reverse coordinate in

$$
                        F=\{r,\ldots,X-1\}.
$$

Indeed these have physical labels from $r+1$ through $N-r$, so they occur in the displayed leaf list. The desired change is for $x$ to give away $S$ leaves from $F$.

At each step $j$ in the reverse half, use the composition with first part $d_j-1$ and remaining parts the chosen loads of the tree of order $n_j$. We refer to that tree as donor $j$. Its center is the current coordinate 0. In fact the first positive advancing position is

$$
                     w_j=d_j-\mathbf1_{2(r+A_j)\ge N}.
$$

Every positive advancing position is adjacent to 0 in the removed graph. When $w_j=d_j$ we have $2d_j>n_j$. Otherwise the first load bound makes $f(w_j)\ge n_j-w_j$. Every later advancing position is at least $f(w_j)$ and has image at least that large. Thus all other nonleaves are hubs at 0 and all remaining vertices are leaves. Use the second half of the lower hypothesis in the final graph $G$, a copy of $H_M$.

### Tracking the labels

At step $j$ the current coordinate of $v_j$ is 0. Indeed each future recipient was below the first positive advancing position of every previous step and so its coordinate went down by one each time. At its own step it goes to $w_j-1$. Thereafter it again loses one per step. The first positive advancing position of a later step is strictly above its current coordinate, since the $A_j$ strictly decrease and the indicator in $w_j$ cannot increase. This gives exactly the final positions $\ell_i$ above.

The coordinate of $x$ at step $j$ is $X-j+1$. This is a fixed label because the cut for it would require a proper prefix of the loads summing to $A_j$. When $j=r$ it is the last label and is fixed as well. Thus its final coordinate is $X-m$, interpreted as an isolate when $m=r$. At every step $j<r$ it is a leaf of donor $j$ at $v_j$, since $w_j+(X-j+1)\ge n_j$ by $N-2r-A_j\ge1$.

The degree of $v_i$ in $G$ is $r+A_i-m$ by the half-graph degree formula. The degree of $x$ there is $r-m$. Its neighbors are the old reverse labels $m,\ldots,r-1$, each shifted down by $m$. In particular it sees none of the $v_i$. Outside the moving set $\{v_1,\ldots,v_m,x\}$ the neighborhoods decrease by inclusion from $v_1$ to $x$, since the coordinates increase. Every member of the largest external neighborhood outside the smallest belongs to $F$. To see the upper bound on its original label, a neighbor of $v_1$ has final coordinate at most $r+S-m$, and a surviving coordinate decreases by at most one at each step. Thus its old label is at most $r+S<X$. For the lower bound, every label below $r$ either is a recipient or belongs to the common neighborhood.

## The cycle and its repair

In every tree packed in $G$ send $v_1$ to $x$, $v_{i+1}$ to $v_i$ and $x$ to $v_m$. This is a permutation even when $x$ started isolated. On external edges the nested neighborhoods show that only leaves in $F$ are being transferred from $x$ in the spanning tree. The changes in degrees of the packed graph at the moving labels, including internal edges, are $+S$ at $x$ and $-a_j$ at $v_j$.

If there are no internal pairs this proves the claim. Otherwise the new internal edges are $xv_j$ for $1\le j<k_1$. Every internal pair with both indices above 1 goes to an existing internal pair by decreasing both indices by one. In row $i$ the pairs with larger endpoint that disappear are precisely

$$
                  (i,t)\qquad k_{i+1}\le t\le k_i
                  \qquad (1\le i\le p).
$$

The last pair in each row is assigned to index $i$, and the others to their larger endpoints. This gives exactly the partner rule above. In particular we can replace each new internal edge $xv_j$ in its **old donor** by the corresponding lost edge incident to $v_j$.

For each such $j$ let $u$ be its partner's label. In donor $j$ the label $x$ is a leaf at $v_j$. The label $u$ is also a leaf, as we verify below. Write $z_j$ for its parent. **Swap these two leaves $x,u$ in donor $j$.** This fills the lost edge $v_ju$ and exchanges $uz_j$ for $xz_j$. We show that $z_j$ is a fresh leaf in $F$ for every swap.

### Verifying the leaf swaps

The label $u$ is fixed by the advancing map at step $j$. Earlier recipients are below $w_j$ by the position argument and later ones have not reached coordinate 0 yet. Since $u$ and $v_j$ are adjacent in $G$, they are not adjacent in this donor. Thus $u$ is a leaf whose parent $z_j$ is a positive advancing position. No other recipient can be this parent.

There are three cases.

* **Later partner.** The current coordinate of $u$ is between 1 and $r-j$. With at least two positive loads, the last advancing position is $n_j-1$ minus the last load. Indeed the second positive advancing label is already above the middle by the first load bound. By rule 2 the last advancing position is at most $X-j$. It is adjacent to $u$ in the half graph, and the edge is removed since the image of that position is $n_j-1$. This identifies $z_j$. It disappears from the smaller host.
* **Earlier partner other than 1.** Rule 3 leaves just one positive advancing position, so it is $z_j$ and disappears. Its current coordinate is at most $d_j\le X-j$.
* **Partner 1.** All these indices come last in the list of swaps. The coordinate of $v_1$ at step $j$ is $X-S-j$, since internal pairs require $2(r+S)>N$. Its parent's current coordinate is at most $n_j-1-(X-S-j)=r+S-j+1\le X-j$. The parent need not disappear. The edge $v_1z_j$ in this donor guarantees that $z_j$ is outside the neighborhood of $v_1$ in $G$.

In every case $z_j$ had original label at most $X-1$, since it could have decreased by at most $j-1$ so far. Its label is at least $r$ because labels below $r$ other than the current center have never been positive advancing positions up to their own step, and earlier recipients are below $w_j$. Thus $z_j\in F$. The disappearing parents are distinct from one another and from all later parents, and they cannot be used by $G$. In the last case the parents are distinct because different donors cannot both have the same edge at $v_1$. Hence none of the extra transfers duplicates another or a transfer from the cycle.

The swaps restore exactly the initial set of occupied internal edges. Each swap preserves degrees in its donor because the exchanged vertices are leaves. The net degree changes computed for the cycle therefore hold for the packed blocks together. All remaining changes transfer distinct leaves from $x$ to recipients, so we have given each $v_j$ exactly $a_j$ leaves and kept $b$ leaves at $x$. This completes the proof.

## Six hubs revisited

Here $N=18$, $r=m=5$, the initial additional loads are four ones, and the gains are $2,1,1,1,1$. The final graph is $H_8$ with the five recipients at $1,3,5,6,7$ and $x$ isolated. Its internal pairs join recipient 1 to recipients 2, 3 and 4. The three donor swaps use respective partners 4, 1 and 1. The 18-tree has degree 7 at its center and rule 2 forces its two loads to be 5 and 5.

## Checks

Run `python3 -IB several.py` in this directory. The [checker](several.py) shares the [basic graph operations](check.py) of the one-branch test. It enumerates the allowed partitions in each slot and tests the literal graph operations by varying one slot at a time, including the final cycle and every leaf swap. The argument above establishes the full product. Different load partitions in a slot give different free trees, since a tree with at least two positive loads has a unique center, and a double star can only come from the single-part partition.

The [recorded run](several.txt) includes all shapes without direct leaves through spanning order 20. It lists the order-19 products by hexadecimal load digits and gives further checks with direct leaves and with many equal loads. The larger examples check the reduction only. No new lower-host packing theorem is assumed for those tests.
