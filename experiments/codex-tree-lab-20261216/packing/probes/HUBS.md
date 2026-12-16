# When two subdivided stars fit

The [star deletion rule](README.md) gives necessary conditions on a universal host. A particular family of harder requests gives exact tests involving just neighborhoods. No enumeration is needed for the one- or two-round criteria below.

Use a graph with centers $c_1,\ldots,c_q$ and an independent set $X$ of all other vertices. In the order displayed, $c_i$ has precisely $2(q-i+1)$ neighbors among $X$ and the later centers. Write $A_i=N(c_i)\cap X$. Since there are only $q-i$ later centers,

$$
 |A_i|\ge q-i+2.
$$

Such graphs always pack the ordinary stars of orders $2q+1,2q-1,\ldots,3$, by using each center's edges to later vertices. Every universal host for these orders has this form.

Let $D_t$ be the tree on $2t+1$ vertices obtained from a star with $t$ edges by subdividing each edge once. It has a hub, $t$ subdivision vertices and $t$ leaves. For $t=1$ designate either end of the path as hub. A **round** asks for $D_t$ in place of the largest remaining ordinary star. Any unspecified suffix uses ordinary stars.

## What one round does

The $t$ subdivision vertices are the only vertex cover of $D_t$ of size at most $t$. If a cover omits $r>0$ of them, it needs all $r$ corresponding leaves and the hub, making its size at least $t+1$. The same argument for the subdivision of an arbitrary tree is in the [exterior obstruction](README.md).

At the first round, the host's $q$ centers cover every edge, so they must be exactly the subdivision vertices. Consequently the hub and leaves are outside. Each center uses two edges to $X$. The remaining graph has the same form with $q-1$ centers. Its new exterior is $X\cup\{c_q\}$. Indeed $c_q$ has spent both its edges to $X$, and all edges among centers remain. This argument repeats at each round.

**One round works exactly when all centers have a common neighbor.** Choose it as the hub. Select a distinct leaf for each center in the order $c_q,c_{q-1},\ldots,c_1$. There are at least $q-i+1$ available neighbors of $c_i$ after excluding the hub, and only $q-i$ earlier selections. Finish with the ordinary stars.

For the entire sequence of $q$ rounds, a necessary condition follows immediately. Each hub uses a fresh edge at $c_1$, so all hubs are distinct. For every $t$, the hubs at stages $q,q-1,\ldots,t$ were all adjacent to $c_1,\ldots,c_t$ in the original graph. Hence

$$
 \left|\bigcap_{i=1}^{t} N(c_i)\right|\ge q-t+1
 \qquad(1\le t\le q).
$$

These prefix inequalities use full neighborhoods. A later center can become a hub once it has joined the exterior.

## A triangular array of edge pairs

On **any** host with these rows, packing the single sequence $D_q,D_{q-1},\ldots,D_1$ is equivalent to an online strategy for **all** mixtures of ordinary stars and once-subdivided stars of the successive odd orders. Online means that each placement is chosen before seeing any later request.

To see the nontrivial direction, fix a packing of the single sequence. Number the rounds $j=0,\ldots,q-1$. Put the two edges used at $c_i$ during round $j$ into cell $(i,j)$. The cells are exactly

$$
  i\ge1,\quad j\ge0,\quad i+j\le q.
$$

Each column is a subdivided star, with one arm per cell. Each row consists of all the forward edges of one center. Indeed, the round argument above shows that both edges in each cell go to vertices currently outside the centers, and the row contains exactly the required $2(q-i+1)$ edges.

After $r$ ordinary and $s$ subdivided requests, retain the cells with $i>r$ and $j\ge s$. An ordinary request consumes the first remaining row, a star of $2(q-r-s)$ edges. A subdivided request consumes the first remaining column, still a subdivided star because only whole arms have been removed. In either case the same description holds for the smaller array. The remaining edge set depends only on $r,s$, regardless of request order.

This proves the equivalence and gives a commuting strategy. The [path obstruction](COMMUTE.md) shows a limitation of this kind of reuse.

## An exact two-round test

Assume $q\ge 2$. The family beginning with $D_q,D_{q-1}$ and ending with ordinary stars packs **if and only if** all centers have a common neighbor and at least one of the following holds.

1. $c_q$ is adjacent to all earlier centers.
2. At least two vertices of $X$ meet every center.
3. At least two vertices of $X$ meet $c_1,\ldots,c_{q-1}$, and every suffix of $s\ge2$ centers has at least $s+2$ exterior neighbors in union,

$$
 \left|\bigcup_{i=q-s+1}^{q} A_i\right|\ge s+2
 \qquad (2\le s\le q).
$$

**Proof.** Pick a common exterior neighbor $x$ as the first hub. We need the second hub to remain adjacent to all of $c_1,\ldots,c_{q-1}$. Once it does, the one-round test finishes the job.

In case 1, the second hub can be $c_q$, since the first round leaves every center-center edge untouched. In case 2, reserve a second common exterior neighbor $y$ as the first-round leaf at $c_q$. The earlier centers can each choose a distinct leaf avoiding $x,y$, in decreasing index order. At $c_i$ at least $q-i$ choices remain before accounting for the $q-i-1$ already selected leaves. This preserves $y$ for the second hub.

Now suppose that neither case holds. The only possible first hub is $x$. The second must be some $y\in X$ adjacent to the first $q-1$ centers, distinct from $x$ and nonadjacent to $c_q$. Thus **every** first-round leaf must avoid $x,y$. Both $x,y$ belong to the union for every suffix of size at least two. The suffix inequalities are therefore necessary.

Conversely choose such a $y$ in case 3. We seek distinct representatives of the sets $A_i\setminus\{x,y\}$. Each is nonempty, including the last because $y\notin A_q$. For any $s$ indices with $2\le s\le q$, either the indices form the terminal suffix or their smallest member $i$ satisfies $i\le q-s$. In the latter case $|A_i|\ge s+2$ by the initial degree bound. In the former case use the suffix inequality. Either way the union has at least $s$ elements after removing $x,y$. Hall's marriage theorem supplies all the first leaves. The second hub is preserved, proving sufficiency.

## The smallest possible width

On $2q+1$ vertices the third case is impossible because $|X|=q+1$. Equivalently, every exterior vertex other than the first hub must be used as a leaf. Only the leaf at $c_q$ can remain adjacent to all earlier centers for the second round.

Here is a nine-vertex example, with one row of forward neighbors per center. The centers are $0,1,2,3$ in order.

```text
0   1 2 3 4 5 6 7 8
1     2 3 4   6 7 8
2         4 5 6 7
3         4 5
```

The common-neighborhood sizes of the prefixes are $8,6,3,1$. All four prefix inequalities hold. The last center misses 2, and 4 is the only common exterior neighbor. The sequence $D_4,D_3,K_{1,4},K_{1,2}$ fails. Prepending a center joined to every old vertex and one new vertex preserves this obstruction and all prefix inequalities. Thus the distinction persists at every larger odd order.

## How much does one family test?

At minimum width $2q+1$ and for $1\le q\le5$, the following is an **exact computational criterion** for universality. Require a vertex adjacent to every other vertex, a universal lower host after its deletion, and a packing of the single sequence $D_q,D_{q-1},\ldots,D_1$.

The first two conditions follow from forced deletion. Conversely, a lower host on at most $2q$ vertices gives just one extension by a fully adjacent vertex after padding to $2q$. Below, the last column agrees with the independent census of universal hosts. Since every universal host must pass, equality of the counts gives sufficiency.

| Largest order | Extensions of universal children | All rounds pass | Universal |
|---:|---:|---:|---:|
| 3 | 1 | 1 | 1 |
| 5 | 1 | 1 | 1 |
| 7 | 3 | 3 | 3 |
| 9 | 14 | 12 | 12 |
| 11 | 131 | 90 | 90 |

At order 11, exactly 38 extensions fail the first two rounds. Three more fail on the third round. The [eleven-test theorem](ELEVEN.md) gives another way to see why a single test suffices after checking the child. All groups other than group 2 have an option beginning with the largest ordinary star. Those options already pass by hypothesis. In group 2, choose the five-vertex path.

The argument from equal counts is finite. The neighborhood tests and proofs above apply at arbitrary order.

## Larger hosts and replay

At largest order eleven, define its depth here as the maximum number of consecutive initial $D$ rounds that the host permits before using only ordinary stars. A depth of 4 cannot occur since the last ordinary star and $D_1$ coincide.

The table starts from the [27,882 extensions of universal children](WIDE.md) and compares the neighborhood tests with direct choices of hubs and leaves. The prefix and pair columns apply the two different criteria separately. The last column measures universality for arbitrary trees, a stronger property on the larger hosts.

| Active vertices | Candidates | One round | Prefix inequalities | Two rounds | Both tests | All rounds | Universal |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 11 | 131 | 131 | 131 | 93 | 93 | 90 | 90 |
| 12 | 3,417 | 3,121 | 2,966 | 2,920 | 2,920 | 2,776 | 2,677 |
| 13 | 24,334 | 19,994 | 16,685 | 17,051 | 16,383 | 15,416 | 13,050 |

The [Python check](hubs.py) uses only the standard library. Its default run tests every assignment of the rows on seven labels with two centers, nine labels with three centers, and nine labels with four centers, as well as the explicit trap. Include the lower banks for the full table and the [adaptive census](WIDE.md) output for individual checks of accepted graphs.

```sh
python3 -IB hubs.py
c++ -std=c++17 -O3 lower.cpp -o lower
./lower
python3 -IB hubs.py univ7.txt univ9.txt
python3 -IB hubs.py univ7.txt univ9.txt univ11.txt
```

The last command checks the necessary all-round condition on every listed graph. It does not independently confirm universality for arbitrary trees. As a further experiment it extends the order-eleven graphs on at most twelve vertices to minimum width at order thirteen. Of the 2,767 extensions, 1,005, 184 and 31 fail after one, two and three rounds respectively. The other 1,547 admit all six rounds. [One of these 1,547 graphs](THIRTEEN.md) fails a request involving the subdivision of a double star.
