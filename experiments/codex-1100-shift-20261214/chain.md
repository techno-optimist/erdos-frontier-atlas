# Retaining the chain rule for the second divisor

The two experiments of [sides.md](sides.md) give a stronger estimate
if we retain the preceding digits in one conditional entropy. For
every positive integer $n$, with $\tau=\tau(n)$, we obtain
$$
   \tau_\perp(n)\ll(1+\log\tau)^3\tau^\theta
                 \ll\tau^{.8871194},\qquad \theta=.8871193.
$$
In particular the [squarefree growth rate](limit.md) satisfies
$$
                \gamma\le 2^\theta<1.84948 .
$$

Run the additional check beside [combined.py](combined.py),
[tighter.py](tighter.py) and [powers.py](powers.py).

~~~sh
python3 -IB chain.py
~~~

## 1. A conditional entropy paid only when needed

Keep the fixed layer of size $m$, notation and inequality (2) of
[sides.md](sides.md). Use the same correlated experiment, now with
$$
       t=.351590204,\qquad d=.256343106,
$$
and take the independent experiment with weight $\mu=.297852125$.

In the independent experiment $U$ is either $A'$ or $B'$. Work first
with one choice fixed. In both cases $U$ is independent of $C$ and
$H(U)=\log m$. Choose any fixed order of the prime digits. We will
move $\tfrac12\log m$ from the left side of the independent bound
to the right. By the chain rule and conditioning,
$$
 H(U\mid C,D)-\tfrac12 H(U)
 \le \sum_i
 \left[H(U_i\mid C_i,D_i,U_{<i})-\tfrac12 H(U_i\mid U_{<i})\right].
                                                               \tag{1}
$$
The preceding digits $U_{<i}$ occur in **both** terms of each bracket.
The other four entropy terms retain their coordinate bounds.

For a digit with exponent $e$ write $x=C_i$, $u=U_i$, $a=\min(x,u)$.
The value $a$ reveals the answers to the successive questions
$u=0, u=1,\ldots$ until a yes answer or until $x$ questions have been
asked. In fact $a<x$ identifies $u$, and $a=x$ means $u\ge x$.

For $0\le j<e$ let
$$
 h_j=\Pr(u\ge j) H(\mathbf1_{u=j}\mid U_{<i},u\ge j),
$$
with zero contribution for a null event. Then
$H(u\mid U_{<i})=\sum_{j=0}^{e-1}h_j$ by the chain rule. If $x$
is fixed, the conditional uncertainty remaining after $a$ is revealed
is $\sum_{j=x}^{e-1}h_j$, since $x$ is independent of $(u,U_{<i})$.
The bracket in (1) is therefore exactly
$$
        \sum_{j=0}^{e-1}\big(\Pr(x\le j)-\tfrac12\big)h_j.     \tag{2}
$$
One may drop negative summands before bounding the rest by
unconditional trial probabilities. This saves entropy when many
digits of a second divisor are already known.

Combine the two experiments as before. The left side is now
$(4-\mu/2)\log m$. To prove the claim it suffices to bound the
combined cost at each digit by $(4-\mu/2)\theta\log(e+1)$, including
the correlated kernel term. The additive $3\log 2$ from the bin
argument is paid only once per layer, and the number of layers
has the same bound as in [sides.md](sides.md).

## 2. Binary digits

At a binary digit put $c_i=\Pr(C_i=1)$ under the uniform layer law.
The only coefficient in (2) is $1/2-c_i$. After dropping any
negative term, removing the conditioning on preceding digits and
averaging both choices of side, the bracket is bounded by
$(1/2-c_i)_+\phi((1-c_i)/2)$ by concavity. Thus, as in Section 4
of [sides.md](sides.md), define
$$
 R(x)=(1-x^2)/2,\quad S(x)=(1-x+2x^2)/2,\quad P(x)=(1-x)/2,
$$
$$
 B(x)=2\phi(R(x))+\phi(S(x)),\qquad
 F(x)=B(x)+(1/2-x)_+\phi(P(x)).
$$
The average independent cost is at most $F(c_i)$.

We claim that $F(x)\le L(x):=F(t)+F'(t)(x-t)$ throughout $[0,1]$.
Set $r=R(t)$, $z=S(t)$, $a_0=P(t)$. On $[0,1/2]$ apply the same
quadratic upper bounds on $\phi$ as in [sides.md](sides.md). The
coefficient in the upper bound for $F(x)-L(x)$ after factoring out
$(x-t)^2$ is now
$$
 -\phi'(r)+\phi'(z)+\tfrac12\phi'(a_0)
 -(x+t)^2-2(x+t-1/2)^2-\tfrac12(1/2-x).
$$
The three subtracted terms sum to at least
$3/4+t/2-25/48$ by completing the square. This makes the coefficient
less than $-.076$ by the replay.

On $[1/2,1]$, $F=B$ is concave. Indeed $R$ is concave and ranges
in $[0,1/2]$ where $\phi$ increases, while $S$ is convex and ranges
in $[1/2,1]$ where $\phi$ decreases. At $y=.561$ use the tangent
$B(y)+B'(y)(x-y)$ as an upper bound. The replay checks that $L(x)$
exceeds it by more than $.0046$ at both endpoints, hence everywhere
in between.

The correlated calculation of Section 3 of [sides.md](sides.md)
is unchanged with the new $t,d$. Since $\sum c_i=ck$ in the uniform
layer law, our combined bound per binary digit after averaging is
$$
           (1-\mu)R_*(c,q)+\mu L(c).
$$
This is affine on the unit square. The four margins below
$(4-\mu/2)\theta\log 2$ in billionths, rounded down in the replay,
are $733,733,732,732$.

## 3. Exponents from 2 through 21

Use the correlated estimate $A_e$ of [combined.md](combined.md).
Use its tables through exponent eight and its diagonal prescription
$2,\ldots,2,1$ for $9\le e\le21$.

For the independent experiment let $k$ here denote the smallest
integer with $\Pr(x\le k)\ge1/2$, allowing $k=e$. Use a strictly
positive trial distribution $p$ on $0,\ldots,e$ as specified below.
Put
$$
 q_u=(\mathbf1_{u=0}+p_{e-u})/2,\qquad
 w(x,u)=p_x q_u,\qquad Q_j=\sum_{u\ge j} q_u .
$$
These $q_u$ are trial probabilities, unrelated to the binary disagreement
fraction. To bound $h_j$ after removing the conditioning on preceding
digits, use the trial success probability $q_j/Q_j$ at question $j$.
The trial cost $\ell_j(u)$ is zero when $u<j$, $\log(Q_j/q_j)$
when $u=j$ and $\log(Q_j/Q_{j+1})$ when $u>j$.
Thus $h_j\le\mathbb E\ell_j(u)$, and
$$
 \sum_{j=b}^{e-1}\ell_j(u)=\log L_b(u),\quad
 L_b(u)=\begin{cases}Q_b/q_u&u\ge b,\\1&u<b.\end{cases}
$$
For $b=e$ both sides vanish. Discard the terms with $j<k$ in (2).
By independence of $x,u$ the resulting trial bound on the bracket is
$$
 \mathbb E\sum_{j=k}^{e-1}
    (\mathbf1_{x\le j}-1/2)\ell_j(u)
 =\mathbb E\log\frac{L_{\max(x,k)}(u)}{\sqrt{L_k(u)}}.
$$

As in [combined.md](combined.md) let $r$ be the equal mixture of the
laws of $a,a+e-x$ under $w$, $v$ the law of $j=|x-u|$. The reciprocal
product of the other four trial probabilities is
$$
      J(x,u)=\frac{\Pr_w(u,j)}{w(x,u)r(a)r(a+e-x)v(j)}.
$$
Set
$$
 T_k(x,u)=\frac{[J(x,u)L_{\max(x,k)}(u)]^2}{L_k(u)} .
$$
This is the **square** of the total cost factor. For uniform independent
triples, $x=C_i,y=C'_i$ have a symmetric joint law. Average over the two
choices $u=0,e-y$ and then interchange $x,y$ as in the earlier proof.
The independent cost, divided by four, is bounded by
$$
 B_e^*=\max_{0\le k,x,y\le e}\frac1{32}
 \log[T_k(x,0)T_k(x,e-y)T_k(y,0)T_k(y,e-x)] .
$$
The trial $p$ may depend on the cutoff $k$ since the law of $C_i$
is fixed for both choices of side.

Use [the table TRIALS](chain.py) for $2\le e\le7$, normalizing
the first weight vector whose associated upper endpoint is at least
$k$. For $8\le e\le21$ use uniform $p$. The replay checks
$$
       (1-\mu)A_e+\mu B_e^*
            < (1-\mu/8)\theta\log(e+1)
$$
in every case. The smallest certified margin exceeds $.000399$.

## 4. Larger exponents and replay

For $b=e+1\ge23$, use the correlated cost divided by four of
$\tfrac34\log b+\tfrac12\log2$ from [combined.md](combined.md).
In (1) the subtracted entropy bounds the first entropy from above
before the factor $1/2$. Thus the bracket is at most
$\tfrac12 H(u\mid x,a)$. The independent estimate in Section 2 of
[combined.md](combined.md) now charges half its former bound of
$\log2+\tfrac12\log b$ for this conditional entropy. The independent
cost divided by four is therefore at most
$$
      \tfrac{11}{16}\log b+\tfrac12\phi(1/4)+\tfrac14\log2 .
$$
After mixing, the coefficient of $\log b$ is $3/4-\mu/16$,
strictly below $(1-\mu/8)\theta$. The replay checks positive
margin at $b=23$, which proves the inequality for every larger $b$.

All finite checks use the rational logarithm enclosures of
[combined.md](combined.md). The tail margin exceeds $.006$.
As controls, increasing $\mu$ to $.3$ breaks the binary comparison at
$(0,0)$. Replacing the exponent-two trials by a uniform law breaks
the local comparison already at cutoff zero. The code uses lower
bounds for both violations.
