# Removing a complete star from two trees

Consider [Erdős problem 743](https://www.erdosproblems.com/743), the Gyárfás–Lehel tree packing conjecture. Write $T_i$ for a tree of order $i$. The order-$n$ star as $T_n$ gives an immediate reduction to $K_{n-1}$. If $T_{n-1}$ is a star, one can instead use a leaf of $T_n$ at its center. Both reductions appear in [Gyárfás and Lehel, *Packing trees of different order into* $K_n$, proof of Theorem 1, cases A and B](https://www.renyi.hu/~gyarfas/Cikkek/10_GyarfasLehel_PackingTreesOfDifferentOrderIntoKn.pdf).

This note gives an exact criterion for exchanging two specified trees for a complete star and one replacement tree. It includes the second reduction. No priority is claimed.

## A local criterion

Choose $2\le m<n$, $x\in T_n$, and $y\in T_m$. Put $k=d_{T_n}(x)$ and $d=d_{T_m}(y)$.

**Claim.** Place the two trees edge-disjointly on $n$ labels with $x,y$ identified. There exists such a placement whose union consists of the complete star at the identified label and a tree of order $m$ avoiding that label if and only if

$$
 k+d=n-1
 \quad\text{and}\quad
 x\text{ has at least } n-1-m\text{ leaf neighbors in } T_n .
$$

The replacement tree may be chosen by the construction. All other trees in the sequence remain unchanged.

**Necessity.** The star requires $n-1$ incident edges. There are $n-1-m$ labels away from the center unused by the replacement tree. Each is isolated in $T_n-x$, hence a leaf neighbor of $x$.

**Sufficiency.** Work on the labels of $T_n$. Removing $x$ gives $k$ components, each with one marked vertex that was adjacent to $x$. Reserve $n-1-m$ singleton components and leave them untouched. The active components now contain $m$ vertices in $m-d$ components. Of these vertices exactly $d$ are unmarked.

Removing $y$ gives $d$ branches, rooted at the former neighbors of $y$. We will put their roots on the $d$ unmarked vertices. The other $m-1-d$ branch vertices go on all but one of the active marked vertices.

Start with a largest active component as the reached set. Process all nonsingleton branches first. For each branch do the following.

1. Put its root on any unused unmarked vertex in the reached set.
2. Put each remaining vertex of the branch on the marked vertex of a fresh component, taking fresh components in decreasing order of size. Add these components to the reached set.

There is always space in the first step. Initially $d\ge1$ and a largest component has an unmarked vertex. While any unreached component has an unmarked vertex, each nonsingleton branch brings in at least one such vertex. Once all unmarked vertices are reached, the unfilled ones suffice for the remaining roots. There are also exactly enough fresh components by the count $m-1-d$ above.

Each branch connects its new components to the old reached set by a tree. Its new edges run between distinct components, so no edge is repeated. After all nonsingleton branches, every active component has been reached. Place the singleton branch roots on the remaining unmarked vertices. The combined forest edges form a tree of order $m$. Restoring the identified label completes the star, since its two lists of neighbors are precisely the marked and unmarked vertices.

## Using the replacement

Call the resulting tree $S_m$. Suppose the sequence of orders $1,\dots,n-1$ with $T_m$ replaced by $S_m$ packs into $K_{n-1}$. Extend the embedding of $S_m$ to a bijection on the $n-1$ labels away from the star center by assigning the reserved singleton labels arbitrarily. Add the center and restore the partition of the star and $S_m$ into $T_n$ and $T_m$. This gives the required order-$n$ packing. No relabeling compatibility condition is needed for the smaller trees.

When $m=n-1$, a pair of degrees summing to $n-1$ suffices. In particular, if $T_{n-1}$ is a star then any leaf of $T_n$ works. For a less immediate example, if $T_{n-1}$ has a vertex of degree $n-3$, any degree-two vertex of $T_n$ works.

Among the $7{,}741\cdot3{,}159=24{,}453{,}819$ pairs of unlabelled trees at orders 15 and 14, exactly 338,234 admit this degree match. This count concerns the specified reduction only. It neither counts all packable pairs nor supplies a lower-order theorem.

## The same reduction in a half-complete graph

Use the [half-complete convention](chain.md) where $H_n$ joins distinct labels with sum below $n$. Consider the trees of orders $n,n-2,n-4,\ldots$ alone. When $m$ is one of the smaller orders, the same criterion reduces the problem in $H_n$ to the one in $H_{n-2}$ with the replacement tree $S_m$.

Indeed there is now at least one reserved singleton since $m\le n-2$. Put the center at label 0 and a reserved singleton at label $n-1$. The center is universal, and the singleton has no other incident edge in $H_n$. The remaining labels induce $H_{n-2}$ after subtracting one. In particular, when $m=n-2$ the criterion requires a pair of degrees summing to $n-1$ with a leaf neighbor on the larger side.

### A complete description when the next tree is a star

Here is a second way to use a star $T_{n-2}$. Assume $n\ge6$. A parity packing in $H_n$ exists if and only if at least one of the following smaller packings exists in $H_{n-2}$, with all orders below $n-2$ unchanged.

- Delete a leaf and its degree-two neighbor from $T_n$ and use the resulting tree at order $n-2$.
- Delete two distinct leaves from $T_n$ and use the resulting tree at order $n-2$. Require the former neighbor of one of the deleted leaves to occupy the universal label 0.

For the first option place the deleted neighbor at 0 of $H_n$ and its leaf at $n-1$. Of the other edges at 0, exactly one restores the link to the shortened tree. The rest give the required star. This is the preceding reduction.

For the second option note that deleting labels 1 and $n-1$ from $H_n$ also gives $H_{n-2}$, preserving 0 and subtracting one from labels $2,\ldots,n-2$. Restore the leaf with prescribed neighbor at $n-1$ and the other at 1. The unused edges at 1 form the required star.

Conversely the star center has degree $n-3$ in its tree and must also support an edge of $T_n$. Only labels 0 and 1 in $H_n$ have degree at least $n-2$. Label $n-1$ is a leaf of $T_n$ forced to attach to 0. If the center is 0 then exactly two incident edges must go to $T_n$, since one is the forced leaf edge and the rest of $T_n$ must connect to that edge. This gives the first option. If the center is 1 then exactly one incident edge goes to $T_n$, giving the second option. In both cases the two restored labels are exhausted by these top trees and hence absent from the smaller edge sets.

## Replay

Run `python3 -IB merge.py --count`. The script groups the order-15 and order-14 trees by their sets of degrees. It also compares the constructive criterion with literal injections for all 202 pairs of shapes with $2\le m<n\le7$, checking every choice of $x,y$ and every positive edge partition. The implementation uses [chain.py](chain.py) and [chain_check.py](chain_check.py) for tree validation and catalogue generation.
