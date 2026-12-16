# Four nonleaves at order 19

Take a path of three edges and hang leaves at its two ends. Write
`B(a,b)` for the result with `a` extra leaves at one end and `b` at
the other. In particular, `B(4,11)` has degrees 5, 2, 2, 12 along
its core.

## All seven positive splits

At order 19 each of the seven possible positive splits of the 15
leaves works with **any** smaller requests. We can interchange
the two ends. The table groups the cases by the smaller load.

| Leaves on the smaller end | Argument |
|---|---|
| 1 | [Strict removal](../../codex-tree-lab-20261216/packing/chain.md) |
| 2 and 7 | [One movable leaf](one_leaf.md) |
| 3 and 6 | [A second use for the two-vertex tree](bridge.md) |
| 4 and 5 | The proof below |

Read the arguments in the order 4 and 5, then 3 and 6, then 2 and 7.
They all use the same color notation. The last two proofs may
change one request before applying the order-18 theorem. The
stronger assertion below about a fixed decomposition applies to
the two stated loads.

The [edge checker](moves.py) is separate from the arithmetic tests.
On one example at order 18 it constructs 63 exact decompositions,
checks every tree and rejects a duplicated edge. These examples
illustrate the trades. The counting arguments are still needed to
establish their availability in general.

~~~sh
python3 -IB check.py
python3 -B bridge.py
python3 -B one_leaf.py
python3 -IB moves.py
~~~

## Lifting from any decomposition

**Claim.** Every decomposition of `K18` into trees of orders 2 through
18 can be changed into a decomposition of `K19` keeping their shapes
and adding either **B(4,11)** or **B(5,10)**. This is an existence
claim for each choice separately. The trees of orders 2 through 18
are unrestricted by the [lower-order certificate](../../../certificates/erdos-743-parity/README.md).

These are two cases beyond the [three-nonleaf lift](../three/README.md).
Their path weights, degrees minus one, are `(a,1,1,15-a)`.
Neither end starts a [strict chain](../../codex-tree-lab-20261216/packing/chain.md)
since both end weights exceed their neighbors. This note gives a
proof for review. It does not settle order 19.

Run `python3 -B check.py` in this directory. The [checker](check.py)
uses the standard library. It reproduces the subset-sum assertions,
the maxima and both equality cases below. The graph moves and the
arguments ruling out equality are proved here by hand.

## How to grow two large ends

Call the trees on the old 18 labels **colors**, with color `i` the
tree of order `i`. Let `rs` be the edge of color 2. Add label `x`
and start with all 18 edges at `x` in a new tree. After any change of
old colors, the new tree gets precisely the edges left over. Write
`c(uv)` for the original color of `uv`. Write `p(v)` for the number
of old colors containing `v`. The positive degrees at `v` add to 17,
and summing `p(v)` over all labels gives `2 + ... + 18 = 170`.

Fix `a = 4` or `5`. We want a path from `x` to some old label `v`
with two intermediate vertices and 15 other leaves divided between
`x` and `v`. Either end can carry the smaller load.

**A path with all leaves at one end.** Suppose the leftover edges
give `x-u-z-v` with all 15 leaves at `x`. Each edge from `v` to
these leaves has an old color. Transpose labels `x,v` in selected
colors to move their leaves from `x` to `v`. Keep the colors of
`vu` and `xz` together, both selected or both unselected. Selecting
them reverses the middle of the path to `x-z-u-v`. All other
edges either stay put or exchange with a leftover edge. In particular
the old edge `xv` is fixed. Each color still has its original shape.
Thus a subset of the grouped weights summing to `a` suffices, where
a color's weight is its number of the 15 edges at `v`.

Here are three ways to use this move.

1. **Two leaves in different colors.** Write `u -> z` when `u` is
   a leaf adjacent to `z` in a color of order at least 3. If
   `u -> z -> v`, the two colors `A = c(uz)` and `B = c(zv)` are
   distinct since `z` is internal in `A`. Replace `u` by `x` in
   `A` and `z` by `x` in `B`. This gives exactly the path above.
   To get its weights, subtract one from each of `B` and
   `C = c(uv)` in the original degree list at `v` and group `C`
   with `A` (degree zero if absent). If `B = C`, subtract twice.
   Since the degree of `v` in `B` is at least two, **every such
   path works when p(v) is at least 7**. The checker tries all
   134 partitions of 17 of length at least seven and all marked
   positions, with 38,925 tests for each goal.
2. **Color 2 first.** The same construction works for `u=r, z=s`
   if `s` is a leaf in `c(sv)`, and symmetrically for `u=s, z=r`.
   Here `A` is color 2 and is absent at `v`. Thus we can freely
   choose weights after subtracting one each for `rv,sv`.
3. **One color.** Suppose `u-z-v` is in a single color, with `u`
   a leaf and `z` of degree two. Simultaneously relabel `u` as `z`
   and `z` as `x` in that color. The new edges there are `xz,xv`.
   Again subtract one each for `zv,uv` at `v`, and group their
   two colors. This loses at most two positive entries, since only
   those two entries change. In particular **p(v) at least 9**
   suffices. Every partition of 15 of length at least seven has a
   subset summing to `a`, as checked in the script.

Call an old label a **support** if it has an incoming arrow in
rule 1. In a failed lift, a support cannot be a leaf adjacent to
any label with `p >= 7` in a color of order at least 3. Otherwise
we have two consecutive arrows. This is the restriction that makes
the final count work.

## Using the edge of color 2

Take any label `v` outside `{r,s}`. Mark `c(rv)` and `c(sv)` in
its list of degrees.

**Distinct marks.** If we can take degree sum `a+1` containing
exactly one marked color, transpose `x,v` in all chosen colors.
The new tree now has edge `xv` and `a+1` leaves at `v`, including
exactly one of `r,s`. Give `xv` to color 2 and take `rs` instead.
The result is the required path with the two loads.

For `p(v) >= 7`, the checker finds only five exceptional pairs
of degree list and marked degrees for each goal. They all have
`p(v) = 7`. It checks the positions separately even when two colors
have equal degree. For example, with goal 4 and list
`(2,2,2,2,2,2,5)`, marking two of the twos prevents a split.
In every exception with a marked degree at least two, subtracting
one from each mark admits sum `a`. So if either `r` or `s` is a
leaf in its marked color, rule 2 works. A leaf there forces degree
at least two at `v` in that color.

**One shared mark.** Let `K` contain `rv,sv`. If `r` is a leaf
there, simultaneously relabel `v` as `x` and `r` as `v` in `K`.
Give `rv` to color 2. Now the new tree has path `x-r-s-v`, with
`d_K(v)-2` leaves already at `v` and the rest at `x`. We may move
those leaves back by swapping `x,v` in `K` and color 2 together.
Indeed the two edges `xs,vr` then reverse the middle of the path.
All other colors can be swapped independently to put their leaves
at `v`. Thus the available weights are the degree list at `v`
with two subtracted from the shared mark. The checker verifies
success for every `p(v) >= 7`. The case of a leaf `s` is symmetric.

For example, decompose `K18` by making color `i` the star from
`i` to all smaller labels. Take `r=1, s=2, v=3, K=3`. The change
above gives `x-1-2-3`. Each of colors 4 through 18 now offers one
leaf, so swapping the first four or five of them gives the two claims.

**Both neighbors internal.** Call `v` *tied* if its two marks
coincide and both `r,s` are internal in that color. Distinct tied
labels use distinct colors, since two paths `r-v-s` in one tree
would give a cycle. If there are `t` ties, each of `r,s` uses at
least `2t` of its 16 edges outside color 2. Hence `t <= 8`.

When `t >= 7` a tie of degree two at `v` already solves the problem.
Use the shared-mark change above even though `r` is internal, and
also transpose `r,v` in every other color except 2. To check this,
the edges `vr,vs` in `K` become `xv,xs`. All other edges of
`K` at `r` move to `v`. On each pair `ry,vy` outside
`{r,s,v}` the old colors simply exchange places since `v` had
no further neighbor in `K`. Color 2 takes `rv`. This leaves
`x-r-s-v` with all 15 leaves at `x`. The weights at `v` are the
original degrees at `r` outside color 2, with the `K` entry reduced
by one. Color 2 joins `K` with weight zero. All `t` tied entries
remain positive. The length-seven subset-sum test finishes the lift.

## Counting a hypothetical failure

Call a label **high** if `p >= 7`. Among the 16 labels outside
`{r,s}`, use the following counts.

| Count | Labels |
| --- | --- |
| `t` | tied |
| `h` | high and tied |
| `b` | high and tied, with no incoming arrow |
| `w` | low and untied |
| `e = 16-t-w` | high and untied |

Every high untied label has `p = 7` and neither `r` nor `s`
is a leaf on its marked edges, by the two marked tests above.
The same leaf restriction holds at ties by definition. So at
either endpoint, among the 16 edges outside color 2, at most
`w` are leaf occurrences of that endpoint. Each other positive
color there uses at least two edges. Each tie also forces at least
one excess edge beyond its first in that color. Together these give

```
p(r), p(s) <= M = min(17-t, 9 + floor(w/2)).
```

For a high tied label `v`, put `D(v) = 16-p(v)`. Let `n` count
edges from `v` outside `{r,s}` on which `v` is internal in the
edge's color. In the tied color `K` there are `d_K(v)-2` such
edges. Every other positive color of degree `d` contributes at
most `2(d-1)`. Hence

```
D(v) = d_K(v)-2 + sum over other positive colors of (d-1)
2 D(v) >= n + d_K(v)-2 >= n + k,    k = 1 if t >= 7, else 0.
```

The last inequality uses the degree-two tie move. For the
`h-b` supports among the high tied labels, `n >= h-1+e` by
the two-arrow rule. For the other `b` labels, `n >= b-1` since
an edge between two labels with no incoming arrows has both
endpoints internal. Summing gives

```
loss = (h-b) floor((h+e+k)/2) + b floor((b+k)/2)
170 <= 2 M + 16 h - loss + 6(t-h) + 7e + 6w.
```

The checker loops over `0 <= b <= h <= t <= 8` and
`0 <= w <= 16-t`. For `t = 0,...,8` the successive maxima of
the right side are

```
130  139  146  154  159  165  168  168  170
```

Only two tuples `(t,h,b,w)` survive. Both require equality.
For each of their high tied labels the lower bound on `n+k`
is even. Thus every inequality in the estimate for `2 D(v)`
is tight. The tied degree is exactly three. Every other positive
color there has degree one or two, and the internal incidences
outside `{r,s}` are exactly those required by the count.
Also `r,s` each use all 16 available edges in eight tied colors
of degree two, so neither can occur in color 3.

* **(8,8,4,8).** Each of the four high tied supports is internal
  on its seven edges to the other high tied labels, with `p = 12`.
  Each of the four high tied labels without an incoming arrow is
  internal only on its three edges to the others of that kind,
  outside `{r,s}`, with `p = 14`. Fix one of the supports. Its
  four edges to the latter labels each have a leaf at the far end.
  At most one is in its tied color. A remaining one therefore
  belongs to a degree-two occurrence at the support. Its other
  neighbor in that color is high tied as well. Rule 3 applies
  with endpoint of occurrence count at least 12.
* **(8,8,8,0).** All eight high tied labels lack incoming arrows,
  have `p = 12` and are internal outside `{r,s}` only on edges
  to one another. Thus every other label outside `{r,s}` receives
  an arrow from each of them and is a support. All labels have
  `p >= 7`, so a support cannot be a leaf in color 3. Its two
  leaves must therefore be high tied. The three-vertex tree itself
  now gives rule 3, ending at either of those leaves.

Both equality cases yield a lift. This rules out failure for each
of the two goals.
