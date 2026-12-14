# Common extensions in a single Steiner system

Let \(\mathcal D\) be any putative Steiner system \(S(15,16,32)\), with no symmetry or partition assumed. For disjoint \(j\)-sets \(P,Q\) let \(m(P,Q)\) count the \((16-j)\)-sets \(T\) disjoint from both such that \(P\cup T,Q\cup T\) are both blocks. Then
\[
 m(P,Q)=
 \begin{cases}
  157320 & j=2,\\
  34960 & j=3.
 \end{cases}
\]
Moreover for disjoint pairs \(A,B,C\) put \(Y(A,B;C)\) equal to the count for \(m(A,B)\) restricted to \(T\) disjoint from \(C\). Then \(Y\) is fully symmetric in the three pairs. For fixed \(A\) and four more distinct letters, the three ways to pair those four letters as \(B,C\) give values summing to \(113620\), so these values can never all be equal.

## Proof

Let \(f\) be the block indicator and \(F=17f-1\) on all 16-sets. Every \(t\)-set with \(t<16\) lies in exactly \(\binom{32-t}{16-t}/17\) blocks, by counting intermediate 15-sets. Hence \(F\) sums to zero through each such set. Complement invariance follows by inclusion-exclusion as in [johnson.md](johnson.md), so \(F\) also sums to zero on the 16-subsets of any 17-set.

Fix \(S\) of size \(s=4\) or 6 and let \(P,Q\) now be any \(j\)-subsets of \(S\). Write \(M_j(P,Q)\) for the common count with \(T\) disjoint from all of \(S\). In particular \(M_j(P,Q)=0\) if \(P,Q\) are adjacent. Put \(N_j=\binom{32-s}{16-j}\). By inclusion-exclusion each \(P\) gives \(N_j/17\) blocks of form \(P\cup T\) since \(s<16\). Therefore
\[
 R_j(P,Q):=\sum_T F(P\cup T)F(Q\cup T)=289M_j(P,Q)-N_j.
\]
For \(I,J\subset S\) of sizes \(j+1,j\), respectively,
\[
 \sum_{u\in I}R_j(I-u,J)=\sum_{x\in S\setminus J}R_{j+1}(I,J+x).
\]
Indeed on the left sum \(F(I-u+T)\) over \(u\), using the zero sum on the 17-set \(I\cup T\) to replace this by \(-\sum_{y\in T}F(I+T-y)\). Write \(T'=T-y\) and sum \(F(J+T'+y)\) over \(y\) outside \(S\cup T'\). By the zero sum through the 15-set \(J\cup T'\) this gives \(-\sum_{x\in S\setminus J}F(J+x+T')\), as required. Here addition and subtraction of one letter mean adjoining and deleting it.

Thus in terms of \(M\) the right sum exceeds the left one by
\[
 D_{s,j}=\frac{(s-j)N_{j+1}-(j+1)N_j}{289},
 \qquad D_{4,1}=157320,\quad D_{6,1}=113620,\quad D_{6,2}=43700.
\]

Take \(j=1\), \(I=A\) a pair and \(J\) a singleton disjoint from it. The left sum vanishes by adjacency. For \(s=4\) just one term on the right can be nonzero, giving \(m(A,S\setminus A)=157320\). For \(s=6\), place the weight \(Y(A,B;S\setminus(A\cup B))\) on each edge \(B\) of the complete graph on the four letters outside \(A\) in \(S\). The right sum gives the weighted degree at \(J\), always \(113620\). Opposite edges have equal weights by adding the degree equations at the endpoints of one edge and subtracting those at the other. Thus \(Y\) is symmetric under interchanging \(B,C\). Since \(A,B\) are interchangeable by definition, full symmetry follows, together with the stated sum.

For \(s=6,j=2\), take \(I,J\) disjoint, leaving one letter \(v\) of \(S\). The left sum is
\(\sum_{u\in I}Y(I-u,J;\{u,v\})=113620\).
On the right the term \(x=v\) gives \(m(I,J+v)\). For \(x=u\in I\) the term counts extensions common to \(I-u,J\) that contain \(u\) and avoid \(v\). Among their \(157320\) common extensions, those avoiding both letters are counted by \(Y(I-u,J;\{u,v\})\). Those containing both give the same count, and the two mixed counts are equal by complementation outside \((I-u)\cup J\), which interchanges the two blocks after taking complements. Thus the term is \(78660-Y(I-u,J;\{u,v\})\). Substitution gives \(m(I,J+v)=2\cdot113620+43700-3\cdot78660=34960\).
