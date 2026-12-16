# What each check establishes

Open [Trees, twice](index.html) in a browser from a checkout. The index and each experiment work offline. Keep the directory layout for links between files. Markdown files are also readable on GitHub.

Use Python 3.9+ and Node 20+ without extra packages. For the packing proof use a C++17 compiler named `c++` as well. Run either suite from the repository root or use `all` for both.

~~~sh
python3 -IB experiments/codex-tree-lab-20261216/replay.py pages
python3 -IB experiments/codex-tree-lab-20261216/replay.py proof
~~~

Add `--list` to print individual commands, which run in this directory. The [runner](replay.py) stops at the first failing exit code. The proof needs about 2 GB of working memory. Allow tens of minutes. It compiles in temporary directories and streams the injections. The page checks run the mathematics and compare embedded data. They do not launch a browser.

## Packing claims

| Question | Scope | How to challenge it |
|---|---|---|
| Unrooted trees through 18 | **All** choices of one tree at each size. The finite proof uses the two halves of the complete graph. | [Main certificate](../../certificates/erdos-743-parity/README.md) and [proof format](../../certificates/erdos-743-parity/FORMAT.md). The proof suite runs all three stages. |
| Unrooted trees at 19 | All choices with a **star at 17**. This research extension uses the main certificate. | [Extra replay](packing/leaves19.md). Omit the direct records to see the seven gaps. |
| Move one leaf at order 17 | All choices through 19 with a **near-star at 17**. | [Short proof](packing/shift19.md) by a leaf swap. The last command in the proof suite verifies a second construction keeping the smaller odd trees fixed. |
| Twelve cases at order 19 | Every choice when the seventeen-tree has maximum degree at least **13**. | [Five local cases](packing/arms.md) and [seven more by computation](packing/branches19.md). The second command includes the star replay. It checks that both constructions use the same lower proof. |
| Rooted trees through 10 | All prescribed root orbits. No requirement to use a fixed split. | [C++ replay and example](packing/rooted_ten.md#replay-or-build-one-packing). |
| Rooted paths | A construction at every odd order and computation at even orders through 20. The [large even orders](packing/tails.md) have a separate proof draft with no explicit threshold. | [Odd construction and independent search](packing/path-offsets.md) and [even replay](packing/even.md). |
| Revealing stars one by one | Sharp lookahead when only the spanning tree can be a nonstar. | [Adversarial game](packing/anticipation.md#replay) through 9 alongside the general argument. |

For a quick test without compiling, run `python3 -IB packing/h18_audit.py` for the direct and conditional partitions or `python3 -IB packing/leaves19.py --controls-only` for the final relabellings and invalid inputs. Neither establishes coverage. The unrestricted question at 19 and the general [Erdős problem 743](https://www.erdosproblems.com/743) are beyond the proof here.

## Page checks

| Page | Replay | What it checks |
|---|---|---|
| [Trees, twice](index.html) | [index_check.js](index_check.js) | The 14 nonempty trees partition all 105 edges. Enumeration of 65,532 subsets checks the largest independent set on each. All experiment links resolve. |
| [Every edge once](packing/eighteen.html) | [eighteen_check.js](packing/eighteen_check.js) `--joint` | Embedded inputs, shape catalogues, route types and three continuations for each conditional pair. |
| [17 points](packing/seventeen.html) | [seventeen_check.js](packing/seventeen_check.js) | All four search routes and the embedded data. |
| [15 points](packing/fifteen.html) | [fifteen_check.js](packing/fifteen_check.js) | 7,744 sequences including every individual shape. |
| [A place for every mark](packing/paths.html) | [paths_check.js](packing/paths_check.js) | Every root profile up to reversal at odd orders 3 through 11, distance multisets through 21 and seeded placements through 41. |
| [Borrow a leaf](packing/swap.html) | [swap_check.js](packing/swap_check.js) | All donor selections on three examples at order 19, the arm trades, the 171 edges and the exported assignments. |
| [One shared leaf](packing/probes/leaf.html) | [leaf_check.js](packing/probes/leaf_check.js) | 177,321 choices of tip through order 16 and the examples in the editor. |
| [The missing count](packing/probes/pivot.html) | [pivot_check.js](packing/probes/pivot_check.js) | Comparison with exhaustive cuts and colorings, including invalid answers. |
| [A slower fall](witness/fall.html) | [stride.py](witness/stride.py) `--check-page` | All fourteen sets of samples and every rank in the claimed runs, with the two neighboring signs. |
| [The switching tree](mean/switches.html) | [switches_check.js](mean/switches_check.js) | Stored phases, switches and sampling. The [separate exact replay](mean/README.md) recomputes which trees win. |
| [The forbidden turn](edge/shape.html) | [shape_check.py](edge/shape_check.py) | 96 forests, 192 exact center sums and 1,900 quantile choices. |

For [Borrow a leaf](packing/swap.html), add `--source` to the Node command to regenerate all three starting examples from the order-18 solver. The [optional browser test](packing/swap_browser.py) needs Python Playwright and its Chromium browser. It exercises controls and the CSV export offline at four widths. Run it with Python assertions enabled.

For extended browser-code runs use `node packing/seventeen_check.js --every` and `node packing/eighteen_check.js --joint --every --no-hints`. Budget hours. Each individual shape occurs at least once. The number of simultaneous choices is much larger. Coverage of those choices comes from the **proof** suite.

The landing example uses the [15-point solver](packing/fifteen.html) with zero-based shape numbers `0 0 1 1 3 6 14 29 65 145 340 804 1952 6910` at orders 2 through 15, relabelled so the full binary tree is in breadth-first order. In the picking game, choose the current vertex and exclude its children, or skip it and leave its children free. Take the larger of the two answers recursively.

## Where computation stops

The [field notes](README.md) link to additional arguments, failed approaches and local tests. In particular the [integer check of the long run](witness/stride.md) is finite. The [asymptotic claims](edge/ordered.md) also need mathematical review. A numerical example or a pass of the page suite cannot establish an asymptotic bound. The research here makes no priority claim.
