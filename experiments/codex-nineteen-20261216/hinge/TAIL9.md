# Exactly 78 hosts for the online 9,7,5,3 game

A host is a simple graph with 20 edges. The opponent asks for one tree
of each order 9,7,5,3, in that order. Place a copy when each request
arrives, without seeing the next request and without changing earlier
placements. Vertices may be reused, edges may not. Count graphs up to
isomorphism after discarding isolated vertices.

**Exactly 78 hosts win.** Six have 9 live vertices, 27 have 10, 34 have
11 and 11 have 12. The [78 keys](keys.txt) can be used to end a longer
packing search. Once the unused edges have one of these types, the
remaining four requests may be arbitrary. A failed key test leaves open
the possibility of an offline packing for a known suffix.

## The search space

The [star-peeling argument](TAIL7.md) forces a unique decomposition.
In the all-paths play the degrees sum to at most 8 at each vertex.
A first request for the 9-star therefore uses every edge at a vertex
of degree 8. No second vertex can have degree 8, since after this move
it would have degree at least 7 and the remaining three paths could
use at most 6. Continue with orders 7,5,3. The successive star centers
are called A,B,C,D. At each remaining step with a star of size \(2r\)
edges, the same bound reads \(2r-1>2(r-1)\).

Every edge has at least one end in the four centers. For a fixed subset
of the six center pairs, assign each center edge to its earlier endpoint.
The remaining margins from 8,6,4,2 specify how many low neighbors each
center needs. A low vertex has a nonempty neighborhood mask on A,B,C,D
with bit weights 1,2,4,8. Choose nonnegative multiplicities for the
eleven masks of size at least two without exceeding the margins.
The four singleton multiplicities then follow by subtraction.
Conversely every such graph peels in order A,B,C,D. After each step,
later centers have degree strictly below the next star size, and each
low has degree at most the number of centers remaining. Thus the six
flags and the mask multiplicities are complete isomorphism invariants.

In [keys.txt](keys.txt), the integer has bits 0 through 5 for
AB, AC, AD, BC, BD, CD respectively. The multiplicity of mask \(m\)
starts at bit \(6+4(m-1)\). Each multiplicity fits in four bits and the
last is at most two, so an unsigned 64-bit integer suffices. Read it
exactly, for example as a JavaScript `BigInt`.

## Solving backward

A **test** for a given 9-tree asks whether one placement leaves any
of the [15 online seven-hosts](TAIL7.md). Different tests on the same
host may use different placements. Winning is equivalent to passing
all 47 tests, by the order of the quantifiers in the game.

[tail9.js](tail9.js) generates the 47 tree shapes by adding a leaf
in every possible place to representatives of the previous order.
Removing a leaf proves exhaustiveness. To name a tree, peel leaves
simultaneously down to its one or two centers and take the smaller
rooted word there. Each vertex contributes an opening parenthesis,
the sorted words of its children and a closing parenthesis. This is
canonical because rooted trees are determined by their child multisets
and isomorphisms preserve centers.

For every host enumerate the possible suffixes, as follows.

1. Choose ordered centers X,Y,Z of stars of sizes 6,4,2. X must be
   among A,B,C,D since each original low has degree at most four.
   Consider every remaining vertex for Y or Z, including original lows.
2. Choose 6 neighbors for X, 4 for Y excluding X, and 2 for Z excluding
   X,Y. These are precisely the possible disjoint star rows in peeling
   order. The seven-host table permits cheap filters. There must be at
   least two edges among the three centers and a common neighbor of
   all three. Every suffix uses at most nine vertices, so a graph with
   more than 18 live vertices fails every test.
3. Keep exactly the rows whose union has an online seven-key. Remove
   their 12 edges. Record a success if the eight remaining edges have
   nine live vertices and are connected, which is equivalent to forming
   a 9-tree. Restore the edges before trying the next choice.

| Required first tests | Surviving hosts |
| --- | ---: |
| None, just the peeling condition | 120,108 |
| Star | 3,028 |
| Star and path | 582 |
| Every 9-tree | 78 |

Of the winners, 68 have all six center edges. The other ten lack
exactly one edge, CD in one case, BD in six and AD in three.

## Thirteen tests suffice and are necessary

On the peeling hosts there are exactly **six smallest test sets**.
Use local indices starting at zero in lexicographic order of the
centered words above, with `(` before `)`. The script prints all 47
names. Index 3 is the path and 46 is the star.

* Include 5, 6, 7, 14, 17, 25, 27, 34, 35, 43 and 46.
* Include one of 36, 39.
* Include one of 2, 16, 28.

For each of the eleven mandatory indices some host fails only that
test. The script prints one such key per index. Among hosts passing
all eleven, only three fail another test. Two fail exactly 36 and 39,
and one fails exactly 2,16,28. The two disjoint sets of failures force
two further tests and their six possible pairs all work. In particular
the path is dispensable here. To apply the criterion to general
20-edge hosts, check peeling first.

## Replay

Run in this directory with Python 3 and a recent Node.js.

```sh
python3 -IB tail7.py
node tail9.js
python3 -IB tail9.py
```

The first command verifies the suffix table. The second performs the
classification and the minimum-test calculation. `node tail9.js --list`
regenerates the key file on standard output without reading it.

[tail9.py](tail9.py) runs the JavaScript classifier in `--proof` mode
and independently checks all **3,666** winning moves. For each key the
labels start with A,B,C,D, then the lows in increasing mask order.
Each move gives X,Y,Z followed by their three neighbor bit sets.
The checker decodes the key, subtracts ordinary edge sets, peels the
suffix afresh and checks membership in the seven-host table. It compares
the 9-trees against a second catalogue using the least word over **all**
roots. This replay separately verifies sufficiency of the 78 keys.
Exhaustiveness and minimum test size rely on the JavaScript enumeration.
