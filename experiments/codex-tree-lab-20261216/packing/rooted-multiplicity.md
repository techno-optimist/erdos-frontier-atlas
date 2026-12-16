# How many places can one attach a path?

Start with a tree on $N$ vertices. Remove a path hanging from a single
vertex and keep that attachment vertex. How many positions can play
its role in the smaller tree? More precisely, how many vertices are
in its orbit under graph automorphisms? Call the best answer $H_d$
if the path has $d$ edges, with $H_0$ the largest orbit without pruning.

There are two reasons to ask.

* In a packing, one can sometimes choose an image of the attachment
  vertex **after** seeing the other trees placed. More equivalent
  vertices give more chances to avoid collisions. Start with
  [the two-edge example](rooted-spokes.md).
* On a random tree, large orbits expose unlikely repetitions of
  identical branches. Their size depends strongly on how a tree
  is sampled. Start with [the branching factor four](rooted-orbits.md).

## Main comparisons

Use natural logarithms. Put $C=(4+\log 24)/3$ and
$\rho\approx0.33832$, the radius for unlabeled rooted trees.
The lengths here are fixed as $N$ grows.

| Tree model | Typical maximum | What survives at finer scales |
|---|---|---|
| Uniform labeled | $H_d\sim(\log N)/C$ in probability | No deterministic centering gives tight errors. The $H_d$ at different lengths become independent in total variation. |
| Uniform unlabeled | $H_d=\log_{1/\rho} N+O_p(1)$ | An arithmetic correction comes from automorphism cycles. Different lengths keep a shared random contribution. |
| Uniform plane | Maximum ordered multiplicity $\log_3 N+O_p(1)$ | It equals the largest number of leaf siblings and both graph-orbit maxima with high probability. |

The plane-tree line concerns the **unpruned** statistics in the
[ordered comparison](rooted-plane.md). On Poisson(1) trees conditioned
on size, the three unpruned maxima have the same first-order growth
as in the labeled line. Yet the ordered multiplicity and the largest
root-preserving orbit differ by order at least $\sqrt{\log N}$
[with probability above 2.3% on a subsequence](rooted-contrast.md).

## Routes through the proofs

1. [Star reduction](rooted-spokes.md) gives the deterministic construction
   and the exact criterion using set sizes and within-block disjointness.
   Its first-order probabilistic consequence uses
   [the orbit theorem](rooted-orbits.md). Passing the criterion guarantees
   an extension from **any** packing of the smaller list. Failure
   does not imply nonexistence of a packing.
2. [Labeled fluctuations](rooted-scales.md) refines the orbit theorem
   using factorizations of orbit sizes.
   [Distribution formulas](rooted-law.md) gives the unpruned laws,
   including the unlabeled cycle identity.
   [The ordering comparison](rooted-contrast.md) combines those two
   arguments to quantify when forgetting order matters.
3. [Pruning laws](rooted-deletions.md) uses the unpruned formulas
   and the factorization estimates to identify the effect of a deletion.
   [The star window](rooted-window.md) uses those laws to give a
   bounded-width transition for independent uniform unlabeled rows.
4. [Joint pruning](rooted-joint.md) uses the same estimates to
   compare several lengths on one tree. Together with the window
   estimates it gives a [probability formula](rooted-adaptive.md)
   for choosing blocks after seeing all the trees.
5. [Uniform plane trees](rooted-plane.md) has a separate proof by
   counting sibling leaves and bounding more complicated repetitions.

## Replays

Each note gives its own replay command and scope. To run the
complete set, keep [rooted.py](rooted.py) and the accompanying
scripts in this directory. Python 3.9 or later suffices.

```sh
for topic in spokes orbits scales plane law cycles contrast deletions window joint adaptive
do
  python3 -IB "rooted_$topic.py" || exit 1
done
```

These are small exact checks on definitions, enumerations,
deterministic reductions and numerical inequalities. The limiting
statements use the analytic and probabilistic arguments linked above.
