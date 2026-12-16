# When can tree placements commute?

Consider the odd half of the [tree-packing problem](https://www.erdosproblems.com/743). At stage $t$ the requested tree has $2t+1$ vertices. Three useful choices are

* $A_t$, the ordinary star,
* $D_t$, obtained by subdividing each edge of a star with $t$ edges once,
* $P_t$, the path.

An **online strategy** embeds the current request before learning the next. A strategy **commutes** if any two allowed prefixes with the same number of requests of each kind leave exactly the same unused labelled edges. The latter property allows all permutations of the prefix to share one concrete proof state. Use request symbols to count the three kinds. Where two symbols describe the same tree one can resolve ties in a fixed way if only the tree is supplied. In the obstruction below the three shapes are distinct at every stage in question.

## The result

Start at $t=q$ in the half-complete graph on labels $0,\ldots,2q$, with an edge between distinct labels whose sum is below $2q+1$.

* There is a commuting online strategy for any sequence of stars and subdivided stars, with **one optional path** at any unknown stage.
* For **every $q\ge 6$**, even the six permutations of $D,D,P,P$ have no commuting online strategy for their first four requests. Intermediate graphs may be arbitrary. The obstruction starts with 13 vertices.

This separates two kinds of strategies. All three shapes admit strict removal to a smaller half-complete graph, so arbitrary orders and multiplicities always work online if the actual remaining labels may depend on the order. The obstruction concerns a stronger reuse condition on labelled residuals. It implies no failed instance of tree packing.

The two-choice strategy is more general than half-complete graphs. On a host with the [forced star rows](README.md), it exists if and only if the single sequence of all subdivided stars packs. See [the triangular array argument](HUBS.md).

## Two equal-degree labels

Represent a stage with $t$ centers $c_1,\ldots,c_t$, a list $L=(y_1,\ldots,y_{t-1})$, and twins $a,b$. The centers form a clique. The other vertices are independent, and $c_i$ sees both twins and all $y_j$ for $j\ge i$. Ignore isolated vertices. This is the half-complete graph, for example with $c_i=i-1$, $y_i=2t+1-i$ and twins $t,t+1$.

When placing $D_t$ or $P_t$ the centers must play the subdivision vertices. Indeed both trees result from subdividing every edge of a tree with $t$ edges once. The subdivision vertices form its unique vertex cover of size at most $t$. Omitting $r>0$ of them from a cover forces inclusion of at least $r+1$ original vertices, since $r$ edges of a forest have at least $r+1$ endpoints. The centers cover the host, proving the claim.

Thus we can draw either tree on the exterior vertices by writing a pair of endpoints for each center. The pair $u,v$ at $c_i$ denotes the two edges $uc_i,c_iv$. All possible drawings have simple descriptions.

* A subdivided star $D(a)$ with hub $a$ uses $a,y_i$ at $c_i$ for $i<t$ and $a,b$ at $c_t$. These choices are forced once the hub is chosen. Only the twins meet all centers, and the leaves are then forced in decreasing index order.
* A path must use $a,b$ at $c_t$. In decreasing index order attach $y_i$ to either current path endpoint at each $c_i$. Indeed the last $t-i+1$ pairs are a forest on at most $t-i+2$ exterior vertices. They form a connected path spanning all those vertices. Adding the next edge must extend this path by its one new vertex.

Write $P(b)$ for the particular path which starts with $a,b$ at $c_t$, attaches $y_{t-1}$ to $b$, then attaches each earlier $y_i$ to $y_{i+1}$. Both letters in parentheses refer to actual vertex labels. Renaming the twins gives the other choices.

## A rule with one optional path

Keep the two twins ordered. At each stage $t\ge2$, perform the indicated move. The table also records the exact smaller half graph. Write $z=c_t$ and let “drop” remove entries from the beginning of the list.

| Request | Edges taken | Center removed | New list | New ordered twins |
|---|---|---|---|---|
| $A$ | All edges at $c_1$ | $c_1$ | Drop one | $(a,b)$ |
| $D$, before the path | $D(a)$ | $z$ | Drop one | $(z,b)$ |
| $P$ | $P(b)$ | $z$ | Drop two and append $b$ | $(a,z)$ |
| $D$, after the path | $D(a)$ | $z$ | Drop one | $(b,z)$ |

For $P$ at $t=2$ the new list is empty. At $t=1$ every request consumes both remaining edges. A removed center can still occur as an exterior vertex of the new state.

To verify the table, inspect each surviving center's exterior neighbors. Removing an ordinary star discards the first center and makes $y_1$ isolated. After $D(a)$, the neighbors of each $c_i$ for $i<t$ are $y_{i+1},\ldots,y_{t-1},b,z$. After $P(b)$ they are $y_{i+2},\ldots,y_{t-1},a,b,z$ for $i\le t-2$, and $a,z$ at $c_{t-1}$. The remaining centers still form a clique.

The ordinary-star update commutes with both other updates. Compare the orders $DP$ and $PD$ starting before the path. For $t\ge4$ both drop three entries from $L$ and append $b$. Both remove the last two centers and leave ordered twins $(c_t,c_{t-1})$. At $t=3$ the same twins remain with empty list. At $t=2$ both orders use every edge. Adjacent swaps therefore preserve the state, proving the first result. If the path budget is removed, choosing either ordering of the new twins after each path still allows arbitrary continuations, with no promise of commutation.

## A forced square

Suppose $t\ge4$ in a half-complete state and an online strategy must make $DP$ and $PD$ end with the same unused edges. Name the twins so that the first $D$ move is $D(a)$. Then every move in this square is forced.

$$
\begin{array}{ccc}
 & H & \\
 D(a)\swarrow && \searrow P(b)\\
 H_D && H_P\\
 P(b)\searrow && \swarrow D(a)\\
 & H_{DP} &
\end{array}
$$

Here is a proof allowing even the paths that do not leave a smaller half graph.

1. The first path uses two exterior edges at every center. The remaining edges are covered by $c_1,\ldots,c_{t-1}$, since $z=c_t$ has spent both its exterior edges. The following subdivided star must therefore use exactly these $t-1$ centers as subdivision vertices.
2. Its hub cannot be $z$. Otherwise all $t-1$ edges between $z$ and earlier centers would be used by $PD$. The first $D$ of $DP$ uses none of these edges. Its following path would have to use all of them, giving degree at least three at $z$.
3. The hub must therefore be the twin left adjacent to $c_{t-1}$ by the first path. Call that twin $h$. The first path cannot touch $h$ at any earlier center. After attaching $y_{t-1}$ the only way of maintaining this is to extend at each newly added endpoint. This forces the first path to be of the displayed form $P(p)$ with $p$ the other twin.
4. If $h\ne a$, then $p=a$. The first path in $PD$ uses no edges from $a$ to $c_1,\ldots,c_{t-2}$. The first $D$ of $DP$ uses all those edges. Equality of the unused sets would force the second $D$ of $PD$ to use at least two of them, making $a$ a repeated leaf. Hence $h=a$, $p=b$.
5. Now $PD$ is fixed. The table gives the same final edges using $D(a)$ followed by $P(b)$. The difference between the two residual graphs specifies exactly the required path after $D(a)$.

In particular, the hub label $a$ for $D$ is propagated across a $P$ move, and the attachment label $b$ for $P$ is propagated across a $D$ move. The two labels at any such square are distinct.

## Four requests force a contradiction

Let $q\ge6$. At the initial square, the first $D$ and $P$ use labels $a$ and $b$ respectively. Apply the square rule again after $D$ and after $P$.

* After $D$ the twins are $c_q,b$. The path label is already $b$, so the new star hub is $c_q$. Propagate that hub across $P$.
* After $P$ the twins are $a,c_q$. The star hub is already $a$, so the new path label is $c_q$. Propagate that attachment across $D$.

At the common state after $DP$ or $PD$, both labels would be $c_q$. This state is half-complete with $q-2\ge4$ centers, so the forced square says they must differ. This contradiction uses only the prefixes of permutations of the four specified requests.

All deductions compare actual edge sets. Even if an algorithm remembers the history, equal residuals before and after a specified move determine the edge set of that move by subtraction.

## An alternative path move by taking a diagonal

The [two-choice array](HUBS.md) also suggests a geometric construction on an extra vertex. This gives a separate example of commutation, with a sharp width bound for this particular recipe.

Use centers $c_1,\ldots,c_q$ and exterior vertices $x_0,\ldots,x_{q+1}$. Extend the list by $x_{q+2+r}=c_{q-r}$ for $0\le r<q$. In cell $(i,j)$ with $1\le i\le q$, $0\le j\le m=q-i$, put the two edges from $c_i$ to

$$
 x_j \quad\text{and}\quad
 \begin{cases}
   x_{m+1},&j=m,\\
   x_{m+j+2},&j<m.
 \end{cases}
$$

In each row all endpoints are distinct. A center used as an endpoint has index greater than $i$, so no edge is repeated between rows. In column $j$ the first endpoint is the common hub. The second endpoints have distinct indices, namely $j+1$ at $m=j$ and $m+j+2$ for $m>j$. If one of these is a center, its index is $2q-m-j>q-j$, outside that column's centers. Thus every row is an ordinary star and every column a subdivided star.

In addition to taking the first remaining row or column, we may once take the outer diagonal $i+j=q$. Its cells connect $x_j$ to $x_{j+1}$ through $c_{q-j}$, hence form a path. After deleting $r$ initial rows and $s$ initial columns it is still the contiguous segment from $x_s$ to $x_{q-r}$. Removing that diagonal leaves precisely the smaller triangular array $i+j\le q-1$. The three operations commute as deletions of boundary cells.

For $q\ge2$ this diagonal recipe requires at least $2q+2$ vertices. If the full diagonal is a path, every center is a subdivision vertex of that path, by the unique-cover argument. In particular, every column hub lies outside the $q$ centers because its column meets the diagonal. The first row uses all $q$ hubs plus two further distinct exterior vertices, its first-column leaf and its diagonal leaf. This proves the width bound. The half-graph strategy in the table avoids it by using paths that cut across cells.

## Direct controls

Run `python3 -IB commute.py` with Python 3.9 or newer. The [checker](commute.py) verifies the edge sets, tree shapes and equality of states for the one-path table through $q=15$, and tests every available boundary deletion in the diagonal array through the same size. Each part checks 3,160 transitions.

For the four-request problem it also searches all possible labelled residuals on 9, 11 and 13 vertices. At each stage it tries all pairs of exterior endpoints for every center, retaining exactly the choices giving a star or path after suppressing subdivision vertices. This uses the unique-cover argument but no constraint that a residual be half-complete. At every grid cell intersect the sets of possible residuals from the immediate predecessor cells. Backtrack through all choices, so every cell must receive a single consistent value across the entire grid.

On 9 and 11 vertices a consistent grid exists, and all six orders are replayed edge by edge. On 13 vertices the intersection search finds no grid, agreeing with the proof for $q\ge6$. The four requests are meaningful starting at $q=4$ if request symbols are kept even at the small coincident shapes.
