# One change of split for 99.958% of the largest even pairs

**Follow-up.** The [later computation](../escape3/README.md) and [final continuation](../escape3/finish.md) close every gap for this changed host. The calculation below records the first bound and the two original checks.

**Finite experiment for review.** A single alternative to the usual parity split works for at least **2,392,116,772** of the **2,393,110,440** ordered pairs of trees on 18 and 16 vertices, with every smaller even request allowed. For **100,509** of the 123,867 shapes at order 18 there is no condition at all on the smaller even trees.

Consequently any of the **6,149** additional spanning trees for [move I](../escape/README.md) packs in $K_{19}$ with any of those pairs and **all** other requests. This can be useful even with a difficult order-17 tree. The counts describe the construction and can overlap other methods. The 993,668 missing pairs are gaps in one witness list. They do not establish any impossibility.

**Follow-up.** [The last sixteen cases with a 16-star](../escape3/star.md) are now covered. A [larger replay](../escape3/README.md) reduces the remaining count to 7,481 pairs, including new placements that depend on the 14-tree. The tables below describe the earlier scans so that each step can be checked on its own.

There is a distinction between the following two questions.

* Given an arbitrary packing, how many alternatives must we be ready to accept if we just permute the low vertices in each tree? [Four are necessary and sufficient](row_limit.md), even with all the low vertices available.
* Given the requested trees, how often can we choose a packing in advance to get a single desired alternative? This experiment addresses that question.

## Moving one edge

Use labels $0,\ldots,18$. On $0,\ldots,17$ join distinct labels summing to less than 18. Move the edge from 1 to 16 so that it now joins 1 to 18. Call this 81-edge graph $E_1$. In the labels $x\mapsto 18-x$ of the spanning-tree experiment, this took the edge joining 17 to 2 and replaced it by the edge joining 17 to 0. The 90 unused edges of $K_{19}$ are exactly the odd host for move I.

For each of the 6,149 spanning shapes cited above, removing a copy from that odd host leaves $H_{17}$ and two isolates. The [parity certificate](../../../certificates/erdos-743-parity/README.md) then gives every smaller odd request. Only the even host changes in the following computation.

## Reusing the middle graphs

Take the [order-18 rectangles](../../codex-tree-lab-20261216/packing/crossing.md). Their first placements were designed for $H_{18}$. Keep the instructions but redo the first placements in $E_1$. The 18-tree can now omit one label, and the 16-tree can omit three. Both the search and the [reviewer](../../codex-tree-lab-20261216/packing/paired18.hpp) use the changed root. Every accepted injection is checked again by edge subtraction and tree identification.

In an `X` record a 64-edge middle graph embeds into $E_1$, with the difference giving the specified 18-tree. A 49-edge [verified destination](../../codex-tree-lab-20261216/packing/destinations.md) embeds into the middle graph, with the difference giving the specified 16-tree. The injections compose. We can therefore combine every first success with every second success in that same middle graph. The literal middle graph $H_{16}$ also has a separate certificate accepting all requests. In a `Y` record the order of the two removals is reversed, with 66 edges in the middle.

| Cumulative files | Rectangles | Pairs covered | Pairs still missing |
|---|---:|---:|---:|
| crossing | 48,775 | 2,391,684,567 | 1,425,873 |
| continued | 119,675 | 2,391,969,898 | 1,140,542 |
| deeper | 153,723 | 2,392,104,833 | 1,005,607 |
| harder | 155,457 | 2,392,116,772 | 993,668 |

The run checked 89,758,860 first placements and 52,628,835 second placements. Repetitions across middle graphs are counted. Besides the 100,509 complete rows there were 261 complete columns, meaning fixed 16-trees with no condition on the 18-tree. We did not reuse the direct placements, conditional records or separate star proof of the [original certificate](../../codex-tree-lab-20261216/packing/complete.md). The changed host requires new evidence for those.

## Exactly when the second tree is a star

There is also a structural restriction on $E_1$ that explains some stubborn examples. It works in general. For even $n\ge8$ add a spare label $n$ to $H_n$ and move the edge $\{1,n-2\}$ to $\{1,n\}$. Call the result $E(n)$, so $E(18)=E_1$.

**Claim.** If the tree of order $n-2$ is a star, a packing in $E(n)$ exists exactly when the following procedure works. Take a packing in $H_{n-2}$ of a suitable tree $S$ on $n-2$ vertices and the original smaller requests. Obtain the desired $n$-tree by one of two moves.

* **P.** Attach a path of length two to a vertex $v$ of $S$.
* **L.** Attach a leaf at 0 and another leaf at a vertex $v$ of $S$, possibly also 0.

In **both** moves $v$ must avoid the label $n-3$ of $H_{n-2}$. This is an additional restriction compared with the [usual star reduction](../../codex-tree-lab-20261216/packing/merge.md).

To prove the claim, only 0, 1 and 2 have degree at least $n-3$ in $E(n)$. Write $A$ for the $n$-tree, which omits one label. The leaves $n-2,n-1$ in the host see only 0, and $n$ sees only 1.

* If the star center is **0**, then $A$ must include at least one of the two leaves at 0 and one further edge there to remain connected. Exactly two edges at 0 are available. Thus $A$ omits the other leaf, say $n-2$. The surviving labels $1,\ldots,n-3,n$ induce $H_{n-2}$ in that order. Restore the two-edge path through 0 to $n-1$. Its attachment cannot be the last surviving label, since $\{0,n\}$ is absent.
* If the center is **1**, then $A$ must use 1 since it cannot omit both 1 and $n$. Only one edge there is available. The endpoint cannot be $n$, since that would disconnect $A$. Thus $A$ omits $n$ and uses both leaves at 0. The labels $0,2,\ldots,n-2$ induce $H_{n-2}$ in that order. Restore $n-1$ at 0 and 1 at any old label except the last, since $\{1,n-2\}$ is absent.
* If the center is **2**, it uses all its edges. The tree $A$ omits 2 and contains all three host leaves. The labels $0,1,3,\ldots,n-2$ again induce $H_{n-2}$ in that order. In particular the missing edge $\{1,n-2\}$ is exactly right for the relabeling. Restore $n-1$ at 0 and $n$ at 1. This is already move L.

In each case all edges outside the indicated smaller host are used by the star and the two restored edges. Conversely P and L can be realized by the first and second constructions respectively, taking the remaining $n-3$ edges at the specified center as the star.

### Why a long arm can be difficult

Let $A$ be a broom with center of degree $d\ge5$, one arm of length $b\ge4$ and $d-1$ other leaves. Then $d+b=n$. The exact criterion becomes a choice of three smaller brooms, each required to have its center at 0 in $H_{n-2}$.

| Smaller center degree | Smaller arm length | How to recover $A$ |
|---:|---:|---|
| $d$ | $b-2$ | P at the tip of the arm |
| $d-1$ | $b-1$ | L at 0 and the tip |
| $d-2$ | $b$ | L twice at 0 |

Indeed in P the tip cannot be the forced leaf $n-3$ of the smaller host, so that leaf has to be at the center, forcing the center to 0. In L, the new leaf at 0 and the old forced leaf have the same neighbor. Only the center can have two leaf neighbors. Removing the other new leaf gives exactly the last two options. Conversely the tip of each shortened arm has distance at least two from 0, so it avoids the forced leaf. This makes the location of the center a genuine part of the remaining problem.

## Following the star column one level further

**Additional finite result for review.** With the 16-star fixed in $E_1$, **123,863 of the 123,867** choices of the 18-tree work with arbitrary smaller even trees. The other four are brooms. Even for those, all but **14** pairs of orders 18 and 14 have a witness for every smaller request. This is a separate count from the rectangle experiment, with overlap.

| Order-18 shape | Center degree | Arm length | Order-14 shapes still missing with the 16-star |
|---:|---:|---:|---|
| 204 | 11 | 7 | 0, 78 |
| 534 | 10 | 8 | 0, 1, 3 |
| 1423 | 9 | 9 | 11, 20, 22, 25, 26, 30, 3158 |
| 3792 | 8 | 10 | 11, 3156, 3158 |

Indices start at zero in the [leaf-extension catalogue](../../../certificates/erdos-743-parity/trees.hpp). The star has index zero.

The two entries involving a second star admit a further exact reduction. For either broom with $d=10$ or $11$, choose the smaller broom on 16 vertices as above. Its center at 0 has degree $e$ among $d-2,d-1,d$. In $H_{16}$ the 14-star must be centered at 1. Indeed its 13 edges cannot fit at 0 together with the broom, and all other vertices except 1 have degree at most 13 and must also meet the broom. Thus label 1 is a leaf of the broom, and 15 is a leaf at 0. Removing these two leaves gives a broom in $H_{14}$ centered at 0 with degree $e-1$ or $e-2$, depending on whether label 1 was the tip or a short leaf. Conversely either choice allows both leaves to be restored, with the remaining edges at 1 giving the star. So it suffices, and is necessary, to pack the smaller requests with a broom in $H_{14}$ centered at 0 of some degree in $[d-4,d-1]$. In particular any of degrees 7, 8 or 9 at that label would handle both of these requests.

Here are the steps in [the replay](stars.cpp).

1. **106,198 shapes.** Move P works after any $H_{16}$ packing if the attachment has degree at least two in the smaller tree. It cannot occupy label 15, which is a leaf in every spanning tree there. P also works if the attachment is a leaf equivalent to another leaf under a tree automorphism. Choose a representative outside 15.
2. **123,544 shapes.** Embed one of the 920 universal 49-edge graphs in $H_{16}$ leaving a spanning tree. Try P and L for every $v\ne15$. To reuse a calculation, root the 16-tree at its leaf 15. This also fixes its unique neighbor 0. Equal sorted rooted words therefore permit exactly the same extensions.
3. **123,819 shapes.** Use the 2,816 partial graphs from [extra16.txt](../../../certificates/erdos-743-parity/extra16.txt) and the 238 from [leaves18.txt](../../codex-tree-lab-20261216/packing/leaves18.txt). Inside each, a 36-edge destination may leave a particular 14-tree. For each 18-tree take the union of 14-trees possible along those routes. Only complete coverage of the 3,159 choices gives a complete row.
4. **123,858 shapes.** Apply the same test with [303 additional records](stars.txt). A line has the 49-edge graph's adjacency masks in decimal, a colon and candidate indices in the original 12-block list. Keep the original numbering including all 93 positions from [hosts15.txt](../../../certificates/erdos-743-parity/hosts15.txt), then the order-12 rows of `extra16.txt`. Only the 4,432 validated universal destinations from the latter are used at this step. An index alone earns no credit. The replay finds actual embeddings.
5. **123,860 shapes.** Allow the placement to depend on the 12-tree as well. In each partial 36-edge graph try to leave every possible 12-tree by embedding a verified 25-edge destination. For each **fixed pair** of orders 18 and 14, take the union of these sets of 12-trees over valid placements. Require all 551 shapes to close the pair.
6. **123,863 shapes.** Generate more 49-edge candidates by adding a fresh center and 13 edges to 36-edge graphs, allowing new leaves. There are at most 16 available labels, so at most two old vertices can be skipped. Verify the injections as before.

The short replay at the last two steps uses 95 partial graphs at order 12 and 3,941 universal graphs at order 10. This gives the same complete rows with 16 pairs still open. The wider replay adds the corresponding graphs from [destinations.txt](../../codex-tree-lab-20261216/packing/destinations.txt), reaching 618 partial graphs at order 12 and 4,358 universal graphs at order 10, and tries the 3,479 additional universal order-12 destinations. This removes two pairs and gives the table. It also verifies 548 of 551 order-12 choices for $(204,0)$ and 528 for each of $(534,0),(534,1),(534,3)$. The later [completion](../escape3/star.md) handles all sixteen pairs from the shorter run.

One useful test case from that search is $(204,0)$. Its only outstanding order-12 indices in the short replay are 58, 151 and 550. Those same three are among the 23 missing for each of the three pairs involving 534. The replay prints the indices. In particular one could target the two-star reduction above with just these three order-12 requests and look for a common center degree in the smaller host.

### Searching for the supplement

Trying all 4,432 order-12 destinations on relevant earlier partial graphs left 21 incomplete rows. Adding a 13-edge star to a destination gave 19. We then sampled placements of particular 16-trees that could recover the outstanding 18-trees. The [prefix criterion](../../codex-tree-lab-20261216/packing/discovery.md) lets us put a designated leaf at 15, its neighbor at 0, and fill the other independent positions in increasing order of host degree. We tested the 49-edge remainders against destinations with a six-vertex clique, grouping similar neighborhoods as in the rectangle search. This brought the number of incomplete rows down to nine before the order-12 unions. The supplement stores positive candidates from those searches. The replay does not depend on finding them again or on any exhaustiveness claim.

## Replay and scope

From the repository root with Python 3.9+ and a C++17 compiler, use the following commands. The first line rechecks the lower proofs. It can take tens of minutes and about 2 GB of memory. The later commands assume the checked files have not changed.

~~~sh
python3 -IB certificates/erdos-743-parity/verify.py --through-18
p=experiments/codex-tree-lab-20261216/packing
c=certificates/erdos-743-parity
s=experiments/codex-nineteen-20261216/escape2
python3 -IB "$s/row_limit.py"
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/changed_even.cpp" -o /tmp/changed_even
/tmp/changed_even 1 "$p" 0
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/stars.cpp" -o /tmp/changed_stars
/tmp/changed_stars "$c" "$p" "$s/stars.txt"
/tmp/changed_stars "$c" "$p" "$s/stars.txt" --wide
~~~

For the [rectangle scan](changed_even.cpp), mode 1 is the result here. Mode 0 uses the original half and modes 2, 3 and 4 test the other three moves. Only mode 1 was measured here. The final argument 0 means all rectangles. A positive limit restricts the scan to a prefix. For example, 5 gives 9,447,996 covered pairs in mode 1. Allow tens of minutes for the full scan and several minutes for the wider star replay.

The upper searches check candidate placements by a second edge subtraction. They share the graph operations, catalogue and tree identification from the lower work. The lower dependency includes the validation of the requested universal graphs in [the original generator](../../../certificates/erdos-743-parity/replay.cpp). These are computational lower bounds. They do not settle unrestricted order 19.

## Second reader for the changed root

The [second reader](second.cpp) constructs the changed graph from the edge rule on nineteen points. It consumes injections from the producer, checks each one and subtracts the edges. The first remainder uses at most eighteen points. The reader moves the last vertex into an unused slot, allowing the [earlier centroid numbering](../../codex-tree-lab-20261216/packing/centroids.hpp) to be used without changes. Its matrix keeps the 18-trees on the rows throughout. Like the first reader it assumes the lower proof. It is separate from the later 16-star argument.

Use the shell variables and compiler commands above. In Bash or Zsh first enable pipe failure propagation. The binary stream should go directly into the reader.

~~~sh
set -o pipefail
c++ -std=c++17 -O3 -I"$p" "$s/second.cpp" -o /tmp/changed_second
/tmp/changed_even 1 "$p" 5 --stream | /tmp/changed_second "$p/destinations.txt" 5
/tmp/changed_even 1 "$p" 0 --stream | /tmp/changed_second "$p/destinations.txt" 155457
~~~

Both readers verified the short run with 6,670 first and 7,352 second placements giving 9,447,996 pairs. On the full run both readers agreed on 155,457 rectangles, 89,758,860 first placements, 52,628,835 second placements and 2,392,116,772 covered pairs. Both counted 100,509 complete rows and 261 complete columns. The streamed run took about 27 minutes.
