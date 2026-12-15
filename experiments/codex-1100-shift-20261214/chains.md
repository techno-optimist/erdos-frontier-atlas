# Optimal growth for binary and ternary chains

Let $\lambda$ denote the root from [overlap.md](overlap.md), and put
$\theta=\lambda^{1/6}=1.6382603484\ldots$. We show that the lower
bound there has the **exact exponential rate** in a class allowing
arbitrary changes of radix, independently chosen secondary signs and
a sublinear number of arbitrary additional atoms. The unrestricted
growth rate $\gamma$ may be higher.

## 1. The class and the bound

Choose any string of digits, indexed from low to high. Each digit
has $m_j\in\{1,2\}$ bits and radix $r_j=m_j+1$. Write
$$
  R_j=\prod_{i<j}r_i,\qquad k_j=\sum_{i<j}m_i,\qquad
  k=\sum_jm_j,\qquad Q=2^k.
$$
The weights of the ordinary atoms at position $j$ are
$$
             2Q R_j2^i+\epsilon_{ji}2^{k_j+i}
             \qquad(0\le i<m_j),\qquad \epsilon_{ji}\in\{-1,1\}.
$$
Adjoin $s$ more atoms of arbitrary positive real weights, assuming
that all subset sums are distinct. The number of disjoint consecutive
subset pairs is
$$
                          O(3^s\theta^k) .                       \tag{1}
$$
The constant is absolute. In particular the maximum over systems of
$n$ atoms with at most one additional atom is $\Theta(\theta^n)$.
Allowing up to $s(n)=o(n)$ additional atoms with $s(n)\ge1$ leaves
the exponential rate unchanged.

To see the lower bound, group four one-bit digits and a two-bit digit
in that order. The leading multipliers within the group are
$1,2,4,8,16,32$, the product radix is 48 and the secondary signs can
be alternated. Thus [overlap.md](overlap.md) applies with its single
special atom. For every large $n$, take $\lfloor(n-1)/6\rfloor$
groups, adding up to five one-bit digits at the high end. Use the new
$Q$ also in $2QT-Q$ for the special weight. Each counted loop in that
proof has $X,Z<48^{\lfloor(n-1)/6\rfloor}=R$ and terminal flags zero.
In particular $Z+R>S$ for the unpadded ordinary leading total $S$,
since ordinary leading values fill $[0,S]$ by the argument below.
Thus $X+T=S-Z<R$. Neither of the two leading fibers in this boundary
can have acquired a new representation from the padding. The special
block still immediately precedes the ordinary block at the same label.
This gives the lower bound for all large $n$.

## 2. A uniform bound on translated fibers

For an ordinary subset write its sum as $2QX+b$, where $X$ is its
leading value and $b$ its signed binary secondary value. The width
of the secondary range is $Q-1$. Higher bits have priority. The
leading values of the low prefix before position $j$ are exactly
the integers from 0 through
$$
       S_j=\sum_{i<j}(2^{m_i}-1)R_i,\qquad
                       R_j-1\le S_j\le 2R_j-2.
$$
This follows by induction. At a step with radix $r$ the prefix interval
is translated by all $nR_j$ for $0\le n\le 2^{m_j}-1$, leaving no gap.
The upper bound follows from $2^{m_j}-1\le 2r-2$.

For any fixed integer $d$, count leading values $X$ for which the
$b$-maximizer at $X$ and the $b$-minimizer at $X+d$ exist and are
disjoint. We claim the count is $O(\theta^k)$ uniformly in $d$
and the chain. Let $S$ be the total leading sum and $D(X)$ the
maximizer at $X$. Complementation converts this into the count of
solutions of
$$
                 X+Z=W=S-d,\qquad D(X)\subseteq D(Z).            \tag{2}
$$
We may suppose $W\ge0$. Use only the low digits of $W$, placing no
restriction on its part beyond the full chain.

At a low prefix of a representation, let $x_0$ be the residue of
the target $X$ modulo $R_j$, between 0 and $R_j-1$. The actual
prefix leading value is $x_0+cR_j$ for $c\in\{0,1\}$. Carry 0 is
always possible. Let $f$ flag whether carry 1 is also possible. The
states $(f,c)$ are
$$
                      N=(0,0),\quad L=(1,0),\quad H=(1,1).
$$
In order $L,N,H$ their actual prefix values range in the disjoint
intervals
$$
             [0,S_j-R_j],\quad [S_j-R_j+1,R_j-1],\quad [R_j,S_j].
$$
Some may be empty. Inclusion in (2) requires the first prefix sum
to be at most the second, so retain just the state pairs in this order
$$
                 (N,N),(L,N),(N,H),(L,H),(L,L),(H,H).
$$
Use these six with addition carry 0, followed by the same six with
addition carry 1.

The transfer $M(m,h,t)$ at a position is indexed by its bit count
$m$, the mask $h$ with a 1 at each negative secondary sign, and
the next digit $t$ of $W$ in radix $r=m+1$. Start with a zero
matrix and use the following rule from each source state with
addition carry $i$.

1. For each $x=0,\ldots,r-1$ set $y=(t-i-x)\bmod r$ and put
   $i'=(x+y+i-t)/r$. These are the two target digits and the next
   addition carry.
2. For the first word set $s_0=2^m-1$. The next feasibility flag is
   $f'=[x\le s_0-r+f]$, since a digit for outgoing carry 1 has the
   form $x+r-e$ with $0\le e\le f$. For each $0\le c'\le f'$
   choose the $e$ that maximizes $n\mathbin{\rm xor}h$ for
   $n=x+rc'-e$ subject to $0\le e\le f$, $0\le n\le s_0$. Keep
   this move to $(f',c')$ only if $e=c$. Use the same rule for
   the other word on $y$.
3. For each resulting pair of moves, if the chosen first digit is
   bitwise contained in the second and the new state pair is one of
   the six retained pairs, increment the entry to that destination
   with addition carry $i'$ by 1.

Here maximizing the masked digit maximizes its secondary contribution,
up to an additive constant. At a fixed prefix residue and outgoing
carry, the digit has priority over all lower bits. Thus the maximizing
representation necessarily uses this unique predecessor, even with
higher bits fixed. Every solution gives a path starting in state 0,
using zero-based indices, and distinct $X$ give different paths when
parallel transitions are distinguished. Indeed the digits $x$ and the
terminal representation carry recover $X$. We can upper bound by all
paths from state 0, with no terminal condition.

## 3. A finite invariant set

There are 16 transfers in lexicographic order of $(m,h,t)$, allowing
all $0\le h<2^m$ and $0\le t\le m$. Number them in hexadecimal from
0 to f. Normalize each transfer by $G=\theta^{-m}M$. The certificate
[chains.txt](chains.txt) gives 242 nonnegative row vectors $v_i$
and verifies, for every normalized generator $G$,
$$
             v_i G\le \sum_j p_j v_j,\qquad
             p_j\ge0,\qquad\sum_jp_j\le1                       \tag{3}
$$
coordinatewise, with coefficients depending on $i,G$. Since the
generators are nonnegative, all nonnegative rows bounded above by
such subconvex combinations form a bounded invariant set. It contains
the first unit row, dominated by $v_0$. Therefore the unrestricted
terminal path count after $k$ bits is $O(\theta^k)$ as claimed.

Here is the full encoding and verification procedure. Put
$z=\theta^{-1}$. The first 242 lines are labels, starting with A or B
and followed by up to eight hexadecimal digits giving normalized
generators to apply on the right in order. Row A has entries at
indices $0,1,2,6$ equal to
$$
         16(7-8z^6+6z^{12},\ 13-12z^6+2z^{12},\
                    11+2z^6,\ 4-z^6-8z^{12}),
$$
and zero elsewhere. Row B reverses those four values. These are
fixed respectively by the products 0303c and 30309. The first product
corresponds to the six-bit construction. Starting from the two fixed
rows and seeking new rows outside the current downward convex hull
was a way to find the certificate. Its verification requires no
optimization.

The next 3,872 lines, ordered first by row and then by generator,
are witnesses to (3). A single integer denotes a row of weight 1.
Otherwise each consecutive pair denotes a row index and its weight
in millionths. Indices start at 0. Run

~~~~
python3 -IB chains.py
~~~~

The [checker](chains.py) uses only integer arithmetic. Factoring out
$\lambda-1$ in the quartic gives $\lambda^3-20\lambda^2+13\lambda-2=0$.
Thus $1-20z^6+13z^{12}-2z^{18}=0$, a polynomial strictly decreasing
on $[0.60,0.62]$ with opposite signs at the endpoints. The root in
this interval is the required $z$ by the enclosure of $\lambda$.
For tests of equality it suffices to reduce powers at degree 18 by
this identity, checking all divisions by 2 exactly. For inequalities
bracket $z$ between consecutive multiples of $10^{-30}$ by bisection,
bounding each power using the endpoints according to the sign of
its coefficient. The program checks 2,258 single-row bounds and 1,614
others using at most six rows and total mass at most $999976/10^6$.
It also requires rejection of a corrupted first witness.

## 4. From fixed shifts to all adjacent pairs

Fix the memberships of the $s$ extra atoms in a disjoint ordered
pair, with at most $3^s$ choices, and let $a$ be their fixed
contribution to the second sum minus the first. Let the actual
positive gap be
$$
               \Delta=a+2Qd+b_B-b_A
$$
for ordinary subsets $A,B$, where $d$ is the difference of their
leading values. In each translate of the full ordinary order every
consecutive gap is less than $3Q$, by the full interval of leading
values and the secondary width. Thus if $\Delta\ge3Q$ the first
endpoint must be last in its translate and the second first in its
translate. This accounts for at most one pair. Otherwise $|b_B-b_A|<Q$
and $0<\Delta<3Q$ allow only a bounded number of integers $d$.

Choose a low prefix of $\ell$ bits, ending at a digit boundary, with
$$
                       2^\ell-1<\Delta<4\cdot2^\ell.
$$
Indeed, take the longest prefix with $2^\ell\le\Delta$ if $\Delta\ge1$,
or the empty prefix otherwise. Successive possible lengths differ
by at most 2 and we already have $\Delta<3Q$.

The upper bits contribute $2^\ell u$ to $b_B-b_A$ for an integer
$u$. The lower bits contribute less than $2^\ell$ in absolute value.
For fixed $\ell,a,d$, the gap bounds leave only a bounded number
of possible $u$. The disjoint upper memberships, accounting for
the fixed secondary signs, are exactly signed binary representations
$$
               u=\sum_{i=0}^{k-\ell-1}e_i2^i,\qquad e_i\in\{-1,0,1\}.
$$
Their count is $O(\varphi^{k-\ell})$, where $\varphi=(1+\sqrt5)/2$.
For completeness, if $C_n(v)$ counts such representations of length
$n$ then
$$
 C_{n+1}(2v)=C_n(v),\qquad C_{n+1}(2v+1)=C_n(v)+C_n(v+1).
$$
Starting with $C_0(v)=[v=0]$, every pair of consecutive counts, sorted
in decreasing order, is bounded by $(F_{n+1},F_n)$ with $F_0=0,F_1=1$.
The recursion proves this by induction.

Once the upper memberships are fixed, the leading difference for
the low prefix is fixed. In its own low leading fiber the first
endpoint must maximize the secondary value, since any improvement
would change it by at most $2^\ell-1<\Delta$ and contradict adjacency.
Similarly the second endpoint minimizes. Section 2 and (3) applied
to this prefix give $O(\theta^\ell)$ choices. Summing over prefix
lengths costs
$$
               O\left(\sum_{\ell=0}^k
                       \theta^\ell\varphi^{k-\ell}\right)
                         =O(\theta^k),
$$
since $\varphi<\theta$. Summing over the extra memberships proves (1).
