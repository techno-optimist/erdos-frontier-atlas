# Four edges to try at order 19

**Follow-up.** The [changed even host](../escape3/finish.md) now takes every even request. [Combining the two choices](extended.md) gives 44,797 spanning shapes, including all those below.

**Finite result for review.** For each of **38,708** specified shapes of the tree on 19 vertices, every sequence of smaller trees packs with it in $K_{19}$. No condition on the tree of order 17 is needed. Of these shapes, 38,329 allow the usual single removal from a half-complete graph. Another 379 work by changing the division of the edges after seeing the smaller packings.

The counts refer to the constructions here. Other methods can overlap this list or go further. This note gives neither an obstruction for the remaining shapes nor a general solution to [Erdős problem 743](https://www.erdosproblems.com/743).

## The usual split

On labels $0,\ldots,n-1$, let $H_n$ join distinct labels whose sum is below $n$. Its complement is a copy of $H_{n-1}$ in reverse order and an isolated vertex at 0. This is the parity strategy of [Fishburn](https://doi.org/10.1002/jgt.3190070309).

At $n=19$ the [lower certificate](../../../certificates/erdos-743-parity/README.md) gives the following two separate results.

* The trees on $18,16,\ldots,2$ vertices can partition the 81 edges of the complement of $H_{19}$.
* The trees on $17,15,\ldots,3$ vertices can partition the 72 edges of any copy of $H_{17}$.

Thus we can try to remove the requested 19-tree from $H_{19}$ leaving a copy of $H_{17}$ and two isolates. Call this **strict removal**. An [earlier test](../../codex-tree-lab-20261216/packing/chain.md) describes every strict removal by a composition of 17. We use that test and separately enumerate injections of the lower host.

## A choice the smaller trees must give us

Fix any packing of the even orders in the complement of $H_{19}$. Write the neighbors there in two rows.

| Vertex | Its neighbors on the even side |
|---:|---|
| 2 | 18, 17 |
| 3 | 18, 17, 16 |

Write $yz$ for the edge between $y$ and $z$. Each entry has an owner, the tree that uses its edge. Vertex 0 occurs in none of the even trees. Whenever a single edge $yz$ in row $y$ is the only one of its owner in that row, replace $y$ by 0 throughout that tree. This trades $yz$ for $0z$. All other even placements remain unchanged. The host available to the odd orders is now

$$
             H_{19} - \{0z\} + \{yz\}.
$$

Every even packing allows at least one of the following four choices.

| Move | $y$ | $z$ | Extra spanning shapes for this move alone |
|---|---:|---:|---:|
| I | 2 | 17 | 6,149 |
| II | 3 | 18 | 10,252 |
| III | 3 | 17 | 11,090 |
| IV | 3 | 16 | 5,201 |

Indeed, the 18-tree must occur in both rows. If the owners in row 2 differ, I works. Otherwise both entries belong to the 18-tree. It cannot own all of row 3 as well, since the two rows and columns 17 and 18 give a cycle. A division of three entries among two or more owners always has a singleton.

There is an equivalent version of any such switch. Replace $y$ by 0 in all the *other* owners of the row instead. Interchanging 0 and $y$ in the resulting host gives the same graph as the singleton move, since 0 started isolated on the even side. For example, move I can also use the edge from 2 to 18.

In each of the four changed hosts, remove a spanning tree leaving $H_{17}$ and two isolates. **Seventeen** shapes outside the original strict list work in all four hosts. This is an intersection. For each such shape we can accept whichever move the even packing offers.

There is also a quick sufficient condition for the entire first list. If I fails then $1,18,2,17$ form a path in the 18-tree. Vertex 1 is a leaf and vertex 2 has degree two, by their degrees in the even host. Thus if the 18-tree has no vertex adjacent both to a leaf and to a degree-two vertex, all 6,149 extra choices in row I are available.

### How to find the seventeen shapes

For a composition of $W=n-2$, let $s$ range over its partial sums, including 0 and $W$. In increasing order form the labels

$$
                   i(s) = s + \mathbf{1}_{2s>W}.
$$

Let $f$ take each such label except the last to the next, and fix every other label. The pairs with $f(u)+f(v)<n$ give $H_{n-2}$ and two isolates. Removing them from $H_n$ gives a tree. In each trial move $yz$ we keep this smaller host in place. If the tree contains $0z$, replace that edge by $yz$ and test that the result is still a tree.

[The first replay](escape.js) examines all $2^{16}$ compositions at order 19. [A second search](windows.js) embeds $H_{17}$ directly in each of the five hosts and compares the complete shape lists outside strict removal. The two methods agree here. The second search does not require any claim that the composition trick always finds every placement after an edge change.

## A family at arbitrary odd orders

Here is a family for which a change of split can be proved useful at every order $n=2k+9$, $k\ge1$. We assume the given smaller sequences can be packed separately into $H_{n-1}$ and $H_{n-2}$ according to parity. The lower certificate supplies this hypothesis for all requests up to $n=19$.

Delete the leaves of a tree once to expose its **core**. A core vertex has weight equal to its original degree minus one. Given the weighted core we recover the tree by adding enough leaves at each vertex to give it degree one greater than its weight.

Choose $1\le t\le k$ and a partition $R$ of $k-t$, possibly empty. Give a center $C$ weight $k+2$. The arms of its core have the following weights from the center outward.

| Arm | Weights |
|---|---|
| $A,D,E$ | $1,1,1$ |
| $B,F$ | $t,1$ |
| One more neighbor | $1$ |
| One neighbor for every part $r$ of $R$ | $r$ |

The center has at most $k+2$ core neighbors. All prescribed leaf counts are nonnegative, and the weight sum $2k+7$ gives order $2k+9$. The center has uniquely largest weight. The two longer arms determine $t$, and removing one compulsory weight-one neighbor recovers $R$. At $k=5$ this gives $5+3+2+1+1=12$ different shapes among the seventeen above.

**Claim.** Every tree in this family packs with the smaller requests under the stated hypothesis, and none is strictly removable.

### Two compositions suffice

Write $a=n-1$, $b=n-2$, $c=n-3$, $d=n-4$. Use the four moves above with $a,b,c$ in place of $18,17,16$. The same cycle argument applies. In a composition, list the parts of $R$ in any fixed order.

For moves I, III and IV start with

$$
                       (k+3,1,t,R,1,1,1).
$$

The label formula puts the center at 0, with initial weight $k+3$. Its core branches are the arm of weights $t,1$, the single neighbors of weights $R$, and three more single neighbors at $d,c,b$, all of weight one. These last three have leaves $3,2,1$ respectively. For example, $f(d)=c$ and $f(3)=3$, so the edge $3d$ is in the removed tree. The same formula gives $2c$ and $1b$.

* In I, move $0b$ to $2b$. The long arm is now $c,2,b$ and $d$ remains a single neighbor.
* In III or IV, move $0z$ to $3z$ for $z=b$ or $c$. The long arm is $d,3,z$. The other of $b,c$ remains a single neighbor.

In each case the center loses one unit of weight.

For move II use

$$
                       (1,1,k+2,R,1,t,1,1).
$$

The label formula puts the center at 2. One core arm from it runs through $c,1,b,0$, with a leaf at $a$ attached to 0. The other core neighbors are the parts of $R$, a weight-one neighbor and the vertex $B$ of weight $t$. Vertex $B$ has label $c-t$ with $f(c-t)=c$, so 3 is a leaf there. Move $0a$ to $3a$. Now 0 is a leaf at $b$ and 3 is the new weight-one core neighbor of $B$. This gives the same requested tree.

### Why the ordinary step fails

Use the [two-ended rule for strict removal](../../codex-tree-lab-20261216/packing/chain.md#the-test). Initially the two ends of a linear order are active, with their weights as running totals. Link the active vertices, advance the side of smaller total inward, and add its new weight to that total. Always advance the same side in a tie. Stop when the ends meet.

The non-pendant vertices of the core form the path $D,A,C,B$. The rule must traverse that path from one end to the other. Indeed the edges incident to a vertex occur consecutively while it is active. The first vertex discarded has only one neighbor. Starting at an interior spine vertex with a pendant neighbor would leave two spine directions to visit. Once a new spine neighbor enters, both it and the interior vertex would need another edge, but one of them must be discarded as soon as they are linked. The same reasoning forces the traversal to continue along the spine.

* Starting at $E,D$, the initial tie has to discard $E$. Next $D$ goes. At $A,C$ the totals are 2 and $k+3$, so $A$ goes. All single neighbors at $C$ must be visited before proceeding to $B$. When $B$ meets $C$ the totals are equal at $k+3$. We must discard $C$ to reach $F$, but $C$ is on the opposite side from $E$. The tie rule forbids this.
* Starting at $F,B$, we must discard $F$ first. The side containing $C$ now has total $k+3$. When $A$ meets $C$, the opposite side has total $t+(k-t)+1+1=k+2$. It must discard $A$, making $D$ unreachable.

This obstruction applies only to strict removal. The four moves give the packing.

## Changing both lower hosts

The direct search can use more freedom. Begin with separate lower packings of orders $18,16,\ldots,2$ and $17,15,\ldots,3$. They need not yet be on the same labels. In either host take the $h$ vertices of degrees 1 through $h$ and one spare isolate, with $h=3$ or $4$. All their neighbors lie in the same $h$ columns. From the isolate upward the row masks in binary are the numbers

$$
                         0,1,3,7,\ldots,2^h-1.
$$

The low rows and the columns are disjoint. The 17-vertex host has a second spare isolate which remains untouched.

For a group of trees, permute these $h+1$ row labels in every tree of that group. This preserves every tree and every edge outside the displayed rows. Different groups may use different permutations, provided their new row masks are disjoint at each row. A common permutation merely relabels the result, so we can fix one group and sort the final row masks. The sorted masks specify a host up to relabeling. Call their list its signature.

### Possible divisions of a window

The largest tree uses every nonempty row and forms a forest on the displayed edges. Enumerate all submasks meeting those tests.

* At width three, group all other trees together.
* At width four, if the other edges form a forest, still keep all other trees together. Otherwise enumerate the submasks for the second tree. They must form a forest and touch at least two of the four rows, since the second tree omits only two labels of the original host. Group the rest together.

These are necessary tests only. Every actual packing occurs among the cases considered. Grouping trees can restrict the moves we try. Every permutation that passes the disjointness test is valid for **any** packing with those group masks.

For each case collect the signatures it can produce. Discard duplicate sets and supersets of other sets. If a smaller set works, any larger one also works. A candidate is required to work with **every** remaining pair of option sets, one on each side.

| Width | Largest-tree patterns | Distinct option sets | Minimal sets | Signatures in those sets |
|---:|---:|---:|---:|---:|
| 3 | 19 | 12 | 4 | 5 |
| 4 | 217 | 332 | 34 | 30 |

### Placing the two hosts together

For example, at width three the ordinary signature is $(0,1,3,7)$. Move I changes it to $(1,1,2,7)$. The other three give $(1,1,3,6)$, $(1,2,3,5)$ and $(1,3,3,4)$.

Fix the even signature on 19 labels. Inject the nonisolated part of the odd signature into its complement. Each lower vertex needs an image with at least one edge to spare, since the final tree must span all vertices. The search tries eligible unused labels in decreasing order of lower vertex degree, checking every required adjacency to earlier images. Transposable lower vertices can be placed in increasing image order. All omitted isolates can be placed on the remaining labels.

After subtraction, exactly $171-81-72=18$ edges remain. A connected remainder is the spanning tree. To compare free trees, peel leaves to the center or pair of centers. At each root recursively sort the parenthesis words of the branches and enclose their concatenation in parentheses. For two centers take the smaller rooted word. Equal words reconstruct isomorphic rooted trees, and isomorphisms preserve the set of centers.

For each pair of option sets take the **union** of the spanning shapes across its pairs of signatures. Then take the **intersection** across pairs of option sets. The actual smaller packings select the option sets. We can then choose the signatures that yield the desired spanning shape.

| Width | Change only even side | Change only odd side | Allow both |
|---:|---:|---:|---:|
| 3 | 17 | 76 | 104 |
| 4 | 75 | 162 | 379 |

These counts all exclude the 38,329 strict shapes. They cannot be added. The replay also checks that the last set contains the 104 from width three.

## Replay

Use Node.js 18 or later, without packages. From this directory run

~~~sh
node escape.js --list
node windows.js --wide --detail
~~~

[The first command](escape.js) prints the seventeen tree codes followed by their four compositions in table order. It tests the row choice, damaged inputs and all 24,716 placements for the 6,179 family members through $n=47$. The argument above covers all $k$ under its lower-packing hypothesis.

[The second command](windows.js) uses both scripts. It compares the direct search to the composition lists, checks damaged masks and cycles, then replays the two-sided counts. Omit `--wide` for width three only. Omitting `--detail` skips the two one-sided width-four counts. Add `--list` to print all additional tree codes for the largest tested width. The search caches only current candidates and can stop a union once all those candidates are covered.

The scripts check how to combine the lower hosts. To replay the lower certificate itself from the repository root, run

~~~sh
python3 -IB certificates/erdos-743-parity/verify.py --through-18
~~~
