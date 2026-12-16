# An independent check on forests

Run `python3 -IBO forest_check.py` alongside [marks.py](marks.py), or pass its path as an argument. This checks the [marking theorem](marks.md) on all 102,485 unlabelled rooted forests of even order through 14, including disconnected forests. It does not call the pruning search.

Encode a vertex by parentheses enclosing the encodings of its children. Concatenate the component words. Ordering siblings and components by size and then word gives exactly one representative of each isomorphism class. As a count check, if there are $f_n$ forests of order $n$, there are $f_{d-1}$ trees of order $d$ by adjoining a root. Taking multisets gives
$$
 F(x)=\sum_{n\ge0} f_n x^n=\prod_{d\ge1}(1-x^d)^{-f_{d-1}} .
$$
The script checks the generated counts against the recurrence from $xF'(x)/F(x)$.

After $p$ preliminary deletions, a block can finish by removing one opening parenthesis, $p+1$ copies of the leaf word `()`, and one closing parenthesis as a single substring. Every occurrence is a complete subtree with exactly the required children. Alternatively delete any one leaf and increase $p$ by one. This requires at least $p+4$ vertices before deleting the leaf, counting the leaf, a center and its eventual children. These moves exhaust the block rule even when a new leaf appears inside a component. Keep the inherited sibling order during deletion. Only an empty word with $p=0$ succeeds.

The comparison uses the forest table in [marks.py](marks.py) with zero marked roots. At orders $0,2,\ldots,14$ the two methods agree on every input, with $0,1,4,19,94,495,2702,15262$ failures respectively. This finite check supplements the proof for arbitrary order.
