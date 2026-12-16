# Trees, twice

16 December 2026 · AI-assisted research notebook for independent review

[Open the interactive index](index.html) · [Run the checks](CHECKS.md)

Open `index.html` in a local checkout, or download an individual experiment and open the HTML file offline. The index starts with one 15-point example. Switch from **Pack edges** to **Pick vertices** to try both questions on the same tree.

A tree has one fewer edge than it has vertices. That small fact leads in two directions.

* **Put the edges back together.** Choose one tree on each of 1 through 18 vertices. There are exactly 153 edges to draw between 18 points. Can we arrange the labels so that each pair of points gets one edge? Try the [seven-vertex obstruction](packing/obstruction.md) to see why the order of the choices matters.
* **Keep vertices apart.** Choose some vertices of a tree so that no two are neighbors. Count those choices separately for each size. Even if the counts rise to one peak and fall away, the rate of decline can still speed up and slow down. How long can a run of the wrong curvature last?

## Try your own packing

[Every edge once](packing/eighteen.html) lets you choose any of the 123,867 trees of order 18, and any one at each smaller size. Download the file, open it offline in a recent browser and give the search tables a few seconds to load. The page checks each tree and all 153 edges. Save the packing as CSV or the diagram as SVG.

In the opening example, switch the 14-vertex tree to shape 2. The other shapes stay the same. How many edges move to a different tree? Watch the largest tree as the solver switches from placement 84 to placement 2. **Deep search** shows an example where the 16-vertex tree goes first.

The [order-18 page check](packing/eighteen_check.js) compares all twelve embedded proof inputs byte for byte, checks all the shape catalogues by a separate encoding and tests every route type. From here run `node packing/eighteen_check.js --joint` to include three continuations for every conditional pair. Add `--every` to cover each individual tree shape at least once. That longer test can take hours. The [data helper](packing/eighteen_data.py) refreshes the page from the inputs with `--write`. See [the optional lookup hints](packing/hints18.md) and [the browser check of every rectangle](packing/rows18.md). The page tests are separate from [the proof for all choices](packing/complete.md).

### Smaller editions

[The 17-point edition](packing/seventeen.html) runs offline. Download the HTML file and open it in a recent browser. Choose any of the 48,629 trees on seventeen vertices, then change any smaller tree. The diagram and the edge map show which tree uses each pair. Save all 136 edges as CSV or the picture as SVG.

Try **Hard case**, select the thirteen-vertex tree and switch from shape 13 to shape 156. The two largest odd shapes stay the same. For shape 13 the search needs the fifth stored placement of that pair. For shape 156 the first one works. The page shows which route through the proof found your packing.

The [page check](packing/seventeen_check.js) compares all five embedded data files byte for byte against the certificate, exercises each route and checks the shapes independently. Run `node packing/seventeen_check.js` from this directory with Node 18 or later. Add `--every` for a longer test covering every shape at each size at least once. This tests individual packings. The certificate below establishes simultaneous coverage of all choices. The page stores the five text files in order, separated by zero bytes, compressed with gzip and encoded in base64. [A small helper](packing/page_data.py) checks those files and can refresh the data block with `--write`.

The [smaller order-15 edition](packing/fifteen.html) needs only the original host list. All three pages number the shapes starting at 1, in the order obtained by adding one leaf and keeping the first occurrence of each isomorphism class. The research programs count from 0. [The order-15 test](packing/fifteen_check.js) runs under Node without packages and checks 7,744 sequences, including each individual shape. The full coverage argument is separate.

## What if every tree has a root?

Mark a vertex of each tree. Can we pack them so those marks all land on **different** points? The [rooted question](packing/rooted.md) is equivalent to specifying one leaf in each tree of the next larger problem and putting all those leaves on a **single** point.

The ordinary odd/even split fails on five points. In fact [every fixed split](packing/rooted-fixed.md) that gives both parts substantial work must fail. A [centered path](packing/rooted-distance.md) forces exactly $q-1$ exchanges between the halves on $2q+1$ or $2q+2$ points. A [small menu of splits](packing/rooted_menu.md) meets this worst-case bound for **all** rooted requests through order nine, including all 2,273,356,800 choices at nine. It also builds individual examples. [Through ten](packing/rooted_ten.md) a mixture of splits, star extensions and direct packings covers 1,634,543,539,200 requests at order ten. The program accepts a custom list of rooted trees.

[A place for every mark](packing/paths.html) lets you move roots on paths or prescribe the distance between two marks on each cycle. Try any odd order from 3 to 41. Keep the point labels fixed to see how the cycles cross. Download the diagram as SVG or every placement as CSV. [The browser code replay](packing/paths_check.js) uses Node 20 or later.

**Paths at odd order.** [The distance construction](packing/path-offsets.md) allows arbitrary roots at every odd order. It actually starts with any list of distances, one for each Hamilton cycle. The cycles partition the edges and all marked endpoints are disjoint. [The lifting argument](packing/rooted-lifts.md) uses a system of binary equations to separate the marks. The [prime case](packing/walecki.md) has extra freedom to forbid rotations. At even final orders we can [choose all the roots of one parity independently](packing/rooted-even.md) if the other paths are marked the same small distance from an end. A [construction with two added edges](packing/anchors.md) covers center roots at all orders and gives a way to extend arbitrary roots on the shorter paths. A [separate finite replay](packing/even.md) covers every even order through 20, including all 13,168,189,440,000 profiles at order 20 up to path reversal.

At even order $2m$ pair up paths whose sizes add to $2m+1$, setting aside the singleton and the spanning path. The [mixed construction](packing/rooted-pairs.md) lets you **choose separately in each pair** which path is marked at an endpoint, leaving the other mark arbitrary, when the spanning path is also marked at an end. With the spanning mark unrestricted the [fraction missed by the endpoint test](packing/rooted-pair-rate.md) depends on the smallest prime divisor of $m$. A missed list can still pack. A [separate indexing rule](packing/rooted-prefixes.md) gives many examples with both roots inside the paths, using just one layout.

**What happens beyond 20?** A [new proof draft](packing/tails.md) starts with a [construction one above a prime](packing/prime-even.md). It proposes that every sufficiently large even order also allows arbitrary roots. The proof gives no numerical cutoff. Arbitrary even orders above 20 and below that unspecified threshold remain a gap.

How many ordinary path decompositions do we need in reserve to cover every possible choice of roots? The [entropy calculation](packing/layouts.md) shows that at 101 vertices, even 350 million would be too few. A degree argument also gives a lower bound on how many root choices **every** decomposition supports. The [best single layout](packing/layout-rate.md) supports a fraction $(2/e)^{n+o(n)}$ in either parity, according to a matching asymptotic argument.

The proposed upper bounds follow two routes. The first gives [$2.32^n$ at large primes](packing/portfolio.md) and [$6.34^n$ for all large odd orders](packing/odd-portfolio.md). To cover a fraction tending to one, the odd argument and its [even counterpart](packing/even-portfolio.md) give the sharp exponential rate $e/2$. The second route uses a prime core and counts [reversible choices](packing/rooted-layouts.md) to give **$2.627^n$ layouts for every profile** at all sufficiently large even orders. [Pairing off the extra vertices](packing/odd-tails.md) extends this bound to odd orders. These are proof drafts for review.

If only the largest tree can be a nonstar, how much must the player see before committing to the next placement? The [lookahead argument](packing/anticipation.md) gives the exact answer $\lfloor(n-3)/2\rfloor$ future requests. The [alternative construction](packing/rooted.md) starts from a connected order of the largest tree.

Three more proposed constructions give distinct roots for entire families. [Arbitrarily rooted double stars](packing/rooted-double.md) allow two simultaneous sets of marks. [A triangular assignment](packing/rooted-blocks.md) gives any number of sets for a family of diameter-four trees. [Reordering the batches](packing/rooted-batches.md) gives unequal arm sizes and a recognition algorithm.

## What can one star buy?

A [star below the top of the list](packing/rooted-spokes.md) can extend any packing of a shorter list if enough attachment points are interchangeable. This suggests a question about a **random** tree. How many vertices can play precisely the same role after removing a short branch?

In a uniform labeled tree on $n$ vertices, the [proposed answer](packing/rooted-orbits.md) is about $3\log n/(4+\log 24)$ for the largest such group. Repeated branching in **fours** gives that constant. The [fluctuations](packing/rooted-scales.md) depend on the arithmetic of the possible group sizes. For a [uniform plane tree](packing/rooted-plane.md) a different mechanism wins. With probability tending to one, the largest group consists simply of leaves with the same parent. These are asymptotic research drafts with separate finite checks.

The [multiplicity guide](packing/rooted-multiplicity.md) compares what happens when we remove a short path first. For labelled trees the draft predicts nearly independent answers for different path lengths. For unlabelled trees an extreme branch can affect several lengths at once. The [cycle calculation](packing/rooted-law.md) connects the fluctuations to a random automorphism.

## Move a single tip

[One shared leaf](packing/probes/leaf.html) tests a stronger condition. Pack the tree on screen and a star of each smaller even size into the half-complete graph. Can the same point be a leaf in every tree? Try moving tip 4 to vertex 1, or see why all ten tips of the 36-vertex example are blocked. Enter your own tree, trace a marking and download the verified edge partition.

The [editor replay](packing/probes/leaf_check.js) checks all 177,321 tip choices through order 16 against the census totals and checks each successful partition edge by edge. An [independent forest check](packing/probes/forest_check.md) compares the marking test with literal deletion for 102,485 rooted forests.

## Can you make six?

[The missing count](packing/probes/pivot.html) starts with a 13-vertex tree, colored so neighbors always have different colors. Flip any whole piece. The count jumps from five to seven. Even if you move the cut, six stays out of reach. Choose 14 vertices to make six with one cut, then try 16 to find two consecutive gaps. The [proof](packing/probes/paritygap.md) predicts the smallest tree for any gap length and deletion budget. The [interactive checks](packing/probes/pivot_check.js) compare the solver with exhaustive colorings and deletion sets.

## Follow the falling counts

[A slower fall](witness/fall.html) shows a tree whose count of independent sets drops by a factor of about 79 at each step. Explore the fourteen heights, compare the two states of the center, or download the samples. A [second integer calculation](witness/stride.md) verifies the page data and the drop factors.

## Which tree fills up least?

[The switching tree](mean/switches.html) lets you change the weight of larger independent sets, draw a random set and watch the champion change. Try **A tiny window**. The winner lasts for less than 0.00008 in the weight. The [exact comparison](mean/README.md) finds 51 phases among 1,346,024 trees through 20 vertices, and 26 under a degree-three limit. At every size limit from 11 onward, the [last unrestricted switch](mean/ends.md) simply adds one more arm to a subdivided star.

The [degree-two calculation](mean/path_mean.md) describes every switch on paths. With a higher degree bound and sufficiently large weight, [subdivisions of breadth-first trees](mean/last_mean.md) become optimal under a size limit. Removing that limit brings in [a different family of hubs](mean/hub.md).

## How long can a run last?

[The longest run of breaks](curvature/runs.md) is proposed to have order **$n/\log\log n$** in forests on $n$ vertices. The [upper argument](curvature/runs-upper.md) works for all forests, including ties in the inequality. For the [lower argument](curvature/runs-lower.md), trees of maximum degree three suffice at every sufficiently large order. [Three improvements](curvature/constant.md) refine that first construction.

**How much of the last interval can break at once?** The [entropy bound](edge/entropy.md) and [ordered signs](edge/ordered.md) now give matching leading constants. Multiply $n/\log\log n$ by about **0.0678924** for degree at most three, or **$(\log 2)/6$** without a cap. The latter is about **0.115525**. Connecting pieces with one carefully placed edge at a time lets us design the whole limiting distribution of the shortfall from a maximum independent set on this scale. The proofs are research drafts. The [finite checks](edge/ordered.py) test the mechanism and examples.

Fix a cutoff much earlier in the sequence, at 88.275% of the largest possible independent-set size. Now the [proposed growth exponent](edge/fraction.md) drops to **between 0.63368 and 0.63549**. The [proposed sharp order](edge/defect.md) is $(n/\log n)^\beta$ with this exponent $\beta$. A [bounded-degree version](edge/glue.md) distinguishes the thresholds for connected trees and forests. A [second numerical check](curvature/cross.md) shows why it helps to look off center. At the center of each of the two calibrated distributions the curvature has the wrong sign. A small displacement reverses it.

[Compare the growth rates](edge/orders.md) as you move the cutoff. The [wider calculation](edge/wide.md) covers fractions from 88.2748% through 88.92% for arbitrary forests and gives intervals for every degree cap from four up. For [degree three](edge/binary.md) the interval is 91.1942% to 91.25%. Another way to choose a rank is to weight each set of size $j$ by $\lambda^j$ and look within one standard deviation of the mean. The [central-window argument](edge/near.md) proposes a sharp order for how far the first such break has to lie above the minimum normalized mean.

For degree at most three a [test using twelve moments](edge/high.md) gives the proposed sharp order for every fixed fraction from 91.1942% up to, but excluding, 100%. The [entropy bound](edge/entropy.md) predicts how quickly the exponent approaches one.

### Make your own distribution

[The forbidden turn](edge/shape.html) calculates all eight sign probabilities on a 3,954-vertex tree. Compare **No links** with **Forward**. Two edges take the chance of a minus followed by a plus from about 50% to below 0.49%. Scroll down, draw a density and see how unequal component widths let evenly weighted messages follow your curve. Both experiments have CSV downloads. A [replay](edge/shape_check.py) checks 96 forests, 192 exact center sums and 1,900 quantile choices.

## Can two peaks be far apart?

Pick independent sets with probability proportional to $\lambda^j$ for size $j$. Consider the shortfall from the maximum size, in units of $n/\log\log n$. The [transition argument](edge/phase.md) predicts a change as $\lambda$ passes through $(\log n)^3$. For a fixed positive power of $\log n$ below three, every limiting distribution is concentrated at one point. At the transition, the [largest possible separation](edge/diameter.md) between two peaks depends on the multiplier in front of $(\log n)^3$.

The [proposed classification](edge/support.md) uses [finite branching patterns](edge/pattern.md) to predict which probability laws can arise. A [degree-three versus degree-four test](edge/separation.md) shows why scaling alone cannot explain the difference between the two classes. Its finite certificate is checkable with Python integers.

How much can the endpoints move at a fixed midpoint? The [degree-four calculation](edge/twice.md) gives the central penalty as one third in normalized units. The [degree-three bound](edge/coefficient.md) puts the corresponding number between 0.353 and 0.354. The next change of formula occurs at a [price ratio between 2.138 and 2.139](edge/alternating.md). The [width comparison](edge/widths.md) describes when increasing the degree cap helps at **every** interior midpoint away from the center.

## How many faraway vertices can move together?

Mark a pair if the absolute covariance of its two occupancy indicators is at least a fixed $a$ between 0 and $1/4$. These pairs form a graph with no induced cycles of length four or more. The [covariance argument](edge/covariance.md) predicts a sharp transition in their maximum density, including a $\log\log n$ correction. At $\lambda\sim c(\log n)^3$ the difference in counts between the two color classes can have variance of order $n^2$, even though the total count has smaller variance. The [finite tests](edge/covariance.py) check the local formulas and graph property.

## All choices through order 17

The [parity certificate](../../certificates/erdos-743-parity/README.md) covers **all 175,619,467,974,700,593,963,052,384,651,200 choices** of tree shapes at order 17. It checks each half of the complete graph separately. Run `python3 -IB certificates/erdos-743-parity/verify.py --through-17` from the repository root.

Our [direct two-tree experiment](packing/pair.md) covered 99.22% of the pairs at orders 15 and 14. It kept both smaller half-complete graphs rigid. Allowing a collection of possible residual graphs made the difference. Some placements depend on requests farther down the sequence. The [order-17 search](packing/discovery.md) also changes which tree to place first. The [grouped proof](../../certificates/erdos-743-parity/PAIRS.md) checks every one of the 376,437,089 pairs at orders 17 and 15. [Three diagnostic checks](packing/catalogue.md) compare the tree counts, continuation test and direct placements with separate calculations.

## All choices through order 18

[Check the partitions](packing/h18_audit.py) with `python3 -IB packing/h18_audit.py` from here for a quick, separate structural check. It examines all the direct and conditional partitions. The full replay also needs the rectangle injections, the continuations, the star case and the coverage check.

A [further search](packing/bonus.md) raised the number of distinct verified 49-edge graphs from 920 to **1,907**. The extra 987 have their own replay. The main proof still uses the smaller list.

The [two pair readers and the separate star check](packing/complete.md) cover all **2,393,110,440 pairs** of trees of orders 18 and 16. Together with the independent odd half, this gives **21,753,456,639,622,238,472,421,409,729,590,190,400** shape sequences on the 153 edges of the complete graph of order 18. From the repository root run `python3 -IB certificates/erdos-743-parity/verify.py --through-18`. This is a finite computational result for review. The general conjecture remains open.

### How the gaps closed

The [first 48,775 rectangles](packing/crossing.md) cover **2,392,631,118 of 2,393,110,440 pairs** of the largest even trees. At each covered pair every other order is free. A [targeted pass](packing/crossing.md#a-second-pass) reduces the remaining count from 479,322 to 198,852.

In [Let the third tree decide](packing/deeper.md), 72 pairs get their own choices of placements depending on the fourteen-vertex tree. Together with more two-tree splits and the star proof, the third pass leaves 11,950 pairs. [Two further passes](packing/deeper.md#from-11950-gaps-to-110) reduce that number to **110 pairs**. The [final conditional unions](packing/complete.md) give witnesses for all 110. A separate diagnostic checks their 347,490 triple placements. The full replay checks each placement used in the proof and the cover of all pairs.

[Two leaves suffice](packing/leaves18.md) if the sixteen-vertex request is a star. The eighteen-vertex tree can have any of the 123,867 shapes. All other orders are arbitrary as well. An [additional replay](packing/leaves18.py) checks every continuation.

[920 possible destinations](packing/destinations.md) each handle every sequence of even orders from fourteen down. Removing the largest two even trees and leaving any one of these graphs is sufficient for that half. A [second split](packing/joint.md) gives the order-sixteen tree to a different host together with all odd orders through fifteen. It handles all 149,556,120 pairs of the two largest shapes on that side.

A [counting obstruction](packing/incidence.md) explains why a tempting switch fails. If the two largest orders stay together and the third goes to the other side, no single host on 18 vertices can handle all requests assigned to the first side under that split. One can still [choose a different split](packing/exchange.md) for different requests.

### Two prescribed roots

In the even half, subdivide every edge of a tree and attach an extra leaf at a vertex of your choice. The [root-changing construction](packing/subdivision.md) handles two such exceptions to the usual star families when all requests after the second are ordinary stars. In the odd half, every first placement of a full subdivision works with the continuation rule. The finite checks include all 55,440 marked placements in the order-14 test.

## Twelve cases at order 19

[Borrow a leaf](packing/swap.html) starts with an actual packing and a star. Choose another center, trade edges with smaller trees and follow the donor after the move. Every step checks the 171 edges. The [switching rule](packing/rooted-donors.md) explains which double stars one such trade can and cannot make.

[Seven holdouts at order 19](packing/leaves19.md) covers **all** choices through 19 when the tree on 17 vertices is a star. The last seven pairs of large trees needed a change in strategy. We let the 13-vertex tree choose how to place the earlier trees. The [extra replay](packing/leaves19.py) checks the extension after the order-18 proof.

[Move one leaf off the star](packing/shift19.md) proves the same conclusion when the 17-vertex tree has fifteen edges at one center and a single extra edge. A short proof borrows one leaf from a smaller odd tree. To keep all the old odd placements fixed we can instead change how the even trees fit. The [near-star replay](packing/shift19.py) checks this second argument, including 482,975 explicit pairs.

[Two edges beyond a star](packing/arms.md) covers all five shapes with a vertex of degree at least 14 by local moves. [Three edges](packing/branches19.md) gets all seven additional shapes of maximum degree 13. This gives **all choices whenever the 17-tree has a vertex of degree at least 13**. Reaching the last case required changing the thirteen-tree too. The general question at order 19 remains open.

## Read the arguments

- [Eleven tests suffice and ten cannot](packing/probes/ELEVEN.md) for recognizing universal hosts on eleven vertices. There are exactly 162 minimum suites. The [smaller census](packing/probes/README.md) explains a forced order of star deletions.
- [15,817 ways to host the five odd trees](packing/probes/WIDE.md) describes the census up to thirteen vertices. A [specific graph](packing/probes/THIRTEEN.md) defeats a tempting recursive test. The [triangular array](packing/probes/HUBS.md) explains what that test can guarantee.
- [When can tree placements commute?](packing/probes/COMMUTE.md) A strategy for stars, subdivided stars and one path works at every odd order. Two paths and two subdivided stars force dependence on the order of play from thirteen vertices on, even though all six orders can be played online.
- [Exchanging edges between rounds](packing/probes/EXCHANGE.md) gives online packings at every order for stars mixed with certain spiders and more general branches. [An exact pruning test](packing/probes/middle.md) shows when the even trees can share a single leaf if every smaller request is a star. A packing without that restriction always exists. A [linear-time test](packing/probes/marks.md) decides which leaves work and finds a third type of obstruction at order 36.
- [Two arbitrary subdivisions](packing/probes/HOLES.md) can occur anywhere among ordinary and subdivided stars on the odd side. A [centroid test](packing/probes/CENTROID.md) handles a prescribed root through order 32. At all orders a [spider](packing/probes/patharms.md) has an exact test. A [path separator](packing/probes/ternary.md) and a [sign argument](packing/probes/paritygap.md) give an exact leaf threshold for placing entire branches on independent sets. At 13, 14 and 15 vertices the requirements are two, one and two. [Depth-first numbering](packing/probes/descents.md) sharpens the condition when few subdivided stars intervene. For short branches, [fixed schedules](packing/probes/fan.md) reach a sharp density under the stated rules. [Without star deletions](packing/probes/gold.md), a matching argument gives the exact tradeoff across different types of branches.
- [Removing a complete star from two trees](packing/merge.md) gives a test that works at arbitrary order.
- [Which trees leave a smaller half-complete graph?](packing/chain.md) A weighted core and a two-ended rule recognize the trees that can be peeled off in one step. The [counting argument](packing/chain_count.md) uses integer partitions to estimate how rapidly that class grows.
- [A single degree-three tree](witness/README.md) has 17,568 consecutive breaks in log-concavity. The two neighboring ranks go the other way.
- [Consecutive failures of log-concavity](curvature/README.md) gives a construction of degree-three trees and a proposed local limit argument. Two integer computations test the key curvature inequality.
- [Where can the first peak occur?](peak/README.md) relates a limiting question to the mean of a finite tree. An [edge inequality](edge/README.md) places the proposed endpoint between 0.4728 and 0.473308.
- [When is the size of a random independent set asymptotically normal?](edge/README.md#a-sharp-normality-threshold) The proposed universal cutoff for forests is about 15.674 in the activity parameter, with equality included.
- [Where normality and log-concavity part ways](edge/beyond.md) proposes a strict separation between the log-concavity endpoint and the worst mean at the critical activity. [A radial construction](edge/mean_cap.md) and the lower estimate pin that mean ratio down to within 0.000081.
- [Strict log-concavity in forests](edge/annuli.md) gives a proposed lower bound of **0.8410141** for the right endpoint. The [small-activity argument](edge/small.md) starts at rank one. The [local normal limit](edge/local.md) includes the critical activity, where variance can be [of order $n\log n$](edge/sharp.md). An [off-center calculation](curvature/shift.md) puts it below **0.882748**.

## Where the old map needs a date

**[P743](../../views/graph/P743.md) · S:gap:743:207194b8.** The [local order-ten certificate](../../certificates/erdos-743/README.md) is a replication. Its historical priority line is incorrect. [Guichard and Massman](https://combinatorialpress.com/jcmcc-articles/volume-008/a-note-on-packing-complete-graphs-with-trees/) reported verification through 11 in 1990. [Kwaczyński](https://github.com/pawelkwaczynski/erdos743) published a computation through 12. [Uyar](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/) reports Lean proofs through 14 and partial coverage at 15. His [paper, Section 4](https://aliuyar.dev/papers/math/gyarfas-lehel-tree-packing.pdf) uses the shapes at 15 and 13 to cover 6,379,260 of their 10,071,041 pairs with the intervening tree arbitrary. Our experiment also tries placing the two *consecutive* largest trees together. Counts for those two choices of coordinates have different denominators.

**[P993](../../views/graph/P993.md) · S:triage:993.** The [finite tree check](../../certificates/erdos-993/README.md) predates the general unimodality proofs. See [Li, Vallier and Zhang](https://arxiv.org/abs/2610.07943) for the forest theorem and attribution to Zhang and Li. The stronger property tested here is log-concavity. It can fail even on trees.

We checked these references on 16 December. We have not replayed the external formalizations. Historical certificates remain frozen. These notes do not change the upstream problem index.
