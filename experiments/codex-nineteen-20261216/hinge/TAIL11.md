# Exactly 488 hosts for the online 11,9,7,5,3 game

Give the opponent one descending tree request at a time as in
[the nine-tree game](TAIL9.md). On a simple graph with 30 edges,
**488 isomorphism types** win. Ignore isolated vertices. Every
winning graph has a clique on its five successive star centers.

| Live vertices | 11 | 12 | 13 | 14 | 15 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Winning types | 0 | 93 | 231 | 156 | 8 |

No other size wins. In particular, even a 30-edge graph on 11 vertices
has too little room for online play. This restriction concerns the
commitment to each move before the next request arrives. The search
does not reject offline packings of specified lists.

## A one-edge repair

On vertices 0 through 10 let \(H_{11}\) have the edges \(ij\) with
\(i<j\) and \(i+j\le10\). There are 235 choices of the first tree.
For **234** of them one can play so that every subsequent request can
be met online. Here is the only exception, given by its edges.

```text
0-1  1-2  2-3  3-4  3-5  3-6  1-7  0-8  8-9  9-10
```

Add a new vertex 11 and move one edge \(ij\) to \(i,11\), where
\(0\le i\le4\) and \(5\le j\le10-i\). Exactly twelve such labeled
changes fix the problem. Take any of the five choices of \(i\) with
\(j=5,6\), or take \(i=0,1\) with \(j=7\). Since 5 and 6 were twins,
these give seven distinct winning types. [tail11.js](tail11.js)
checks both the exception and all of these edge changes.

## Classification

**Start with a star.** The [peeling argument](TAIL7.md) forces a
unique first center A of degree 10. Deleting its incident edges
must leave one of the [78 online nine-hosts](TAIL9.md). Conversely,
add a new center to such a host. Choose any subset of the four old
centers B,C,D,E, choose a number from each class of low vertices
with identical neighborhoods, and give A enough new private leaves
to reach degree 10. Discard choices exceeding 10. These alternatives
are inequivalent because the centers are fixed by peeling, and twins
can be permuted freely. This gives 100,452 hosts.

**Use six forced placements as filters.** For any tree \(T\) on six
vertices subdivide all five edges once. In the resulting 11-tree
there is a unique vertex cover of size at most five, namely the five
subdivision vertices. Indeed if a cover omits \(s>0\) of these
vertices, it must contain both ends of each corresponding edge of
\(T\). Those edges form a forest on at least \(s+1\) vertices, so
the cover has size at least \((5-s)+(s+1)=6\).

The five host centers cover all edges. Hence every copy of the
subdivision uses all five centers as its subdivision vertices and
six low vertices as the vertices of \(T\). The copy removes exactly
two low edges at each center and no center edge. Its complement
therefore peels with margins 8,6,4,2 at A,B,C,D, with E now a low.
[The classifier](tail11.js) tries every assignment of a low to the
root of \(T\). For each new child, choose an unused center adjacent
to its parent image, then an unused low adjacent to that center.
Among equal low masks, only the first unused twin need be tried.
Check the complement against the 78 keys.

| Cumulative first tests | Types left |
| --- | ---: |
| Star | 100,452 |
| Also subdivided path, i.e. the 11-path | 7,249 |
| Also subdivided star | 3,003 |
| Also the other four subdivisions | 2,746 |
| All 235 trees | 488 |

**Try every remaining first move by its complement.** For each of
the 2,746 survivors, embed each of the 78 possible online nine-hosts
as a subgraph. Choose four distinct images of its centers in peeling
order. The degrees outside the earlier images must be at least
8,6,4,2 respectively. Check every required center edge, then assign
each low to a fresh common neighbor of its required centers.
Extra host edges are allowed. For equal low masks choose images in
increasing label order, since any permutation uses the same edges.
Subtract the embedded graph and record the ten remaining edges when
they form a connected graph on eleven live vertices. This enumerates
exactly the first trees leaving online continuation. To win, a host
must realize the full catalogue from [leaf growth](TAIL9.md).

## Keys and replay

Each line of [keys11.txt](keys11.txt) contains 34 hexadecimal digits.
The first three digits encode the center flags, in order AB, AC, AD,
AE, BC, BD, BE, CD, CE, DE from bit 0 through 9. The common prefix
`3ff` means that all ten edges occur. The next 31 digits are the
multiplicities in order of masks 1 through 31, using A,B,C,D,E
with weights 1,2,4,8,16. The largest possible count is ten.

Run the [nine-host replay](TAIL9.md) first, then run these commands.

```sh
node tail11.js
python3 -IB tail11.py
```

The JavaScript pass checks the exhaustive counts, the edge examples
and the key list. The `--list` option reproduces the 488 keys on
standard output. [tail11.py](tail11.py) invokes `--proof` and checks
all **114,680** positive placements independently with ordinary edge
sets. For each move, the witness gives the nine-key and an injection
of its vertices into the larger graph. Both label orders use the
centers first, then lows in increasing mask order. The checker
verifies containment of all twenty edges and compares the residual
trees to the complete catalogue using all-root canonical words.
The positive replay depends on the nine-host table. Completeness of
the classification and the missing tree of \(H_{11}\) depend on
the exhaustive JavaScript search.
