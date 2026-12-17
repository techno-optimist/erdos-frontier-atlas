# Where the proof stops

[Open the map](index.html) locally with [data.js](data.js), [view.js](view.js) and [frontier.css](frontier.css) beside it. The map describes the remaining pairs from [the union of the calculations](../union.md). Each pair is a free tree of order 19 and a free tree of order 17. The question is whether every list of trees at the other orders can accompany them in an edge partition of the complete graph of order 19.

## How to read it

* The vertical coordinate refers to the larger tree, the horizontal one to the smaller tree. Change the grouping to look at maximum degree, number of leaves or diameter. Each view counts each unresolved pair once.
* **Count** shows which groups contain the most unresolved pairs. **Share** asks which groups have the largest fraction still unresolved. Its denominator is the product of the two numbers of possible tree shapes with the indicated properties, including resolved shapes. Changing the scale selects its peak. Each scale uses the logarithm of positive values, from light teal to dark in light mode and the reverse in dark mode. Blank cells have zero gaps. The axes omit values with no gaps at all.
* Choose a colored square to see an actual pair from that cell. Arrow keys move between populated squares. The address records the grouping, scale and selection. The orange vertex is one center of the tree. Tree numbers are zero-based [catalogue indices](../../../../certificates/erdos-743-parity/trees.hpp).
* The displayed example maximizes the product of its two trees' overall gap counts within the chosen cell, with ties broken by smaller catalogue indices. A frequent appearance can reflect the limitations of a particular search. The map says nothing about impossibility.

## Rebuild

Run the [union replay](../union.md) with the final output option, then run these commands here, using that output for `left.xz`.

~~~sh
python3 -IB generate.py left.xz --check
python3 -B test_browser.py
~~~

[The generator](generate.py) checks the translation of the original tree numbers to centroid ranks in both directions. It enumerates every shape to obtain the bin sizes, computing the three statistics recursively from the branches at a centroid. The longest path either lies within a single branch or passes through the root and uses its two deepest branches. The generator then looks up the remaining pairs and writes the three tables and centered drawings. With `--check` it compares the entire result byte for byte. Without that flag it regenerates the JavaScript data file.

The optional [browser test](test_browser.py) uses Playwright and Chromium. Set `CHROMIUM_PATH` to use a custom executable. It loads the page offline, checks keyboard and pointer selection and saved addresses at five widths, and reconstructs the displayed graphs from the SVG segments to check their sizes, connectivity, vertex separation and group attributes.
