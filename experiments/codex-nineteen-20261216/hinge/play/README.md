# One tree at a time

[Open the page](index.html) with [choices.js](choices.js), [play.js](play.js) and [play.css](play.css) in the same folder. Pick a shape and advance one order. Going back can change later placements. Choosing a later tree never changes the earlier edges.

This is one explicit strategy for catalogue entries **165,577** at order 19 and **23,735** at order 17. The latter is the tree with four branches of three leaves each. The two trees are fixed before any other odd request is known. Each later choice can depend on what has happened so far. There is no need to announce the whole list in advance.

| Order | Choices | Positions after the move |
|---:|---|---:|
| 15 | path or star | 2 |
| 13 | path or star | 4 |
| 11 | path or star | 8 |
| 9 | all 47 shapes | 376 |
| 7 | all 11 shapes | 4,136 |
| 5 | all 3 shapes | 12,408 |
| 3 | the unique tree | 12,408 |

The table counts histories. Several histories may give isomorphic graphs. For comparison, the [original paper by Gyárfás and Lehel](https://www.renyi.hu/~gyarfas/Cikkek/10_GyarfasLehel_PackingTreesOfDifferentOrderIntoKn.pdf) proves the case of paths and stars throughout, at arbitrary order, as Theorem 2. Here the even trees, the two largest odd trees in the example and the last four requests need not be paths or stars.

## Read the edges

In the matrix a square is an edge between the labels of its row and column. A number is the order of the tree using that edge. The orange squares belong to the selected tree. The other odd orders use the remaining squares above the striped region. The 81 striped squares are reserved for **any** even requests. Under reversal of the labels they form the [verified even half](../../../../certificates/erdos-743-parity/README.md) with an isolate.

## Replay

From this directory use the following commands. The browser test requires Playwright and Chromium and accepts a custom binary via `CHROMIUM_PATH`.

~~~sh
parity=../../../../certificates/erdos-743-parity
c++ -O3 -std=c++17 -I"$parity" ../weave_stream.cpp -o /tmp/atlas-reference
python3 -IB generate.py /tmp/atlas-reference --check
python3 -B test_browser.py
~~~

[The generator](generate.py) obtains the two labeled trees from the catalogue and checks the three permutations, one for each tree and one to name the remaining graph. The [path and star strategy](../path_prefix.py) reaches one of the [78 winning types](../TAIL9.md) on every branch. For the page the generator then finds **actual edge subsets for every request**, checking tree shapes by rooted words. It generates all small shapes independently by adding leaves. The stored instructions index the unused edges in lexicographic order. At each level the selected move depends only on the earlier choices and the current shape. There is no lookahead.

Omit `--check` to regenerate the data. The [browser test](test_browser.py) reconstructs every partition from the page's own choices, checks the full catalogue sizes and checks drawing clearances. It also exercises navigation, address restoration and the edge preview in both color schemes.
