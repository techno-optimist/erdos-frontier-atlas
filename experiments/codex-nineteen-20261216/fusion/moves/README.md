# Changing two rows with one spare vertex

When trying to pack both largest odd trees at order 19, we can first pack the even trees and ask which changes they allow to the graph left for the odd ones. Here are three ways to narrow that search.

* For **8,024** of the 123,867 unlabelled trees of order 18, the pair of moves **I and IV** suffices. At least one is available in every packing with that 18-tree.
* A list of **seven** alternatives works for every packing and avoids all three changes confined to row 3.
* A list of **129** alternatives works for every packing and avoids **every** change obtainable by splitting just one row. A finite check on the first six rows proves this at all orders from 13 on.

[Moving the two middle vertices](middle.md) instead gives a sharp general result. At order 18 exactly 128 alternatives are needed for those permutations, even with arbitrarily many spares. None is isomorphic to a change confined to the low rows.

The last two lists give different graphs to try. [Four choices are optimal](../../escape2/row_limit.md) for a universal guarantee over all packings under relabellings restricted to the low rows and spares. The first list uses an assumption on one tree.

These statements concern the availability of moves. To prove a packing for a particular pair of odd trees using a list, one still needs to handle those trees and the other odd requests in **each** of the corresponding complements. This note adds no counts to the [pair search](../../products/search.md).

Two related constructions keep the smaller orders together. [Moving a whole block](stars/README.md) lets an entire packed graph supply a star. [Reversing the second placement](reverse/README.md) splits a branch on the spanning tree, with explicit examples at orders 19 and 20.

## The rows

Let $H_m$ join distinct labels with sum below $m$ on $0,\dots,m-1$. Start with **any given** decomposition of $H_m$ into trees of orders $m,m-2,\ldots$ and add one spare isolated vertex $u_0$. Write $A$ for the largest tree. Set $h=\lfloor(m-1)/2\rfloor$ and $p=m-h$.

The columns $c_j=j-1$ for $1\le j\le p$ form a clique. The remaining vertices are independent rows $u_i=m-i$ for $1\le i\le h$. Row $i$ sees exactly the columns in $[i]=\{1,\ldots,i\}$. The owner of an entry is the tree using that edge. Tree $A$ occurs in every row because it spans $H_m$.

At $m=18$, reversing labels by $k\mapsto18-k$ and placing the spare at 0 gives the even part of $K_{19}$. The [lower certificate](../../../../certificates/erdos-743-parity/README.md) supplies an initial packing for every even request. Moving entry $j$ of row $i$ to the spare changes the available odd graph by deleting $\{0,19-j\}$ and adding $\{i,19-j\}$.

In any group of trees, swap one row label with the spare throughout every tree in that group. All entries of this group in that row move together. For a single row, moving the complementary group gives the same new graph up to exchanging the row and the spare. Thus a split is an unordered partition of $[i]$ into two nonempty parts.

The [four original moves](../../escape/README.md) are the split of row 2 (I) and the three splits of row 3 isolating columns 1, 2 and 3 (II, III and IV respectively).

**Two rows can share the spare.** Pick disjoint groups of owners, one contributing $X$ at row $i$, the other $Y$ at row $j$, with $i\ne j$. If $X\cap Y=\varnothing$, we can apply both swaps. No tree is asked to move two labels onto the same spare and the new edges there are all distinct. The three new sets of neighbors are

$$
 [i]\setminus X,\qquad [j]\setminus Y,\qquad X\cup Y.
$$

## A pair of choices from the shape of the largest tree

Take $m\ge7$. If row 2 is split among owners, I works. Otherwise $A$ owns both entries there and the sole entry in row 1. In $A$ we see a path $a,s,b,t$ in that order, where $a=u_1$ is a leaf, $b=u_2$ has degree two, $s=c_1$ and $t=c_2$.

At row 3, $A$ must occur and cannot own both columns 1 and 2, which would close a 4-cycle. Splitting off the entries of $A$ gives one of the following possibilities. The third column in the table records a necessary condition on the path, obtained by looking at the degree and neighbors of $u_3$ in $A$.

| Move | Entries of $A$ in row 3 | Necessary feature |
|---|---|---|
| II | $\{1\}$ or $\{2,3\}$ | Another leaf at $s$ or another degree-two neighbor at $t$ |
| III | $\{2\}$ or $\{1,3\}$ | A leaf at $t$ or another degree-two neighbor at $s$ |
| IV | $\{3\}$ | A leaf other than $a$ with neighbor outside $\{s,t\}$ |

Here “another” excludes the displayed $a,b$. For a free tree, mark the features it has over **all** oriented paths with these degree conditions, using bits 1, 2 and 4 for the rows of the table. This overestimates which splits along $A$ can occur. It makes no claim to detect all possible changes by other owners.

If only bit 4 is allowed, either I works or the split along $A$ gives IV. If there are no marks then I alone works. Indeed, any such path has a second leaf somewhere in the tree besides $a$. Its neighbor is $s$, $t$ or outside that pair, yielding at least one mark.

At order 18 the [shape replay](shapes.py) gives these counts.

| Mask | 0 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|
| Trees | 2,764 | 7 | 5,260 | 32,638 | 4,929 | 78,269 |

Thus I or IV suffices for $2764+5260=8024$ shapes. Allowing II as a third option raises this to 40,662. Allowing III instead gives 12,953.

## Seven choices avoiding row 3

For $m\ge9$, try I and the six splits of row 4 **other than** $\{4\}\mid\{1,2,3\}$. If I fails, $A$ owns all of row 2. Neither row 3 nor row 4 can be monochromatic, since each contains $A$ and $A$ cannot take both columns 1 and 2 again.

If row 4 offers only the excluded split, exactly two owners occur there. One owner $D$ takes column 4 alone. Choose any owner $F\ne D$ present in row 3. Its set $S$ there is nonempty and proper. Move $D$'s entry 4 and $F$'s entries $S$ to the spare together. Row 4 now has $[3]$, so we can use it as row 3. The other two slots have $[3]\setminus S$ and $\{4\}\cup S$, an allowed split of row 4.

The same argument works whenever one owner has just column $j$ in row $j$ and row $j-1$ has at least two owners. It can produce a split of row $j$ in which column $j$ is grouped with at least one other entry.

## Forcing a change beyond all one-row splits

For $m\ge13$, use rows 1 through 6 and the spare. Encode a set of columns as an integer with bit $j-1$ denoting column $j$. The initial sorted masks are $(0,1,3,7,15,31,63)$. The [list of alternatives](choices.txt) starts with $(1,1,3,14,15,23,63)$. One way to get this first entry is to move columns 2 and 3 from row 3 and column 4 from row 5. This makes masks $1,23,14$ at rows 3, 5 and the spare respectively.

These masks identify the host up to isomorphism, even if we allow arbitrary relabelling of the result. Indeed column degrees do not change, and columns 1 through $h$ have distinct degrees from $m-1$ down to $p$, above the degree of every other vertex. Record the neighborhoods of the other vertices among those columns, then discard $p-h$ copies of $[h]$ for the remaining clique vertices. This recovers the multiset of row neighborhoods including the spare. Conversely, matching row neighborhoods gives an isomorphism fixing the clique. For our list we can also discard one copy of each unchanged $[7],\dots,[h]$ if present in the initial graph.

In each listed alternative two distinct sets $[i],[j]$ from the initial rows are both absent. Any one-row split would retain at least one of these two sets, even if it could split an owner's entries. Thus none of the listed changes is isomorphic to a one-row split.

**Finite proof.** Group the owners as $A=T_m$, $B=T_{m-2}$, $C=T_{m-4}$ and the group $D$ of all smaller trees. In increasing row order, try all assignments of the $i$ entries of row $i$ to these four groups. Keep only prefixes satisfying the following conditions.

1. $A$ occurs in every row. $B$ has missed at most two rows and $C$ at most four, by their orders in the $m$-vertex host.
2. The entries of each of $A,B,C$ induce a forest. To test this, maintain three separate connectivity partitions of the six columns. The new row can join columns in distinct components, merging those components. Joining two columns already connected would create a cycle. No forest test is imposed on $D$.
3. No two rows yet seen admit a listed change by the two simultaneous swaps above. Try the exact nonempty proper sets contributed by **distinct** groups at the two rows. Require disjoint sets of columns.

Any packing failing to give a listed change would pass all three conditions at each step. The [checker](check.py) enumerates the following numbers of surviving prefixes, proving that there is no such packing.

| Rows seen | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Prefixes | 1 | 7 | 163 | 566 | 492 | 0 |

Removing the first signature leaves one surviving assignment in this relaxed test. It need not extend to a decomposition of the host. The list has no claim of minimum size.

## Replay

Run these from this directory. The first command uses only Python's standard library and the supplied list. The second also imports the [catalogue generator](../../../../certificates/erdos-743-parity/stream.py). It rebuilds each tree from its centroid branches, joining the roots of two equal halves when there are two centroids.

    python3 -IB check.py
    python3 -IB shapes.py

The optional [discovery program](trim.cpp) begins with 300 distinct outcomes of two proper disjoint shifts losing both original row sets. In one search it records the first available change for every prefix cut short by such a change. It discards unused outcomes and tries dropping the rest one by one, least frequently used first with lexicographic tie breaking. The Python proof only needs the resulting list.

    c++ -std=c++17 -O3 trim.cpp -o /tmp/atlas-two-rows
    /tmp/atlas-two-rows | cmp - choices.txt
