# One edge between the two halves

The [join certificate](joint.md) gives two ways to reconsider a stubborn pair of orders 18 and 16. Both use the same 71-edge join $J$ on labels 2 through 17. Its complement in $K_{18}$ is $C=H_{18}+\{1,17\}$, where $H_j$ joins labels summing to less than $j$ on $0,\dots,j-1$. These are reductions for a specified sequence. The [incidence bound](incidence.md) proves that $C$ fails on some requests. The complete graph can still admit a packing via another split.

## Changing the requested order

Let $A,B,T$ have orders 18, 16 and 17, respectively. The join handles $B$ with the smaller odd orders, so it suffices to pack $A,T$ and the even orders below 16 in $C$.

There is an exact obstruction to getting additional coverage this way. Suppose every leaf deletion in $T$ gives $B$ up to isomorphism. Then a successful $C$ placement would itself give an $H_{18}$ placement of $A,B$ and those same smaller even trees. Indeed, as [in the join argument](joint.md), one can always arrange for $T$ to own edge $\{1,17\}$ at a leaf. Deleting it gives the required packing. For example, make $T$ by attaching four neighbors to a root and giving each of those neighbors three more leaves. There is just one shortened shape. This observation survives any restriction on the residual graph after removing the two largest trees on that side, provided it depends only on its isomorphism type.

More generally let $\mathcal P(T)$ consist of the free tree shapes obtained by deleting a leaf. The $C$ route works precisely when some $F\in\mathcal P(T)$ admits an $H_{18}$ packing with $A$ and those smaller even trees, with a vertex of $F$ that can recover $T$ by leaf attachment placed at 1. A search that only reuses existing $H_{18}$ witnesses can therefore skip a request when the list contains no witness for any such $F$. A missing entry in a list of examples does not prove impossibility.

### Exactly sixteen shapes have only one shortening

The [Harary–Palmer theorem, quoted by Asciak et al. as Theorem 2.1(i)](https://ajc.maths.uq.edu.au/pdf/60/ajc_v60_p169.pdf#page=4), says that if deleting either of two leaves gives isomorphic trees, some automorphism carries one leaf to the other. Thus having only one shortened shape is the same as having one orbit of leaves.

At order 17 the tree then has a single center. Indeed if the center were an edge, transitivity between leaves on opposite sides would force equal halves, contradicting odd order. Root at the center. The branches must be identical as rooted trees, and within each branch all its descendant leaves must be equivalent under automorphisms fixing its root.

Let $u_s$ count rooted trees of order $s$ whose childless vertices form one orbit. We have $u_1=1$ and
$$
                      u_s=\sum_{d\mid s-1}u_{(s-1)/d}
                      \qquad (s>1)
$$
by choosing the number $d$ of identical branches. At the center require at least two branches. Conversely any such choice works, since the equal branch heights make the chosen vertex the unique center. At order 17 there are therefore
$$
                      u_8+u_4+u_2+u_1=11+3+1+1=16
$$
shapes, including the four-branch example above.

## Moving the extra edge

Instead give the join a new leaf at label 1. For each $v\in\{2,\ldots,17\}$ consider the complementary pair

$$
       Q_v=J+\{1,v\},\qquad R_v=C-\{1,v\}.
$$

The odd orders use $Q_v$ and the even orders use $R_v$. The original parity split is $v=17$. The two choices 16 and 17 are equivalent, as are 8 and 9. Each pair can be swapped simultaneously in $C$ and $J$.

For a fixed sequence one may record the sets of successful labels on each side separately. Any common label gives a packing. This avoids taking the Cartesian product of the two lists of tree requests.

A counting shortcut uses only the join theorem. Write $m(F,T)$ for the number of vertices of $F$ at which adding one leaf gives a copy of $T$, and set

$$
         r(T)=\max_{F\in\mathcal P(T)} m(F,T).
$$

**At least $r(T)$ different labels work on the odd side.** Indeed take a maximizing $F$, place it with all the smaller odd requests in $J$, and try each of the $r(T)$ distinct images as $v$. Thus if fewer than $r(T)$ labels fail on the even side, that sequence packs. For example, to go beyond the original split, any $r(T)\ge3$ guarantees at least one successful choice outside 16 and 17.

Of the sixteen shapes with a single shortening, the path has $r(T)=2$ and every other one has $r(T)=1$. Indeed, in a nonpath at least two central branches still attain the original maximum depth after one leaf is removed. This is automatic with at least three branches. With two branches each contains multiple leaves at that depth. The shortened tree therefore retains the unique center and the original radius. Any successful reattachment must retain this center too, since adding a vertex cannot decrease the eccentricity of an old vertex. At the level just above the original leaves exactly one vertex now has one fewer child than the common original number, determining the only possible attachment.

There is another shortcut if the order-15 request is a star and $T$ is not. Delete two leaves of $T$ with distinct parents. This is possible because a nonstar tree has diameter at least three. Pack the shortened tree and all smaller odd requests through order 13 in the copy of $H_{15}$ on labels 2 through 16 in $J$. Restore one leaf at 17 and the other at 1. We can choose which leaf goes to 1, so its parent can avoid 16, giving some $v\in\{2,\ldots,15\}$. The remaining fourteen edges at 17 form the order-15 star. If $T$ itself is a star, the [complete star reduction](merge.md) already applies in $K_{18}$.

## Counting the choices

Run `python3 -IB exchange.py`. The [script](exchange.py) checks the complementary labels and uses [the tree catalogue](chain_check.py) at order 16. Attaching a leaf at every vertex of each free tree enumerates all possible marked shortenings. For each resulting free tree it counts the distinct source shapes and the largest multiplicity from one source. Even when two attachment vertices are equivalent by symmetry, their images in a fixed placement are distinct.

Of the 48,629 unlabelled trees of order 17, **13,830** have $r(T)\ge3$. Only 16 have a single shortening up to isomorphism. The same script counts 47 full subdivisions and checks the [incidence test](incidence.md), which admits 51 of the 72 possible one-edge transfers at order 18.
