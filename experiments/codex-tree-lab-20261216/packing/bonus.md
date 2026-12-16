# 987 more ways to finish at fourteen

Each of these graphs has 49 edges. For **every** choice of trees on 14, 12, 10, 8, 6, 4 and 2 vertices it has an edge partition into the seven trees. There are 50,923,256,904 such choices. All 987 graphs here have 16 active vertices, so the largest tree leaves two vertices unused.

Together with the [first 920 graphs](destinations.md), the list gives **at least 1,907 distinct isomorphism classes**. Their counts by number of active vertices are 40 at fourteen, 775 at fifteen and 1,092 at sixteen. The [order-18 packing proof](complete.md) uses only the original list.

## A test for a candidate

Try taking out a tree on fourteen vertices, leaving a graph on 36 edges. For most requests a single remainder can handle the entire smaller problem. A stricter search that insists on such a remainder can miss useful candidates. If the remaining problem has several possible remainders, allow different lower requests to choose different ones. Their union must work **for each fixed top shape**. Taking a union over different top shapes would lose precisely the dependence we need to check.

I kept looking among graphs with a clique of seven vertices of degrees 13 down to 7 and independent remaining vertices. After finding witnesses, I preferred lower graphs that the previous searches already used. The new data add 35 partial graphs at level eight, 75 universal graphs at ten and 1,377 universal and 404 partial graphs at twelve. The partial flag allows incomplete coverage at that graph alone. The [language test](../../../certificates/erdos-743-parity/FORMAT.md) checks the joint effect of the choices available for each request. The clique degrees and sorted neighborhoods give the [isomorphism test](destinations.md#what-they-look-like).

## Replay

Run `python3 -IB bonus.py` in this directory with Python 3.9 or later and a C++17 compiler. Allow several minutes. The [script](bonus.py) appends the [additional instructions](bonus.txt) **after** `destinations.txt` in the order-16 replay, with block numbers continuing in file order separately at each level. It checks the actual injections and the accepted languages through a pipe, then checks distinctness and the final inventory. The recorded run accepted 41,233 blocks and 13,711,346 moves. The full list is available from this replay without rerunning the heuristic search.
