# At high activity, subdivide the tree with the most subtrees

Fix an integer degree bound $\Delta\ge2$. Write $s(T)$ for the number of nonempty connected vertex sets of a tree, including singletons, and $S_m$ for its maximum on $m$ vertices under this degree bound. Let $G_m$ be the maximizing tree. It is unique up to isomorphism, as recalled below. Write $D(T)$ for the tree obtained by subdividing each edge once.

For a nonempty forest $F$, let $i_k$ count its independent sets of size $k$, let $a=\alpha(F)$ and give a set of size $k$ weight $\lambda^k$. Its mean size $\mu_\lambda$ satisfies
$$
 \lim_{\lambda\to\infty}\lambda\left(1-\frac{\mu_\lambda}{a}\right)
 =R(F):=\frac{i_{a-1}}{a i_a}.
$$
This ratio also occurs as the hardness parameter in [Ebadi et al., p. 3](https://eapg.mit.edu/wp-content/uploads/2022/10/Maximum-Indepenent-Set.pdf#page=3). We study its extremal value on forests.

**Theorem.** Let $m\ge2$. Among nonempty forests on at most $2m$ vertices with maximum degree at most $\Delta$,
$$
                   \max R(F)=\frac{S_m}{m}.
$$
Only $D(G_m)$ attains equality. It has $2m-1$ vertices, so either size limit $2m-1$ or $2m$ gives the same answer. For $\Delta\ge3$ it is also the unique minimizer of $\mu_\lambda/a$ whenever
$$
                        \lambda\ge256\,m^2 S_m .
$$
This is a sufficient bound. For degree two see the [all-activity calculation](path_mean.md).

To construct $G_m$, fill vertices in breadth-first order. Give the root up to $\Delta$ children, and subsequent vertices up to $\Delta-1$ each, filling each parent before starting another. Stop at $m$ vertices. See [Kirk and Wang](https://doi.org/10.1137/070687736) and [Zhang, Zhang, Gray and Wang, Theorems 2.3 and 2.4](https://arxiv.org/pdf/1209.0275#page=5). Specifically, the nonincreasing degree list here starts with every degree one and distributes $m-2$ additional units to the earliest entries up to degree $\Delta$. Its partial sums majorize those of every permitted list. The two cited theorems give strict improvement under strict majorization and uniqueness of the breadth-first tree at a fixed degree list. A [self-contained proof](polarize.md) counts several disjoint subtrees as well. The [last switches](last_mean.md) use that stronger comparison.

For $\Delta\ge m-1$ the answer is the subdivided star with $S_m=2^{m-1}+m-1$. For $\Delta=3$, the first $S_m$ starting at $m=1$ are $1,3,6,11,17,28$. The recurrence below computes these directly.

## One vacancy

Take a maximum matching with $b$ edges. By the bipartite matching theorem $a=|V(F)|-b$. Equivalently, prove this identity by removing a leaf and its neighbor together. A maximum matching can use their edge and a maximum independent set can take the leaf in place of its neighbor. Isolated vertices cause no difficulty.

Call each matched pair a slot and give each unmatched vertex its own singleton slot. There are $a$ slots, and a maximum independent set fills every one. A set one short leaves just one vacancy. Contract the matching edges. The resulting graph on slots is a forest, with each edge forbidding one pair of endpoint choices.

Call a slot **forced** if it makes the same choice in every full assignment. Singletons are forced. For every forced pair, its unused endpoint is adjacent to the chosen endpoint of some forced neighbor. Otherwise each neighbor could avoid a conflict with that unused endpoint in some full assignment. Take the corresponding assignment on each separate branch of the slot forest and combine them with the unused endpoint. This contradicts forcing.

Retain one such blocking edge per forced pair, pointing toward the blocking neighbor. Keep the matching and every edge between two unforced slots. Delete all other edges. Two forced pairs cannot point at each other along the same edge, which would require their chosen endpoints to be unused. Thus each retained forced component points toward a single unmatched vertex. Starting at that vertex and working outward shows that all its choices are still forced.

The set of full assignments is unchanged. Indeed, every deleted edge incident with a forced slot has an unused endpoint at some forced slot. Otherwise it either conflicts with a full assignment or forces the other slot. Deleting these edges can only increase the counts below $a$. The ratio $R$ of a disjoint union is the average of its component ratios weighted by their independence numbers, here the numbers of slots.

### Forced components

On $t$ slots the retained graph is $D(T)$ for a tree $T$ of order $t$ and maximum degree at most $\Delta$. Its original vertices are the chosen endpoints and its subdividing vertices are the unused endpoints, each now of degree two. It has just one full assignment.

In fact the sets in $D(T)$ that are $j$ short correspond exactly to unordered collections of $j$ disjoint nonempty connected vertex sets of $T$. Mark the original vertices omitted from the independent set, and join two of them if the subdivision vertex between them was selected. The difference between the numbers of marked vertices and joins is $j$, the number of components. Conversely, take all subdivision vertices internal to those connected sets and all original vertices outside them. Edges between different sets need no separation. In particular
$$
             R(D(T))=s(T)/t .
$$

### Unforced components

On an unforced component, label the two choices in each slot by zero and one so that forbidden pairs have opposite labels. Start anywhere and choose the labels at each child to achieve this on the parent edge. Direct the edge so it forbids a one at the tail and zero at the head. The rule is now $x_u\le x_v$ for every arrow $u\to v$. At most $\Delta-1$ arrows point each way at a slot, since each endpoint already meets its matching edge.

Let $H_j$ be the maximum number of connected sets containing the root in a rooted tree on $j$ vertices with at most $\Delta-1$ children per vertex. This is increasing by adjoining a leaf. In any rooted tree put
$$
              h(v)=\prod_{w\text{ child of }v}(1+h(w)).
$$
This counts sets containing $v$ in its descendant subtree. Summing $h(v)$ over the vertices gives $s(T)$ by the unique vertex nearest the root in each set.

Fix a vacancy $y$ in an unforced component on $t$ slots. Repair an assignment by setting $y$ and all slots with a directed path to $y$ to zero. This is legal because this region is closed under incoming arrows. The former ones in the region, together with $y$, form a connected set containing $y$. Indeed each one forced every subsequent occupied slot along its path to be one. Thus for each repaired assignment, this connected set determines the original one.

Reverse all arrows and bits for a second repair to one. If the incoming and outgoing trees at $y$, each including $y$, have sizes $u,v$, the number of assignments with that vacancy divided by the number of full assignments is strictly below $\min(H_u,H_v)$. Each repair reaches only one of the two nonempty classes of full assignments, and the two trees satisfy $u+v\le t+1$.

We claim that for an unforced component $C$,
$$
                         tR(C)\le S_t-1
                         \quad(t\ge2).
$$
Indeed each vacancy contributes less than $H_{\lceil t/2\rceil}$ and at least two slots at leaves contribute less than one each. For $\Delta=2$, $H_j=j$ and $S_t=t(t+1)/2$, giving the claim from
$(t-2)\lceil t/2\rceil+2\le S_t-1$. The cases $t=2,3$ follow the same way at every degree bound.

For $\Delta\ge3$ let $k=\lfloor t/2\rfloor\ge2$ and $l=\lceil t/2\rceil$. We have $H_k\ge2k-2$ by $H_2=2$, $H_3\ge4$, and $H_{j+2}\ge2(1+H_j)$ from adding a new root and one more leaf. Join by an edge the roots attaining $H_k$ and $H_l$. Each side also has a singleton away from its root. Consequently
$$
 S_t\ge H_k H_l + H_k+H_l+2
     \ge (t-2)H_l+4 .
$$
This proves the claim. For a single unforced slot $R=1/2$.

## Comparison across component sizes

Write $A_t=S_t/t$. Attaching a new leaf to a leaf $z$ of an optimal tree adds $1+h(z)$ connected sets, with the old tree rooted at $z$. The recurrence gives $h(z)\ge h(v)$ for all $v$, hence $h(z)\ge A_t$. This also works from a single vertex. Thus
$$
                 A_{t+1}-A_t\ge 1/(t+1).
$$
Moreover for $t\ge2$ another leaf contributes just one, so $S_t\le(t-1)h(z)+1$. It follows that $A_{t+1}-A_t\ge A_t/(t^2-1)$ for $t\ge2$.

An unforced component has at most $b\le m$ slots. If any singleton slot exists then $b\le m-1$, and each forced component has at most $b+1\le m$ slots. Each component other than $D(G_m)$ contributes a ratio at most $A_m-1/m$. This follows by the size comparison for smaller components, the unforced bound, and integrality of the subtree count for other subdivisions of order $2m-1$. An extremal subdivision consumes $2m-1$ vertices, so it can occur only alone or together with one isolated vertex.

In this last case the ratio is $(S_m+1)/(m+1)$, below $A_m$ by $(A_m-1)/(m+1)$. Since $A_m\ge(m+1)/2$ by the path, this gap is at least $1/(3m)$ for $m\ge2$. If there is no extra vertex, the connected subdivision spans the original forest and no edges can have been deleted. Therefore, with $A=A_m$, in all nonextremal cases we have
$$
            A-R(F)\ge\frac1{3m}.
$$
Also when $a<m$, $R(F)\le A_a$, so summing the second growth estimate, with $A_2-A_1=1/2$, gives
$$
         A-R(F)\ge (m-a) R(F)/m^2 .
$$

## Several vacancies and an effective activity

Assume $\Delta\ge3$. The retained forest can be described entirely by arrows. At forced slots give the usual choice label zero, the alternate label one, and keep the singleton roots fixed at zero. Our blocking arrows then impose precisely the implications above.

Given a set of $j\ge1$ vacant slots, repair them and all slots that can reach any of them to zero. To encode the lost information, let each nonvacant slot in this region choose one outgoing arrow along a shortest path to a vacancy, breaking ties in a fixed way. This gives $j$ rooted trees, pointing toward their roots. In each, the former ones together with the root form a connected set containing the root. Every nonroot has at most $\Delta-1$ children. A root can have $\Delta$ children. The total number of vertices of these trees is at most $b+j$, since every nonroot was a matched pair.

Split each root into two adjacent vertices, redistributing its children so that both vertices have at most $\Delta-1$ children, including the new edge as a child of the top vertex. This is possible since $\Delta\ge3$. Each old root-containing set lifts injectively by including both new vertices. Combine the $j$ trees two at a time by adding a new root over two existing roots. Thus every tuple of root-containing sets yields a distinct root-containing set in a tree on at most $m+3j-1$ vertices. Since $H_{u+1}\le2H_u$ by forgetting a nonroot leaf, and $H_m\le S_m$, even before dropping edges we have
$$
 c_j:=\frac{i_{a-j}}{i_a}
          \le {a\choose j}2^{3j-1} S_m .
$$

Finally set $x=1/\lambda$, $R=R(F)$ and write
$$
 \lambda(1-\mu_\lambda/a)=
 \frac{R+E}{1+aRx+B},\qquad
 E=\sum_{j=2}^a\frac ja c_j x^{j-1},\quad
 B=\sum_{j=2}^a c_j x^j.
$$
Use the same notation with stars for the proposed maximizer of this deficit, where $R_*=A$ and $a_*=m$. For $x\le1/(256m^2S_m)$ we get
$$
 0\le E\le4 S_m((1+8x)^{a-1}-1)
 \le\frac{384}5 m S_m x\le\frac3{10m},\qquad 0\le B\le axE .
$$
Here $a\le2m$, $16mx\le1/6$ and $e^u-1\le u/(1-u)\le6u/5$ for $0\le u\le1/6$. The same bounds apply to the starred errors.

For a nonextremal forest, the cross product in favor of the proposed maximizer is at least
$$
 (A-R)-(m-a)_+xAR-E(1+mxA)-(R+E)mxE_* .
$$
The second term has magnitude at most $m^2xA(A-R)$. Also $R+E\le2A$ and $mxA\le m^2xA\le1/256$. Thus the displayed expression is at least
$$
 \frac{255}{256}\frac1{3m}
   -\left(1+\frac3{256}\right)\frac3{10m}>0.
$$
This proves the asserted finite-activity comparison.

## Small checks

Run `python3 -IB slots.py` with the [standard-library checker](slots.py). It generates all 15,202 unlabelled forests of orders 3 through 14 from rooted branches at tree centroids. Across 40,771 degree comparisons it tests the sharp leading ratio and its gap at each pair of orders, along with the several-vacancy bound and the stated finite activity where applicable. Once the star cap is reached it tests the unrestricted class. The checker uses the usual two-state independence-polynomial recurrence on the original trees.
