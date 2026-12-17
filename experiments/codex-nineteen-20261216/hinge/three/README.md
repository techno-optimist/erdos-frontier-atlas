# Two out of three

Open [index.html](index.html) from a checkout. The diagrams use the [six placements](../TAIL15.md#each-pair-really-is-possible) in [the proof](../tail15.py). Choose one of three pairs at the top, then either opening. Both buttons use the same graph. The matrix shows one half of its adjacency table. A highlighted square and the labeled vertices give the two ends of an edge. On a keyboard, focus the matrix and use arrow keys.

The numbers that name some vertices are just labels taken from the proof. The live vertices after each opening get a fresh description by degree. The six vertices of degrees 12 down to 7 form a clique. For each other vertex, encode which of those six are its neighbors. Its position number is the one-based line of [the order-13 table](../keys13.txt) with the resulting multiplicities. The browser checks the clique, the independent set and the table lookup.

The [three-opening argument](../TAIL15.md) proves the obstruction. These pictures check the positive examples for the three pairs. The opponent gets to choose any tree at each smaller odd order after the opening is committed. Seeing the whole sequence in advance gives a different problem.

## Replay

Run the [order-13 checks](../TAIL13.md#keys-and-replay) first. From this folder use Python 3.9 or later. The browser test uses Python Playwright and Chromium. Set `CHROMIUM_PATH` to use an existing Chromium executable.

~~~sh
python3 -IB generate.py --check
python3 -B test_browser.py
~~~

[The generator](generate.py) calls the original placement checks and compares [examples.js](examples.js) byte for byte. Omit `--check` to regenerate it. [The offline browser test](test_browser.py) switches through the six first moves at each of six widths, checks every drawn edge against the matrix and tests the keyboard and pointer controls. Keep [the shared style sheet](../play/play.css), [local styles](three.css) and [the viewer](three.js) with the page.
