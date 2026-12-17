# Count crossings instead of searching for paths

**A finite characterization for review.** In the [split graphs here](README.md), two tests on the low neighborhoods decide whether the largest path fits for **up to five centers**. The tests first fail at six. With **up to four centers**, four more inequalities decide whether *every mixture of stars and paths* packs, even with the requests arriving in decreasing order. No search for a path is needed to apply the tests.

| Centers | Hosts | Pass partition test | Pass both tests | Admit the largest path | Admit all mixtures |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 3 | 2 | 2 | 2 | 2 |
| 3 | 29 | 20 | 20 | 20 | 15 |
| 4 | 1,017 | 790 | 790 | 790 | 366 |
| 5 | 148,986 | 130,910 | 130,599 | 130,599 | untested |

The exact finite implications use exhaustive checks. All the necessary bounds below have direct proofs. These concern a possible remainder in a packing. An earlier placement can leave a different graph.

## The two tests for one path

Let the centers $1,\ldots,m$ form a clique. All other vertices, called low vertices, form an independent set. Center $i$ has exactly $i+1$ low neighbors. Isolates do not matter. A path on $2m+1$ vertices must alternate low vertices and centers, using every center. Contract each internal low vertex to a link between two centers. The resulting path visits every center exactly once. Its links must come from **different** low vertices.

**Partitions.** Delete any $t$ centers and partition the remaining centers into $k$ nonempty groups. At least $k-1-t$ different low vertices must touch two or more groups. Indeed deletion from the contracted path leaves at most $t+1$ pieces. Connecting the groups within those pieces takes at least $k-1-t$ links between groups. This holds even if one group occurs in several pieces.

**Endpoints.** Mark a center if either of the following counts is less than two.

* The number of other centers sharing at least one low neighbor with it.
* The number of its low neighbors also touching at least one other center.

An internal center needs two different neighbors on the contracted path, via two different low vertices. Every marked center must therefore be an endpoint. Allow at most two marks.

After the largest path, center 1 has no low neighbors left. Demote it to the low side. The remaining centers have lost two low neighbors each and gained center 1, so they again satisfy the rule after renumbering. A largest star instead removes the last center, leaving the prefix of the rows. The largest star is forced at that center by degree when $m>1$.

### The first failure at six

Take these low neighborhoods, with each letter denoting one vertex.

| Center | Low neighbors |
|---|---|
| 1 | x a |
| 2 | y b c |
| 3 | z w d e |
| 4 | z w f g h |
| 5 | x w v i j k |
| 6 | y w v l m n o |

The only marks are at 1 and 2. The partition test passes. But only $w$ can carry a link from the block $\{3,4\}$ to its complement. Since both endpoints of the center path are outside this block, at least two such links would be required. There is no 13-vertex path. This suggests a further test for larger hosts. Every proper nonempty block with only one crossing low vertex must contain an endpoint.

Here is a hand check of all partitions. The links $15,56,62,63,34$ using $x,v,y,w,z$ respectively form a spanning tree. This proves the test without deletions and after deleting any one center except 6, since deleting a vertex of degree at most two leaves at most two components. After deleting 6, use $15,53,34$ via $x,w,z$, with 2 isolated. For two deletions only four singleton groups give a positive demand. Two of $3,4,5,6$ survive, so $w$ suffices. For three or more deletions the demand is never positive.

## Four centers and two successive paths

First apply the one-path tests to **every prefix** of the four rows. Of the 1,017 hosts, 429 pass this step. It handles any list having just one path, since the preceding stars remove the largest centers. The remaining issue is the pair of paths on nine and seven vertices. The [earlier capacity bound](README.md#a-count-for-any-number-of-paths) rules out 59 of the 63 failures. Here are four inequalities, including that one, that together find all 63.

For each original low vertex $x$ let $N$ be its set of neighboring centers. For a score function $f$ and weight $w$, compute

$$
L(N)=\max_{S\subseteq N,\ |S|\le2}
  \left(f(S)+w\,\mathbf{1}_{|N\setminus(S\cup\{1\})|\ge2}\right).
$$

The set $S$ describes the incident edges spent at $x$ in the first path. A low vertex can contribute one link to the second path only if at least two of its neighbors other than 1 remain unused there. Demoted center 1 can itself supply one link to the second path. So **$w+\sum_x L(N(x))$ must reach the stated target** in each row of this table.

Write $I$ for the indicator that $|S|=2$, $I_4$ for the indicator that $|S|=2$ and $4\in S$, and $I_{ab}$ for the indicator that $|S|=2$ and $S\ne\{a,b\}$.

| Test | First score $f(S)$ | Second weight $w$ | Target | Newly excluded |
|---|---|---:|---:|---:|
| D | $I$ | 1 | 5 | 59 |
| C | $I_{12}$ | 1 | 4 | 2 |
| A | $\lvert S\cap\{1,2\}\rvert+I_4$ | 1 | 7 | 1 |
| B | $\lvert S\cap\{1,2,3\}\rvert+I_4+I_{23}$ | 2 | 13 | 1 |

Here is why the targets are necessary.

* **D.** There are three links in the first center path and two in the second. This recovers the earlier bound after allowing one link at the demoted vertex.
* **C.** The three groups $\{1,2\},\{3\},\{4\}$ need at least two crossing links in the first path. Add two in the second.
* **A.** The first path uses four low incidences at 1 and 2. Center 4 must participate in at least one link. Add the two second links.
* **B.** The first path uses six low incidences at 1, 2 and 3. At least one link touches 4. At least two cross between the groups $\{1\},\{2,3\},\{4\}$. Give the two second links weight two each. A link may score in several ways, precisely as in the formula for $f$.

For example, take neighborhoods $ab, acd, abcd, befgh$. D, C and A all pass. The low vertices $a,b,c,d$ give B maxima $3,3,2,2$ and the remaining lows give zero. Adding the allowance of two for center 1 gives 12, one short of 13. The extra test matters.

The table counts failures in order. Each of the four tests also occurs as the **only** violated test for at least one of the 429 hosts. The 366 survivors admit an online strategy. For fewer centers the single-path prefix tests alone suffice. The finite verification compares the counting tests with [an exhaustive strategy search](paths.py) which requires one first placement that works for every later choice.

## Replay

~~~sh
python3 -IB colors.py
c++ -O3 -std=c++17 hall.cpp -o /tmp/atlas-hall
/tmp/atlas-hall
~~~

[The Python check](colors.py) builds the neighborhoods one center at a time. Each new row specifies how many low vertices to use from each previously indistinguishable class. This enumerates hosts up to low-label permutations. Center degrees are distinct and exceed every low degree. The check compares the two one-path tests directly against path search on every host through five centers. It compares all the strategies and two-path tests through four centers.

[The independent C++ count](hall.cpp) instead chooses the multiplicity of every non-singleton neighbor mask, then fills in the forced singleton counts. For each ordering of the centers up to reversal, there are $m+1$ positions for low vertices. Each end requires a neighbor of the end center. Each internal position needs a common neighbor of its adjacent centers. Hall's marriage theorem gives exactly the test in the code. Every subset of positions needs at least that many distinct candidates. The resulting independent totals appear in the first table.
