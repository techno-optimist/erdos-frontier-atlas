# Same count, different trees

[Open the diagrams](index.html) to try the correspondence. The highlighted vertices keep their identities. Try [six equal legs](index.html#19/3-3-3-3-3-3/1), [a long leg and two short ones](index.html#19/16-1-1/2) or [the path](index.html#17/16/2). Keep [the pairing](pairing.js), [drawing code](view.js) and [style sheet](page.css) in this folder to browse offline.

Why are there **376** spiders of order 19 and also **376** trees of diameter at most four? The same question arises at order 17 with **223** on each side. Here is a direct bijection for every order $n\ge5$. All trees here are unlabelled.

## Start with paths from a common point

Write $m=n-1$. Every spider with a branching vertex gives a partition of $m$ into at least three positive parts, its leg lengths. The path accounts for the single part $m$. Drop all partitions into exactly two parts, since joining two paths at their ends just gives the same path. This leaves $p(m)-\lfloor m/2\rfloor$ spiders, with $p$ the ordinary partition function.

Usually, keep the initial edge of each leg and attach all later vertices of that leg to its first neighbor. A part of size $L$ now gives one branch of size $L$, consisting of its first vertex and $L-1$ leaves. Two adjustments make this rule reversible.

1. Split the path at a midpoint before applying the rule. This gives two branches of sizes $\lceil m/2\rceil$ and $\lfloor m/2\rfloor$.
2. Suppose there is just one long leg, of length $L\ge2$, and $b\ge2$ single edges. If $L-1>b$, bundle all the short legs into **one** branch of size $b$. Use the first short vertex as hub and attach the other short vertices to it. Keep the long branch of size $L$.

## Read the rule backwards

Every tree of diameter four has a unique center. Its branches form a partition with at least two parts of size at least two. Conversely, every such partition gives exactly one tree, since all vertices lie within two steps of the center.

* Three or more branches give exactly the original leg lengths.
* For two branches write their sizes $a\ge b\ge2$. When $a-b\le1$, take the path. When $a-b\ge2$, take a spider with one leg of length $a$ and $b$ more legs of length one. This is precisely the bundle rule.

A double star of diameter three has adjacent centers with $x\ge y\ge1$ leaves on the two sides. Since $n\ge5$, we have $x\ge2$. Take $x$ legs of length one and one leg of length $y+1$. The bundle rule does not apply. This convention picks one representation even in a tie. A star corresponds to the all-ones partition. These cases exhaust the shallow trees.

## The overlap matters

At $n\ge6$ the path is too long to occur in both families. For any other spider the diameter is the sum of its two longest legs. To get at most four, either every leg has size one or two, or there is a single leg of size three and every other leg has size one. The intersection therefore has $\lfloor m/2\rfloor+2$ members. At order five all three trees belong to both.

| Order | Spiders | Diameter at most four | Both | Either |
|---:|---:|---:|---:|---:|
| 19 | 376 | 376 | 11 | 741 |
| 17 | 223 | 223 | 10 | 436 |

Each of the [two-spider](../products/limited/spiders.md) and [two-shallow-tree](../radial/diameter/README.md) packing results handles 83,848 pairs. Exactly 110 pairs satisfy both hypotheses, so together these statements cover **167,586** different pairs. Taking either family independently at each order would give 323,076 pairs. The other **155,490** are the two strictly mixed cases. Changing the edges of a tree can create conflicts with other trees in a packing, so this bijection alone says nothing about those packings.

The [mixed supplement](../hinge/MIXED.md) and the [combined replay](../products/union.md) address those other 155,490 cases by packing the trees themselves. The combined result uses the stated checkpoint in that replay.

## Check

Run `node check.js` here. [The check](check.js) builds both graphs for each partition, tries every possible root to compare free trees, tests diameters and degrees, and counts distinct images and intersections for orders 5 through 20. As a second count, it independently enumerates the center partitions, double stars and stars. [The browser test](test_browser.py) uses Playwright with Chromium and no network. Run `python3 -B test_browser.py` with the optional `CHROMIUM_PATH` set to a local browser binary. It checks controls, saved selections, both themes and vertex separation across all 599 pairs of diagrams.
