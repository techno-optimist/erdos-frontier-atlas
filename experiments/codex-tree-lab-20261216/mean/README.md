# The switching tree

Research notebook · 16 December 2026 · [Back to Trees, twice](../README.md)

Pick an independent set in a tree, giving a set of size $k$ weight $\lambda^k$. What fraction of the largest possible size do we get on average? Which tree makes that fraction **smallest**?

[Open the interactive figure](switches.html) locally in a browser. Start with **Four branches**, then try **A tiny window** and press the right or left arrow button. Each press crosses exactly one boundary. **Draw a set** samples a fresh independent set with the selected weights. The tables and downloads are in the page.

## What the finite calculation finds

For **every** maximum order $N$ from 3 through 20, we compute the entire sequence of winning shapes as $\lambda$ goes from zero to infinity, excluding the endpoints. We do this twice, once with all trees and once with degree at most three. Trees of any positive order up to $N$ compete. Adding disconnected forests gives the same minimum, by taking a weighted average over components.

| Order limit | Trees | Phases | Degree at most three | Phases |
|---:|---:|---:|---:|---:|
| 5 | 8 | 5 | 7 | 4 |
| 10 | 201 | 16 | 83 | 10 |
| 15 | 13,188 | 33 | 2,233 | 17 |
| 18 | 205,004 | 44 | 20,761 | 22 |
| 19 | 522,959 | 49 | 44,607 | 23 |
| 20 | 1,346,024 | 51 | 96,840 | 26 |

In each of the 36 calculations the minimizer is unique inside each phase. Precisely the neighboring two shapes tie at a boundary. No shape leaves and then comes back in the same calculation. Across these limits 137 distinct trees occupy 645 phases, with 609 switches counted with multiplicity. [phases.json](phases.json) gives the actual trees, integer coefficients and rational brackets narrower than $10^{-22}$ for all switches. A bracket together with its two polynomials specifies a boundary exactly. The displayed decimals are rounded.

* **Narrowest relative window.** With degree at most three and $N=19$, the tree with parent word `00012445568AABB` wins from about $0.67792934133$ to $0.67800834957$. Without root isolation, sampling at even quite a fine spacing could miss a whole phase.
* **An intervening path.** At $N=10$ the nine-vertex path wins between two subdivided stars. From $N=11$ onward the last change always adds one more arm to a subdivided star. The [first and last switch argument](ends.md) proves the unrestricted assertion for all such $N$ and identifies many preceding switches. The last threshold grows like $2^r/r$ when $N=2r+1$ or $2r+2$.
* **Scope.** For the infimum over unrestricted finite trees, [the large-order argument](../edge/defect.md) gives a positive finite-size gap at every fixed activity. These champions minimize under a size limit. At $\lambda=1$ see the [peak problem](../peak/README.md) for why the unrestricted infimum matters.

## What happens beyond the table?

These arguments are proposed for mathematical review. Only their finite examples and explicit checks have been replayed.

1. With maximum degree two the only competitors are paths. The [path argument](path_mean.md) identifies every switch. Each winning path has odd order.
2. As the activity becomes large, the leading correction to the normalized mean depends on the ratio of counts one step below the maximum and at the maximum. The [matching argument](slots.md) proposes an exact extremum for every order and degree cap. [Reflecting branches](polarize.md) gives a coefficient comparison for subdivisions, including counts of several disjoint subtrees.
3. The [degree-dependent switches](last_mean.md) generalize the last part of the star calculation. For large size limits and degree caps of at least three, the proposed final winner is the full subdivision of a breadth-first tree with degrees filled greedily. For a fixed degree bound, the location of the last switch grows exponentially with the size limit.
4. With no size limit, a [hub joining stars](hub.md) sharpens the second term of the unrestricted large-activity estimate. For the leading term with a degree cap, compare the [entropy argument](../edge/entropy.md). Its constant $h_{\Delta-1}$ equals $\log\gamma_\Delta$ in the switch calculation.
5. For every fixed finite cap of at least three, a [two-state bound](field.md) and a [balanced construction](stack.md) give a formula for the largest normalized deficit $1-\mu/\alpha$ at large activity. The error decays as a power of the activity.
6. A [moving degree cap](rotate.md) interpolates between the two regimes. With unrestricted degree a [periodic term](third.md) survives in the next correction. It comes from choosing an integer number of arms on a star.

See the [reading order](mean_overview.md) for the dependencies. Run `python3 -IB slots.py`, `python3 -IB polarize.py` and `python3 -IB highmean.py` for the auxiliary checks on small forests, exact coefficient comparisons, path recurrences and switch brackets.

## A tree in two roles

Take a center, attach four neighbors, then give each neighbor three leaves. Its independence polynomial is
$$
                ((1+x)^3+x)^4+x(1+x)^{12}.
$$
The first term leaves the center vacant and the second occupies it. The center and all twelve leaves form a maximum set. The shape is the unique winner at $N=20$ for the open interval between switches near $0.658516787293$ and $0.745814147707$. This is catalogue index 23735 on 17 vertices, with indices starting from zero.

Deleting any one leaf gives the same 16-vertex shape, index 8961. In the [first packing pass](../packing/crossing.md) that column alone accounted for **30,599** missing pairs. Only one column had more. This count is a property of the chosen witness list. It says nothing about the intrinsic impossibility or difficulty of a packing. Run `python3 -IB ../packing/crossing.py` here for the column diagnostic.

## Replay

Python 3.9+, a C++17 compiler with signed 128-bit integers and, for the figure test only, Node.js. Run from this directory.

~~~sh
python3 -IB envelope.py --check-page
python3 -IB ends.py
node switches_check.js
~~~

The first command regenerates the computation in a temporary directory and checks the recorded data and the embedded copy byte for byte. Use `--write` to refresh the JSON. The page embeds exactly its single line inside the `data` script element. The last test enumerates independent sets of all 137 displayed trees, checks the geometry and probabilities, compares the adjacent means at every boundary and checks 64,500 deterministic sample draws for independence.

The outer keys in `phases.json` are the order limits. Second keys 20 and 3 give the unrestricted and restricted runs respectively. A tree's `parents` string gives the parents of vertices 1 through $n-1$ as base-20 digits, one per parent, with `A` through `J` meaning 10 through 19. The `id` is the zero-based index in the full [tree catalogue](../../../certificates/erdos-743-parity/trees.hpp) at that order. Entry $k$ of `ranks` is the number of independent sets of size $k$. Entry $i$ of `bounds` separates shapes $i$ and $i+1$.

## Why it covers the continuum

Let $P$ be an independence polynomial, of degree $a=\alpha$. Its normalized mean is $xP'(x)/(aP(x))$. For two polynomials $P,Q$ of degrees $a,b$, the sign of the difference at positive $x$ is the sign of
$$
 D(x)= b xP'(x)Q(x)-a xP(x)Q'(x)
     =\sum_{i,j}(ib-ja)P_i Q_j x^{i+j}.
$$
Zero initial powers can be removed.

**Tree inventory.** The [screen](screen.cpp) uses the leaf-extension catalogue. Removing one leaf shows inductively that no shape is missed. Sorted child words distinguish rooted trees. Root at the center or use the smaller word from the two centers. We also check both inventories independently by the tree dissymmetry identity in [envelope.py](envelope.py). In an unrooted tree the noncentral choices of a vertex or edge pair off with directed edges, using the direction toward the center for a vertex and the reverse direction for an edge. For a central edge, its two endpoints give its two directions. This gives the identity on isomorphism classes. An ordinary root admits up to the degree cap in planted children. A planted root has one fewer available neighbor.

**Polynomials.** Keep two products at each vertex, one for choosing it and one for skipping it. In the first product multiply $x$ by all the child skip polynomials. In the second multiply all the child sums. The root sum is $P$. For the survivors a separate vertex-deletion recursion checks every coefficient.

**Fast exclusion.** A grid of floating-point comparisons selects a small set of *eligible competitors*. An inaccurate choice can make the search slower. It cannot certify an exclusion. On $0<x\le1$, and again with the polynomial reversed at $1/x$ for $x\ge1$, we require a strictly positive integer lower bound on every subinterval being discarded. Different intervals may use different competitors. If any part is inconclusive, keep the whole tree.

Concretely, strip vanishing leading and trailing terms and apply Horner's rule. Given a lower bound $L$ on the next intermediate value and $0\le l\le x\le h\le1$, multiplication by $x$ gives a lower bound $Ll$ when $L\ge0$, and $Lh$ otherwise. Round down to multiples of $2^{-50}$ after each product. Bisect to depth at most 18. A nonsingleton has degree of its independence polynomial at most 19. All polynomial coefficients are bounded by $2^{20}$, and $\sum|D_i|\le19^2 2^{40}<2^{49}$. The fixed-point Horner magnitudes are bounded by $2^{99}+40$ before multiplying by an endpoint numerator at most $2^{18}$. Signed 64-bit coefficients and signed 128-bit intermediate values suffice.

**Exact lower envelope.** At $N=20$ the fast screen in our run retained 98 and 35 candidates respectively. The final list is independent of these particular screen counts. Put $y=x/(1+x)$. On a rational interval in $y$ with endpoints $a/(a+c)$ and $b/(b+d)$, substitute
$$
               x=\frac{a+bt}{c+dt},\qquad 0<t<\infty,
$$
and clear the denominator by its degree. This covers the open interval, including when $a=0$ or $d=0$.

Choose a winner at a rational interior point by exact evaluation. If the transformed difference from a competitor is nonzero with nonnegative coefficients, that competitor loses strictly to this tree throughout the open interval. Remove it. With only two survivors, opposite signs at the ends and one coefficient sign change prove a unique, simple crossing by Descartes' rule. Bisect with rational signs to isolate it. Otherwise subdivide and repeat. Every split point itself is checked for a unique winner. If a proposed split is a tie, choose a different interior point before subdividing. A failure to separate, an unhandled equality or an inconsistent junction fails the replay. Thus even a competitor winning only at an isolated point could not silently disappear.

**Sampling on the page.** For a vertex with its parent absent, the conditional occupation odds are $\lambda$ divided by the product of one plus each child odds. A root-to-leaf pass draws the root from those odds, forces children of a chosen vertex vacant and draws the other children independently by the same rule. Rerooting gives each marginal shown on the tree. The size histogram instead uses the exact set counts multiplied by the chosen weight to the power of the size. The browser uses floating point to render and sample.
