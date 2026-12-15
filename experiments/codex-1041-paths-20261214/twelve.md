# A degree-twelve counterexample to Erdős problem 1041

There are monic degree-twelve polynomials arbitrarily close to $z^{12}-1$
with all zeros in the open unit disc such that every path between distinct
zeros inside $\{|f|<1\}$ has length greater than two. The same strict bound
holds for the one-dimensional Hausdorff measure of a connected set
joining two zeros there.

We use the method of [ani's original degree-seven construction](https://www.erdosproblems.com/forum/thread/1041#post-8861)
and the [degree-nine proof](paths.md). The even-degree construction has
a middle term. Its coefficient must be purely imaginary for the reciprocal
symmetry, and we use that freedom to get the required signs of the critical
levels. The joined roots approach $e^{i\pi/3}$ and $-i$.

## Sparse polynomial

Let $v=e^{i\pi/24}$ and $P(vT)=Q(T)$, where
$$
 Q(T)=iT^{12}+10^{-16}\sum_{j=1}^{6}
       \big(X_j+i(H_j+Y_j)\big)T^j
$$
with exact integer arrays in ascending order

~~~
H = (-174503131020249, -6140845404606387, -9266607697263496,
     8710092013813764, 16236076071994360, 0)
X = (-1079541, -2130438, 4125142, 6836564, -2376464, -2686035)
Y = (-1667735, -916430, 972928, 0, 0, 2686035)
~~~

Thus $P(w)=w^{12}+\sum_{j=1}^6 a_j w^j$ is monic. Since $v^6=e^{i\pi/4}$,
the coefficient $a_6=i\sqrt{2}\,(2686035)10^{-16}$ is purely imaginary.

The following rational inequalities are checked by [twelve.py](twelve.py).
Run it with `python3 -IB twelve.py` in this directory. Set $\delta=10^{-9}$,
$r=10^{-4}$. Use as centers $b$ the following complex integers divided
by $10^{11}$, in order.

~~~
 25620985540 + 97330139522 i
 25620985543 - 97330139533 i
 86001131712 + 44806101272 i
 86001131719 - 44806101274 i
-50833297082 + 80127418333 i
-50833297088 - 80127418342 i
 58597377006 + 6 i
-68419115729 - 369 i
-67999080999 + 365 i
-42286152751 + 13 i
 -1470667860
~~~

For $Q(b+t)=\sum e_k t^k$ we have
$$
 |e_1|+\sum_{k=3}^{12} k |e_k|\delta^{k-1}< 2 |e_2|\delta,
 \qquad
 \sum_{k=1}^{12}|e_k|\delta^k<10^{-15}.
$$
The first ten centers satisfy $10^{14}\Re e_0<-5$. At the last center
$b_*$ we have $150<10^{14}\Re e_0<160$. These estimates use the sum
and the maximum of the absolute values of the two coordinates as upper
and lower bounds for modulus. The centers are separated by more than
$10^{-3}$. Thus Rouché comparison of $Q'$ to $2e_2 t$ gives eleven simple
critical points in disjoint discs of radius $\delta$. Exactly one, say
$u$ in the disc about $b_*$, has positive real critical level.
Write $c=vu$. Then $0<\Re P(c)<2\cdot10^{-12}$.

At $b_*$ we also have
$$
 |e_2|>1/2,\qquad |e_1|<10^{-9},\qquad
 \sum_{k=3}^{12}|e_k|(2r)^k<10^{-10}.
$$
On the circle $|T-u|=r$ the difference between $Q(T)-Q(u)$ and
$e_2(T-b_*)^2$ is less than $10^{-15}+2r\,10^{-9}+10^{-10}$, whereas
$|e_2(T-b_*)^2|>(r-\delta)^2/2$. Consequently
$|P(w)-P(c)|>10^{-9}$ on $|w-c|=r$, and $P(w)-P(c)$ has exactly two
zeros thereinside counting multiplicity.

## Positive directions

For $d=(3+4i)/5$ or $d=-7/50-i$, write
$\Re Q(b_*+td)=\sum_{k=0}^{12} q_k t^k$. Exact expansion gives
$$
 q_0>10^{-12},\quad q_1>-10^{-9},\quad q_2>1/10,
 \quad q_3,q_4>0,\quad q_5>1,\quad q_{12}>9/10,
 \quad\sum_{k=6}^{11}|q_k|<1/4.
$$
The initial quadratic is positive for $t\ge0$. The middle
terms of degrees 6 to 11 are absorbed by $q_5t^5$ for $0\le t\le1$
and by $q_{12}t^{12}$ for $t\ge1$. Thus the two shifted rays lie in
$\{\Re Q>0\}$ and meet at $b_*$. Their directions have arguments in
$(\pi/4,\pi/3)$ and $(17\pi/12,3\pi/2)$ respectively, since
$1<4/3<\sqrt{3}$ and $50/7>2+\sqrt{3}$. These are the open sectors
of $\{\Re(iT^{12})>0\}$ centered at $7\pi/24$ and $35\pi/24$.
Joining each shifted ray to its sector's radial center by circular arcs
far out, then multiplying by $v$, shows that the radial tails of
$\xi=e^{i\pi/3}$ and $\eta=-i$ belong to one component of
$\{\Re P>0\}$. The projection satisfies
$$
 -\Re(c(\bar\xi+\bar\eta))\ge
 |b_*|\big(\cos(7\pi/24)-\sin(\pi/24)\big)-2\delta
 > 0.005 ,
$$
using $|b_*|>0.014$, $\cos(7\pi/24)>1/2$ and $\sin(\pi/24)<0.14$.

## From the sparse polynomial to the lemniscate

For sufficiently small $s>0$ set $\rho=1-s^{13}$ and
$$
 f_s(\rho z)=\rho^{12}\left[z^{12}-1+s^6 a_6 z^6+
  \sum_{j=1}^{5}s^{12-j}(a_jz^j-\bar a_jz^{12-j})\right].
$$
The bracket is anti-self-inversive, with the middle term included once.
Its simple zeros near the twelfth roots of unity lie on the unit circle
by invariance under $z\mapsto1/\bar z$ and uniqueness in each small
neighborhood. The zeros of $f_s$ have modulus $\rho$ and differ from
their limiting roots by $O(s^6)$. On setting $z=sw$ the bracket becomes
$-1+s^{12}P_s(w)$ with $P_s\to P$ coefficientwise.

The [degree-nine proof](paths.md) now applies. In detail, the signs at
the eleven limiting critical points put exactly one simple critical
point $\rho s c_s$ in $\Omega_s=\{|f_s|<1\}$, with $c_s\to c$. Its
critical value $V_s$ satisfies $1-|V_s|=s^{12}\Re P(c)+o(s^{12})$.
The compact path connecting sufficiently large points of the two radial
tails persists in the scaled positive region. On both tails,
$P_s(x\xi)/x^{12}$ and $P_s(x\eta)/x^{12}$ are $1+O(1/x)$ uniformly
for large $x\le1/s$, so the scaled rays stay inside $\Omega_s$ up to
the fixed small neighborhoods of the two limiting roots. Hence the
corresponding zeros belong to one component. The only monodromy generator
over the punctured unit disc is a transposition, so this is the only
component containing a pair and it has degree two.

The radial slit from $V_s$ to the boundary has length less than
$3\cdot10^{-12}\rho^{12}s^{12}$ for small $s$. By the circle estimate
above and coefficientwise convergence, Rouché comparison gives two local
preimages counting multiplicity for each slit value inside $|w-c_s|<r$.
They remain in the double component by continuation from the critical
point, exhausting its degree. Off this slit there are two disjoint
sheets, so a path between the zeros must meet $|z-\rho s c_s|<\rho s r$.
Its length therefore exceeds
$$
  2+(0.005-2r)s+o(s)>2 .
$$
The same lower bound applies to connected sets by taking distance from
$\rho s c_s$ on each open sheet, as in the final paragraph of
[the degree-nine proof](paths.md).
