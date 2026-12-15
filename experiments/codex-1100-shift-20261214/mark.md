# Mark a few unused primes

Write $f(n)=\tau_\perp(n)$ for the number of coprime consecutive
divisor pairs and $\tau=\tau(n)$. We propose the bound
$$
             f(n)\ll (1+\log\tau)^2\tau^\theta,
      \qquad \theta=.8842925.                                  \tag{1}
$$
It holds for all $n$. Thus $f(n)\ll\tau^{.8842926}$, and the
[squarefree growth rate](limit.md) satisfies
$\gamma\le2^\theta<1.84586$. For comparison the older general
bound for regular injections has exponent $\log_2 3-2/3$, as
discussed in [regular.md](regular.md).

The key is to sample **two** coprime pairs sharing some unused primes.
We reveal a random portion of the unused primes of the first pair.
Then we draw a fresh pair knowing only this information. The resulting
two pairs have the same distribution, and are independent conditional
on the revealed information. Their remaining uncertainty can be
measured one prime at a time, while retaining all the previous digits.

## 1. What the order of divisors tells us

Use natural logarithms, with $H$ denoting entropy in natural units and
$\phi$ the entropy of one bit. Set $n=\prod p_i^{e_i}$ and order its
divisor exponent vectors by $w(A)=\sum A_i\log p_i$. Use one
nonempty layer of $m$ coprime consecutive pairs $(A,B)$ whose log
gaps lie in a fixed dyadic range $[s,2s)$. There are
$O((1+\log\tau)^2)$ such layers by [sides.md](sides.md), Section 1.
We need no further partition into fixed cardinalities.

Write $C=e-A-B$ for the unused exponents. The values of $w(A)$
are separated by at least $s$, those of $w(B)$ by at least $s$,
and those of $w(C)$ by at least $2s$. In particular any of the
three vectors determines the entire pair. Let $h=\log m$.
Choose a uniform pair and let $U$ be one of $A',B',C'$ of another
pair in the layer, using a fixed choice of component. The two
pairs may be dependent. Define
$$
 D=\min(C,U),\quad V=|C-U|,\quad Y=A+D,\quad Z=A+C-D.
$$
In particular $Y+Z-e=A-B$ recovers both disjoint sides, and
$Y,Z$ together recover $C,D$. With $\delta=w(B)-w(A)$,
$$
 w(Y)+w(Z)=w(e)-\delta,\qquad
 2w(Y)=w(e)-\delta+w(U)-w(V).
$$
If $P=\lfloor w(Y)/s\rfloor$, at most two bins $P$ are possible
given $Z$. At most four vectors $U$ are possible given $P,V$.
Thus the mutual information $I(Y;Z)$ is at least
$H(P)-\log2\ge H(U\mid V)-3\log2$. Expanding the entropies as
in [sides.md](sides.md) gives
$$
  2H(C,U)\le H(Y)+H(Z)+H(V)+H(C\mid U,V)+H(U\mid C,D)+3\log2.      \tag{2}
$$

## 2. Sampling through the marks

Given $C$, draw a vector $J$ of marks independently at each prime
using only the local digit $C_i$. Given $J$, take $U=C'$ to be
an independent draw from the conditional distribution of $C$.
Then
$$
 H(C,U)=h+H(U\mid J)+H(J\mid C)-H(J\mid C,U),
 \qquad H(U\mid J)=h+H(J\mid C)-H(J).
$$
Since $D$ is known given $C,U$, we can also expand
$H(U\mid C,D)$ by adjoining $J$ and subtracting $H(J\mid C,U)$.
Substitute into (2), leaving half of $H(U\mid J)$ unexpanded, to get
$$
 \begin{aligned}
 \tfrac72 h \le {}& H(Y)+H(Z)+H(V)+H(C\mid U,V)\\
  &+H(U\mid C,D,J)-\tfrac12 H(U\mid J)\\
  &+\tfrac32 H(J)-\tfrac72 H(J\mid C)
             +H(J\mid C,D)+H(J\mid C,U)+3\log2.                  \tag{3}
 \end{aligned}
$$
All positive terms in the first and last lines can be bounded by
sums of their coordinate versions. The negative $H(J\mid C)$
splits exactly because of the channel used. For the middle line,
use the chain rule with a fixed ordering of the primes, bounding
by the sum of
$$
        H(U_i\mid C_i,D_i,U_{<i},J)-\tfrac12 H(U_i\mid U_{<i},J).
                                                                    \tag{4}
$$
This keeps the entire vector $J$ as well as the earlier digits of
$U$ in both terms. The digits of $C$ need not be independent.

## 3. Cost of marking a binary digit

For $e_i=1$ set $J_i=0$ when $C_i=0$. When $C_i=1$, mark it by
$J_i=1$ with probability $p=.56168385$, otherwise put $J_i=0$.
Write $x=\Pr(C_i=1)$ and $d=\Pr(C_i\ne U_i)$ at this single digit.
After conditioning on the entire mark vector, let
$v=\Pr(C_i=1\mid J)$. Then $C_i,U_i$ are independent bits with
the same conditional parameter $v$. In particular
$$
       \mathbb E(1-v)=1-x,\qquad
       \mathbb E[v(1-v)]=d/2.
$$

In (4), if $C_i=1$ then $D_i$ reveals $U_i$ completely. Otherwise
it reveals nothing. Conditional on $J$, the bit $C_i$ is independent
of $(U_i,U_{<i})$, so the contribution of (4) is bounded by
$\mathbb E[(1/2-v)_+\phi(v)]$. Define
$$
 G(v)=\left(1-\frac1{2(1-v)}\right)_+\phi(v),\quad G(1)=0,
 \qquad r=.17340442,\quad S=G'(r),\quad T=G(r)-rS .
$$
On $[0,1/2]$ the first factor is nonnegative decreasing concave,
and $\phi$ is nonnegative increasing concave. The product has
nonpositive second derivative there. The tangent $T+Sv$ therefore
bounds $G$ from above on this interval, and also on $[1/2,1]$
since $T+S>.4$ and $G$ is zero there. Multiply by $1-v$ and average.
This charges only $(1-x)T+d S/2$ for (4).

For the other terms in (3) write the trial cost
$L_z(a,b)=-a\log z-(b-a)\log(1-z)$ for mass $b$ with mass $a$ of
ones. Each entropy is at most its corresponding trial cost.
Put
$$
 t=.35995640,\quad q=2r(1-t),\quad u=(1-t+q)/2,\quad
 a=tp,\quad z=a/(t-q/2).
$$
The full contribution of the digit to (3) is at most
$$
 \begin{aligned}
 P(x,d)={}& L_u(1-x+d,2)+L_q(d,1)+(1-x)T+d S/2\\
       &+\tfrac32 L_a(xp,1)-\tfrac72 x\phi(p)
                     +2L_z(xp,x-d/2).                           \tag{5}
 \end{aligned}
$$
Indeed $1-Y_i+Z_i=1+C_i-2D_i$ has expectation $1-x+d$ and
$V_i$ has mean $d$. Binary $C_i$ is determined by $U_i,V_i$.
The mark $J_i=1$ requires $C_i=U_i=1$, an event of probability
$x-d/2$, detected both by $(C_i,D_i)$ and by $(C_i,U_i)$.
Use trial probability $z$ on that event and zero elsewhere.
This explains both conditional costs in the last term.

## 4. A small independent contribution

Use a second experiment. Take two independent uniform pairs,
setting $U=A'$ or $U=B'$ and averaging the resulting bounds.
Use (2), moving $H(U)/2=h/2$ to the right as a subtraction
and expanding as in (4) with no marks. The left side is again
$7h/2$. On a binary digit the cost is at most
$$
 F(x)=2\phi((1-x^2)/2)+\phi((1-x+2x^2)/2)
                         +(1/2-x)_+\phi((1-x)/2).
$$
This is Section 2 of [chain.md](chain.md). In brief, averaging the
two choices of side gives mean membership $(1-x)/2$ at $U_i$.
The average density of $Y_i,1-Z_i$ is $(1-x^2)/2$, that of $V_i$
is $(1-x+2x^2)/2$, and the coefficient of the remaining conditional
entropy is $1/2-x$. Apply concavity after dropping negative terms
in this last bound.

The tangent $L(x)=F(t)+(x-t)F'(t)$ majorizes $F$ on $[0,1]$.
For $x\le1/2$ use the quadratic calculation of [chain.md](chain.md)
at the new $t$. With $R=(1-t^2)/2$, $B=(1-t+2t^2)/2$ and
$P_0=(1-t)/2$, a sufficient positive margin is
$$
 3/4+t/2-25/48+\phi'(R)-\phi'(B)-\phi'(P_0)/2>.09.
$$
For $x\ge1/2$ the two remaining terms are concave there. Their
tangent at $.562$ lies below $L$ at both endpoints, so throughout.

Mix the independent estimate with weight $\mu=.05189292$ and the
marked estimate with weight $1-\mu$. The two experiments have the
**same** $x$ at every digit, since in both the first pair is
uniform on the layer. With $\theta=.8842925$ the affine inequality
$$
       (1-\mu)P(x,d)+\mu L(x)<\tfrac72\theta\log2
$$
holds at all four corners of $[0,1]^2$, using affine extension even
at infeasible corners. Thus it holds throughout the square.
For higher exponents [nearest.md](nearest.md) proves the same
comparison with $\log(e_i+1)$ on the right. Sum over all digits
and pay $3\log2$ once. This gives
$\log m\le\theta\log\tau+(6/7)\log2$ and proves (1).

## 5. Verification

Run the standard-library replays from this directory.

~~~sh
python3 -IB mark.py
python3 -IB nearest.py
~~~

[The binary check](mark.py) uses the rational log enclosures of
[nearest.py](nearest.py). The margins for the independent tangent
in millionths, rounded down, are $90585,3576,3319$. The four affine
margins in billionths are $297,328,290,322$. Changing $\mu$ to $.05$
or the mark probability to $.56$ with all trials held fixed breaks
the certificate. The replay verifies both failures by the opposite
bounds on the log terms. It also checks
$\theta\log2<.612945$ and $2^{.8842926}<1.84586$.
