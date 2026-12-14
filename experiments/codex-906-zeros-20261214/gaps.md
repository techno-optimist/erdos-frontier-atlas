# Arbitrary rises and falls in the requested zero count

There is an exact extension of [the schedule theorem](schedules.md) for counts in a fixed disk. Here the positive numbers $V_n$ need only tend to infinity. Put
$$
 W_j^{(A)}=\max_{0\le i\le j}\{V_i-A(j-i)\},\qquad
 P_W(r)=\log\sup_{k\ge0}\frac{r^k}{k!}\prod_{j<k}W_j .
$$
The sequence $W^{(A)}$ is the least majorant of $V$ that can fall by at most $A$ per step.

**Theorem.** Given any finite positive envelope $G$, there exists a transcendental entire $f$ with $\log M_f(r)\le G(r)$ eventually, having at least $c V_n$ zeros of $f^{(n)}$ counted with multiplicity in some fixed disk $|z|\le K$ for all large $n$, if and only if
$$
 \text{for some }A,a>0,\qquad P_{W^{(A)}}(ar)\le G(r)
 \quad\text{for all large }r.                                        \tag{1}
$$
One may insist on real coefficients and simple zeros throughout all derivatives. No distribution in smaller disks is asserted.

The need for the extra majorant is explained in [the variance argument](drops.md). We prove sufficiency. For a nondecreasing sequence the majorant coincides with $V$ and the stronger conclusion of [the schedule theorem](schedules.md) is available.

## 1. A sparse series

Abbreviate $W=W^{(A)}$ and let
$$
 b=a/4,\qquad A_k=b^k\prod_{i<k}W_i,\qquad
 0<\delta\le\min(1/16,1/(16A)).
$$
Starting at $E_0=0$, set
$$
 E_{m+1}=E_m+\max(1,\lfloor \delta W_{E_m}\rfloor),\qquad
 f_0(z)=\sum_{m\ge0} A_{E_m}\frac{z^{E_m}}{E_m!}.
$$
As in [Section 2 of the schedule proof](schedules.md#2-a-collection-of-exponential-series), (1) gives an entire series with absolute majorant $o(e^{G(r)})$, and $G(r)/r\to\infty$.

Fix large $n$. On $|z|=r$ with $1\le br\le2$ the term of $f_0^{(n)}$ at index $j\ge0$ has absolute value
$$
 t_j=A_{n+j}r^j/j!\qquad\text{if }k=n+j\in\{E_m\}.
$$
We always restrict to these indices. All relevant consecutive retained degrees $p,p+d$, including the pair straddling $n$, satisfy
$$
 \tfrac12\delta W_p\le d\le\delta W_p,\qquad
 W_i\ge(15/16)W_p\quad(p\le i\le p+d),                                \tag{2}
$$
because $W_i\to\infty$ and $W_i\ge W_p-A(i-p)$. In particular the first retained term is at least $A_n$. Indeed if its index $j>0$, the product from $n$ to $n+j-1$ has each factor at least $(15/16)W_p\ge j$, with $p<n$ the preceding retained degree.

## 2. Discarding two kinds of small terms

Call a retained index eligible when
$$
 j\ge\delta W_n,\qquad W_{n+j}\ge j/32.
$$
Ineligible terms together have size at most $3/10$ of the sum of all absolute values, throughout the stated interval of radii.

First suppose $j<\delta W_n$. Then $W_k\ge (15/16)W_n$, and for the gap $d$ after $k$ we have $j+d\le3\delta W_k$. By (2)
$$
 \frac{t_{j+d}}{t_j}\ge\left(\frac{15}{48\delta}\right)^d\ge5.
$$
Successors are distinct, so the sum of these small terms is at most one fifth of the total.

Next suppose $W_k<j/32$. For the gap $d$ preceding $k$, (2) gives
$d\le (16/15)\delta W_k<j/480$ and thus $j-d\ge0$. Each $W_i$ for $k-d\le i\le k$ is at most $W_k+Ad\le(16/15)W_k$ by the fall bound. Thus
$$
 \frac{t_j}{t_{j-d}}
 \le\left(\frac{2(16/15)W_k}{j-d+1}\right)^d<1/10 .
$$
Predecessors are distinct, giving the remaining tenth. This argument covers even a huge upward jump immediately after an ineligible term.

## 3. Finding a circle with a dominant term

Eligible indices exceed a lower bound tending to infinity. Each is followed by a gap of length at least $\delta j/64$ by (2). Hence they form a sequence with successive ratios at least $1+\delta/64$, and the distance from each eligible $j$ to any other eligible index is at least $\gamma j$, where $\gamma=\delta/128$.

Use the variable $x=\log(br)\in[0,\log 2]$. The upper envelope of $\log t_j$ over eligible indices is locally finite by convergence of the absolute series at a larger radius. Each term wins on an interval, possibly empty. Delete from each nonempty winning interval its points within
$$
 h_j=\frac{3\log j}{\gamma j}
$$
of either endpoint. The total length removed is $o(1)$ as $n\to\infty$, by geometric separation of eligible indices and $j\ge\delta W_n\to\infty$. Thus there is an $x$ remaining, with winner $j$. For any other eligible $i$, comparison at $x\pm h_j$ gives
$$
 t_i/t_j\le e^{-|i-j|h_j}.
$$
The sum of these ratios is at most $2j^{-3}/(1-e^{-h_j})=o(1)$. Including all ineligible terms, the total sum of absolute values is at most $(10/7)(1+o(1))t_j$. Thus $t_j$ beats the sum of the rest by a fixed fraction of itself, and $t_j\ge (7/10-o(1))A_n$.

By Rouché's theorem there are exactly $j\ge\delta W_n\ge\delta V_n$ zeros inside the chosen circle, which is contained in $|z|\le 2/b$. This remains true if $f_0$ is replaced by $f_0+\varepsilon e^z$, $|\varepsilon|\le1$, since $A_n\to\infty$ and the radii are bounded. The same countable-exception argument as in [the real construction](schedules.md#5-real-coefficients-and-simple-zeros-everywhere) gives real $\varepsilon$ for which all zeros of all derivatives are simple. Here the infinite gaps alone ensure no derivative of $f_0$ satisfies $g'=g$. This proves sufficiency.
