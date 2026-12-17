# Every double star at seventeen

**Finite result for review.** Choose trees of all orders from 1 through 19. Let the seventeen-tree be any double star. Then the list packs into the complete graph on 19 points.

Here $D(a,b)$ consists of two adjacent centers with $a,b$ additional leaves respectively. We allow $a=0$. At order 17 the eight choices have $a+b=15$ and $0\le a\le 7$. The [previous argument](../codex-tree-lab-20261216/packing/branches19.md) reached the first four. The others have maximum degrees 12, 11, 10 and 9. In particular, they need no hypothesis on the size or shape of a branch of the nineteen-tree.

The [earlier obstruction](../codex-tree-lab-20261216/packing/rooted-donors.md) fixed most of the packing and allowed only certain smaller odd trees to help. Here even the two largest trees can change labels. We preserve every shape except the star that we intend to replace. This can move edges across the original parity split.

## Which labels can move together?

Begin with a complete packing containing a star with center $x$ and leaf set $A$. Write $Z$ for the labels outside the star. Color each edge outside the star by its tree, calling these trees donors. Choose a second center $v\in A$.

Make one group per donor, then join the groups of the colors on $xz$ and $vz$ for each $z\in Z$. Use the resulting equivalence classes. The weight of a class is the number of edges $vu$ it owns with $u\in A\setminus\{v\}$. These positive weights sum to $|A|-1$ after discarding classes of weight zero.

Pick any collection of classes. Transpose $x$ and $v$ in every donor of every selected class.

* For $z\in Z$ the two edges to $x,v$ either exchange colors or stay put. In either case both remain covered exactly once.
* For $u\in A\setminus\{v\}$ the edge $vu$ moves to $xu$ if its donor was selected. Give $vu$ to the new tree in exchange.
* The edge $xv$ stays and no other edges change.

This yields $D(a,|A|-1-a)$ for every subset sum $a$ of the class weights. The procedure also proves that every other tree is unchanged up to isomorphism.

Write $p(v)$ for the number of donors containing $v$. There are at least $p(v)-|Z|$ positive classes. Indeed start with the positive degrees of $v$ in its donors. When processing $z$, subtract one from the weight of the group owning $vz$ and join it to the group owning $xz$. The subtraction and union together lose at most one positive group. If the groups coincide and the old weight is at least two, there is no loss.

## A short subset-sum test

If $L$ positive integers have sum less than $2L$, their subset sums include the entire interval from zero to the sum. Sort them in increasing order. Suppose the first $i-1$ terms make the interval through their sum $s$, but term $i$ is larger than $s+1$. Then $s\ge i-1$, so the sum of all the terms is at least

$$
(i-1)+(L-i+1)(i+1)=L+i(L+1-i)\ge 2L.
$$

Otherwise adjoining the next term always extends the interval without a gap.

## Why a good second center exists

Use the [star proof at nineteen](../codex-tree-lab-20261216/packing/leaves19.md). The following counting argument also applies at any odd order $n=2m+1\ge7$ **conditional on having a starting packing of the same form**.

The star has order $n-2$, so $|A|=2m-2$ and $Z=\{y,w\}$. Here $y=n-1$ is the outermost restored leaf. The other label $w$ is joined to the center $x$ in the spanning tree. In both restorations $y$ occurs only in the spanning tree and possibly the even orders. In the first restoration $x=0$ occurs outside the star only in the spanning tree. In the second $x=1$ can also occur in the tree of order $n-1$, where it is a leaf joined to $y$. Indeed $xy$ is then the only edge available at $x$ on the even side and that tree spans the even host.

The sum of donor incidences is the sum of the orders from 2 to $n$, less $n-2$. Hence

$$
\sum_u p(u)=2m^2+m+1,\qquad
p(x)\le2,\quad p(y)\le m+1,\quad p(w)\le 2m-1.
$$

Here $y$ can occur in all $m$ even trees as well as the spanning tree. The bound at $w$ counts all donor trees.

If some $v\in A$ has $p(v)\ge m+1$, it already gives at least $m-1$ positive classes. Suppose instead that $p(v)\le m$ throughout $A$. Then

$$
\sum_{v\in A}p(v)\ge m(2m-2)-1,\qquad p(w)\ge 2m-2.
$$

So all leaves have $m$ incidences, with at most one exception of $m-1$.

**Recover one class at the edge to $w$.** In the spanning tree delete $x$ and $y$. What remains is exactly the shortened tree from the restoration, on $2m-1$ points including $w$. It cannot be a star centered at $w$. Otherwise $w$ already has degree at least $2m-1$ in the spanning tree when we put back $xw$, leaving room for at most one more donor, contradicting $p(w)\ge 2m-2$. Thus in the shortened tree $w$ has a neighbor $q$ that is not a leaf. In particular $q\in A$. For this $q$, processing $w$ loses no positive group, since $xw$ and $qw$ belong to the spanning tree and $q$ has degree at least two there. This gives at least $m-1$ positive groups unless $q$ is the exceptional leaf.

**Recover another class if there is an exception.** In that case every bound on $x,y,w$ is tight. We have the second restoration. Both $w$ and $y$ occur in the tree of order two, so it owns $wy$. In the tree of order $n-1$ the path from $y$ to $w$ must therefore have length at least two. Its first step is to a nonleaf $r\in A$, since $x$ is a leaf in that tree. The edges $xy$ and $ry$ belong to that same tree. Processing $y$ for $r$ loses no positive group. If $r\ne q$, then $p(r)=m$ and this suffices. If $r=q$, both savings apply at once since the two pairs of edges lie in different donors. Either way we get at least $m-1$ positive groups.

Their total weight is $2m-3<2(m-1)$. One choice of $v$ thus supplies **every split**, as claimed. At $m=9$ the earlier certificate provides the required starting packing for all lists with a seventeen-star.

## Boundary of the argument

This is a conversion of an existing packing. It does not establish the required starting packing for arbitrary $m$. In a different packing the number of groups is a sufficient test. Even a smaller number can give all the subset sums. For the finite prerequisites see the [order-18 certificate](../../certificates/erdos-743-parity/README.md) and the [star replay](../codex-tree-lab-20261216/packing/leaves19.md#replay-and-trust-boundary).
