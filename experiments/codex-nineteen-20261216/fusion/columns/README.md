# When the same donor has to move twice

**An exact limit for a particular star conversion.** Turn the seventeen-star into a tree with four branches, each carrying three leaves. Its center and four neighbors all have degree four. In the starting packing below, even allowing every donor one transposition with the center cannot do this. **One repeated donor suffices.** We can leave the nineteen-tree fixed.

| Donors required to stay fixed | Minimum extra uses, counting uses after the first |
|---|---:|
| None | 1 |
| Order 19 | 1 |
| Orders 18 and 19 | 2 |

This example separates a simultaneous trade from a [sequence of trades](../../arms/growth.md#repeating-the-switch). It concerns one labelled starting packing. It gives neither an obstruction to packing the trees nor a proof of the whole column with arbitrary other trees.

[Leaving extra edges](surplus.md) extends the packing criterion to smaller trees. In the [changed host](changed.md), even the four equal branches still fail the intact-half test. The [four-hub case](changed_tie.md) gives a first loss at order 23 when every hub carries at least two leaves. [The full test for at least three hubs](changed_all.md) gives the first loss at order 17.

[The two remaining hubs](changed_two.md) complete the diameter-four test. At order 19 the changed host accepts 171 of 215 shapes beside the intact smaller half. There are 46 successes with two hubs and 125 with three or more.

## Which moves are allowed?

Begin with a star centered at $x$ with leaf set $A$. Call each other tree with edges a donor. A move transposes $x$ and one other label throughout one donor. The unused edges at the end must give the desired tree on the **same vertex set**, with center $x$ and branches at hubs chosen from $A$. We even allow intermediate overlaps for the lower bound. Our constructions have a complete packing after every row of moves.

**An endpoint bound.** In any such problem, single out some path donors avoiding $x$. Let $E$ consist of the labels in $A$ occurring as their endpoints. Suppose $f$ other donors are allowed to move. To make $k$ hubs each carrying an odd number of leaves requires at least

$$
\max(0,k-|E|-f)
$$

extra uses of donors.

Indeed each of these hubs gains odd degree, so some move must change a donor's degree there by an odd amount. Each move can do this for at most one hub. On its first move a path avoiding $x$ can do it only at an original endpoint. The $f$ other first moves and the extra uses must cover the remaining hubs. This also applies if the donors already occupy both parity halves.

## A starting packing

Take $x=0$ and $A=\{1,\ldots,17\}\setminus\{10\}$. Omit order 1. At orders 2 through 16 use these paths, in vertex order.

~~~text
 2    18 10
 3     9 2 10
 4     8 14 15 18
 5     9 1 3 4 10
 6    10 12 17 8 16 18
 7     9 6 8 3 2 5 10
 8    18 9 14 16 15 13 17 10
 9    10 1 4 2 7 6 3 5 9
10    10 13 16 11 17 15 12 14 18 8
11    10 3 7 5 11 2 1 6 4 8 9
12     8 15 9 13 14 10 11 12 16 7 17 18
13    10 6 11 4 5 12 2 8 7 1 13 3 9
14     8 13 12 7 14 6 15 11 18 5 16 17 9 10
15     9 7 11 3 15 1 12 6 2 14 4 13 5 8 10
16     8 12 9 11 14 5 15 7 13 6 17 4 18 3 16 10
~~~

The 120 path edges are distinct. In the complete graph on 1 through 18, the unused edges with sum at least 19 form a tree on 18 labels. Those with sum below 19 form a tree on labels 1 through 17. Add $0$ and attach the two edges $10$–$0$ and $0$–$18$ to this last tree. Give the remaining edges at 0 to the seventeen-star. This is the [first star restoration](../../../codex-tree-lab-20261216/packing/leaves19.md#where-the-leaves-land).

Here $E=\{8,9\}$ and $k=4$. The endpoint bound already gives the lower bounds when at least the nineteen-tree stays fixed.

## Even if both large donors can move

Suppose each donor moves at most once. We must attain equality in the endpoint count. The hubs are $8,9$ and two further labels $r,s$ with the moves at $r,s$ in orders 18, 19 respectively. In particular each large donor must move. The only other nontrivial moves are in paths. A path move at a label of positive degree reduces the donor degree there, so it cannot occur outside the four hubs. We can ignore any move that has no effect.

For a donor transposed at $v$, its original neighbors of $v$ become its **targets**, the labels it joins to 0. These lists must be disjoint across all moved donors and must avoid every hub, since the four hub spokes stay in our tree. At a hub $v$ the original degrees there in the donors moved at $v$ must sum to 3, plus their original degrees at 0. This sum is therefore **5 at $s$ and 3 at every other hub**.

### The move in order 19

Outside 8 and 9 the paths have even degrees on $A$, so $s$ must have odd degree in order 19. The transposition at $s$ in that tree takes its edges $0$–$10$ and $0$–$18$ to the edges from $s$ to 10 and 18. For the seven possible $s$ below neither of these edges was already in order 19. Their old owners must give them up. They cannot transpose at 10 or 18, so both must transpose at $s$.

| $s$ | Original neighbors in order 19 | Owner at 10 | Owner at 18 |
|---:|---|---:|---:|
| 2 | 13, 15, 16 | 3 | 18 |
| 4 | 7, 9, 12 | 5 | 16 |
| 6 | 5 | 13 | 18 |
| 11 | 1 | 12 | 14 |
| 13 | 2 | 10 | 18 |
| 15 | 2 | 4 | 18 |
| 17 | 1 | 8 | 12 |

Order 18 must move elsewhere, ruling out four rows. At 4 the required degrees already sum to $3+2+2=7$. The remaining possibilities each use the entire budget of 5.

| $s$ | Donors at $s$ | Targets |
|---:|---|---|
| 11 | 12, 14, 19 | 1, 10, 12, 15, 18 |
| 17 | 8, 12, 19 | 1, 7, 10, 13, 18 |

### The move in order 18

The same parity test gives the following choices for $r$.

| $r$ | Original neighbors in order 18 |
|---|---|
| 1, 7, 12 | 18 |
| 3, 5, 14 | 17 |
| 16 | 4, 6, 9 |

The target 18 is taken, and 9 is a hub. A target of 17 forces $s=11$. Thus $r$ is 3, 5 or 14. Each needs one path of degree two there. Discard orders 12 and 14, already used. Also discard any path targeting a hub or any of $1,10,12,15,17,18$. Reading the path list gives just the following.

| $r$ | Available path orders | Their targets |
|---:|---|---|
| 3 | 9 | 5, 6 |
| 5 | None | |
| 14 | 15 | 2, 4 |

If $r=3$, the only unused paths at 9 with all targets still available are orders 3 and 15. Their combined degree there is two. If $r=14$, at 8 only order 7 remains, also giving two. Neither reaches three. This finishes the lower bound.

## Reuse one donor

For each row transpose 0 with the indicated hub in all the listed donors, using their **current** labels. Give the three indicated leaves to that hub in exchange for their old spokes at 0.

| Hub | Donor orders | Leaves moved |
|---:|---|---|
| 3 | 5, 18 | 1, 4, 17 |
| 8 | 4, **14**, 16 | 12, 13, 14 |
| 9 | 3, 9, 15 | 2, 5, 7 |
| 15 | 8, **14** | 6, 11, 16 |

Order 14 originally starts at 8. The move at 8 puts 0 at its endpoint next to 13. In the last row, 15 has neighbors 6 and 11 in order 14, and 16 and 13 in order 8. The two donor edges to 13 trade places. Thus four original degree units at 15 yield only three new leaves. Reusing order 14 gives the needed odd change.

If both large donors stay fixed, two extra uses suffice.

| Hub | Donor orders | Leaves moved |
|---:|---|---|
| 8 | 12, **14**, 16 | 12, 13, 15 |
| 9 | 5, 13, **15** | 1, 3, 7 |
| 2 | 9, **15** | 4, 6, 14 |
| 16 | 10, **14** | 5, 11, 17 |

## Replay

Run the [checker](check.py) with Python 3.9 or later.

~~~sh
python3 -IB check.py
~~~

It reconstructs the starting trees. For an alternative check of the obstruction it uses only the endpoint reduction, the degrees and the targets at 0. Of 182 ordered pairs $(r,s)$, 49 allow individual degree totals and 30 also allow each hub to avoid all four hub labels in its targets. None allows disjoint choices of both donor orders and targets across the four hubs. The script then checks all 171 edges and all tree sizes after each of the eight rows. Each change to a donor is a permutation of its labels. Omitting the last transposition in each construction must fail.

## Leaving a whole smaller half

A second approach keeps an intact copy of $H_{n-2}$ next to a specified tree of order $n-2$ in $H_n$. For diameter four the [three-or-more-hub argument](radial.md) and the [two-hub argument](two.md) propose an exact answer for every order. At 19 the intact copy fits beside **175 of 215** possible trees of diameter four. All 49 two-hub shapes work. Among the remaining 166, exactly 40 are excluded by the test. These counts concern just the smaller copy and the tree. The two unused edges could still be in the wrong places for the desired spanning tree.

### A second finite check

[Enumerate the images](enumerate.cpp) directly with a C++17 compiler. This program uses neither the interval assignments nor the proposed inequalities while constructing placements.

~~~sh
c++ -O3 -std=c++17 enumerate.cpp -o enumerate
./enumerate 22
~~~

Assign labels of the smaller graph in numerical order. When assigning label $i$, it must meet every already assigned neighbor and have room for its required degree. For each earlier neighbor $j$, labels $i$ through $n-3-j$ all need distinct neighbors of the image of $j$ in the remaining pool. This gives a safe count test. All degrees in the smaller graph are distinct except two equal middle degrees. Those two vertices can be interchanged because they have identical adjacency to every other vertex. Sorting their images therefore counts each copy once.

Delete a copy and try every pair of unused edges among the $n-1$ remaining edges. Require exactly two isolated vertices. A tree of diameter four has a star on at least three nonleaves. Check this star and count the leaves attached to its vertices. Their edges and the star edges must account for all $n-3$ edges, ruling out any detached edge. The checker compares the resulting **set of shapes** against the prediction only after the enumeration ends.

| Order | Distinct smaller copies | Attainable with two hubs | Attainable with at least three |
|---:|---:|---:|---:|
| 19 | 2,468,403 | 49 | 126 |
| 20 | 5,959,252 | 56 | 163 |
| 21 | 14,386,907 | 64 | 209 |
| 22 | 34,733,066 | 71 | 264 |

The finite check covers orders 9 through 22. It finds the first excluded two-hub shape at order 22, with central degree four and loads six and nine. The two arguments linked above address larger orders. The earlier Python enumeration of the three-or-more-hub case retains both orientations of the middle pair at odd orders, so its placement counts there are twice the number of distinct copies.
