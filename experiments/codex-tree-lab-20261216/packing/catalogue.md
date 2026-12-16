# Cross-checking the finite packing argument

From this directory run `python3 -IB catalogue_check.py` with Python 3.9 or newer and a C++17 compiler. It checks three parts of the [parity argument](../../../certificates/erdos-743-parity/README.md). This is a diagnostic on the certificate, independent of running the full proof.

## Three ways to count the trees

The C++ program adds one leaf in every possible position. For every output tree through order 18 we scatter the vertex names among 25 slots and ask the Python centroid classifier to identify the result. Every shape is reached exactly once at each order. As a separate check let $r_n$ and $a_n$ count rooted and unrooted unlabelled trees on $n$ vertices. With $r_1=a_1=1$, the script computes

$$
 (n-1)r_n=\sum_{j=1}^{n-1} r_{n-j}\sum_{d\mid j}d r_d,\qquad
 a_n=r_n-\frac12\left(\sum_{i=1}^{n-1}r_i r_{n-i}-\mathbf1_{2\mid n}r_{n/2}\right).
$$

For the first identity a root carries a multiset of rooted branches. Thus $R(x)=\sum_{n\ge1}r_nx^n=x\prod_{d\ge1}(1-x^d)^{-r_d}$. Apply logarithmic differentiation and compare coefficients.

For the second, mark a vertex or an undirected edge of an unrooted tree. Exactly one of these objects is its center, obtained by peeling the leaves from both ends until one vertex or two adjacent vertices remain. A vertex mark away from the center determines the first edge toward the center, directed inward. An edge mark away from the center determines that edge directed outward. For a central edge the two possible orientations both arise from marks on its endpoint vertices. This is reversible and respects isomorphism. Thus trees with vertex or edge marks count unmarked trees plus trees with a directed edge. Cutting a marked edge produces an unordered pair of rooted trees in the undirected case and an ordered pair in the directed case. The difference gives the stated correction for two identical halves.

There are 48,629 shapes at order 17 and 123,867 at order 18. These counts check the **inventory**. The separate [order-18 certificate](complete.md) verifies that every request packs.

## Does the continuation test accept precisely the complete languages?

Build 150 small random systems of blocks with a fixed seed. For each level independently choose an alphabet of one through four possible letters. Draw transitions to blocks two levels down. For every subset of a level compare the proof checker's answer with a literal enumeration of the accepted words and the full Cartesian product. The 48,600 comparisons include empty and overlapping choices. They exercise the implementation of the continuation test. Its correctness argument is in the [stream format](../../../certificates/erdos-743-parity/FORMAT.md).

## Which pairs use the direct splits?

Subtract the indicated lower graph and 17-vertex tree from the half-complete graph. Identify both trees by taking the lexicographically smallest parenthesis encoding over **all** vertex roots. There are 3,269 different triples of the two shapes and a lower graph, corresponding to 3,078 pairs of shapes. Of these, 3,027 have a single destination. The other 51 have between two and twelve. The total includes one pair also covered by the grouped part of the proof.
