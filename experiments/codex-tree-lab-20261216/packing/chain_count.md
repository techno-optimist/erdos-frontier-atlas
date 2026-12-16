# How many trees permit strict removal?

Research draft for independent review. We count **unlabelled tree shapes** for the single-step method in [the recognition theorem](chain.md).

Let $a_k$ count the strictly removable trees of order $k$. Let

$$
 A(x)=\prod_{j\ge1}(1-x^j)^{-1}.
$$

**Proposed theorem.** There is a unique $r\in(0,1)$ satisfying $r A(r)^2=(1-r)^2$, and

$$
 a_k=\Theta(\lambda^k), \qquad \lambda=r^{-1/2},
 \qquad 1.976862648063817 < \lambda < 1.976862648063818.
$$

The number of available compositions of $k-2$ is $2^{k-3}$. The fraction needed for one representative of each shape tends to zero exponentially.

## Fold the composition

Write $W=k-2\ge1$. A composition of $W$ is a set $D$ of internal breakpoints in $\{1,\ldots,W-1\}$. Fold these points at the middle. For every $s\in D$ record

- a left event at time $s$ if $2s\le W$,
- a right event at time $W-s$ otherwise.

Order the events by increasing time, left first at ties. These are exactly the successive advances of the two-ended procedure in [the recognition theorem](chain.md). Indeed the next left and right advances use the least unused breakpoint and $W$ minus the greatest unused breakpoint. Taking the smaller, with a left advance at equality, merges the two lists. If the only remaining breakpoint is at the midpoint, there is just one left event.

Let $m=\lfloor(W-1)/2\rfloor$. Each time from 1 to $m$ carries one of four symbols, namely nothing, left only, right only, or both in that order. When $W$ is even there is one more optional left event at time $m+1$. This coding is bijective.

## Sort the gaps

In a maximal run of advances on one side, keep the first time and sort the successive positive gaps within the run in nondecreasing order. This preserves the last time, hence the ordering of the different runs and all ties between them.

Why does the tree stay the same? Each advance after the first in that run consumes a vertex that has only just entered. It receives one edge, to the same fixed opposite vertex. Its weight is exactly the gap since the previous advance on its side. Sorting the gaps permutes these pendant core vertices together with their original leaves. All other weights stay fixed because the first and last times of the run stay fixed. This includes the weight of the final surviving vertex, given by subtracting the two sides' consumed totals from $W$. Consequently every shape has a representative with sorted run gaps.

Let $F_m$ count such sorted words on $m$ ordinary time slots, without a midpoint. Erasing an optional midpoint preserves the order of the other gaps. Thus $a_k\le 2 F_m$.

## A lower bound with bounded multiplicity

Take any nonempty sorted word of length $m$ and shift its events two slots to the right. Add two single events at times 1 and 2, alternating sides, with the second on the side opposite to the first old event. Add three alternating single events at times $m+3,m+4,m+5$, starting on the side opposite to the last old event. Take either $W'=2(m+5)+1$ or $W'=2(m+5)+2$, with no midpoint event. These longer words still have sorted run gaps. The padding is reversible by deleting the indicated slots.

For these padded words the spine of the core starts at a vertex with exactly one pendant core neighbor. The first event consumes that neighbor. The second event consumes the first spine vertex, linking it to the next spine vertex. Similarly the last three events alternate. The last spine vertex is introduced after the third-last event, is linked to its predecessor at the second-last event, then is consumed at the last edge. Its only pendant is the final surviving vertex.

A resulting weighted core determines at most four padded words. Choose a direction of its spine and assign its bipartition to the two sides. At each interior spine vertex, the entire pendant block is consumed on the opposite side. Its first pendant is consumed after the previous spine vertex on that same side, so **all** these pendant weights are successive gaps within one run. Their order is forced up to equal weights. The two endpoint blocks each have just one pendant. Thus the chosen direction and side determine both lists of weights in their order of introduction. They determine the composition and therefore the word. This proves

$$
 a_{W'+2}\ \ge\ (F_m-1)/4 .
$$

The constant padding works for both parities of $W'$. It avoids any assumption that a typical shape has few orders.

## The ordinary generating function

Put $B=x/(1-x)$ and $C=1/(1-x)$. For a single nonempty run, its sorted internal gaps form an integer partition, including the empty partition for a single event. Its contribution is $A(x)$, by choosing the multiplicity of every possible gap independently. The first run starts after a positive time, contributing $B$. The elapsed time from the last left event of a run to the first right event of the next may be zero, contributing $C$. The reverse transition costs at least one time unit, contributing $B$. End padding contributes $C$.

The empty word at each length contributes $C$. For $2j+1$ runs there are two choices of starting side and $j$ pairs of transitions. For $2j+2$ runs there is one further transition of cost $B$ or $C$. Summation gives

$$
 \sum_{m\ge0} F_m x^m
 = C + B C A\,\frac{2+(B+C)A}{1-B C A^2}.
$$

The product for $A$ is analytic in $|x|<1$ by locally uniform convergence. The function $D(x)=B C A^2$ increases strictly from 0 to infinity on $(0,1)$. Thus $D(r)=1$ at a unique $r$, with $D'(r)>0$. The denominator has no other zeros in $|x|\le r$. Inside the circle this follows by absolute values, and on it equality in the triangle inequality would require the degree-one and degree-two terms, both positive at $r$, to have the same argument. This forces $x=r$. The numerator there is positive.

The generating function has a simple pole at $r$ and no other poles in a slightly larger closed disk. Subtracting the principal term $c/(1-x/r)$ with $c>0$ and using Cauchy's coefficient bound gives $F_m\sim c r^{-m}$. The upper and padded lower bounds, with $m=k/2+O(1)$, prove the claimed growth rate.

## Replay

Run `python3 -IB chain_count.py`. It compares the shape before and after sorting for all compositions through order 15, enumerates all four-symbol words through eight slots, and checks the padded multiplicity and generating-function coefficients. The first nine values of $F_m$ are

```text
1  4  16  64  252  988  3864  15105  59034
```

The numerical bracket for $\lambda$ is checked by rational arithmetic. At each proposed endpoint $L$ put $x=L^{-2}$ and compare $1/L$ with $(1-x)\prod_{j\ge1}(1-x^j)$. The omitted product after the first 32 factors lies between $1-x^{33}/(1-x)$ and 1, by the elementary product inequality. The finite shape checks are tests of the derivation. The growth assertion uses the preceding counting argument.
