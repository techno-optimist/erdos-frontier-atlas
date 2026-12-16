# Which smaller graphs can finish a tree packing?

For two exceptional requests among stars try the [whole-branch test](paritygap.md). It reduces one placement to the question of how many vertices of a forest can have the same color after a small number of deletions. The proposed sharp formula predicts an unexpected dip. With 13 or 15 vertices one deletion can leave a missing color count. With 14 vertices it always suffices. The [depth-first rule](descents.md) uses extra information about the earlier tree.

The [eleven-test theorem](ELEVEN.md) gives an exact recognition result on eleven vertices. Seven individual graphs in the lower bound each fail on just one of the 364,485 families.

The [census up to thirteen active vertices](WIDE.md) finds 15,817 universal graphs for the five odd orders through eleven. The [triangular array](HUBS.md) handles two families of shapes at all odd orders, and a [four-request obstruction](COMMUTE.md) limits how far the same concrete states can be reused. A [thirteen-vertex counterexample](THIRTEEN.md) separates the two-shape test from arbitrary requests.

Two all-order results also apply to the even half. [Trading edges across rounds](EXCHANGE.md) lets an online player accept stars and certain spiders with branches of length four. [The common-leaf test](middle.md) characterizes exactly which largest trees permit this induction when all smaller requests are stars. The ordinary packing works for all such requests.

The [forest ordering lemma](HOLES.md) permits two arbitrary once-subdivided trees among ordinary and subdivided stars on the odd side. The [prescribed-root test](CENTROID.md) gives a sufficient condition for a second exception on the even side through order 32. For a different strategy the [fixed-table construction](fan.md) reaches a sharp asymptotic density for two levels of branching. The [fixed forward rows](gold.md) give a different sharp tradeoff when ordinary stars are absent.

These are computational research notes on the odd orders in [Erdős problem 743](https://www.erdosproblems.com/743). They study a particular way of dividing the edges. A failure here says nothing against the conjecture on the complete graph.

For odd $k=2q+1$, call a finite simple graph **universal at order $k$** if every choice of trees of orders $3,5,\ldots,k$ partitions its edges. It has exactly $q(q+1)$ edges. We ignore isolated vertices. Unused vertices in the host are allowed in each individual tree. Reusing a vertex in two different trees is also allowed. Reusing an edge is forbidden.

Fishburn's half-complete hosts and the lookahead in [Ali Uyar's November 2026 paper](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/) motivate the question. A graph can be a useful continuation even when it has more than $k$ nonisolated vertices. We ask which such graphs have this property when the entire remaining sequence can influence the next placement.

## A forced deletion rule

Suppose $G$ is universal. A family of $q$ paths shows $\Delta(G)\le 2q$. A largest tree that is a star forces equality. Now choose that star and $q-1$ paths. The star center uses all its incident edges. A second vertex of degree $2q$ would have at least $2q-1$ incident edges left for $q-1$ paths, which is impossible. Hence the center is unique. Deleting it leaves a universal graph at order $k-2$, because we can keep the largest star fixed regardless of which smaller trees were requested.

Iterating forces unique maximum degrees $2q,2q-2,\ldots,2$. The $q$ centers form a vertex cover. This gives an especially small isomorphism test. List the edges among the centers in forced order, then list each remaining vertex's set of neighboring centers in sorted order. No further edges can exist. Equality of these lists is equivalent to isomorphism, with zero columns for padding.

It also gives a complete candidate generator. Start with no edges and reverse the deletion sequence. When moving to level $k$, join one new center to $k-1$ distinct vertices, with isolated vertices available to use as needed. Quotient by the isomorphism test after each step. A universal host on at most $n$ vertices can only have a universal child on at most $n-1$. All sizes below use padding within that bound.

### All six shapes at order five

Write $a$ for the first center. The lower path has edges $bx,by$. Among the four neighbors of $a$, count how many lie in $\{b,x,y\}$. There are six cases, according as $ab$ is present or absent and zero, one or two of $x,y$ are adjacent to $a$.

**Exactly the cases with at least two neighbors in this set work.** Rename so $ax$ is present and choose a private neighbor $z$ of $a$. The path $y,b,x,a,z$ leaves two edges at $a$. For the five-vertex fork, take three edges of the star at $a$ and add $xb$. Omit $ab$ if present and otherwise omit $ay$. Either choice leaves a two-edge path. The star itself leaves the original lower path.

Conversely if $a$ misses both $x,y$, there is no path on five vertices. If $a$ meets just $x$ among $b,x,y$, the fork must branch at $a$, with $x$ continuing to $b$. The two leftover edges have no common endpoint.

### An exterior obstruction

For any tree $F$ on $q+1$ vertices, subdivide every edge once. Its $q$ subdivision vertices are its unique vertex cover of size $q$. Indeed, if a cover omits $r>0$ subdivision vertices it must include all endpoints of the associated $r$ edges of $F$. Those edges form a nonempty forest with at least $r+1$ endpoints. This would give at least $(q-r)+(r+1)$ vertices in the cover.

Consequently every copy of the subdivision in $G$ uses all the forced centers, exactly as its subdivision vertices. Equivalently, on the outside vertices make color $c$ available on a pair whenever both are adjacent to center $c$. For every $F$ there must be a copy of $F$ with all $q$ colors used once. Taking $F$ to be a star forces a common outside neighbor of all the centers.

### A small trap

On vertices $0,\ldots,7$, use the edges

```
01 02 03 05 06 07   23 25 26 27   46 47
```

These rows have lengths $6,4,2$. Each even row $i$ takes all but one of the larger labels. They pass the forced deletion rule. Nevertheless this host cannot pack a seven-vertex tree with two degree-three vertices at distance two, a five-vertex star and the three-vertex path.

The degree-three vertices in the largest tree must be among $0,2,6,7$. Either $6$ or $7$ as such a vertex would need all of its neighbors $0,2,4$, precluding $0,2$ as its nonadjacent partner. The pair $6,7$ would have three common neighbors in the tree, also impossible. Thus $0,2$ must each use three edges, leaving no vertex of degree four for the star.

Every larger odd order has a similar trap. Prepend a new top row with two additional vertices, using all but one of the older or additional vertices other than its own center. Equivalently, shift the previous labels by two, then join $0$ to every label greater than $1$. The new top star can be centered only at $0$, so the smaller obstruction survives.

## Replaying the census

Compile with a C++17 compiler supporting GCC or Clang integer bit builtins.

```sh
c++ -std=c++17 -O3 strict.cpp -o strict
./strict --controls
./strict > strict11.txt
./strict --verify strict11.txt
```

The programs generate the tree catalogues by attaching a leaf at every possible vertex and identifying isomorphisms by sorted rooted parenthesis encodings minimized over all roots. Every nonsingleton tree has a leaf, so the generation is exhaustive by induction. The embedding enumerator introduces each vertex next to its already placed parent. It uses original host degrees as necessary lower bounds and orders images of isomorphic sibling branches, which can always be interchanged. Success deletes the actual edges, and the next tree gets a fresh vertex set.

For orders up to nine, every tuple is tested on every candidate until the first failing tuple, with all placements allowed. At order nine there are $47 \cdot 11 \cdot 3 = 1551$ tuples. At order eleven, `strict` uses a sufficient test. For each of the 235 shapes of the largest tree, some placement must leave a universal order-nine graph from the preceding census. A strict rejection can simply mean the placement must depend on later trees.

| Order | Vertex limit | Candidates after extending universal children | Exactly universal |
|---|---:|---:|---:|
| 3 | 9 | 1 | 1 |
| 5 | 10 | 6 | 3 |
| 7 | 11 | 96 | 22 |
| 9 | 12 | 1,569 | 572 |

For order eleven the same extension gives 27,882 candidates on at most thirteen vertices. The strict test accepts 3,130 of these, split as 53, 926 and 2,151 graphs with 11, 12 and 13 nonisolated vertices respectively. Each output row is a graph on labels 0 through 12. The integer in position $v$, counting from zero, has bit $u$ set exactly for a neighbor $u$ of $v$. A zero stands for an isolated vertex.

The census output has SHA-256 `8678a8fa808bae60a49480b9e9694584fef2135e57680f9c001c5f20557a2689`. The scan took about five minutes on one core in the original run. To export just the lower banks and audit order seven independently, run the following in a clean working directory.

```sh
c++ -std=c++17 -O3 lower.cpp -o lower
./lower
python3 -IB subsets.py univ7.txt
```

Both lower files use twelve masks per row. The independent Python check generates every tree shape of orders five and seven via Prüfer words. It enumerates all hosts with the three forced star rows, without first testing their children. This gives 207 candidates. For each candidate it tests all choices of six edges for the seven-vertex tree and two adjacent remaining edges for the last path. The leftover four edges must give a five-vertex tree. The resulting 22 graphs agree individually with the C++ output. This is an independent comparison through order seven. The higher levels rely on computational exhaustion.

The two positive bank tests have different meanings. The default run reconstructs the complete strict list. The `--verify` option checks individual listed graphs, detects duplicate isomorphism types and permits a subset. It does not certify completeness of a supplied file.
