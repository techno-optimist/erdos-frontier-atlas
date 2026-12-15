# Two experiments with the unused prime factors

For every positive integer $n$, with $\tau=\tau(n)$, we propose
$$
    f(n)=\tau_\perp(n)\ll (1+\log\tau)^3\tau^\theta,
       \qquad \theta=.8877793.                               \tag{1}
$$
Here $f(n)$ counts coprime consecutive pairs of divisors. Thus
$f(n)\ll\tau^{.8877794}$. In the squarefree case
$2^{.8877794}<1.850326$, giving the stated upper bound for the
growth rate. This argument works directly with gaps in the divisor
order. The two experiments sample different parts of a second pair.
They have different strengths, depending on how many primes the first
pair leaves unused.

We use natural logarithms. For a finite random variable $X$ write
$H(X)=-\sum_x p(x)\log p(x)$ with zero summands omitted. Write
$H(X\mid Y)$ for the mean entropy of the conditional laws and
$I(X;Y)=H(X)+H(Y)-H(X,Y)$. We use the chain rule, subadditivity and
the fact that conditioning reduces entropy. These follow by expanding
the definitions and applying concavity. In particular, for any trial
law $\nu$ positive on the support, $H(X)\le-\mathbb E\log\nu(X)$
by Jensen applied to $\nu(X)/p(X)$. Put
$\phi(x)=-x\log x-(1-x)\log(1-x)$ with the continuous endpoint values.

## 1. A layer of comparable gaps

Write $n=\prod p_i^{e_i}$ and $e=(e_i)$. The divisors are exponent
vectors $0\le A\le e$, ordered by the weights
$w(A)=\sum A_i\log p_i$. For a coprime consecutive pair $A,B$ in this
order, let $C=e-A-B$. The digits of $C$ are nonnegative because
$A_iB_i=0$. Restrict to a nonempty class with
$\delta=w(B)-w(A)\in[s,2s)$, $s=2^j$ with $j$ any integer. The distinct
intervals have disjoint interiors, so their left endpoints are at
least $s$ apart and likewise for their right endpoints. Hence
$w(C)=w(e)-w(A)-w(B)$ is separated by at least $2s$ and $C$ identifies
the original pair.

There are $O((1+\log\tau)^2)$ occupied classes. Choose one gap from
each occupied class with even dyadic exponent. In increasing order
each chosen gap is more than twice its predecessor, hence exceeds
the sum of all its predecessors. All $2^r$ subset sums of the $r$
choices are distinct. Each is a combination of the prime logarithms
with integer coefficients of magnitude at most $re_i$. Thus
$$
 2^r\le\prod_i(2re_i+1)\le (2r+1)^{\log_2\tau}\tau .
$$
Taking logs and using $\log(2r+1)=O(\sqrt r)$ gives the bound.
Repeat for the odd exponents.

Let $k$ count the binary digits, those with $e_i=1$. Split the class
again so that $C$ has exactly $ck$ ones on these digits, with at most
$k+1$ choices. For a nonempty layer of size $m$ we prove
$\log m\le\theta\log\tau+O(1)$. This implies (1) after summation.
When $k=0$, omit the binary terms.

## 2. Two experiments and a common inequality

Let $C$ identify a random triple of the layer, and let $U$ be either
the complement $C'$ or one of the two sides $A',B'$ of a second
triple. The choice is fixed within an experiment. The label $w(U)$,
the sum of the digits weighted by prime logarithms, determines that
second triple. In each experiment the possible labels are at least
$s$ apart, since the distinct consecutive intervals have disjoint
interiors and lengths at least $s$.

Use $D=\min(C,U)$, $V=|C-U|$, $Y=A+D$ and $Z=A+C-D$. Now $Y+Z-e=A-B$, so taking positive and negative parts recovers $A,B$.
Hence $Y,Z$ together recover $C,D$. Conversely $C,D$ recover $Y,Z$.
The gap
$\delta=w(B)-w(A)$ satisfies
$$
 w(Y)+w(Z)=w(e)-\delta,\qquad
 2w(Y)=w(e)-\delta+w(U)-w(V).
$$
For $P=\lfloor w(Y)/s\rfloor$ there are at most two possible bins
given $Z$. Given $P,V$ the value of $w(U)$ is in an interval of
length $3s$, yielding at most four possible vectors $U$. Consequently
$$
 2H(C,U)\le H(Y)+H(Z)+H(V)+H(C\mid U,V)+H(U\mid C,D)+3\log 2. \tag{2}
$$
Indeed $P$ is a function of $Y$, so $I(Y;Z)\ge I(P;Z)$.
We have $I(Y;Z)\ge H(P)-\log 2$, $H(P)\ge H(U\mid V)-2\log2$
and $H(Y,Z)=H(C,U)-H(U\mid C,D)$. The five entropy terms on the
right are each at most the sum of their coordinate versions.
For example $H(C\mid U,V)\le\sum_i H(C_i\mid U_i,V_i)$.
The term is needed for a prime power, since $U_i=V_i=1$ allows
$C_i=0$ or $2$.

**Correlated experiment.** Set $U=C'$. Use a symmetric entrywise nonnegative positive semidefinite table
$\rho_i$ of mass one with positive marginals $\pi_i$. Put
$K_i(x,u)=\rho_i(x,u)/(\pi_i(x)\pi_i(u))$. On ordered pairs in the
layer take probability proportional to $\prod_i K_i(C_i,U_i)$.
Its normalizer is at least $m^2$. Indeed
$\rho_i-\pi_i\pi_i^\top$ is positive semidefinite by Cauchy–Schwarz
in the form given by $\rho_i$. Thus $K_i$ dominates the all-ones
matrix in this order by diagonal rescaling. The same holds for the
tensor product by expansion, and we test it against the layer indicator. Hence
$$
         H(C,U)\ge 2\log m-\sum_i \mathbb E\log K_i(C_i,U_i).
$$
Thus in bounding $4\log m$ from (2) we add $2\mathbb E\log K_i$
to the five entropy terms at each coordinate. Only entries on the positive support enter the logarithmic expectation.

**Independent experiment.** Take two independent uniform triples in
the layer, once with $U=A'$ and once with $U=B'$. In each case
$H(C,U)=2\log m$. Average the resulting bounds from (2).

Finally use a convex combination of the two bounds for $4\log m$
with weights $1-\mu,\mu$ respectively, where $\mu=0.227251$.
The laws used in the two bounds may differ because the layer and
the number $m$ are fixed.

## 3. Binary digits in the correlated experiment

Set $t=0.357285067$ and $d=0.262920754$. Use the common table
$$
    \rho=\begin{pmatrix}1-t-d/2&d/2\\d/2&t-d/2\end{pmatrix}.
$$
Its marginal probability of one is $t$, and $0<d<2t(1-t)$ makes it
positive definite. Let $q$ be the expected fraction of binary digits
where $C,U$ disagree. They both have exactly $ck$ ones on these digits.
For $0<z<1$ write $L_z(x,y)=-x\log z-y\log(1-z)$, extended linearly
to all real $x,y$. Define
$$
 \begin{aligned}
 L(c)&=L_t(c,1-c),\\
 J(c,q)&=-(c-q/2)\log(t-d/2)\\
 &\quad-(1-c-q/2)\log(1-t-d/2)-q\log(d/2).
 \end{aligned}
$$
Then $\sum_i\mathbb E\log K_i=k(2L(c)-J(c,q))$ on the binary digits,
by counting common ones, common zeros and disagreements.

The five entropy terms in (2), after restriction to these coordinates,
contribute at most
$$
 k\left[2\phi((1-c+q)/2)+\phi(q)+(1-c)\phi\left(\frac{q}{2-2c}\right)\right].
$$
Indeed $C_i$ is known given $U_i,V_i$. The conditional uncertainty of
$U_i$ given $C_i,D_i$ is confined to $C_i=0$, on which the expected
total of ones is $kq/2$. Concavity gives the last term, interpreted as
zero when $c=1$. On average the two densities of $1-Y$ and $Z$ give
$(1-c+q)/2$, since $1-Y_i+Z_i=1+C_i-2D_i$. The bound for $V$ uses
its mean density $q$. These arguments do not require fixed sizes of
$A$ or $B$.

Replace each entropy by its trial bound at the corresponding expression
in $t,d$. With $u=(1-t+d)/2$ and $v=d/(2-2t)$ this gives the affine
upper bound per binary coordinate, including the kernel term,
$$
 \begin{aligned}
 R_*(c,q)&=4L(c)-2J(c,q)+L_d(q,1-q)\\
          &\quad+L_u(1-c+q,1+c-q)+L_v(q/2,1-c-q/2).
 \end{aligned}
$$

## 4. Binary digits in the independent experiment

At a binary digit write $a_i,b_i,c_i$ for the membership probabilities
in $A,B,C$ under the uniform law on the layer. The probability $p_i$
of membership in $U$ is $a_i$ or $b_i$ according to the choice of
side. The two triples are independent. Thus the five entropy terms
at this digit contribute at most
$$
 \phi(a_i+c_ip_i)+\phi(b_i+c_ip_i)+\phi(c_i+p_i-2c_ip_i)
                          +(1-c_i)\phi(p_i).
$$
For the second term use the complement of $Z$. Average the two choices
of $U$. By concavity replace $p_i$ by $(1-c_i)/2$, also averaging
the first two entropy arguments. The result is bounded by $G(c_i)$,
where
$$
 \begin{aligned}
 G(x)&=2\phi(R(x))+\phi(S(x))+(1-x)\phi(P(x)),\\
 R(x)&=(1-x^2)/2,\quad S(x)=(1-x+2x^2)/2,\quad P(x)=(1-x)/2 .
 \end{aligned}
$$

Set $r=R(t), z=S(t), a_0=P(t)$. Since $\phi''(y)\le-4$, for
$0<y<1$, $0\le v\le1$ we have
$$
 \phi(v)\le \phi(y)+\phi'(y)(v-y)-2(v-y)^2.
$$
Apply this to the three terms of $G(x)$. Keeping the factor $1-x$
on the last, the coefficient of $(x-t)^2$ after subtracting
$G(t)+G'(t)(x-t)$ is bounded above by
$$
 -\phi'(r)+\phi'(z)+\tfrac12 \phi'(a_0)
 -(x+t)^2-2(x+t-1/2)^2-\tfrac12(1-x).
$$
The sum of the three subtracted quantities is at least
$1+t/2-25/48$ by completing the square in $x+t$. The resulting
upper bound is strictly negative. The derivative
$$
 G'(t)=-2t \phi'(r)+(2t-1/2)\phi'(z)-\phi(a_0)-a_0 \phi'(a_0)
$$
is negative too. Therefore $G(x)\le G(t)+G'(t)(x-t)$ for every
$x\in[0,1]$. Summing this inequality uses only $\sum c_i=ck$.

Average the two experiments in the proportions $1-\mu,\mu$ of Section 2.
The combined upper bound per binary digit is
$$
       (1-\mu)R_*(c,q)+\mu[G(t)+G'(t)(c-t)] .
$$
This is affine in $c,q$ on the whole unit square. At all four corners
it is strictly below $4\theta\log2$ by the [rational checks](combined.md).
It matters that the layer stays fixed, since the two experiments must
use the same $c$. This already proves (1) for squarefree $n$.
