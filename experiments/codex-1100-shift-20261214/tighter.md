# Taking an independent set from a second pair

The translation argument in [upper.md](upper.md) can be sharpened to
$$
                          \gamma<1.850326.
$$
Keep the notation of that proof, including natural logarithms, the
binary entropy $f$ and the layer with fixed cardinalities $ak,bk,ck$
of the three sets $A,B,C$. Put
$$
 M=1.850326,\qquad t=0.357285067,\qquad d=0.262920754 .
$$

For $c\le t$, use the correlated pair of sets $C,U$ and the affine
majorant in Sections 1–3 of upper.md with these values of $t,d$.
The condition $0<d<2t(1-t)$ holds. The four corners satisfy
$$
 4\log M-4L(c)+2J(c,q)-F_*(c,q)>10^{-9}
 \qquad(c\in\{0,t\},\ q\in\{0,1\}).
$$
Thus $4h\le4\log M-10^{-9}$ in this range.

## Independent experiment

Take two independent uniform triples $(A,B,C)$ and $(A',B',C')$
from the layer. First let $U=A'$, then repeat with $U=B'$. In each
experiment $w(U)$ determines its triple by the distinct labels.
Thus $H(C,U)=2kh$. Again set
$$
 D=C\cap U,\quad V=C\triangle U,\quad Y=A\cup D,\quad
 Z=A\cup(C\setminus D).
$$
The pair $Y,Z$ is equivalent to $C,D$ since $C$ identifies its
original triple. The two label identities
$$
 w(Y)+w(Z)=K,\qquad 2w(Y)-K=w(U)-w(V)
$$
hold for any choice of $U$. The entropy argument of Section 2 of
upper.md gives
$$
 4kh\le H(Y)+H(Z)+H(V)+H(U\mid C,D).                        \tag{1}
$$
Indeed $H(Y,Z)=2kh-H(U\mid C,D)$ and
$I(Y;Z)\ge H(w(Y))\ge H(U\mid V)=2kh-H(V)$.

At coordinate $i$ write $a_i,b_i,c_i$ for the three membership
probabilities in one uniform triple, and $p_i$ for the membership
probability in $U$. The two experiments give $p_i=a_i,b_i$,
respectively. By independence between triples and subadditivity
across coordinates, the right side of (1) is at most the sum of
$$
 f(a_i+c_ip_i)+f(b_i+c_ip_i)
   +f(c_i+p_i-2c_ip_i)+(1-c_i)f(p_i).
$$
For the second term take the complement of $Z$. For the last use
$H(U_i\mid C_i,D_i)$ as an upper bound on the conditional
contribution. Given membership in $C$ the bit is known, while outside
$C$ its probability remains $p_i$.

Average the two inequalities and use concavity, replacing $p_i$
by $(a_i+b_i)/2=(1-c_i)/2$ and averaging the first two entropy
arguments as well. This gives
$$
 \begin{aligned}
 4kh &\le \sum_{i=1}^k G(c_i),\\
 G(x)&=2f(R(x))+f(S(x))+(1-x)f(P(x)),\\
 R(x)&=(1-x^2)/2,\quad S(x)=(1-x+2x^2)/2,\quad P(x)=(1-x)/2.
 \end{aligned}
$$

## A supporting line on the entire interval

Set $r=R(t), z=S(t), a_0=P(t)$. Since $f''(y)\le-4$, for
$0<y<1$, $0\le v\le1$ we have
$$
 f(v)\le f(y)+f'(y)(v-y)-2(v-y)^2.
$$
Apply this to the three terms of $G(x)$. Keeping the factor $1-x$
on the last, the coefficient of $(x-t)^2$ after subtracting
$G(t)+G'(t)(x-t)$ is bounded above by
$$
 -f'(r)+f'(z)+\tfrac12 f'(a_0)
 -(x+t)^2-2(x+t-1/2)^2-\tfrac12(1-x).
$$
The sum of the three subtracted quantities is at least
$1+t/2-25/48$ by completing the square in $x+t$. The resulting
upper bound is strictly negative. The derivative
$$
 G'(t)=-2t f'(r)+(2t-1/2)f'(z)-f(a_0)-a_0 f'(a_0)
$$
is negative too. Since $\sum_i c_i=kc$, when $c\ge t$ we obtain
$$
 4h\le G(t)+G'(t)(c-t)\le G(t)<4\log M-10^{-9}.
$$
The uniform slack for both ranges gives $\gamma<M$ by taking
products as in Section 3 of upper.md.

## Arithmetic checks

Run the standalone standard-library check with
~~~~
python3 -IB tighter.py
~~~~
It bounds natural logarithms by the first 64 terms of the series
for $2\operatorname{arctanh}((x-1)/(x+1))$. Writing
$y=(x-1)/(x+1)$, the absolute error is at most
$2|y|^{129}/(129(1-y^2))$. All interval endpoints and comparisons
are rational. In billionths rounded down, the four affine margins
in order of $c=0,t$ and $q=0,1$ are
$105874307,105874307,1267,1267$. The respective margins for
$4\log M-G(t)$, $-G'(t)$ and the negative quadratic coefficient
are $1267,1007634056,336073539$. The code also checks that this
certificate fails at $M=1.850325$ and when changing $d$ to $0.263$.
