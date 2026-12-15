# An entropy bound for translated pairs

Use the reduction in `limit.md`. The resulting growth constant
satisfies $\gamma<1.852641$. This proof uses only the following
properties of each finite construction. We have triples $(A,B,C)$
partitioning $[k]$, an additive label $w$ on subsets and a constant
$T$ such that
$$
 w(B)=w(A)+T
$$
in every triple. The values of $w(A)$ are distinct across triples,
and hence so are those of $w(B)$ and of $w(C)=K-2w(A)$, where
$K=w([k])-T$. In particular, $C$ determines its whole triple.
In Section 3 of `limit.md` take $w$ to be the leading label $a$,
$A,B$ the successful maximizing and minimizing subsets, and $C$
their complement.

Use natural logarithms and write $H$ for entropy,
$f(p)=-p\log p-(1-p)\log(1-p)$ with the continuous endpoint
values. Restrict to a nonempty layer of triples with respective
sizes $ak,bk,ck$ and let $\mathcal F$ be its family of sets $C$.
Put $h=k^{-1}\log|\mathcal F|$. At most $(k+1)^2$ layers occur.

## 1. A correlated pair of sets

Choose rational parameters
$$
 t=386165/10^6,\qquad d=298055/10^6,
$$
so $0<d<2t(1-t)$. First draw two subsets with independent coordinate
pairs of indicator bits, each pair having law
$$
 \rho=\begin{pmatrix}1-t-d/2&d/2\\d/2&t-d/2\end{pmatrix}.
$$
Each row and column marginal has success probability $t$.
The probability that both subsets belong to $\mathcal F$ is at
least the square of the probability for one. Indeed at each
coordinate use a common Bernoulli bit of parameter $t$ with
probability $1-d/(2t(1-t))$, otherwise draw two independent such
bits. Conditional on the shared positions and bits the two subsets
are independent and identically distributed. Apply Jensen's
inequality to the conditional probability.

Write $(C,U)$ for the resulting pair conditioned on both belonging
to $\mathcal F$. Define
$$
 D=C\cap U,\quad V=C\triangle U,\qquad q=\mathbb E|V|/k .
$$
For $0<z<1$ write $L_z(x,y)=-x\log z-y\log(1-z)$, extended linearly
to all real $x,y$. Define
$$
 \begin{aligned}
 L(c)&=L_t(c,1-c),\\
 J(c,q)&=-(c-q/2)\log(t-d/2)\\
   &\quad-(1-c-q/2)\log(1-t-d/2)-q\log(d/2).
 \end{aligned}
$$
Then
$$
 k^{-1}H(C,U)\ge 2h+J(c,q)-2L(c).                              \tag{1}
$$
Indeed each set in $\mathcal F$ has original probability
$\exp(-kL(c))$, so the conditioning event has log probability
at least $2k(h-L(c))$. Conditional entropy is the conditional
expectation of the negative log of the original probability plus
the log probability of the conditioning event. The expectation
here equals $kJ(c,q)$ by the counts of common ones, common zeros
and unequal bits.

## 2. Two uses of labels

Take $A,B$ from the triple determined by $C$, and put
$$
 Y=A\cup D,\qquad Z=A\cup(C\setminus D).
$$
Now $C=Y\triangle Z$ and $D=Y\setminus Z$. The unknown remainder
$U\setminus C$ is contained in the complement of $C$ and has
size $|C\setminus D|=|V|/2$. By the binomial entropy bound and
concavity,
$$
 H(Y,Z)\ \ge\ H(C,U)-k(1-c)f\left(\frac{q}{2-2c}\right).      \tag{2}
$$
Use this for $c<1$.

The additive relations are
$$
 w(Y)+w(Z)=K,\qquad 2w(Y)-K=w(U)-w(V).
$$
The first makes $w(Y)$ a common deterministic function of $Y$
and $Z$, so $H(Y)+H(Z)\ge H(Y,Z)+H(w(Y))$. This follows by
conditioning each term on the common function and using subadditivity.
The second relation and injectivity on $\mathcal F$ give
$$
 H(w(Y))\ge H(w(Y)\mid V)=H(U\mid V)
              =H(C,U)-H(V).                                   \tag{3}
$$
Here $U$ together with $V$ recovers $C$.

Any random subset of expected size $pk$ has entropy at most $kf(p)$
by subadditivity over its indicator bits and concavity. The mean
densities of $Y,Z,V$ are respectively $a+c-q/2,a+q/2,q$. Moreover
$$
 f(a+c-q/2)+f(a+q/2)\le 2f((1-c+q)/2)
$$
by replacing the first argument with its complement and averaging.
Combining (1)–(3) now yields
$$
 4h\ \le\ 4L(c)-2J(c,q)+F(c,q),\qquad
 F(c,q)=f(q)+2f((1-c+q)/2)+(1-c)f\left(\frac{q}{2-2c}\right).
                                                                    \tag{4}
$$

## 3. A fixed affine majorant

Write $M=1852641/10^6$. If $c\ge t$, the distinct sets $A$ and
the distinct sets $B$ give
$h\le\min(f(a),f(b))\le f((1-t)/2)$, including $c=1$.

For $0\le c\le t$ take $u=(1-t+d)/2$ and $v=d/(2-2t)$. The
elementary entropy bound $f(p)\le L_z(p,1-p)$ gives
$$
 F(c,q)\le F_*(c,q)=L_d(q,1-q)
  +L_u(1-c+q,1+c-q)+L_v(q/2,1-c-q/2).
$$
This inequality is used only at feasible densities. The right side
is affine on the entire rectangle $0\le c\le t$, $0\le q\le1$.
So to verify
$$
 4\log M-4L(c)+2J(c,q)-F_*(c,q)>10^{-9}
$$
it suffices to check the four corners, even though some are infeasible.
This and $\log M-f((1-t)/2)>10^{-9}$ are the five exact checks in
`upper.py`. Thus every layer satisfies
$h\le\log M-10^{-9}/4$.

For fixed $k$ the finite constructions of Section 3 of `limit.md`
with $m$ successful values can be repeated on $kt$ atoms for any
integer $t\ge1$, ignoring the special atom and using the same digit
labels. Each tuple of successes gives a partition triple on these
atoms with distinct leading sums and the same translation. Applying
the layer bound there gives
$$
 m^t\le(kt+1)^2\exp\big(kt(\log M-10^{-9}/4)\big).
$$
Take roots and let the number of repetitions tend to infinity.
The supremum characterization in `limit.md` gives $\gamma<M$.

## 4. Replay

Run `python3 -IB upper.py` with the standard library. For $x>0$,
put $y=(x-1)/(x+1)$. The identity
$$
 \left|\log x-2\sum_{j=0}^{39}\frac{y^{2j+1}}{2j+1}\right|
 \le\frac{2|y|^{81}}{81(1-y^2)}
$$
follows by integrating the geometric series. The code evaluates
these rational intervals and chooses each endpoint according to
the coefficient sign. In billionths, rounded down, the five
certified lower margins are $143,20505091,20505448,380,737$.
The first is for the large-$c$ case. The corners are ordered by
$c=0,t$ and then $q=0,1$. As negative controls the code checks
that the proposed certificate fails at $M=1.852640$ and rejects
the inadmissible parameters $t=1/3,d=1/2$.
