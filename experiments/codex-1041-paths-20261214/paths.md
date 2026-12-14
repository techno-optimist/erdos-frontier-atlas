# A degree-nine family for Erdős problem 1041

**Claim.** There are monic polynomials of degree nine with all zeros in
the open unit disc such that every path joining distinct zeros inside
$\{|f|<1\}$ has length greater than 2. They can be taken arbitrarily
close to $z^9-1$.

The original question already has a negative answer in degree seven,
due to [ani](https://www.erdosproblems.com/forum/thread/1041#post-8861).
The degree-nine example below uses the same geometric principle.
For the two-sheet argument see also the
[account by Will Cook](https://github.com/wcook04/plectis-erdos/blob/main/paper/1041/erdos-1041-lemniscate-newton-flow.tex).
The proof uses rational arithmetic to isolate eight critical points and
two positive rays of one fixed sparse polynomial. All finite bounds are
given below and reproduced by running `python3 -IB paths.py`.

## The construction

Write $P(w)=H(-iw)$, with
$$
\begin{split}
H(t)={}&i(t^9-2.170688530546t^4-3.901834538099t^3\\
       &\qquad -2.298728544593t^2-0.505702327944t)\\
       &+10^{-9}(267t^4+9t^3-300t^2-111t).
\end{split}
$$
All decimals are exact. In particular $P(w)=w^9+\sum_{k=1}^4 a_k w^k$.
Use the following polynomials for sufficiently small real $s>0$.
$$
\begin{split}
F_s(z)&=z^9-1+\sum_{k=1}^4 s^{9-k}
     (a_k z^k-\overline{a_k}z^{9-k}),\\
\rho&=1-s^{10},\qquad f_s(z)=\rho^9 F_s(z/\rho).
\end{split}
$$
Each $F_s$ has one simple root near each ninth root of unity for
small $s$. Its zeros are invariant under $z\mapsto 1/\bar z$, so by
uniqueness near each limiting root they lie on the unit circle. Hence
$f_s$ is monic with simple zeros $z_j=\zeta_j+o(s)$ of modulus
$\rho$, where $\zeta_j=e^{2\pi i j/9}$. The error follows from the
$O(s^5)$ coefficient perturbation of the simple-root polynomial.

Put $\Omega_s=\{|f_s|<1\}$. The scaling
$$
f_s(\rho s w)=\rho^9(-1+s^9 P_s(w)),\qquad
P_s(w)=P(w)-\sum_{k=1}^4 s^{9-2k}\overline{a_k}w^{9-k}
$$
gives coefficientwise convergence $P_s\to P$. On each compact set
where $\Re P>0$, the corresponding points $\rho s w$ belong to
$\Omega_s$ for all sufficiently small $s$. For $\Re P<0$ they
are outside its closure, since $1-\rho=o(s^9)$.

## Finite inequalities

With $r=10^{-6}$, these direct substitutions give
$|H'(a)|<u r$, $|H''(a)|>v$ and the listed bounds on the real part.

| $a$ | $u$ | $v$ | $10^9\Re H(a)$ |
|---|---|---|---|
| $1.195581625$ | 2 | 180 | $< -0.49$ |
| $0.521136730\pm i$ | 3 | 118 | $< -0.49$ |
| $-0.528607384\pm0.73i$ | 2 | 23 | $< -0.49$ |
| $-0.547106043$ | 0.06 | 0.6 | $< -0.49$ |
| $-0.447836203$ | 0.07 | 0.4 | $< -0.49$ |
| $a_*=-0.185698070$ | 0.006 | 1.1 | $(10,11)$ |

On $|t|\le1.21$ the triangle inequality gives
$|H''|<350$, $|H'''|<1700$. The eight radius-$r$ discs are
disjoint in that region. Since $u+850r<v$, Rouché's theorem comparing
$H'(a+z)$ with $H''(a)z$ puts one simple critical point in each.
Within each disc $|H(t)-H(a)|\le (u+175)r^2$.
Thus $P$ has just one critical point $c$ with $\Re P(c)>0$,
and
$$
 |c-i a_*|<r,\quad 0<\Re P(c)<12\cdot10^{-9},\quad |P''(c)|>1.09.
$$

Two more substitutions, using $1.73205<\sqrt3<1.73206$,
give the following coefficientwise lower bounds for
$\Re P(i a_*+x\zeta_j)$ as a polynomial in real $x$.
For $j=0$ it dominates
$$
 10^{-9}(10-6x)+2.2x^3-1.25x^7+x^9 .
$$
For $j=3$ it dominates
$$
 10^{-9}(10-6x)+0.49x^2+2.2x^3+
 x^4\big(1.9-0.075x+x^3(0.62-1.45x+x^2)\big).
$$
Indeed in $H$ the two directions are $-i$ and $(\sqrt3+i)/2$.
Both expressions are positive on $x\ge0$. For the first use
$2.2-1.25y^2+y^3>1$ on $y=x^2\ge0$. For the second the quadratic
is $>0.09$, making the bracket positive on both $[0,1]$ and
$[1,\infty)$. The linear term is harmless on $[0,1]$ and is
dominated by $x^3$ thereafter.

## Which zeros can meet

By persistence of simple critical points and the scaled sign test,
$f_s$ has exactly one critical point in $\Omega_s$, namely
$\rho s c_s$ for $c_s\to c$ a critical point of $P_s$. Its
critical value $v_s=f_s(\rho s c_s)\to-1$ satisfies
$$
 \delta_s=1-|v_s|=s^9\Re P(c)+o(s^9).
$$
The positive rays just checked show that $z_0,z_3$ belong to the
same component of $\Omega_s$. Indeed, for $j=0,3$ take
$w=i a_*+x\zeta_j$ from $x=0$ to $1/s$. On every fixed initial
segment the scaled sign test applies. For all large $x$, uniformly
in small $s$, $P_s(w)/x^9=1+O(1/x)$. Thus
$2\Re P_s(w)>s^9 |P_s(w)|^2$ when $x\le1/s$ is sufficiently large,
so $\rho s w\in\Omega_s$ there as well. Each endpoint approaches
$\zeta_j$ and can be joined to $z_j$ in a fixed small ball about
$\zeta_j$, by uniform convergence to $z^9-1$.

Over the open unit disc punctured at $v_s$, the polynomial is an
unbranched covering. A loop around the puncture induces a single
transposition, since just one critical point lies over the disc and
it is simple. This loop generates the fundamental group, so the
covering splits into one double and seven single components. Filling
the fibres over the puncture preserves the components by the local
power maps. Therefore the only possible pair in one component is
$z_0,z_3$, and that component has degree two.

## Length

Cut the value disc along $J_s=\{\lambda v_s:1\le\lambda<1/|v_s|\}$.
Its complement is simply connected and contains 0. The double
component splits over this complement into two sheets, so a path
joining the zeros must meet the preimage of the slit.

That preimage within the double component lies in
$|z-\rho s c_s|<10^{-3}\rho s$. To see this, take
$|w-c_s|=10^{-3}$. For all sufficiently small $s$,
$|P_s''(c_s)|>1$ and the third derivative has modulus $<1800$
on and inside this circle. Hence
$$
 |P_s(w)-P_s(c_s)|\ge \tfrac12 10^{-6}
     -\tfrac{1800}6 10^{-9}=2\cdot 10^{-7}.
$$
Each slit value differs from $v_s$ by at most
$\delta_s< 2\cdot10^{-8}\rho^9 s^9$ for small $s$. Rouché
comparison with the quadratic term therefore gives two local
preimages, counted with multiplicity. They stay in the double
component by continuation from the critical point along the slit
and exhaust its degree.

Every candidate path thus meets a point within $0.002s$ of
$i a_*s$ for all sufficiently small $s$. Its length is at least
$$
 |z_0-i a_*s|+|z_3-i a_*s|-0.004s
   =2+\big(-a_*\sqrt3/2-0.004\big)s+o(s)>2.
$$
This proves the claim.

The same bound holds for the one-dimensional Hausdorff measure of a
connected set containing the pair in $\Omega_s$. Indeed, on each open
sheet, distance to $i a_*s$ must attain every intermediate radius
between $0.002s$ and the distance of that sheet's root. A missing
radius would make the portion in that sheet beyond it relatively
open and closed in the connected set, since the sheet boundary in
$\Omega_s$ lies above the slit. Distance is 1-Lipschitz, and the
two contributions add by measurability of the open sheets for
Hausdorff outer measure.
