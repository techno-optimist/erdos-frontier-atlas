# The exact prescribed-root criterion for spiders

Take the [prescribed-root ordering problem](CENTROID.md) on ranks $1,\ldots,t$ with a fresh root at $t+1$. At each rank $i$ at most one larger rank $f(i)\le t$ is forbidden as its parent. Suppose $t\ge1$ and the tree $F$ is formed from paths meeting only at the prescribed root, one endpoint of every path. We call their lengths the arm sizes.

**Theorem.** An order exists for every forbidden list if and only if the root is a centroid and has a one-edge arm.

This gives a second even exception of [the packing construction](HOLES.md) at every size in this family. The test applies to the rooted tree before subdivision and before adding the extra direct leaf. Necessity concerns universality against the abstract lists. It need not hold for the lists encountered in a particular packing.

For necessity, forbidding $t$ at every smaller rank forces $t$ onto a one-edge arm. Forbidding $i+1$ at every $i<t$ rules out consecutive ranks on any one arm, since ranks increase along it. Thus every arm has size at most $\lceil t/2\rceil$, exactly the centroid condition.

## Two paths and one spare rank

Reserve a one-edge arm. We first prove that the remaining ranks can form two paths of any nonnegative sizes summing to $t-1$ and differing by at most two. In either path a rank uses the next larger rank of the same path as parent, or the fresh root if there is none.

Put a sign $w_t=1$ at the top rank. Proceed downward, setting $w_i=-w_{i+1}$ if $f(i)=i+1$ and $w_i=w_{i+1}$ otherwise. The two sign classes are legal paths. Each rank either uses $i+1$ legally or has the opposite sign from its only forbidden parent.

Write $S=\sum_i w_i$. Choose a spare rank $x$ and reverse the signs below $x$. The difference in class sizes is now
$$
 D_x=\sum_{i>x}w_i-\sum_{i<x}w_i.
$$
It runs from $S-w_1$ to $w_t-S$ in steps of magnitude at most two and has the parity of $t-1$.

* For difference zero, $t$ is odd, so $|S|\ge1$ and the endpoints straddle zero.
* For difference one, $t$ is even. When $S=0$ an endpoint works. Otherwise $|S|\ge2$ and we pass through absolute difference one.
* For difference two, $t$ is odd. When $|S|\ge3$ we pass through absolute difference two. If $|S|=1$, take a spare rank of the minority sign and leave all the other signs unchanged. Both signs occur since this case requires $t\ge3$.

The resulting signs have the right sizes. The only possible violation is at $i=x-1$, if it exists. Indeed all other ranks below $x$ still satisfy the original adjacent-sign rule, as do those above it.

**Moving the spare rank.** Suppose a violation occurs at $i$, whose next larger rank of the same sign is $j=f(i)$, with $i<x<j$. Give $x$ that sign and make $j$ spare. This preserves both counts. The parent of $i$ is now $x$, which is legal. No rank other than $i$ had $j$ as a parent. Only the newly filled rank $x$ may now violate its condition, and if so its new parent lies above the new spare rank $j$. Repeat. The spare rank strictly increases, so the process stops. This proves the two-path assertion.

## Fitting all the arms

Splitting a legal path into consecutive pieces gives legal arms, since each piece can start at the fresh root. Thus we may first combine any groups of arm sizes and later cut them apart. Keep one one-edge arm as the spare throughout. If it is the only arm there is nothing to prove.

Set $m=\lfloor(t-1)/2\rfloor$. If a group has size at least $m$ and at most $\lceil t/2\rceil$, it and the remaining total differ by at most two. Use the two-path assertion. Otherwise all group sizes are less than $m$. With at least four groups the two smallest sum to at most $m$, so combine them and repeat. At most two groups would already give a size at least $m$. The only remaining case therefore has three positive group sizes below $m$.

If all three are equal, give one an independent set of ranks from the forbidden forest. The larger side of a bipartition has enough ranks. On the remainder keep the spare and form two equal paths by the preceding construction. Here and below, a restriction to a subset of ranks keeps their order and drops prohibitions with targets outside the subset.

Otherwise name the three sizes $a,b,c$ with $a>c$. Use the two-path construction to obtain chains $A,B$ of sizes $m$ and $t-1-m$, in some order. Read each from largest rank to smallest. Let $y$ be the $(b+1)$st largest rank of $B$. We may choose the names of the chains so the $(c+1)$st **smallest** rank of $A$ exceeds $y$. Indeed in each chain the $(c+1)$st smallest rank is at least its own $(b+1)$st largest, since $b+c+1$ is at least each chain size. Take as $B$ the chain with the smaller $(b+1)$st largest rank.

For $s=a$ or $c$ keep the smallest $s$ ranks of $A$ as one arm and the largest $b$ ranks of $B$ as another. The third arm consists of the upper part of $A$ followed by the lower part of $B$. Its only new internal edge gives $y$ the parent at the $(s+1)$st smallest rank of $A$. Both choices give a parent larger than $y$, and these two parents are distinct. At most one can be forbidden. The resulting three sizes are $a,b,c$ as required. Cutting the grouped arms apart finishes the proof.

## Replay

Run `python3 -IBO patharms.py`. This constructs the order for every admissible arm partition against all $(t-1)!$ maximal forbidden lists through $t=9$, then for 1,000 larger seeded examples with partial lists. It checks the arm sizes, the use of each rank once, and the order and legality of every edge. There are 725,760 checks at $t=9$ alone. The proof for arbitrary size is independent of these tests.
