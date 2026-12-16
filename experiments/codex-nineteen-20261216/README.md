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
