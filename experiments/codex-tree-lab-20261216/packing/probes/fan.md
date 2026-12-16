# A sharp schedule for two levels of branching

In [the exchange construction](EXCHANGE.md), the alternating schedule permits about $t/4$ long arms in a spider, with ordinary stars allowed at any time. We raise this to $t/3-O(\log(t+2))$. More generally, fix a positive integer $f$ throughout a half graph. Set
$$
 B=2f+3,\qquad N=\left\lfloor\frac{t}{4f+2}\right\rfloor,
 \qquad A_f(t)=2\bigl(N-s_B(N)\bigr),
$$
where $s_B$ denotes the sum of digits in base $B$. Then
$$
 A_f(t)=\frac{t}{2f+1}-O_f(\log(t+2)).
$$

**Online packing theorem.** At each order $2t+1+\delta$, with $\delta=0$ for odd orders and $1$ for even orders, allow either an ordinary star or the following construction.

1. Take a rooted tree $F$ with $t$ edges and height at most two. At most $A_f(t)$ children of its root may have children of their own. Each such vertex may have up to $f$ children.
2. Subdivide every edge exactly once. For even orders attach one direct leaf at the original root.

All these requests pack in the half graph. The current placement can be chosen before seeing later requests. Applying the theorem separately to the two parities gives a packing in the complete graph. As in the exchange construction, an additional strictly removable tree can also be attached under the bound below.

For $f=1$ the second option is a spider with $m\le A_1(t)$ arms of length four, $t-2m$ arms of length two and $\delta$ direct leaves. At $t=300,3000,30000$, this permits $96,992,9992$ long arms respectively. For $f=2$ one can have up to $t/5-O(\log(t+2))$ doubly branching children of the original root. In general up to $ft/(2f+1)-O_f(\log(t+2))$ vertices of $F$ can be at depth two. The elementary formula pays a small-order penalty, so the earlier schedules remain useful.

We prove that the coefficient $1/(2f+1)$ for the number of parents is best possible among the fixed tables defined below. The upper bound concerns this method alone.

## Turning the exchange conditions into a table

Write $j$ for the current column, $r$ for the number of preceding row deletions and $t=Q-j-r$, using the exchange notation. If row $b$ represents a child of the root with children of its own, call it a parent row. Its backward position is $p=Q-j-b$. The row $i=b-g$ for one of its children, called a tip, has position $p+g$. The exchange targets a future leaf slot in row $i$ of column $j+g$, whose backward position there is again $p$.

A **fixed table** gives each column $j\ge0$ a collection of groups. A group specifies one parent position $p\ge0$ and $f$ distinct positive gaps $g$. Use integer positions and gaps. Require the following properties.

* Within each column all parent positions and all tip positions $p+g$ are distinct from each other. Gaps are distinct across all groups of that column.
* Target slots $(p,j+g)$ are distinct globally and disjoint from all parent slots $(p,j)$.

Use any groups having every tip position below $t$. Give each depth-one vertex with children a group and use as many of its tips as needed. Fill unused rows with the other children of the root. These rules imply the three exchange conditions. Each parent keeps its original leaf slot, every exchange uses an untouched future slot and no two exchanges send the current hub to the same future column. Deleting a row for a star simply discards any pending changes in that row.

## Constructing the table

For each scale $J=B^e$ with $e\ge1$, set $a=J/B$. For every integer $h\ge0$ use a block with offsets
$$
 P=2h(f+1)J,\qquad G=2hfJ .
$$
Reduce modulo $J$ using representatives $0,\ldots,J-1$. For a given column $j$, put
$$
 s_+=(a-j)\bmod J,\qquad s_-=(-a-j)\bmod J,
 \qquad C=\mathbf1_{s_->s_+}.
$$
Thus $s_--s_+=CJ-2a$.

Use indices $v=0,1$, $k=0,\ldots,f$, and a sign $+$ or $-$ to specify the $4(f+1)$ parent positions
$$
 p=P+\bigl(k+v(f+1)\bigr)J+s_{\pm}.
$$
The following rule assigns the gaps. For each $k,v$, take both sides $w=0,1$ and all $l=1,\ldots,f$. Set $y=(2l+w)a$. Choose the minus sign when

* $w=0$ and $k<l$, or
* $w=1$ and $k>f-l$.

Otherwise choose plus. Write $\eta=1$ for minus and $0$ for plus, and $x=(-1)^\eta a$. Assign to the indicated parent the gap
$$
 g=G+y-x+LJ,
$$
using this integer shift.

| Case | $L$ |
|---|---|
| $w=1$ | $k-\eta+vf$ |
| $w=0$, $C=0$ | $k-1+\eta+vf$ |
| $w=0$, $C=1$, minus | $k+f-l+(1-v)f$ |
| $w=0$, $C=1$, plus | $k-l+vf$ |

For each $k,v$ there are $f-k$ minus signs on side zero and $k$ on side one. Thus each parent receives exactly $f$ gaps. In every case $0\le L<2f$.

## Why the entries fit

**Separating scales.** Both $p+j$ and $p+j+g$ are divisible by $a$ but not by $J$. In base $B$, the least significant nonzero digit of the former is $1$ or $B-1$, and that of the latter lies between $2$ and $B-2$. Indeed these numbers are congruent to $x$ and $y$ modulo $J$, respectively. Also $g$ is divisible by $a$ but not by $J$. These divisibilities separate the scales even when $B$ is composite. No tip or target can be a parent.

**Separating blocks.** Within one scale the intervals
$$
 [P,P+2(f+1)J),\quad(G,G+2fJ),\quad(P+G,P+G+(4f+2)J)
$$
contain the parents, gaps and tips respectively. Thus different $h$ cannot collide for any one kind of entry. Parent positions within the block are distinct since $s_+\ne s_-$.

**Target slots.** If two exchanges have the same target, the coordinate sum of that target fixes the scale and the value $y$ modulo $J$, hence $w,l$. Its position $p$ fixes $h,k,v$. Now the sign is determined, and $j\equiv x-p\pmod J$ determines the source column modulo $J$. This fixes $C$ and hence the gap. The common target column then fixes the exact source column.

**Gaps.** The residues $y-x$ on side $w$ are $(2i+1+w)a$ with $0\le i\le f$. Fix one residue. It comes from the minus sign at $l=i$ and the plus sign at $l=i+1$, omitting out-of-range cases.

* On side one these choices have $k>f-i$ and $k<f-i$ respectively. The numbers $k-\eta$ cover $0,\ldots,f-1$ once.
* On side zero the choices have $k<i$ and $k>i$ respectively. If $C=0$, the numbers $k-1+\eta$ cover $0,\ldots,f-1$ once. If $C=1$, the minus indices give $k+f-i$ in $[f-i,f)$ and the plus indices give $k-i-1$ in $[0,f-i)$.

In each case the two values of $v$ give every shift $0,\ldots,2f-1$ exactly once. All gaps are distinct.

**Tips.** As $p+g+j\equiv y\pmod J$, only equal $w,l$ need comparison. Subtract the common offset $P+G+s_++y-a$ from $p+g$ and divide by $J$. The answer is
$$
 k+v(f+1)+L+C\eta.
$$
For $w=1$ this is $2k+v(2f+1)+(C-1)\eta$. For $w=0$ and $C=0$ it is $2k+v(2f+1)-1+\eta$. Both lists are strictly increasing in $k$ for fixed $v$, and the two $v$ ranges are disjoint.

For $w=0$ and $C=1$ the two formulas become
$$
 \begin{cases}
 2k+2f-l+1+v & (k<l),\\
 2k-l+v(2f+1) & (k\ge l).
 \end{cases}
$$
Within either line the two $v$ values give opposite parities. Comparing the lines for the same $v$ also gives opposite parities. With $v=0$ on the first line and $v=1$ on the second, equality would require equal $k$, which is excluded. In the other direction the first line is larger even comparing $k=0$ to $k=f$. This completes the proof of the table.

## Counting groups

Use just the blocks with $(4f+2)(h+1)J\le t$. Their number of groups is
$$
 4(f+1)\sum_{e\ge1}\left\lfloor\frac{N}{B^e}\right\rfloor
 =2(N-s_B(N)).
$$
Expand $N$ in base $B$ and sum a geometric progression for each digit. This proves the stated bound.

For the attachment from the exchange argument, use $u(t)\le a'\le t$ rows for $F$ and take the strictly removable attachment of order $2t+1+\delta-2a'$ with the required root. As there, take $t-u(t)$ nondecreasing in $t$. Require $p\ge t-u(t)$ so every parent row $b$ is at most $r+u(t)$. Keeping just complete blocks with $P\ge t-u(t)$ permits at least
$$
4(f+1)\sum_{e\ge1}\max\left\{0,
 \left\lfloor\frac{N}{B^e}\right\rfloor
 -\left\lceil\frac{t-u(t)}{2(f+1)B^e}\right\rceil\right\}
\ \ge\ \frac{t}{2f+1}-\frac{t-u(t)}{f+1}-O_f(\log(t+2))
$$
parents. Individual surviving groups may also be used.

## Reserving an arbitrary suffix

Choose a fixed threshold $T$. Throughout the stages $t>T$, use only groups with $p\ge T$, equivalently the preceding cutoff with $u(t)=\max(0,t-T)$. When the process reaches $t=T$ no pending change can remain. Indeed a pending target in row $i>r$ at column $k\ge j$ would have backward position $Q-k-i<Q-j-r=T$, contrary to the cutoff. The surviving array is therefore exactly a half graph up to relabeling. One can switch at that point to any proof valid on that smaller host.

In particular, take $T=8$ for the odd half and $T=7$ for the even half. Combining with the order-17 certificate allows **completely arbitrary trees of orders at most 17** after the constrained larger requests. The leading coefficient of the bound above is unchanged. Only the earlier phase is claimed to be online, since the smaller certificate may use the full suffix.

## Optimal coefficient for fixed tables

Suppose a fixed table offers at least $d t$ whole groups with all tips below $t$ for all columns and all sufficiently large $t$, with $d>0$. In each column select the first $m$ groups by increasing largest tip. The $i$th largest-tip value in this order is at most $i/d+O(1)$ uniformly, by taking $t=\lceil i/d\rceil$ or the starting threshold. Hence the sum of all tip positions is at most $fm^2/(2d)+O_f(m)$. The $fm$ distinct positive gaps sum to at least $fm(fm+1)/2$.

Average over columns $0,\ldots,R-1$ and send $R$ to infinity with $m$ fixed. For each $p$, every selected parent occupies a slot and reserves $f$ other slots at that position. All these slots are disjoint, and their columns are at most $R+O_d(m+1)$ because the gaps never exceed the tip positions. Thus at most $(R+O_d(m+1))/(f+1)$ selected parents have this position. Put $M=(f+1)m$. Summing $p\ge M-(M-p)_+$ gives an average parent sum of at least
$$
 mM-\frac1{f+1}\sum_{p=0}^{M-1}(M-p)
 =\frac{(f+1)m^2-m}{2}
$$
in the limit inferior. Multiply by $f$ and add the gap sum. The average tip sum is at least $f(2f+1)m^2/2$. Letting $m$ tend to infinity proves $d\le1/(2f+1)$. Taking any smaller $d$ bounds the uniform lower limiting density as well. The argument leaves open what can be achieved by schedules depending on the history or using more general exchanges.

## Checks

Run `python3 -IBO fan.py` with the exchange program alongside it. It checks 5,395,392 individual entries over periods at the first two scales for $1\le f\le16$. It then passes the new row assignments to the existing physical-edge replay for orders 900 and 901 and $f=1,2,3,5$. At each setting it checks full groups at every step, then a mixture of ordinary stars, partial groups and varying strict attachments. The proof does not depend on these finite tests.
