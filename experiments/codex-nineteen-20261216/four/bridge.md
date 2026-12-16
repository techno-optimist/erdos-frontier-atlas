# A second use for the two-vertex tree

This extends the [distance-three argument](README.md) to two more
spanning requests, **B(3,12)** and **B(6,9)**. In each case every
sequence of smaller requests packs with that tree on 19 labels.
The proof uses the [order-18 result](../../../certificates/erdos-743-parity/README.md)
and, in one case, changes a request before invoking it. We do not
claim a lift from every fixed decomposition for these two goals.

Use the notation and the graph moves in [the first proof](README.md).
Here `a` is 3 or 6. We still have the elementary fact that a partition
of 15 of length at least seven admits sum `a`. Run
`python3 -B bridge.py` for that test and every finite calculation
below. The [script](bridge.py) imports [check.py](check.py). The
graph constructions, the interpretation of counts and the elimination
of equality cases remain human arguments.

## A preliminary fusion

If an old request of order `j` has a vertex of degree `d = 5`
for goal 3, or `d = 11` for goal 6, we can finish immediately.
The new tree has an end of degree `18-d`. Delete that end, leaving
one branch of order `d+1` rooted at its former neighbor, plus
`17-d` isolated leaves. Delete the degree-`d` vertex from the
old request, leaving `d` components rooted at its former neighbors.
Identify their roots bijectively with the `d` nonroot vertices of
the branch. The result is a tree of order `j` since the components
attach separately to a tree and contribute `j-1-d` extra vertices.

Use that replacement in a decomposition of `K18`. Split its edges
back into the branch and the components. Restore both deleted
vertices at the new label `x`. Its spokes go to the component
roots for the old request, and to the branch root and the `17-d`
labels outside the branch for the new tree. They partition the 18
spokes. From now on, exclude this degree and use an arbitrary
order-18 decomposition of the original requests.

## Cutting the path a second way

Suppose we have two arrows `u -> z -> y` outside the terminals
`{r,s}`. Set `A = c(uz), B = c(zy), C = c(uy)`.
The first construction in the [earlier proof](README.md)
gives `x-u-z-y` and 15 leaves at `x`. One option is to group
`A,C` and move leaves as before.

Here is a second option when `c(yr),c(ys)` are distinct. Transpose
`x,y` in any selection of colors containing exactly one of those
marks. Leave color 2 untouched for now. We can choose `A,C`
independently because we will give the middle edge `uz` to color 2
and put `rs` into the spanning tree instead. The two old terminal
labels now attach to opposite ends and form the new middle.

To verify the load, let `P` be the selected degree sum at `y`
in the original decomposition. Write `[A]` for 1 if selected and
0 otherwise, and similarly for the other colors. Excluding `u,z`,
the leaves on `y` number `P - [B] - [C]` before restoring `rs`.
Label `u` contributes `[C]`, label `z` contributes `1-[A]`,
and restoring `rs` turns exactly one of those original leaves at
`y` into a path vertex. Thus the final load at `y` is

```
P - [A] - [B].
```

There is no edge collision. The old spokes at `x,y` to each
other label have one old owner and one leftover edge apiece, and
`xy` stays fixed. Only after replacing the middle edge do we need
the leftover edges to form a tree. In checking this option we
leave `A` unselected if absent at `y`.

## Counts and degree tests

Use the same notion of tied labels as in the first proof. Here
the threshold for membership in `H` is **nine**. Let `t` count
all ties, `H` be the tied labels with `p >= 9`, `h = |H|`,
and `b` count the labels in `H` which are not supports. The
other `t-h` ties have `p <= 8`. We continue to call a label a
support if it has an incoming leaf arrow of order at least three.

Two consecutive arrows ending in `H` always work. Subtracting
two entries and grouping as in rule 1 loses at most two positive
colors. Indeed if the decremented entries differ, the `B`
entry stays positive because its degree was at least two. If
they coincide, only the combined entry and possibly the one
grouped with it are affected. Rule 3 for a single pendant path
ending in `H` also works. Therefore a support in `H` is internal
on its `h-1` edges to the rest of `H`. A nonsupport in `H`
is internal on its `b-1` edges to the other nonsupports there.
As in the first proof, for `v` in `H`, with `n(v)` its number
of internal incidences outside `{r,s}`,

```
D(v) = 16 - p(v)
2 D(v) >= n(v) + k,
```

where `k=1` if ties of degree two at their middle label have
been excluded, and `k=0` otherwise. We may always take `k=1`
for `t >= 7` by the degree-two tie move.

The function `marks` tries the original split and shared-mark
tests for every partition of 17 of length at least seven after the
fusion exclusion. It prints all failures, retaining distinct colors
of equal degree. The needed consequences are as follows.

* For goal 3, every untied label has `p <= 7`. At length seven
  both marks must be distinct.
* For goal 6 the only untied exception above length seven has
  degrees `(1,1,1,1,1,1,1,10)` and both marked degrees one.
  The only shared-mark failure at length seven has shared degree two.
* For either goal, at an untied length-seven label with two
  distinct marked degrees both at least two (possibly equal in
  value), the rule with color 2 first works if either terminal
  is a leaf on its marked edge.

### Removing the extra exceptions for goal 6

Skip this subsection for goal 3. If `s` supports a leaf `u`,
use `u -> s -> r` with color 2 second. On the degree list at
`r` outside color 2, subtract one for `c(ur)` and group that
entry with `c(us)` if present. These colors differ since
`u` is a leaf adjacent to `s`. The list sums to 16 before
the subtraction, with at least `t` entries at least two.
The function `six_preliminary` checks that a failed test forces
`p(r) <= 8` and `t <= 5`, with `p(r) <= 6` if `t = 5`.
The same calculation shows that the degree-two tie move works
for `t >= 5`, by just decrementing the corresponding tied
entry. Thus here we can use `k = 1` already at five ties.

Let `f` count the terminals which are supports. Each reduces
the opposite terminal's bound from `17-t` to the one just
computed. An untied length-eight label requires both terminals
to be supports. There are at most eight such labels. Each uses a
degree ten in an old tree of order at least 11, and two degrees
ten in one tree would require at least 20 vertices by the degree sum.
Consequently, with `S` the upper bound just found on
`p(r)+p(s)`, the occurrence sum is at most

```
S + 16h - (h-b) floor((h+k)/2) - b floor((b+k)/2)
  + 8(t-h) + 7(16-t) + 8[f=2].
```

Maximizing over `0 <= b <= h <= t` gives

| t | f=0 | f=1 | f=2 |
|---:|---:|---:|---:|
| 0 | 146 | 137 | 136 |
| 1 | 153 | 145 | 145 |
| 2 | 159 | 152 | 153 |
| 3 | 165 | 159 | 161 |
| 4 | 169 | 164 | 167 |
| 5 | 170 | 164 | 166 |
| 6 | 174 | — | — |
| 7 | 175 | — | — |
| 8 | 178 | — | — |

Hence `t >= 5` and neither terminal supports a leaf. This
excludes all distinct marked pairs containing a one. If an
untied length-seven label `y` has shared degree two, say
`r` is a leaf there. Use rule 3 on `r-y-s`. It reduces the
shared degree at `s` by one and groups with color 2 of remaining
weight zero. All `t` tied colors retain degree at least two.
The resulting partition of 15 with at least five entries of
size at least two admits sum 6, again by the script.

### The bound for both goals

Among untied labels, let `w` count those with `p <= 6` and
`m = 16-t-w` the remaining labels. Each of the latter now has
`p = 7` and distinct marks. We have

```
p(r), p(s) <= min(17-t, 9 + floor(w/2)).
```

For goal 6, at most the `w` low untied labels can see a terminal
leaf, as already proved. For goal 3, suppose for example that
`p(r) > 9 + floor(w/2)`. The endpoint count in the first proof
then forces a terminal leaf `r` at a length-seven label `y`.
Its marked degree at `y` is at least two. The other marked
degree must be one by the test with color 2 first. Thus
`y -> s -> r` with color 2 second works since `p(r) >= 10`.
Deleting color 2, decrementing one entry and grouping two
entries still leaves at least seven positive weights summing to 15.

Define `S = p(r)+p(s)` now as the actual sum and put
`E = 2(17-t)-S`. For a color with terminal degrees `d_r,d_s`
(zero if absent), the excess beyond one at each positive terminal
contributes to `E` after deducting the two mandatory units of
excess in each tied color. Thus **a fixed color marks at most
2+E untied labels**. In a tied color the two edges to the tied
label are already used. In any other color there are at most
two first incidences and at most `E` additional ones.

Now fix a support `z` in `H` and one witness `u -> z` in
color `A`. Label `u` cannot be a terminal by the tie at `z`.
Whenever `z` is a leaf at a length-seven untied label `y`,
we have `u -> z -> y` outside the terminals. The test `dual`
tries both path choices described above on every surviving degree
list for `y`. In every failure **A is one of the two marks at y**.
For audit, the possible triples of degrees at `y` in the order
`(A,B,C)` are `(1,6,2), (1,6,6), (3,3,3)` for goal 3, and
`(2,2,9)` for goal 6. Thus at least
`q = max(0,m-2-E)` of the `m` edges from `z` to such labels
are internal at `z`.

This raises the lower bound on `n(z)` for supports to `h-1+q`.
Using `k = 1` for `t >= 7` and zero otherwise gives

```
170 <= S + 16h - (h-b) floor((h+q+k)/2) - b floor((b+k)/2)
         + 8(t-h) + 7m + 6w.
```

The function `main_bound` loops over the displayed count ranges
and `0 <= E <= 2(16-2t)` using the cap on `S`. Its maxima
for `t = 0,...,8` are

```
130  139  147  154  160  165  169  169  172
```

Only `t=h=8` and `S=18` survive, so `E=0`. Both terminals
have exactly eight tied colors of degree two besides color 2.

## Why the apparent slack disappears

If `m=8`, color 3 alone gives a lift. The terminals cannot
occur in it and any leaf belonging to `H` works by rule 3.
At a length-seven untied label a marked degree one is impossible.
It would give a leaf adjacent to a degree-two terminal whose
other neighbor in that color lies in `H`, again rule 3.
For the remaining profiles `marks` tests rule 3 on either leaf
of color 3, subtracting one in that color and one for the edge
between the leaves and then grouping the two.

Otherwise the script prints the surviving triples `(b,m,total)`.
First consider `total = 170`. In every such case `q` is even.
At each support in `H`, the bound
`2D >= n+1 >= 8+q` is tight. Thus it has degree three in its
tied color, degree at most two elsewhere, and exactly `q`
internal incidences outside `H` and the terminals. Among its
`b` edges to nonsupports in `H`, at most `1+q` can have a
leaf at the far end. Indeed the tied color can hold only one,
and in any other color such a leaf requires a second neighbor
outside `H` to avoid rule 3. The terminal edges are already used.
Hence at least `(8-b) max(0,b-1-q)` of these edges are internal
at the nonsupport end. The nonsupports have room for at most
`b (b mod 2)` such extra incidences, from
`D = ceil(b/2)` and their `b-1` mandatory incidences apiece.
The script checks that the demand exceeds the space in each case.

The only larger totals have `b=4, q=0` and are at most 172.
Of the four supports in `H`, let `j` attain the minimum
`D=4`. They require at least `3j` extra internal incidences
at the nonsupport ends by the preceding argument. Each unit of
extra loss there allows at most two such incidences. The other
`4-j` supports each pay an extra unit themselves. In total this
costs at least `4-j + ceil(3j/2) >= 4`, exceeding the slack of
at most two. Thus both new spanning requests pack.
