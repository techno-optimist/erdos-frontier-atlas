## Optional rectangle lookup hints

A browser can reconstruct the two injections for a request directly from the [rectangle records](crossing.md). It may spend time on many middle graphs before trying a useful one. The optional byte stream changes only their search order. The tool always checks adjacency, injectivity and the canonical code of each remainder before returning a pair. A complete pass over the remaining rectangles follows any unsuccessful lookup.

Run these commands in this directory with C++17 and GCC or Clang.

~~~sh
c++ -O3 -std=c++17 -I../../../certificates/erdos-743-parity hints18.cpp -o /tmp/hints18
/tmp/hints18 >/tmp/hints18.bin
python3 -IB eighteen_data.py --hints /tmp/hints18.bin
~~~

The generator reads `destinations.txt`, `crossing.txt`, `continued.txt`, `deeper.txt` and `harder.txt`. It runs the rectangle part of the first [reader](paired18.hpp) without saving the full event stream. Its two checks at exit expect 155,457 rectangle records and 64,376 cells left by the rectangles alone. The [complete proof](complete.md) also uses direct placements, conditional placements and the star column. Use the complete verifier to check the mathematical result.

Count only `X` and `Y` records, starting at zero. Omit the first 40,000 records from the byte stream. For every subsequent record, collect the center-rooted canonical words `w` of the second trees in accepted `J` events. For `X` these trees have order 16. For `Y` they have order 18. Compute one byte per word, using unsigned arithmetic.

~~~text
((low32(w XOR (w >> 16)) * 0x9e3779b1) mod 2^32) >> 24
~~~

Write the number of distinct bytes in unsigned LEB128, followed by those bytes in increasing order. The count ranges from zero through 256. There is no header or trailer. An `H` shortcut would contribute all 256 values. The single shortcut here falls in the omitted prefix.

The 115,457 suffix records contain 356,105 distinct record-byte entries. The raw stream has 471,737 bytes and SHA-256 `1c78b4d8cc226e2fcffe709ef6f60c85810def9c2f830ae363a33d869c4f49c3`. The comparison above checks the decompressed stream embedded in the page.

Both collisions and omitted witnesses are expected. A matching byte is a suggestion to try a rectangle. The browser still searches for an actual injection of the middle graph into the host and a second injection of a verified destination into that middle graph. The `H` shortcut instead passes the exact remainder to the existing order-16 routine.

### Why the fallback still finds a witness

For an injection of a graph $G$ into a host $H$, the degree left at the image of $v$ is $d_H(f(v))-d_G(v)$. Unused host vertices retain their original degrees. A request on fewer vertices is padded with zeros. The first search rejects impossible degree counts. During a partial injection, an edge between assigned labels that fails to come from $G$ must stay in the requested tree. This gives additional necessary bounds on the number of incident edges left at each assigned label and the multiplicity of each pair of endpoint degrees.

The second search shares work across destinations. Their first seven vertices form a clique of degrees 13 through 7. All other vertices are independent. Listing the latter by degree and neighborhood lets a trie share the same partial injection among graphs with equal prefixes. A fresh marker restricts each query to the listed destinations. The unrestricted case allows every leaf.

At either stage, swapping twin vertices preserves the graph. Among successful injections choose the lexicographically least image list. It cannot use a larger target twin while a smaller one is still free, since swapping their names would improve the list. It also cannot map interchangeable source vertices in descending order. The symmetry tests keep this representative.

These restrictions preserve existence. A candidate still has to pass the final test on the actual residual graph. The two moves compose because they meet at exactly the same labelled middle graph.
