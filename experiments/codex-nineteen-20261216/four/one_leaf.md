# One movable leaf finishes the distance-three family

**Claim for review.** The spanning requests **B(2,13)** and
**B(7,8)** each pack in `K19` with arbitrary smaller requests.
Combined with [goals 4 and 5](README.md), [goals 3 and 6](bridge.md)
and the [strict case](../../codex-tree-lab-20261216/packing/chain.md)
`B(1,14)`, this covers every pair of positive end loads totalling
15. The two middle vertices have degree two throughout this family.

This note uses the notation and moves of the [first proof](README.md).
For goal `a = 2` or `7`, first apply the
[fusion construction](bridge.md) if any old degree is `a+2` or
`17-a`, using the appropriate end. Thus we may exclude degrees
4 and 15 for goal 2, or 9 and 10 for goal 7. Use a decomposition
from the [order-18 result](../../../certificates/erdos-743-parity/README.md).

Run `python3 -B one_leaf.py` in this directory. The
[arithmetic checker](one_leaf.py) uses [check.py](check.py) and the
Python standard library. It enumerates integer partitions with
marked positions, then bounded integer counts. The graph moves,
counting inequalities and elimination of equality are hand arguments.

## Using a single incoming arrow

Let `y` be outside the terminals `r,s` of color 2. Suppose the
marks `c(yr),c(ys)` differ and `u -> y` in color `A`, with
`u` outside the terminals. Relabel `u` as the new label `x`
in that color. The leftover edges now include the path `x-u-y`
and all remaining spokes at `x`.

Transpose `x,y` in any selection containing exactly one mark.
The transferable weights at `y` are its original degrees with
one subtracted in `A`, since `xy` stays in that color.
Both `xu` and `yu` are leftover throughout. Insert `rs` in
the new tree, taking **either** `xu` **or** `yu` for color 2.
The terminals form the new middle. Label `u` can hang from
either end. If the selected weight was `L`, the load at `y`
can therefore be `L-1` or `L`.

For example, with original degrees `(2,2,2,2,2,2,2,3)` and two
twos marked, there is no original sum 3 containing exactly one
mark. An incoming arrow from a nonterminal permits choosing a
single unchanged marked two, since at most one was reduced.
Leaving `u` at `y` gives load 2.

The function `profiles` tries the original split, the shared-mark
test where needed, and this new choice, separately for all positions
even at equal degrees. For a failed split it prints the degree list,
the two marked degrees, and the remaining possible degrees of
colors supporting a nonterminal leaf. Each such degree is paired
with a flag recording whether that color is marked.

## Two useful counts

As before, `t <= 8` counts tied labels outside `{r,s}`. Let `H`
be the high tied labels, `h = |H|`, `b` the number in `H` with
no incoming arrow, and `s_H = h-b` the number of supports there.
High means `p >= 7` for goal 2 and `p >= 9` for goal 7.
For each goal, `profiles` checks two facts after the degree exclusions.

* Two consecutive arrows always work when the last vertex is high.
  The second color has degree at least two there.
* A single-color path `u-z-v` with `u` a leaf and `z` of degree
  two works when `p(v) >= 8` for goal 2 or `p(v) >= 9` for goal 7.
  Here even degree one at `v` in that color is allowed.

In a failed lift, each support in `H` must therefore be internal
on its `h-1` edges to other labels of `H`. On edges between
nonsupports both ends are internal. For `v` in `H` write
`D(v) = 16-p(v)`. For any count `N` of specified internal
incidences there outside `{r,s}`, the first proof gives

```
2D(v) >= N + k
```

with `k = 1` when a degree-two middle in a tied color is ruled out,
and `k = 0` otherwise.

We will also use the following refinement at a support `v` in
`H`. Let `N` count all its edges to a specified set of other
labels, each internal at `v`, with every possible endpoint in
that set meeting the single-color path threshold above. Suppose
`j` of those edges have a leaf at the far end. Then

```
j <= 3(2D(v)-N) - 2k.                                      (1)
```

To see this, separate the slack `2D(v)-N` by color. In the
tied color of degree `d` at `v` the contribution is at least
`d-2 >= k`, covering at most `d-2` counted leaves. In any
other positive color of degree `d >= 3` the contribution is at
least `d-2`, covering at most `d <= 3(d-2)` leaves. For degree
two with a counted leaf, the other neighbor cannot also be in
the specified set, by the single-color path move. This leaves
at least one unit of slack. Degree one contributes nothing.
The tied color needs only factor one, hence the saving `2k`.

## Goal 2

Here take `k=1` when at least one terminal has `p >= 8`.
The degree-two tie move would retain at least seven positive
weights summing to 15 at that terminal, which suffices for goal 2.
Otherwise take `k=0`. In particular `t >= 7` forces `k=1`.

Outside the terminals let `e` count high untied labels, `u`
count the nonsupports among these, and `w = 16-t-e` count
low untied labels. The subset tests give the following restrictions.

* Every high untied label has distinct marks and `p <= 9`.
  Neither terminal can be a leaf on its marked edge. If a
  terminal is a leaf the degree at the other end of that edge
  must be at least two, and the test with color 2 first works.
  Hence each terminal has
  `p <= M = min(17-t, 9+floor(w/2))`, further capped at 7
  when `k=0`.
* A high untied **support** of length eight or nine has both
  marked degrees at least two. Its incoming arrow must come from
  a nonterminal, so the one-leaf test applies. The remaining
  profiles at length eight have at least five ones, and those
  at length nine have seven ones. If there are exactly five
  ones at length eight, the only possibility is
  `(1,1,1,1,1,2,5,5)` with both fives marked.

Those ones require distinct low neighbors outside the terminals.
Indeed a support cannot send an arrow to a high label, and both
marks have degree at least two. With `W=w+t-h` low labels
available, each high untied support therefore has
`p <= C = 7 + [W>=5] + [W>=7]`.

Each support in `H` has at least `h-1+e` internal incidences
outside the terminals. The corresponding number for a nonsupport
in `H` is at least `b-1+u`. The sum of occurrences now gives

```
loss = (h-b) floor((h+e+k)/2) + b floor((b+u+k)/2)
170 <= 2M + 16h - loss + 6(t-h+w) + 9u + C(e-u).
```

The function `bound_two` maximizes over `0 <= b <= h <= t`,
`0 <= w <= 16-t`, `0 <= u <= e` and both allowed values of
`k`. Its maxima for `t=0,...,8` are

```
162  161  160  162  167  169  170  170  170
```

Every survivor requires equality, `h=t`, `k=1` and `u=0`.

| t | b | w | e | C |
|---:|---:|---:|---:|---:|
| 6 | 6 | 5 | 5 | 8 |
| 7 | 6 | 5 | 4 | 8 |
| 8 | 4 | 6 | 2 | 8 |
| 8 | 4 | 8 | 0 | 9 |
| 8 | 6 | 5 | 3 | 8 |
| 8 | 6 | 6 | 2 | 8 |
| 8 | 8 | 0 | 8 | 7 |

**First two rows.** The `e` high untied labels are supports
of length eight with only five low neighbors available. Each
therefore has just three internal colors, two marked fives and
one unmarked two. Both terminals attain `p=17-t`, so all their
colors outside color 2 and the tied colors are leaf occurrences.
Thus every marked color at those `e` labels is tied.

Each edge between the `e` labels is internal at both ends by
the two-arrow rule. In any color the forest on these labels
has at most one marked vertex per component. Indeed two such
vertices have a path through their common terminal or through
the tied path joining the two terminals, disjoint internally
from that component. A path inside the component would create
a cycle. Hence in each component containing edges, their count
is at most the number of unmarked internal occurrences in that
component. Across all colors this gives at most `e` edges,
contradicting `e(e-1)/2 > e`.

**Next four rows.** A nonsupport in `H` has `D=b/2`, so all
its internal incidences outside the terminals go to the other
`b-1` nonsupports in `H`. Fix a support in `H`. Apply (1)
to its `N=7+e` edges to the other high labels outside the
terminals. All those labels have `p >= 8` by equality and
the table. We have `j >= b` and `2D-N <= 2`, with
`2D-N = 1` for even `e`. Thus `j <= 1` when `e` is even,
and `j <= 4` for the row with `e=3, b=6`. Both contradict
`j >= b`.

**Last row.** All labels are high. A support cannot be a leaf
in color 3. The terminals each use all 16 edges outside color
2 in eight tied colors, so neither occurs in color 3. All high
untied labels are supports. The two leaves of color 3 must then
belong to `H`, where equality gives `p=12`. The tree of
order three supplies the single-color path.

## Goal 7

Write `S=p(r)+p(s)`. If a terminal supports a leaf, use color 2
second as in the [bridge proof](bridge.md). On the opposite
terminal's degree list outside color 2, decrement one entry and
join it to a different entry or to an absent color. These lists
sum to 16 and have at least `t` entries of size at least two.
The function `endpoints` checks that failure requires at most nine
occurrences at that opposite terminal including color 2, and
`t <= 6`. For `t=6` it requires at most seven occurrences.
Hence terminal support is possible only when

```
(t <= 5 and S <= 26-t) or (t = 6 and S <= 18).
```

The same function checks the degree-two tie move, which just
decrements the tied entry. We can use `k=1` when `t>=6` or
`S>=19`, as in the latter case some terminal occurs at least
ten times. Otherwise use `k=0`.

Among untied labels let `w` count lengths at most six, `m`
length seven and `u` lengths at least eight. The marked tests
give two useful constraints.

1. The only possible profile at length at least eight is
   `(1,1,1,1,1,2,2,8)` with both twos marked in distinct colors.
   The test with color 2 first forbids a terminal leaf there.
   The one-leaf move forbids any other incoming arrow. Thus
   each such label has length eight and is a nonsupport. Every
   edge from it to `H` is internal at the end in `H`.
2. Whenever terminal support has been excluded, both marked
   degrees at a length-seven label are at least two. At most
   `16-2t` such labels can have a shared mark, since the tied
   colors already use at least `2t` edges at each terminal and
   a second path between them in a tied color is impossible.
   In the distinct case the one-leaf test leaves at most two
   possible neighbors in `H` that can be leaves at that
   label. In fact the only possible colors accepting such leaves
   are one marked degree three (using one edge on a terminal)
   or one unmarked degree two, in separate profiles.

Set `e=max(0,m-(16-2t))` when terminal support is excluded,
and `e=0` otherwise. The second constraint forces at least
`e max(0,h-2)` extra internal incidences on the `H` side.

Let `J` count edges inside `H` having a leaf end. They all run
from a support to a nonsupport and the leaf is at the nonsupport,
so `0 <= J <= b s_H`. Write `D_s,D_b` for the sums of `D(v)`
over those two classes in `H`. Count internal incidences on
edges within `H` and on edges to the `u` nonsupports of length
eight. For supports we also use (1) on just the edges inside
`H`, summing with `N=h-1` at each support. The resulting
inequalities are

```
D_s >= s_H floor((h+u+k)/2)
6 D_s >= s_H (3(h-1)+2k) + J

D_b >= b floor((b+u+k)/2)
2 D_b >= b(h+u-1+k) - J

2 (D_s + D_b) >= h(h+u-1+k) - J + e max(0,h-2).
```

Finally we require

```
170 <= S + 16h - D_s - D_b + 8(t-h+u) + 7m + 6w.
```

The function `bound_seven` rounds the loss bounds up to integers.
It tries `0 <= b <= h <= t <= 8`, `2(t+1) <= S <= 2(17-t)`,
all nonnegative splits `w+m+u=16-t`, and the stated range of
`J`. The maxima for `t=0,...,8` are

```
162  160  158  162  164  167  169  168  168
```

All are below 170. This finishes the last goal.
