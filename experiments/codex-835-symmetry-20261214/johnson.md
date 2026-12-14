# Symmetries of an optimal Johnson coloring

Research note for review. These are necessary conditions for [Erdős Problem 835](https://www.erdosproblems.com/835). For context on Steiner partitions, complement invariance and previously reported large-prime exclusions, see the [problem bibliography](https://erdosproblems.ai/wiki/problems/set_systems/E0835) and [discussion](https://www.erdosproblems.com/forum/thread/835).

Suppose the \(k\)-subsets of \(2k\) letters are properly colored with \(k+1\) colors in the Johnson graph, with two sets adjacent if they differ by one exchange. Write \(G\le S_{2k}\) for the group of letter permutations preserving the partition, **allowing simultaneous permutation of the colors**.

* For \(k>2\), every involution of \(G\) must be fixed-point-free on letters and fix every color. For \(4\mid k\) and for \(k=18\), the order of \(G\) is odd.
* For \(k=16\), the color action is faithful and the only possible group orders are \(1,3,5,7,15,17,21\). In particular a color-transitive group would have to be cyclic of order 17. These restrictions leave the existence question open.

## Counting transversals and pair unions

The extensions of any \((k-1)\)-set use all colors exactly once. Counting intermediate \((k-1)\)-sets shows that every \(t\)-set, \(0\le t<k\), lies in exactly
\[
 \lambda_t=\binom{2k-t}{k-t}/(k+1)
\]
blocks of each color. In particular \(k>1\) must be even since \(\lambda_{k-2}=(k+2)/2\). If \(F\) is the difference of two color indicators, then inclusion-exclusion gives
\[
 F(A^c)=\sum_{T\subseteq A}(-1)^{|T|}\sum_{B\supseteq T}F(B)=(-1)^k F(A)
\]
for each \(k\)-set \(A\). Thus complementary sets have the same color.

Now put \(k=2h>2\) and fix any perfect matching of the letters. For color \(c\), write \(N_c\) for its number of transversals and \(D_c\) for its number of unions of \(h\) matched pairs. Then
\[
 N_c-(-1)^hD_c=\frac{2^k-(-1)^h\binom{k}{h}}{k+1}>0.
\]
Indeed, count blocks avoiding all full matched pairs by inclusion-exclusion. All terms involving \(j<h\) pairs are exactly \(1/(k+1)\) of the corresponding terms for all blocks together, by \(\lambda_{2j}\). The term at \(j=h\) is \((-1)^hD_c\). At \(k=16\), **every matching gives at least 3098 transversals of each color**.

Consider any involution in \(G\). The number of fixed letters is even.

* At least four fixed letters are impossible. Set two of them aside, and pair the others among themselves, retaining all transpositions as pairs too. Among the resulting \(k-1\) pairs are at least one transposition and one pair of fixed letters. Take an invariant \((k-1)\)-set made from one of the two distinguished letters and \(k/2-1\) pairs. Exchanging a selected transposition for an unselected pair of fixed letters changes the number of fixed letters outside this set. That number must equal the number of fixed colors, by the equivariant bijection given by extensions.
* With two fixed letters, pair them and use all transpositions as the other pairs. Through any \(h-1\) transpositions together with one fixed letter, adding the other fixed letter gives the unique fixed color \(c\). By complements, all unions of \(h\) pairs have color \(c\). Yet the image of every transversal is adjacent to its complement, so \(N_c=0\). The identity with \(D_c=\binom{k}h\) would give \(2^k=(-1)^{h+1} k\binom{k}h\), impossible. The magnitude on the right is larger, since \(k\binom{k}{k/2}/2^k\) equals one at \(k=2\) and increases by a factor \((k+1)/k\) with each increment by two.
* With no fixed letters, use the transpositions themselves. Every transversal goes to its complement and every union of pairs is invariant. Thus any moved color would have \(N_c=D_c=0\), impossible.

In the last case each color occurs \(\lambda_{k-2}=h+1\) times through the union of \(h-1\) pairs. For \(h\) even, this requires at least one invariant extension per color, whereas there are just \(h+1\) invariant extensions in total.

For \(k=18\), fix \(h-2=7\) pairs. On the eleven remaining pairs color every edge by the color obtained by adjoining both endpoint pairs. For each color every vertex degree is even by the preceding count \(\lambda_{16}=10\), since non-invariant extensions occur in twos. Similarly the edge count of each color is odd by \(\lambda_{14}=\binom{22}4/19=385\). Thus every color requires at least three edges, impossible since \(19\cdot3>\binom{11}2\). This proves the odd-order assertions by Cauchy's theorem.

## Prime orders when \(k=16\)

No element of odd prime order \(\ell\) fixes all colors. If its support has at least 16 letters, fill a 16-set from successive whole cycles and then a proper nonempty consecutive interval of one cycle, possible since \(\ell\nmid16\). Otherwise take 15 fixed letters and one moved letter. Either set is adjacent to its image. This proves faithfulness, so \(\ell\le17\).

If there are \(b\) nontrivial cycles, the possible numbers of them in an invariant 15-set are all integers
\[
 \max(0,b-\lfloor17/\ell\rfloor)\le j\le\min(b,\lfloor15/\ell\rfloor),
\]
by considering the complement too. The extension bijection shows that there can be at most one such integer, since the number of fixed letters outside must always be the same. For \(1\le b\le\lfloor32/\ell\rfloor\) this gives the table.

| \(\ell\) | \(b\) | fixed letters | fixed colors |
|---:|---:|---:|---:|
| 3 | 10 | 2 | 2 |
| 5 | 6 | 2 | 2 |
| 7 | 4 | 4 | 3 |
| 11 | 2 | 10 | 6 |
| 13 | 2 | 6 | 4 |
| 17 | 1 | 15 | 0 |

For 11 and 13, put \(r=16-\ell\). Adjoin any \(r\) fixed letters to one specified cycle. These invariant sets must use only the \(r+1\) fixed colors, giving a proper \((r+1)\)-coloring of \(J(2r,r)\), impossible since \(r>1\) is odd.

## The remaining group orders

Suppose there is a 17-cycle. Two such cycles with supports meeting in at least seven letters generate a subgroup moving at most 27 letters. By the table its only possible prime divisor is 17, and \(17^2\nmid32!\), so they generate the same cyclic subgroup. Otherwise two distinct supports \(A,B\) meet in two to six letters. Moving \(B\) by a cycle on \(A\) gives a different support since \(A\cap B\) is nonempty and proper in \(A\). It still contains \(B\setminus A\), returning us to the excluded case. Thus the subgroup of order 17 is unique. Restriction to its support is faithful by the table and embeds \(G\) in the normalizer of a 17-cycle on 17 letters. That normalizer has order \(17\cdot16\), since on \(\mathbb F_{17}\) a permutation conjugating \(x\mapsto x+1\) to \(x\mapsto x+a\) is affine. Hence \(|G|=17\).

Otherwise the action on ordered 5-tuples of distinct letters is free by the table, taking a prime-order power of any nonidentity stabilizer element. Thus \(|G|\mid 32\cdot31\cdot30\cdot29\cdot28\), and the remaining primes give \(|G|\mid105\). Orders 35 and 105 are impossible. Either a Sylow 5-subgroup or a Sylow 7-subgroup would be normal, since the only nontrivial possibilities for their counts, 21 and 15, would together require \(21\cdot4+15\cdot6\) nonidentity elements. The product with a subgroup of the other prime order gives a subgroup of order 35, necessarily cyclic by Sylow's theorems. But a 5-element commuting with a 7-element must preserve and hence fix the four letters fixed by that 7-element. This contradicts the table.

If \(|G|=15\), then \(G\) is cyclic by Sylow's theorems. Its elements of orders three and five fix the same two letters and the same two colors by commutation. The other letter orbits have sizes 15 and 15 and the other color orbit size 15.

If \(|G|=21\), then \(G\) must be nonabelian. Otherwise the two letters fixed by an element of order three would be fixed by the subgroup of order seven too, leaving only two of its four fixed letters for the element of order three to move. Let \(P\) be the normal subgroup of order seven. An element \(s\) of order three acts nontrivially on \(P\) by conjugation, so fixes exactly one point in any \(P\)-orbit of size seven it preserves, by the affine argument above. On the four \(P\)-fixed letters, \(s\) fixes one and cycles three. Hence it preserves exactly one of the four seven-letter orbits and cycles the others. On colors it preserves both seven-element orbits and cycles the three \(P\)-fixed colors. The letter orbits of \(G\) have sizes \(1,3,7,21\) and the color orbits have sizes \(3,7,7\).
