# Exactly 62 opening tests at order 13

A test names one tree on 13 vertices. A simple 42-edge graph passes
if some placement of that tree leaves one of the [488 winning
order-11 graphs](TAIL11.md). The placement may depend on the test.
A fixed test set is sufficient if every graph passing its tests can
handle **all** 1,301 openings this way.

**The minimum size is 62. Exactly 72 test sets attain it.** This is
over arbitrary simple graphs with 42 edges, ignoring isolates. The
proof also recovers the [44 winning graphs](TAIL13.md) by placing
the first tree directly. The calculation only consults the list
of 44 for a final comparison.

## One minimum set

Number the 13-trees from zero by lexicographic order of the centered
parenthesis words defined in [the nine-tree game](TAIL9.md), with
`(` before `)`. These are local indices. The fifty tests below are
necessary in every sufficient set.

```text
 123  126  127  202  210  309  372  501  595  668
 678  681  686  691  693  707  709  710  712  715
 721  726  738  765  767  777  785  793  849  859
 876  882  883  884  909 1063 1199 1215 1216 1238
1241 1248 1251 1252 1255 1258 1259 1270 1284 1300
```

One way to complete the set is to add

```text
39 198 223 683 690 717 774 934 1035 1068 1151 1243
```

The [replay](tests13.js) includes a six-center clique and a list
of low masks as a witness for each of the fifty necessary tests.
It checks all 1,301 tests on each witness, verifying that exactly
the stated one fails. Among all graphs passing those fifty tests,
67 types remain. Exactly 44 win. Of the remaining 23, twelve have
the following pairwise disjoint failure sets, one per row.

```text
979 1243
717 943
179 198
690 1242
404 1068
934 1060
679 1035
223 1066
39 80 645
683 762 1245
720 774 1236
227 1151 1219 1272
```

We need at least one more test from each row. Trying one from each
and checking coverage of all 23 losing types gives 72 possibilities.
This proves both bounds on size and counts all minimum sets.

## Why the fifty tests reduce the search to finitely many extensions

Test 1300 is the star. Test 1063 has maximum degree three. Since
the largest degree in any winning 11-host is ten, passing test 1063
bounds the initial maximum degree by 13. In any successful star
placement, its center A therefore has degree 12 or 13. The second
case matters because we cannot yet assume the graph wins all tests.

Write B through F for the five centers of the winning remainder,
a clique with degrees 10 down to 6. There are two cases.

* If A has degree 12, attach A to any subset of the five centers,
  choose how many of each equal low mask to attach, and take enough
  fresh leaves to give A twelve neighbors. This enumerates 3,764,419
  extensions.
* If A has degree 13, its degree in the remainder is one. Take A to
  be a singleton low of that remainder with neighbor $y$ among B
  through F. Keep the old A–$y$ edge and add the twelve star edges
  to other vertices by the same procedure. We can discard most
  choices of $y$ and of A's adjacencies to B through F before
  generating their low patterns, using the test below.

Either way the host has a six-vertex cover A through F. Encode A's
neighbors among B through F by a five-bit mask $a$ with weights
1,2,4,8,16. Number the six cover vertices from 0 and put $y=0$ for
the ordinary case. For fixed $a,y$ the degrees at the six cover
vertices are known. A has degree 12 or 13. Vertex $i>0$ starts
with degree $11-i$ and gains one precisely when adjacent to A via
a new edge.

## Direct test by the six cover vertices

Fix an opening tree $T$ and a pair $a,y$. First assign a distinct
vertex of $T$ to each used cover vertex. A cover vertex may also be
idle. Consider every such assignment.

1. All unassigned vertices of $T$ must form an independent set,
   because they must map to lows. Each tree edge already assigned
   must exist in the host.
2. For each cover vertex subtract the tree degree assigned there,
   or zero for an idle vertex. In a winning remainder, degrees
   10,9,8,7,6 occur once each and identify the five centers
   in order. No other degree exceeds five. An original low has
   degree at most six. Thus the first four roles are forced among
   the cover vertices. The fifth is either forced there as well,
   or occupied by an untouched common low of degree six. If such
   a promotion is needed, reserve one common low. All are twins.
3. Check every remaining edge or nonedge between the original
   cover vertices. Two new centers must be adjacent. Two vertices
   now outside the new clique must be nonadjacent. Record the
   surviving masks of the latter vertices on the five new centers,
   including the edge to a promoted low if present.
4. Each still unassigned tree vertex needs a specific set $q$ of
   neighbors among A through F. Only the multiset of these requests,
   the ordered center roles and the masks recorded in step 3 matter
   for extending the assignment. Keep one representative for each
   such combination.

These four steps precede the choice of low masks in the extension.
In the degree-13 case there are 80 possible pairs $y,a$ with the
edge A–$y$ present. For all but $(1,15),(1,31),(5,31)$ at least
one necessary test admits **no** assignment through step 4.
The three remaining pairs give 139,967 extensions counting
constructions. None passes all fifty necessary tests.

To finish any test on a concrete extension, assign each request $q$
to a distinct available original low whose mask contains $q$.
Equal requests may use increasing labels. All edges from available
lows to cover vertices outside the new clique must be consumed.
Consequently on those one or two coordinates the mask and $q$ must
agree. The program also compares the counts touching one or both
of these coordinates, detecting an unused forbidden edge.
For a low assigned no request, use $q=0$.

Remove the bits in $q$, relabel the surviving bits by their new center
roles and omit zeros. Add the masks from step 3. This is the exact
remainder, since the five centers form a clique and no edge joins
two remaining lows. Check its multiset against the order-11 bank.
Every tested placement is an injection and every possible successful
placement is represented by the choices above.

## Replay

After checking the [order-11 table](TAIL11.md), run

```sh
node tests13.js
node tests13.js --list
```

The first command verifies the result. The optional second command
also prints the full catalogue and all 72 choices of twelve
additional tests. The checker shares the leaf-growth catalogue and
order-11 decoder with earlier replays. It uses neither the C search
nor its filters to decide any host. In particular the order-13
classification used for the [three-opening obstruction at 15](TAIL15.md)
can also be checked through this route.
