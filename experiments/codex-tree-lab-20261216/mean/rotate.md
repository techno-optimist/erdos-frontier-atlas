# The crossover when the degree limit grows

Write $L=\log\lambda$, $a=\alpha(T)$ and $\mu=\mu_\lambda(T)$, with natural logarithms and weights $\lambda^{|I|}$ on independent sets. Allow a cap $\Delta=d+1\ge3$ that may vary arbitrarily with $\lambda$, including no cap. Put
$$
 t_0=1,\quad t_{j+1}=1+t_j^d,\quad
 c_d=\lim_{j\to\infty}d^{-j}\log t_j,\quad h_d=(d-1)c_d .
$$
Use $c_\infty=0$, $h_\infty=b=\log2$. Let $D_\Delta(\lambda)$ be the supremum of $1-\mu/a$ over all nonempty finite forests under the cap.

**Theorem.** Uniformly in $\Delta\ge3$ as $L\to\infty$,
$$
   D_\Delta(\lambda)
      =\min\left\{\frac{h_d}{L-c_d},\frac{b}{L+b}\right\}
        +O\left(\frac{\log L}{L^3}\right).                          \tag{1}
$$
The same estimate holds for the upper or lower limit as $n\to\infty$ of the maximum over connected trees of order $n$. For each $L$ this order limit is taken with its cap fixed.

In particular if $L/d\to x<\infty$, the formula becomes
$$
       D_\Delta(\lambda)
             =\frac{b}{L}-\frac{b\max\{b,x\}}{L^2}+o(L^{-2}).
$$
The crossover is at a degree limit of about $\log_2\lambda$. At larger degrees the unrestricted second term already applies. For finite fixed $d$ the sharper error in [the branching construction](stack.md) applies.

The upper estimates in (1) are given by the [two-state induction](field.md) and the [maximal-set encoding](hub.md). We give the uniform lower estimates. All constructions can use a single tree of order polynomial in $L$. Sections 1–3 alone give an error $O((\log L)/L^{9/4})$. The appendix improves it to the stated bound.

## 1. Small and moderate caps

For $2\le d\le L^{1/4}$ use the construction in [stack.md](stack.md), adjusting only the height of its top tree. We record the uniformity details. From the series for $c_d$,
$$
       (1-1/d)b\le h_d\le (1-1/d)b+2^{-d}/d.                        \tag{2}
$$
Thus $b-h_d\gg1/d$, so the first entry of the minimum in (1) is smaller in this range.

As there, choose the largest $m$ such that $D=d^m\le L/(8(d+1))$. Here $D\gg L^{1/2}$, $D/d\gg L^{1/4}$, and $z_*=L/(d+1)\gg L^{3/4}$. Use the same two terminals of orders $2N-1$ with $h_d N+c_d$ bracketing $d z_*$ and size step $D$ in $N$. Each has $N=O(L)$. The numbers of complete blocks and internal vertices used in either terminal are at most $N$. Since $t_m\ge2^{D/d}$, all log errors from the block approximation in (1) of that proof are smaller than any inverse power of $L$. The same holds for the odds errors in (2) there, by $S_N\ll\exp(h_d N)$ with the [uniform growth constant](last_mean.md) and $h_dN+c_d\le L-7z_*/8$.

Take the smallest odd height giving $K\ge L^4$ terminal positions in the top tree. Thus $K\le d^2 L^4$. The balanced rounding and the estimate $h_dD\le z_*/8$ give the same propagation with total errors still smaller than any inverse power, even if at most two terminal marks are forbidden and contribute bounded shifts. The shortfall on the alternating event is $(dK-1)/(d+1)\asymp K$. The formula for $h_d a$ in §3 of that proof has an absolute $O(L)$ remainder by the exact counting identities and rounding error at most $h_dD$. Thus the normalized deficit is at least $h_d/(L-c_d)-O(L^{-5})$ uniformly. The argument with marks carries over to connected orders.

## 2. Large caps and a path of stars

Now $d>L^{1/4}$. Put
$$
      B=24\log L,\qquad
      D=\min\{d,\lfloor(L-8B)/b\rfloor\},\qquad
      A=L-Db,\qquad P=(D-1)b.
$$
Both $A$ and $P$ are at least $8B$ for sufficiently large $L$, and $D\gg L^{1/4}$. Use a star with $D$ arms, each edge subdivided once, rooted at its center. A single arm below a center has field $\log(1+R)=\log(2-1/(1+\lambda))=b+O(e^{-L})$, with $R$ the occupation odds at its first vertex. The center field is then very close to $A$. The construction below will prescribe approximate fields at every center and connecting vertex.

Begin with one such star of center $C_0$ and set $U_0=A$. For $i=1,\ldots,J=\lceil L^4\rceil$ take a new vertex $Q_i$ above $C_{i-1}$ and add $b_i$ fresh stars as further children of $Q_i$. Put a new center $C_i$ above $Q_i$, with $D-1-r_i$ additional subdivided arms of its own. Finally put a single new root $Q_{J+1}$ above $C_J$. All added edges join the indicated roots directly.

To choose the integers, rotate the previous field by $-P$ modulo $A$. More precisely choose the unique $b_i$ such that
$$
                 -B\le T_i=U_{i-1}-P+b_i A<A-B .
$$
If $T_i\ge B$ take $r_i=0$. Otherwise take $r_i=\lceil(B-T_i)/b\rceil$. Set
$$
                V_i=L-U_{i-1}-b_i A=A+b-T_i,\qquad
                U_i=T_i+r_i b=L-V_i-(D-1-r_i)b .
$$
These are the intended fields at $Q_i$ and $C_i$ respectively. At every step $B\le U_i<A-B$, $V_i\ge B$. Also $0\le b_i\le1+P/A\le D-1$ by the defining interval and $P\ge8B$. Since $r_i\le 2B/b+1<D-1$, all degrees are at most $D+1$. The last field $V_*=L-U_J$ is at least $B$.

The adjustment at a near-boundary step costs few arms in total. Indeed $r_i>0$ implies $U_i\le B+b$, so at the next step $U_i-P<-B$ and $b_{i+1}\ge1$. Consequently, with $k=\sum_i b_i$ and $r=\sum_i r_i$,
$$
          r\le(2B/b+1)(k+1),\qquad
          k A=JP+U_J-A-rb .                                        \tag{3}
$$
In particular $k\gg JP/L$ by the two bounds together.

## 3. Propagation and shortfall

The actual field at a vertex is $\log(1+\exp(L-\sum_w z_w))$ in terms of its child fields $z_w$. At every center and $Q$ vertex the intended affine value is at least $B$. There are $O(L^6)$ vertices, since $J=O(L^4)$ and $D=O(L)$. The sum of the arm errors $O(e^{-L})$ and affine approximation errors $O(e^{-B/2})$ over them is $o(1)$. Formally, if accumulated errors so far are less than $B/2$, the exponent argument is at least $B/2$, so the next error beyond the affine update is at most $e^{-B/2}$. Errors propagate by summation of absolute values on disjoint subtrees. This proves the bound by induction. The argument also permits at most two forbidden internal arm vertices, changing their input fields by at most $b$ each.

Given a vacant parent, the vacancy probability of any of the centers and $Q$ vertices is at most $e^{-B/2}$. This also holds for the root. Since the two types alternate and an occupied parent forces vacancy, the probability that all $Q$ vertices are occupied and all centers vacant is at least $1-O(L^{-6})$.

Let $M=1+J+k$ count all centers, including those in the fresh stars, and $S=D(1+k)+(D-1)J-r$ count all arms. The independence number is $a=M+S$, attained by all centers and all tips. Indeed, working up the tree, each center is required to attain the maximum in its own descendant tree, whereas each $Q$ can be vacant at the maximum, by the gain recursion of [the two-state argument](field.md). On the displayed probable event the size is at most $J+1+S$, so the shortfall is at least $k$.

By (3) the final affine field satisfies $V_*=Sb-kL$. Thus
$$
   \frac{ab}{k}=L+\frac{Mb}{k}+\frac{V_*}{k},\qquad
   \frac{Mb}{k}=b(1+A/P)+O(B/D)
                    =\frac{L-b}{D-1}+O(B/D).
$$
For the middle estimate divide (3) by $Pk$ and use $r=O(Bk)$, $|U_J-A|\le L$, $k\gg JP/L$. These bounds absorb $V_*/k\le L/k$ as well. If $D=d$ the term $(L-b)/(D-1)$ is at least $b$. If $D<d$ it is $b+O(B/L)$. Also by (2)
$$
                 \frac{b}{h_d}(L-c_d)
                    =L+\frac{L-b}{d-1}+O(L2^{-d})
$$
with the fraction on the right taken as zero at infinite $d$. The normalized deficit is at least $(1-O(L^{-6}))k/a$. This proves the estimate with error $O(B/(DL^2))$, sufficient for (1) when $d\ge L/(8b)$.

Finally join copies using internal arm vertices as marks, each used at most once. Taking centers and tips still gives additive maximum sizes. Each copy conditional on the exterior has at most two forbidden marks, so the same estimates hold. As in [the branching construction](stack.md), a leftover path at one end reaches every sufficiently large order at fixed activity, establishing the connected version.

## Appendix. No lost arms in the middle range

Suppose $L^{1/4}<d\le L/(8b)$. Now $D=d$, $A\ge7L/8$ and $8B\le P<L/8$ for large $L$. A binary merge avoids the need to discard arms. We use the affine fields of §2.

* Start with a fresh subdivided star of field $A$. A unary step adds a parent $Q$ above the current center and a new center with $d-1$ arms above $Q$. If the old field is $u$, the new fields are $L-u$ at $Q$ and $u-P$ at the center. Repeat until the center field is in $[2P,3P)$. Throughout, the $Q$ fields are at least $L-A=db$.
* Merge two such outputs of fields $u_1,u_2$ by a common parent $Q$ and a new center with $d-1$ arms above $Q$. The new fields are $L-u_1-u_2\ge L-6P$ and $u_1+u_2-P\in[3P,5P)$. One or two unary steps bring the output back to $[2P,3P)$.
* Use $k+1$ starting stars with $k=\lceil L^4\rceil$, combining their outputs one at a time. End with a single new root $Q$ above the final center.

Let $J$ count all unary and binary steps, $U$ be the final center field and $V_*=L-U$. Here $J=O(kL/P)=O(L^5)$, so the total order is $O(L^6)$. All affine fields at centers and $Q$ vertices are at least $B$. Thus the propagation, probability, and joining estimates in §3 still apply.

Each merge sums its inputs and subtracts $P$, and a unary step subtracts $P$ from its sole input. Thus $U=(1+k)A-JP$. The counts of centers and arms are $M=1+k+J$ and $S=d(1+k)+(d-1)J$. As before $a=M+S$, the shortfall is at least $k$ on the alternating event, and $V_*=Sb-kL$. This gives
$$
        \frac{ab}{k}=L+\frac{L-b}{d-1}+O(L/k).
$$
Since $k\ge L^4$ and $L2^{-d}$ is smaller than any inverse power of $L$, this suffices for (1).
