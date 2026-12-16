# Split a branch by moving the whole lower packing

Start with a tree of height two. It has a branch with $a+b$ leaves and also a leaf attached directly to the center. We want to move $a$ of the leaves of the large branch to that direct leaf. This note gives a way to do it by interchanging two labels in every tree of one parity below the two top orders.

For example, at order 19 put **seven** hubs at a center, with leaf counts $4,2,1,1,1,1,1$. The construction works with **14 choices of the 18-tree and every choice of all orders through 17**. The analogous statement for $5,2,1,1,1,1,1$ at order 20 allows 14 choices at order 19 and every choice through 18.

## The all-orders statement

Write $H_m$ for the graph on labels $0,\ldots,m-1$ joining distinct labels whose sum is below $m$. A load at a neighbor of a center means the number of leaves attached to that neighbor. A zero load makes it a direct leaf.

**Lower hypothesis.** For the given requests, assume that the trees of orders $N-1,N-3,\ldots$ pack into $H_{N-1}$ and the trees of orders $N-2,N-4,\ldots$ pack into $H_{N-2}$. Order one can be ignored. This is a hypothesis on two separate half graphs. The argument below works whether $N$ is odd or even.

Choose integers $r\ge2$ and $a\ge1$ with $2(r+a)\le N$. Choose positive integers $c_1,\ldots,c_h$ of total $C\le r-1$, allowing the empty list. Put

$$
 b=N-1-r-a-C,\qquad d=N-r-a,\qquad L=r+a-1.
$$

Thus $b\ge a$ and $d\ge L+1$. Use these two trees.

* $R$ has order $N+1$. Give its center degree $r+1$ with positive loads $a,b,c_1,\ldots,c_h$. The other $r-1-h$ neighbors are direct leaves.
* $T$ has order $N$. Give its center degree $d$. Its positive loads form any partition of $L$ **except** a partition in which all parts are equal to the same divisor of $a$. Fill the other neighbor positions with direct leaves.

**Claim.** Under the lower hypothesis these two trees pack with the smaller requests into $K_{N+1}$.

**Unconditional range from the lower certificate.** For $N+1\le20$ the [finite parity result](../../../../../certificates/erdos-743-parity/README.md) supplies the lower hypothesis for all requests. In particular the step to order 20 uses only the hosts through 18. At larger orders the claim retains the explicit hypothesis above. The conditions on the top two trees still apply throughout.

## A placement rule

Here is the [composition rule](../../../../codex-tree-lab-20261216/packing/chain.md) in the notation we need. For a composition of $m-2$ take its partial sums including 0 and $m-2$. For each such sum use the label

$$
                     i(s)=s+\mathbf1_{2s>m-2}.
$$

Let $f$ take each listed label except the last to the next one and fix all others. Its values are 1 through $m-2$ once each and $m-1$ twice. Edges with $f(i)+f(j)<m$ form a copy of $H_{m-2}$ by mapping $i$ to $f(i)-1$ and ignoring the two positions mapped to $m-1$ by $f$. These edges lie in $H_m$ since $f(i)\ge i$.

In the difference, a vertex at which $f$ advances has degree one plus the corresponding part. Every other vertex has degree one. To see this, put $w(j)=j+\mathbf1_{2j<m}$. The two degrees before subtraction are $m-w(j)$ and $m-1-w(f(j))$, the latter also giving zero for an ignored position. Now $w(i(s))=s+1$. No two vertices fixed by $f$ can be adjacent in the difference.

## The initial tree

On labels $0,\ldots,N$ apply the rule to $H_{N+1}$ with

$$
                         (r,a+b,c_1,\ldots,c_h).
$$

Use the copy of $H_{N-1}$ for its given packing. In the difference, label 0 sees label $r$ and the $r$ highest labels $N-r+1,\ldots,N$. Indeed $f(0)=r$ and $f(r)=N-C\ge N-r+1$. All later advancing labels are at least $N-C$. They carry the positive loads $c_i$. In particular all the nonleaves other than 0 are adjacent to 0. The difference is a tree, since every other vertex has degree one and cannot meet another such vertex. Label $N$ is one of the direct leaves.

The leaves at $r$ are precisely

$$
                    C+1,\ldots,N-r\quad\text{except } r.
$$

Indeed a neighbor other than 0 in the original host has label $j$ with $1\le j\le N-r$ and $j\ne r$. These labels are fixed by $f$, and $f(r)+j\ge N+1$ exactly when $j\ge C+1$. This branch has load $a+b$.

## Place the second tree in reverse order

Order the parts of the partition for $T$ as $t_1,\ldots,t_k$ so that **no prefix sums to $a$**. Such an order exists. If a prefix has sum $a$, it has a nonempty suffix since $L>a$. Pick unequal parts on opposite sides, put them at the boundary by permutations within the sides and interchange them. Only the sum at the boundary can change in this last exchange. All earlier sums are below $a$ and all later ones are above. If we cannot find unequal parts across the boundary then every part is the same divisor of $a$, the excluded case.

The complement of $H_{N+1}$ is $H_N$ on labels $1,\ldots,N$ in reverse, with 0 isolated. Use the **reverse coordinate** $z=N-j$ for physical label $j$. Apply the rule to $H_N$ with

$$
                           (d-1,t_1,\ldots,t_k).
$$

Write $g$ for its advancing map. The second difference is $T$, centered at reverse coordinate 0. In fact $g(0)=d$ for $N>2(r+a)$, and $g(0)=d-1$ in equality. Every later advancing position $z>0$ is a neighbor of 0 in the difference. In the first case $g(0)+g(z)\ge N$ since $2d>N$. In equality $N=2d$, the first such position is $d-1$ and its image is at least $d+1$. Thus again all nonleaves except the center are its neighbors and the remaining vertices are leaves.

## The only exchange

The lower $H_{N-2}$ has reverse coordinates $z$ on the outer host and local coordinates $g(z)-1$ inside the copy. Let $X=N-r$ be the reverse coordinate of the original large branch. We have $g(X)=X$ because $X=i(d-1+a)$ and the chosen ordering avoids prefix $a$.

In the lower copy the two reverse coordinates $X,0$ have the following neighbors, still written in reverse coordinates.

| Position | Neighbors in the lower copy |
|---|---|
| $X$ | $1,\ldots,r-1$ |
| 0 when $N>2(r+a)$ | $1,\ldots,r+a-1$ |
| 0 when $N=2(r+a)$ | $1,\ldots,r+a-2$ and $r+a$ |

Indeed the test for a neighbor $z$ of $X$ is $g(z)<r$. For a neighbor of 0 it is $g(z)<N-g(0)$, with $z=0$ always excluded. In equality the reverse coordinate $r+a-1$ advances past the threshold while $r+a$ is fixed. This gives the last row, including the skipped middle position.

Let $D$ be the extra neighbors of 0 in this table. There are $a$ of them, all in $[r,r+a]$. Their physical labels $N-z$ are leaves of the large branch, since

$$
               r<N-r-a\le N-z\le N-r,\qquad C\le r-1.
$$

Now transpose $X$ and 0 in **every tree of the lower $H_{N-2}$ packing**. The common neighbors retain both edges. The changed edges in that block move from 0 to $X$ at exactly the positions in $D$. In physical labels, this block takes the $a$ edges from $r$ to those leaves and returns the corresponding edges from $N$. It meets neither of the other packed blocks. The remaining spanning tree has load $b$ at $r$ and load $a$ at $N$, as required.

## Counting the partners

Write $p(L)$ for the partition number and $\tau(u)$ for the number of positive divisors of $u$. The number of choices for $T$ is

$$
                      p(L)-\tau(\gcd(a,r-1)).
$$

The discarded constant parts divide both $L$ and $a$. The center can be recognized by its degree $d$ except possibly when $d=L+1$ and the partition has just one part. In that exceptional double star either of the two equal-degree vertices gives the same partition. Thus no two credited partitions represent the same free tree.

To specialize to [no direct leaves](../../../radial/README.md) in $R$, take $r-1$ other hubs each with one leaf. For $N=18$ and again for $N=19$, the choices $2\le r\le7$ and $2\le a\le9-r$ give **21 distinct spanning trees and 256 pairs of top trees** at each order. Each has positive loads $b,a,1,\ldots,1$. These are outside [strict removal](../../../../codex-tree-lab-20261216/packing/chain.md#two-consequences), since the sum excluding $b$ is $a+r-1>r$. Other packing arguments can overlap the counts.

## Replay

Run `python3 -IB check.py` here. The [checker](check.py) tests every parameter and partition in the claim for spanning orders 7 through 21, enumerating the additional loads up to ordering. It checks the two literal lower-host placements and the exchanged partition of the complete edge set, the two tree shapes and the counting formula. It prints the no-direct-leaf cases at 19 and 20 using hexadecimal load digits. The checks at 21 verify only the reduction to lower hosts. Internal packings at that step still require the lower hypothesis.

## Moving several branches

A [cycle and its repair](several.md) move several groups of leaves at once. For **all 367 spanning trees of diameter four** at order 19, there are two ways to use this idea.

* [Restrict only the upper even orders](diameter.md). Every smaller odd tree is arbitrary. There is also a version for spanning order 20.
* [Restrict only the upper odd orders](opposite.md). Every even tree is arbitrary. In 131 of the 178 non-strict cases there is a condition on the 17-tree alone, giving 1,341 pairs with all remaining orders free.

These are conditions on the trees that donate leaves. They do not require the donors to have diameter four. For a different choice of hypotheses see the [pair map](../../../radial/diameter/README.md).
