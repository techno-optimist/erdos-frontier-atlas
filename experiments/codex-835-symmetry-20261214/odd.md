# Two fixed letters under an odd prime symmetry

Use the setting of [johnson.md](johnson.md). Let a symmetry of odd prime order \(p\) have two fixed letters \(a,b\) and \(2h\) cycles of length \(p\). Then \(k=1+hp\) and \(h\) is odd. Through the union of any \(h\) cycles, exactly two extensions are invariant, those by \(a,b\). Thus there are exactly two fixed colors, say \(c,d\). Write \(H\) for the family of \(h\)-sets of cycle indices for which the extension by \(a\) has color \(c\). By complement invariance exactly one of \(U,U^c\) lies in \(H\).

If \(J\) consists of \(j<h\) indices, the number \(d(J)\) of members of \(H\) containing \(J\) satisfies
\[
 2d(J)\equiv\binom{2h-j}{h}\pmod p.
\]
Indeed, the count of blocks of color \(c\) containing \(a\) and all cycles in \(J\) is congruent to the count of invariant such blocks, namely \(d(J)\). Multiply the former count \(\lambda_{1+jp}\) by \(k+1\equiv2\pmod p\). The result is \(\binom{1+(2h-j)p}{1+hp}\), giving the claim by coefficient comparison modulo \(p\).

If \(p>(h+1)/2\), every \((h-1)\)-set of indices lies in exactly \((h+1)/2\) members of \(H\). Counting intermediate \((h-1)\)-sets gives \(d(J)=\tfrac12\binom{2h-j}{h}\) for all \(j<h\). Hence **\(h=2^r-1\)** for some \(r\). Otherwise there is a zero binary digit \(2^s<h\) in \(h\), making \(\binom{h+2^s}{h}\) odd by coefficient comparison modulo two.

At \(k=16,\ p=5\), we get \(h=3\). Every pair lies in two members of \(H\). The triples through one distinguished index give a simple 2-regular graph on the other five, necessarily a 5-cycle. Complementation determines the other triples. Thus there is just one possibility up to relabeling.

## The order-three case at \(k=16\)

Here \(h=5\) and \(p=(h+1)/2\), so the inequality above misses by equality. The orientation \(H\) of the complementary 5-sets on ten indices has \(d(J)\in\{0,3,6\}\) for each 4-set \(J\). There are just two possibilities up to relabeling, by the small finite check below.

* **Majority.** A fixed 5-set \(D\) defines \(H=\{U:|U\cap D|\ge3\}\).
* **Regular.** Every pair belongs to 28 members. Exactly fifteen 4-sets have degree zero and fifteen have degree six. Together these thirty 4-sets form a Steiner quadruple system on ten points.

Both types meet all the displayed congruences. This does not produce a coloring.

### Finite check

If every 4-set had degree three, the degree of each triple would be \(7\cdot3/2\), impossible. The average degree is three because exactly half the 5-sets belong to \(H\), so some 4-set \(I\) has degree six. Denote the remaining six indices by \(B\). For each \(i\in I\), form the graph \(A_i\) on \(B\) consisting of edges \(e\) for which \((I\setminus\{i\})\cup e\in H\). At every vertex the degree is two or five since adjoining this vertex to \(I\setminus\{i\}\) gives a 4-set with degree one plus that graph degree. Thus each graph is a 6-cycle, two triangles, a complete graph on two vertices joined to four independent vertices, or the complete graph. Indeed, with just one universal vertex the remaining five would need a perfect matching, and with at least three universal vertices every vertex must be universal.

For a pair \(P\subset I\), write \(U_P\) for the family of triples \(X\subset B\) with \(P\cup X\in H\). These are the only remaining choices since \(H\) is an orientation. Membership of \(X\) in \(U_{I\setminus P}\) equals one minus membership of \(B\setminus X\) in \(U_P\), using indicator values. For each edge \(e\subset B\), with \(m_P(e)\) its degree in \(U_P\), we have
\[
 m_P(e)\equiv-\sum_{i\in I\setminus P} A_i(e)\pmod3
\]
from the degree of \(P\cup e\). Summing over edges through a vertex gives twice its degree in \(U_P\) congruent to \(-2-2\), so this degree is one modulo three. Consequently
\[
 m_P(e)+m_{I\setminus P}(e)\equiv 4-|U_P|+1+1\equiv-|U_P|\pmod3
\]
by counting triples disjoint from \(e\). In particular \(\sum_{i\in I} A_i(e)\) must be constant modulo three over all edges.

The standard-library replay [thirds.py](thirds.py) enumerates all 86 labeled graphs in order by type (edge count and presence of a triangle), then lexicographically. By relabeling \(B\) we may choose one graph of the earliest type present and put it in the first labeled form of that type. By reordering \(I\) we may then order all four graphs. The constant-sum test leaves nine quadruples. For each \(P\) the pair equations above give a 15-by-20 linear system over \(\mathbb F_3\), solved by elimination and enumerating the free entries as bits. Keep only binary solutions compatible with the opposite pair. Combining the three independent choices gives 219 candidates in total. Checking all degrees on 4-sets gives nine normalized survivors. The script checks every lower congruence too, verifies the seven majority cases directly and checks the other two are isomorphic by an explicit permutation.

Run `python3 -B thirds.py` from this directory. Expected output follows.

~~~text
graphs 86 quadruples 9 assignments 219
normalized survivors {'regular': 2, 'majority': 7}
~~~
