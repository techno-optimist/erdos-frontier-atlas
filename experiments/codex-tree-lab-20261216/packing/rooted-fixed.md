# Why every useful fixed split fails for rooted packing

The [ordinary packing through eighteen](complete.md) uses a fixed separation of odd and even orders. For a [rooted packing](rooted.md), prescribe one root in every tree and ask that all root images be different. This small change rules out **every** fixed separation into substantial parts. Five vertices already force the obstruction.

## The precise restriction

Take $n\ge4$. Partition the orders $2,\ldots,n$ into parts, and split the edges of $K_n$ into host graphs, one for each part. Choose both partitions **before** seeing any trees or roots. Allow placements to depend on the entire list. Vertices may belong to several hosts. The singleton can always take the remaining root label.

**Claim.** If every rooted list packs subject to this rule, one part contains all orders from 4 up and at least one of 2 and 3.

Thus the only edge sets one could separate off are a single edge or the two edges of a three-vertex path. Even those splits give the same question again. From any rooted packing a global permutation can carry the edges of $T_2$ or $T_3$ to a preselected copy. The conclusion concerns a restriction on proofs. The unrestricted rooted question stays open.

### First force the hosts

Use the input of all stars. The spanning star takes all edges at its center. The next star must avoid that center and takes all edges at its own center on the remaining labels. Continuing, name the centers $v_n,v_{n-1},\ldots,v_2$ and the last label $v_1$. The color of $v_iv_j$ for $i>j$ is exactly the part containing order $i$.

Every prefix through $m$ must itself work with the induced coloring. To see this, request a spanning star rooted at its center. Its center may be any label having all its edges in the last color. All such labels are twins for the whole edge coloring, so we may move it to $v_n$ by a color-preserving permutation. Delete that label. The smaller trees of orders at least two necessarily avoided it, and we may put the singleton anywhere left over. Repeat down to $m$.

Here is a useful condition requiring no roots. In any prefix ending at $m$, the color of $m$ has degree $m-1$ at $v_m$. Request paths of every order. If $S$ is the set of orders in that color in the prefix, then
$$
                  \sum_{i\in S}\min(2,i-1)\ \ge\ m-1.              \tag{1}
$$

### The five-point obstruction

It suffices to consider two colors, since we may merge parts. At order four, (1) forces 4 to join at least one of 2 and 3. At order five, if 5 has a different color from 4, that color can contain at most one earlier order. By (1) it has to be 3. So the only possibility to exclude is precisely the odd/even split.

Call the labels $0,1,2,3,4$ in decreasing order of the indices of the $v_i$. The odd edges are $01,02,03,04,12,13$. The even edges are $14,23,24,34$.

* For $T_4$ take a center-rooted star. The even graph forces its center to 4.
* For $T_5$ use the edges $ab,bc,cd,ce$, rooted at $a$.
* For $T_3$ prescribe its center as root.

Label 4 has only one odd neighbor, 0. It must carry a leaf of $T_5$, and $a$ is excluded by the root of $T_4$. Exchange $d,e$ if necessary to put $d$ at 4. Now $c$ is at 0, and $ab$ is one of $12,13$. Of the odd edges, the two left for $T_3$ are $0a$ and $1e$, writing a letter for the label of its vertex. They must meet, so $a$ is at 1 and the center of $T_3$ is at 1 too. This repeats a root.

The very same request has an unrestricted packing. Put $(a,b,c,d,e)=(0,1,2,3,4)$. Put the star at 3 with leaves $0,1,4$, the three-vertex path at 4 with leaves $0,1$, the edge $02$ rooted at 2 and the singleton at 1. The five roots occupy $0,3,4,2,1$.

### All larger orders

We have forced 4 and 5 into one color along with at least one smaller order. If $m\ge6$ is the first later order in a different color, that color contributes at most $2+2=4$ in (1), less than $m-1$. This proves the two-color claim. In a partition into arbitrarily many parts, give the part of 4 one color and all other parts the other color. The same conclusion applies.

## The weaker path test alone

For ordinary trees with two colors, (1) already limits the choices to an alternating initial segment followed by a constant tail. Indeed the two sums through $m$ total $2m-3$. Once consecutive orders $m-1,m$ get the same color for $m\ge3$, that color has at least $m$ at $m$ by the previous test and the new contribution of two. The other has at most $m-3$. Giving it order $m+1$ would only raise it to $m-1$. The same reasoning then repeats. This is a necessary condition. The root collision above is the extra obstruction for genuinely alternating colors.

The [small check](rooted_fixed.py) enumerates literal injections for the five-point obstruction, verifies the unrestricted example and checks every two-color string through order 16 against the arithmetic condition.
