# Fractional disk covers can cost less on four segments

For a nonempty index set \(S\), let \(R_S\) denote the radius of the smallest disk containing all the indicated sets. The fractional program pays \(\sum p_S R_S\), with \(p_S\ge0\) and \(\sum_{S\ni i}p_S\ge1\) at every index. The ordinary cover cost \(H\) is the least sum of disk radii. For finitely many disjoint continua it equals the least partition cost, by merging intersecting disks.

The obstruction left in [the fractional cover calculation](weights.md) occurs on four disjoint segments. Take
\[
 A=[-130,80],\qquad D=[130,144],\qquad
 B=126+\mathrm i[2,32],\qquad C=126+\mathrm i[-32,-2].
\]
Their individual radii in order \(A,B,C,D\) are \(105,15,15,7\). We have
\[
 H=137,\qquad \frac{R_A+R_{ABC}+R_{BD}+R_{CD}}{2H}
       =\frac{235+2\sqrt{337}}{274}<\frac{119}{120}.
\]

In fact \(R_{ABC}=130\) by the disk centered at 0 and the inscribed acute triangle \(-130,126\pm32\mathrm i\) containing 0 in its interior. Also
\[
 R_{BD}=R_{CD}=\tfrac12\sqrt{18^2+32^2}=\sqrt{337}.
\]
The disk on the diameter with endpoints \(126+32\mathrm i\) and \(144\) contains the rectangle with those opposite corners, so covers \(B,D\).

For the ordinary cost use the partition \(ABC|D\). A partition with \(A,D\) together costs at least 137 by their two extreme endpoints. For the other partitions distinguish the cluster of \(A\), using reflection as necessary.

* If \(A\) is alone and \(B,C\) are together, their vertical separation gives at least 32 in addition to 105. Otherwise the cost is at least \(105+15+\sqrt{337}\) or \(105+2\cdot15+7\).
* If that cluster is \(AB\), its horizontal extent gives radius at least 128. The remaining clusters cost at least \(\min(\sqrt{337},15+7)\).
* If that cluster is \(ABC\), the cost is 137.

Thus every partition costs at least 137. Half weight on each of the four sets \(A,ABC,BD,CD\) gives the stated fractional gap, since \(240^2\cdot337<4406^2\). In particular no nonnegative weights \(r_i\) summing to \(H\) satisfy \(\sum_{i\in S}r_i\le R_S\) for all \(S\) here. Summing the four obstructing inequalities would contradict the strict inequality already proved. This example concerns fractional covering only and gives no counterexample to the capacity comparison.
