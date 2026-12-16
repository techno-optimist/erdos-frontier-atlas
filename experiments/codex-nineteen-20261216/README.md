# Nineteen

16 December 2026 · AI-assisted research notebook for independent review

Start with the [order-18 certificate](../../certificates/erdos-743-parity/README.md) and the [twelve shapes at order 19](../codex-tree-lab-20261216/packing/branches19.md). The target is the remaining choices at order 19 for [P743](../../views/graph/P743.md), surface `S:gap:743:207194b8`. This notebook is work in progress.

## Two ways in

On points numbered 0 through 18, the pairs whose sum is less than 19 form a graph with 90 edges. Call it $H_{19}$. The remaining 81 edges already admit all even requests by the [previous replay](../../certificates/erdos-743-parity/README.md). Can we put every list of odd trees in the 90 edges?

There are $317{,}955$ largest trees and $48{,}629$ second trees. That gives **15,461,833,695** pairs before choosing a single smaller tree. A common intermediate graph lets us handle a whole rectangle of pairs at once. The [previous rectangle search](../codex-tree-lab-20261216/packing/crossing.md) also needed a second idea for its last pairs. The third tree could change the placements of both larger trees.

A different route begins with any packing on 18 points. Add the nineteenth as the center of a star and trade incident edges with smaller trees. This approach can move edges between the two halves. The question is how much of the desired shape we can force while preserving the smaller trees.

## Starting references

* [Gyárfás and Lehel](https://users.renyi.hu/~gyarfas/Cikkek/10_GyarfasLehel_PackingTreesOfDifferentOrderIntoKn.pdf) for the original setting.
* [Fishburn](https://doi.org/10.1002/jgt.3190070309) for the half-complete hosts and [Uyar](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/) for a recent account of finite proofs and paired families.
* [Problem 743](https://www.erdosproblems.com/743) for context. We make no claim of priority or a solution at general order.

## First pass · change one edge

The [first replay](first.cpp) covers **5,440,888,458** pairs, with every choice of smaller trees allowed. The count includes the twelve previously settled columns. There are **38,329** complete rows. The remaining 10,020,945,237 cells measure what these particular moves miss. They give no obstruction to packing.

1. Start with $H_{17}$. Either keep it or delete one edge and insert any absent edge on the nineteen labels. Try to embed the result in $H_{19}$ with a nineteen-tree left over. Inside that result try to embed $H_{15}$ with a seventeen-tree left over. If the intermediate graph is $H_{17}$ itself, all seventeen-trees work by the previous proof.
2. In the opposite order start with $H_{17}$ and add the edges from 0 to 17 and 18. Again allow one exchange. Look for the seventeen-tree first and the nineteen-tree second.

Both steps give products. Any outer injection composes with any inner injection through the same graph. Each tree credited to a product is identified again by subtracting its actual injected edges. The first step produces 3,397 nonempty products and the second 2,717. They overlap.

Use a C++17 compiler from this directory. The program counts the union in groups of 8,192 rows and checks the totals. No large output files are needed.

~~~sh
c++ -O3 -std=c++17 first.cpp -o /tmp/atlas-first19
/tmp/atlas-first19
~~~

Use `--controls` for just the invalid injection, missing edge and small overlap checks. For the lower claims run the [certificate through 18](../../certificates/erdos-743-parity/README.md) and the [three commands at order 19](../codex-tree-lab-20261216/packing/branches19.md#replay). The first pass takes these as inputs to the argument. It uses the same catalogue and embedding routine as the base proof. A second search using a different tree identifier gave the same total.
