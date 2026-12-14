# How symmetric could a Johnson coloring be?

Research notes on [Erdős #835](https://www.erdosproblems.com/835),
14 December 2026. For the first case considered here, $k=16$, the
question is whether the 16-subsets of 32 letters can be colored with
17 colors so that changing just one letter always changes the color.
Every color would give a Steiner system $S(15,16,32)$. We neither
construct nor rule out a coloring.

* [The matching argument](johnson.md) counts transversals of every
  perfect matching. At $k=16$ it excludes involutions even when a
  permutation of the letters may relabel all the colors. The only
  remaining group orders are $1,3,5,7,15,17,21$.
* [The odd-prime argument](odd.md) describes the choices on fixed
  blocks for elements of orders 3 and 5. There are just two
  possibilities up to relabeling for order 3 and one for order 5.
* [The cyclic example](cyclic.md) concerns the only remaining
  color-transitive case. Three compatible large sets of triple
  systems on 19 letters fail to extend together to 20 letters.
  The obstruction survives arbitrary relabelings of all three sets.
  The computation excludes this example only.
* [Common extensions](pairs.md) gives restrictions that would hold
  even in one Steiner system without any symmetry. For instance,
  any two disjoint pairs have exactly 157,320 common extensions by
  fourteen further letters.

## Replay

Run `python3 -IB thirds.py` for the classification, then
`python3 -IB partial.py` for the cyclic example. These require
Python 3.9 or later. The second also needs a C++17 compiler such as
Clang or GCC. It uses a temporary executable and checks two small
control instances before the complete 94,947,906-node search.
A second local implementation reconstructed the starters from
the uncovered pairs of the triple lists, used an undo stack for
the search and obtained the same count. Both searches used the
same minimum-column rule. Only the main implementation is included.

These are proposed mathematical results. The finite checks do not
validate the theoretical reductions and there is no claim of priority.
