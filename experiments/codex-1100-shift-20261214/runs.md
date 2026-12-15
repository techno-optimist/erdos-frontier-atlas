# Consecutive runs with all gcds equal to one

Write $f_r(n)$ for the number of blocks of $r$ consecutive positive
divisors of $n$ in which **every two** divisors are coprime. We count
each starting index once, allowing overlaps, and take $r\ge2$. Define
$$
 M_r(x)=\max_{n\le x} f_r(n), \qquad
 L_r=\liminf_{x\to\infty}
             \frac{\log M_r(x)\,\log\log x}{\log x}.
$$
[Erdős and Tenenbaum (1989), pp. 289–290](https://www.renyi.hu/~p_erdos/1989-37.pdf#page=5)
define the function and give a lower bound in Theorem 6 for $r\ge3$.
The logarithm of their lower bound is of order
$(\log\log x)^2/\log\log\log x$. Here the shifts from [tall.md](tall.md)
give the following proposed result.

**Theorem.** For every fixed $r\ge2$,
$$
                 M_r(x)=\exp\!\left(\Theta_r
                         \left(\frac{\log x}{\log\log x}\right)\right).
$$
Even restricting the maximum to squarefree integers, $L_r>0$ and
$$
             \liminf_{r\to\infty}
                \frac{r^3 L_r}{(\log r)^2}\ge\frac89.           \tag{1}
$$
The order of limits matters. The estimates here are for arbitrarily
large **fixed** lengths. The value $8/9$ is sharp for the finite
optimization below. Its sharpness for the divisor problem is open
in these notes.

## 1. One shift per endpoint

Use the finite criterion (2) of [tall.md](tall.md), with the same
$A_i,c_i,z_j,W$ and now $0<b_i<1/r$. Set
$$
 \psi_r(b)=-rb\log b-(1-rb)\log(1-rb),\qquad G_r=\sum_i c_i \psi_r(b_i).
$$
For $G_r>r-1$ the criterion implies
$$
                       L_r\ \ge\ \frac{G_r-(r-1)}{W}.            \tag{2}
$$

In fact the proof isolating ordinary products is unchanged. Stirling's
formula now gives $\exp((G_r+o(1))k)$ ordered disjoint $r$-tuples
$(D_1,\ldots,D_r)$ of prescribed products. In a uniform tuple each
individual endpoint is uniform. By a union bound a fraction $1-o(1)$
has all $r$ endpoints good. For this proof take goodness with the
constant $20r$ in place of 10. The proof of isolation works with
any fixed constant, since the ratio of the product bound to $e^k$
in that proof tends to zero.

Use $\delta=e^{-k}$ as before. Choose $r$ independent shifts $u_i$
uniformly in $[10k,(10+4B)k]$, $B=1+\sum_i c_i$. Keep the outcomes
for which
$$
    2(i-1)\delta < y_i := u_i+\log D_i-u_1-\log D_1
                         <(2i-1)\delta,\qquad 2\le i\le r.
$$
These inequalities have probability $\gg_r(\delta/k)^{r-1}$ for a
fixed good tuple, by taking $u_1$ in the middle half of the interval
and then using the allowed intervals for the other parameters.
In the coordinates $u_1,y_2,\ldots,y_r$ the Jacobian has absolute
value one.

For each subset $S$ of the $r$ shifts with $|S|\ne1$, exclude
$$
     \left|\log F+\sum_{i\in S}u_i-u_1-\log D_1\right|< 4r\delta
                                                        \tag{3}
$$
for every $F\mid N$. At fixed $y_i$, the coefficient of $u_1$ in
the absolute value is $|S|-1\ne0$. Thus (3) costs $O_r(\delta)$
in interval length. The number of possible $F$ for each $S$ is at
most $\exp(k E_m+o(k))$ by the same weight bound as before.
The total probability lost is
$O_r((\delta/k)^r)\exp(k E_m+o(k))=o((\delta/k)^{r-1})$ since
$E_m<1$. All implicit constants may also depend on the fixed criterion
data.

By averaging, one choice of all the shifts leaves at least
$\exp((G_r-(r-1)+o(1))k)$ surviving tuples. Convert the shifts to
distinct prime logarithms with errors $o(\delta)$ by the prime
interval theorem used in [tall.md](tall.md). Distinctness follows
also from goodness since distinct ordinary endpoints differ in log
by more than $20r\delta$. The aligned endpoints occur in the prescribed
order. Goodness excludes any competitor using just one new prime,
and (3) excludes all remaining competitors, even after rounding.
Each tuple gives a different block. The size of the new integer
still has logarithm $Wk\log k+O_r(k)$, so the same choice of $k$ as
in [tall.md](tall.md) proves (2).

With one group one obtains
$$
 L_r\ \ge\ \left(\sqrt{\psi_r(b)}-\sqrt{(r-1)\phi(b)}\right)^2
$$
whenever $\psi_r(b)>(r-1)\phi(b)$, with $\phi(b)$ binary entropy in
natural units. Indeed optimize over $A>1$ as in the two-endpoint
case. This applies for small enough $b$, since
$\psi_r(b)/\phi(b)\to r$ as $b\downarrow0$. For the upper order it
suffices that $f_r(n)\le\tau(n)$. For $n\le x$, primes at most
$\sqrt{\log x}$ contribute $O(\sqrt{\log x}\log\log x)$ to
$\log\tau(n)$, and the remaining exponents have sum at most
$2\log x/\log\log x$. This proves the theorem for fixed $r$.

## 2. Optimizing for long runs

Let $B_r$ be the supremum of the right side of (2) over all finite
lists satisfying the strict criterion, allowing the length and all
parameters to depend on $r$. We show that
$$
                       B_r\sim\frac89\frac{(\log r)^2}{r^3}.    \tag{4}
$$
This is an optimization within our sufficient conditions. We do
not assume an extremizing list exists.

### Construction

Write $l=\log r$. Choose a fixed finite partition
$1=t_1<t_2<\cdots<t_m$ and $A_i=r t_i$. Use a common trial
$$
 b_1=\frac{4l}{3r^2},\qquad z_j=z=\frac1r\log\frac{1-b_1}{b_1}.
$$
For $1<t_i\le3/2$ choose $b_i=(1+\exp(z A_i))^{-1}$.
For $t_i>3/2$ use $b_i=l^2/r^3$.
Write $P_i=\log(1+\exp(-z A_i))+z A_i b_i$. Choose the masses by
$$
 c_1P_1=1-1/r-1/r^2,\qquad
 c_iP_i=\frac1r(1/t_{i-1}-1/t_i)\quad(i>1).
$$
These partial sums obey (2) of [tall.md](tall.md) with strict
slack $1/r^2$. All $b_i$ satisfy $0<b_i<1/r$ for large $r$.

Here $P_1=\phi(b_1)\sim(8/3)l^2/r^2$. The identities
$$
 \begin{aligned}
 r\phi(b)-\psi_r(b)
    &=\sum_{h\ge2}\frac{r^h-r}{h(h-1)}b^h,\\
 \phi(b)&=b\log(1/b)+b+O(b^2)
 \end{aligned}                                                 \tag{5}
$$
follow from the log series. Thus $(r\phi(b_1)-\psi_r(b_1))/P_1\to1/3$,
and $c_1\psi_r(b_1)=r-1-1/3+o(1)$.

For $1<t_i\le3/2$, $P_i=\phi(b_i)$ and
$b_i\sim(4l/(3r^2))^{t_i}$. Hence $c_i A_i=o(r^3/l^2)$, including
at $t_i=3/2$, and $\psi_r(b_i)/(rP_i)\to1$.
For $t_i>3/2$ the log term in $P_i$ is
$O((l/r^2)^{t_i})=o(l^3/r^3)$ and $P_i\sim 2t_i l^3/r^3$.
Again $c_i A_i=o(r^3/l^2)$, whereas
$\psi_r(b_i)/(rP_i)\to3/(2t_i)$. Thus
$$
 W\sim\frac{3r^3}{8l^2},\qquad
 G_r-(r-1)\ \longrightarrow\
 -\frac13+\sum_{i=2}^m(1/t_{i-1}-1/t_i)\min(1,3/(2t_i)).
$$
The sum can approach
$\int_1^\infty\min(1,3/(2t))\,dt/t^2=2/3$
by taking a fine partition and a large endpoint. Taking the lower
limit for each fixed partition, then approximating the integral,
proves the lower bound in (4) and hence (1).

### Converse within the criterion

We give details since a large number of very small groups is
permitted. Consider any sequence of admissible lists as $r\to\infty$
for which $R=(G_r-(r-1))/W$ is at least a fixed positive multiple
of $l^2/r^3$. Write
$$
 h_i=\phi(b_i),\quad d_i=c_i h_i,\quad D=\sum_i d_i,\qquad
 P_i(z)=\log(1+\exp(-z A_i))+z A_i b_i.
$$
The minimum of $P_i(z)$ over $z$ equals $h_i$. Thus $D<1$ by the
last constraint. In particular
$$
         1=R W+r(1-D)+\sum_i c_i(r h_i-\psi_r(b_i)).               \tag{6}
$$
All terms are nonnegative by (5). Consequently $D>1-1/r$,
$W=O(r^3/l^2)$, and the total cost in excess of entropy for the
final trial $z_m$ is less than $1/r$.

We first locate most of the mass $d_i$. In statements about almost
all mass, the exception has sum $o(1)$ along the chosen sequence.

* For any fixed $\epsilon>0$, almost all mass has
  $r^{-3-\epsilon}\le b_i\le r^{-2+\epsilon}$. Below the lower
  threshold use $\sum c_i\le W$ and monotonicity of $\phi$ near
  zero. Above the upper one use the quadratic term of (5),
  $h_i\le b_i\log(e/b_i)$ and (6).
* For almost all mass,
  $z_m A_i=\log(1/b_i)+o(l)$, in the sense that for each fixed
  positive tolerance times $l$ the exceptional mass tends to zero.
  Indeed if $z A_i\ge \log(1/b_i)+\epsilon l$, the linear term in
  $P_i(z)$ alone exceeds $h_i$ by a fixed fraction on the range
  just found. If $z A_i\le\log(1/b_i)-\epsilon l$, use monotonicity
  of $P_i$ up to its minimizing argument
  $z A_i=\log((1-b_i)/b_i)$. At the comparison point the log term
  alone is $\gg b_i r^\epsilon$ for $0<\epsilon<1/2$. The final
  excess cost bound proves the assertion.

In particular $z_m>0$ for large $r$. Fix a small $\epsilon>0$ and put
$$
              A_*=\frac{2l}{z_m},\qquad
              T=\frac{(3+4\epsilon)l}{z_m}.
$$
Almost all mass has $A_i\le T$, so $T>1$. For every index $j$ with
$A_j>T$ the prefix through $j$ has mass $1-o(1)$ uniformly. Its
trial $z_j$ therefore has total excess cost $o(1)$ on that prefix.
The same comparison as above shows $z_j/z_m=1+o(1)$ uniformly
there. Indeed for any sequence of such indices there is a common
set of mass $1-o(1)$ where both arguments approximate
$\log(1/b_i)$ to within any fixed tolerance times $l$, and
$\log(1/b_i)\ge l$.

For $A_i>T$ temporarily discard the terms with $b_i<r^{-3-\epsilon}$.
Their total entropy mass is at most
$$
              W\phi(r^{-3-\epsilon})/T=o(1/T).
$$
Give the remaining mass at $A_i$ weight $w_i=\max(1,A_i/T)$.
Then for all $A\ge T$,
$$
       F(A)=\sum_{\substack{A_i\le A\\\text{retained}}}w_i d_i
                        \le1-1/A .
$$
To see this, apply the trial at the last index $j$ with $A_j\le A$.
For the low terms $P_i(z_j)\ge h_i$ suffices. For a retained high
term with $T<A_i\le A_j$ we have
$$
 P_i(z_j)\ge z_j A_i b_i\ge (A_i/T)h_i
$$
since $h_i/b_i\le1+(3+\epsilon)l$ and
$z_jT=(1+o(1))(3+4\epsilon)l$. The claim follows from the prefix
constraint. Integrating, with each term contributing its original
mass, gives
$$
 D-o(1/T)\le\int_T^\infty F(A)\frac{T\,dA}{A^2}
               \le1-\frac1{2T}.
$$
Thus $1-D\ge(1/2-o(1))/T$ and $A_*\gg r$ by (6).

For almost all mass we now have
$A_i\ge(1-\epsilon)A_*$ and $\log(1/b_i)\le(2+\epsilon)l$.
The first assertion follows from the earlier concentration and
$b_i\le r^{-2+\epsilon/2}$ on almost all mass. For the second, on
that range of $A_i$ the sum of the $c_i$ is $O(r^2/l^2)$ by the
bound on $W$. Multiply this by $\phi(r^{-2-\epsilon})$ to bound
the exceptions.

Use the quadratic term of (5) again in (6). On this last set of
mass $1-o(1)$, the contribution per unit $d_i$ of the first and
third terms of (6) is at least
$$
 \frac{R(1-\epsilon)A_*+r(r-1)b_i^2/2}{b_i(1+(2+\epsilon)l)}
 \ge\frac{\sqrt{2R(1-\epsilon)A_* r(r-1)}}{1+(2+\epsilon)l}.
$$
Set $\alpha=A_*/r$, $\beta=R r^3/l^2$. We already have
$\alpha,\beta$ bounded below by positive constants, so this estimate
also bounds both above. On any convergent subsequence, take limits
in (6) with the bounds just proved and then let $\epsilon\downarrow0$.
The limiting values satisfy
$$
              1\ge\frac1{3\alpha}+\sqrt{\frac{\alpha\beta}{2}}.
$$
Consequently $\beta\le2(1-1/(3\alpha))^2/\alpha\le8/9$ for
$\alpha\ge1/3$, the maximum occurring at $\alpha=1$. This proves
the converse in (4).
