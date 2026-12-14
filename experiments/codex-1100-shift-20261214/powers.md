# Uniform entropy estimate with repeated prime powers

Let $n=\prod_{i=1}^k p_i^{e_i}$ with $e_i\ge1$ and $\tau=\prod_i(e_i+1)$.
The following argument gives
$$
 \tau_\perp(n)\ll \tau^\theta(\log(2\tau))^2,\qquad
 \theta=0.8895833,\quad 2^\theta<1.852641 .                    \tag{1}
$$
The same argument for exact translations has no logarithmic loss.
The essential hypotheses are injective labels, disjoint supports of
the two members of each pair, and either a common translation or comparable gaps with the separation in Section 1.
No estimate on the sizes of the primes is needed.

## 1. Gap classes

Write $w(A)=\sum_i A_i\log p_i$ on exponent vectors $0\le A_i\le e_i$.
Order these vectors by increasing $w$. Fix a nonempty family of
coprime consecutive pairs $(A,B)$ for which
$\delta=w(B)-w(A)\in[s,2s)$, $s>0$. Put $C=e-A-B$.
For a coprime pair $A_iB_i=0$ at each coordinate, so $C$ is an
exponent vector too. The values $w(C)=w(e)-w(A)-w(B)$ differ by
at least $2s$ across the selected pairs. Indeed the closed intervals
of consecutive sums have disjoint interiors and lengths at least $s$.
Thus $C$ determines its whole triple $(A,B,C)$. The same is true
of $A$ and of $B$. Let $\mathcal F$ be the family of these $C$,
$m=|\mathcal F|$.

There are $O((\log(2\tau))^2)$ occupied dyadic intervals of gaps.
Choose one gap from each interval $[2^j,2^{j+1})$ with $j$ even
that contains a gap. In increasing order each chosen gap is more
than twice its predecessor, hence greater than the sum of all its
predecessors. If $l$ gaps were chosen, all $2^l$ subset sums are
distinct, and each is a linear combination of the $\log p_i$
with integer coefficients of magnitude at most $le_i$. Hence
$$
        2^l\le\prod_i(2le_i+1)\le(2l+1)^k\tau.
$$
Since $k\le\log_2\tau$ and $\log_2(2l+1)=O(\sqrt l)$, this
suffices. Repeat for the odd indices.

## 2. Weighting the pairs

For the moment take any positive probability vector $\eta_e$ on
$\{0,\ldots,e\}$ for each exponent. Set
$$
 R_e(c)=\big[\eta_e(0)\eta_e(e-c)\big]^{-1/2},
 \qquad L(C)=\prod_i R_{e_i}(C_i).
$$
As the two digits $A_i,B_i$ are $0,e_i-C_i$ in some order, $1/L(C)$
is the geometric mean of the product probabilities of $A$ and $B$.
Both are injective functions of $C$, so $\sum_{\mathcal F}1/L(C)\le1$
by Cauchy–Schwarz. Take
$\lambda=31564/10^6$ and $b=\lambda/(1-\lambda)$. Hölder gives
$$
                    \sum_{\mathcal F} L(C)^b\ge m^{1/(1-\lambda)}.
                                                                    \tag{2}
$$

For each exponent let $\rho_e$ be a symmetric positive semidefinite
nonnegative matrix of total mass one and strictly positive row
marginal $\pi_e$. Define
$$
        K_e(c,u)=\rho_e(c,u)/(\pi_e(c)\pi_e(u)).
$$
Then $K_e-\mathbf1\mathbf1^\top$ is positive semidefinite. Indeed
$\rho_e-\pi_e\pi_e^\top$ is positive semidefinite by Cauchy–Schwarz
in the semidefinite form given by $\rho_e$, and rescaling the
coordinates gives the claim. Taking tensor products preserves the
lower bound by the all-ones matrix, by expansion into positive
semidefinite terms. On $\mathcal F^2$ take the pair $(C,U)$ of
random vectors with probability proportional to
$$
        L(C)^bL(U)^b\prod_i K_{e_i}(C_i,U_i).
$$
By the matrix bound and (2) the normalizing sum is at least
$m^{2/(1-\lambda)}$. With natural logarithms its entropy satisfies
$$
 H(C,U)\ge\frac{2\log m}{1-\lambda}
 -\sum_i\mathbb E\log\left(
    K_{e_i}(C_i,U_i)
    [R_{e_i}(C_i)R_{e_i}(U_i)]^b\right).                       \tag{3}
$$
All expectations using logarithms below refer only to entries in
the positive support. The joint law of the two vectors is symmetric.

## 3. Splitting the complement

Form the vectors
$$
 D_i=\min(C_i,U_i),\quad V_i=|C_i-U_i|,\qquad
 Y=A+D,\quad Z=A+C-D,
$$
where $A$ belongs to the triple of $C$. Each is an exponent vector.
The identity $Y+Z-e=A-B$ recovers $A,B$ by taking positive and
negative parts since their supports are disjoint. Thus $Y,Z$
recover $C,D$. Conversely $C,D$ give $Y,Z$. We have
$$
 H(Y,Z)=H(C,U)-H(U\mid C,D).
$$
Let $P=\lfloor w(Y)/s\rfloor$. Since
$$
 w(Y)+w(Z)=w(e)-\delta,\quad
 2w(Y)=w(e)-\delta+w(U)-w(V),
$$
given $Z$ there are at most two possibilities for $P$. Given $P,V$,
the label $w(U)$ lies in an interval of length $3s$, hence there
are at most two possibilities for $U$ by the separation in Section 1.
Consequently
$$
 \begin{aligned}
 H(Y)+H(Z)&\ge H(Y,Z)+H(P)-\log 2,\\
 H(P)&\ge H(U\mid V)-\log 2\\
     &=H(C,U)-H(V)-H(C\mid U,V)-\log 2.
 \end{aligned}
$$
The first inequality uses $I(Y;Z)\ge I(P;Z)$, since $P$ is a
function of $Y$. We obtain
$$
 2H(C,U)\le H(Y)+H(Z)+H(V)+H(C\mid U,V)+H(U\mid C,D)+2\log2 .
                                                                    \tag{4}
$$
The term $H(C\mid U,V)$ matters when $e_i\ge2$. For instance
$U_i=V_i=1$ can give either $C_i=0$ or $C_i=2$.

For a family with a fixed additive translation $\delta$ and
distinct labels $w(C)$ one uses $P=w(Y)$ instead, so both costs
of $\log2$ disappear.

## 4. Local certificate

Work at one coordinate of exponent $e$ and abbreviate $c=C_i$,
$u=U_i$, $d=\min(c,u)$, $j=|c-u|$. Fix trial probabilities
$r,v$ on the digit alphabet and conditional probabilities
$p(u\mid c,d)$, $q(c\mid u,j)$. They need only be positive at
possible values. Apply subadditivity across coordinates to the
right side of (4), including $H(C\mid U,V)\le\sum_i H(C_i\mid U_i,V_i)$
and similarly for $U$. Bound each entropy by the mean negative
logarithm of its trial probability, which follows from the
nonnegativity of relative entropy. Use $r$ for both $Y_i$ and
$e-Z_i$, as the latter transformation preserves entropy. Their
values are $d,d+e-c$ in some order since $e-Z_i=B_i+d$.
Thus the sum of the five entropy terms at this coordinate costs
at most the mean of
$$
 -\log\big[r(d)r(d+e-c)v(j)p(u\mid c,d)q(c\mid u,j)\big].
$$
Define
$$
 T_e(c,u)=\frac{K_e(c,u)^2}
 {r(d)r(d+e-c)v(j)p(u\mid c,d)q(c\mid u,j)} .
$$
Combine (3) and (4), and use symmetry in $c,u$ in the expectation.
Then $\log m$ is bounded by $(1-\lambda)\log2/2$ plus the sum
over coordinates of the mean values of
$$
 B_e(c,u)=\frac{1-\lambda}{8}\log[T_e(c,u)T_e(u,c)]
        +\frac{\lambda}{4}\log[R_e(c)^2R_e(u)^2].              \tag{5}
$$
We verify $B_e(c,u)\le\theta\log(e+1)$ whenever $\rho_e(c,u)>0$.
This proves (1) by summing over the gap classes.

For $e=1$ take $\eta_1(1)=306917526/10^9$. For $e\ge2$ take
$\eta_e(0)=1/2$ with the other half uniform over the positive
digits. Here $R_e(c)^2\le4e$, and we use this upper bound.

For $1\le e\le8$ the matrix $\rho_e$ is the integer matrix
`W(e)` in `powers.py` divided by the sum of its entries.
The trial probabilities are calculated from this matrix alone.
Under this particular law of $(c,u)$ take $r$ to be the mixture
with equal weights of the laws of $d$ and $d+e-c$, $v$ the law
of $j$, and $p,q$ the corresponding conditional laws of $u,c$
given the indicated variables. These are trial probabilities,
so no independence or prescribed marginals of the actual vectors
conditioned on the family are required.

For $e\ge9$ take $\rho_e$ uniform on the diagonal. Thus $K_e=e+1$
on its support, $v(0)=1$ and the two conditional probabilities
are 1. Take $r(e)=1/2$ and $r(i)=1/(2e)$ otherwise. We get
$T_e(c,c)\le (e+1)^2 4e$. Since $2\sqrt e\le(e+1)^{39/50}$
for $e\ge9$ by $6^{50}<10^{39}$ and logarithmic differentiation,
the ratio $B_e(c,c)/\log(e+1)$ is at most
$(1-\lambda)\cdot0.89+\lambda\cdot0.78<\theta$.

## 5. Exact arithmetic

Run `python3 -IB powers.py`. Positive definiteness is checked by
successive rational Schur complements with positive pivots.
For log intervals write $x=2^a z$, $1\le z<2$. With
$y=(z-1)/(z+1)$ use
$$
 0\le\log z-2\sum_{\ell=0}^{13}\frac{y^{2\ell+1}}{2\ell+1}
       \le\frac{2y^{29}}{29(1-y^2)}
$$
from the geometric series, including $z=2$ to bound the factor
$a\log2$. The minimum certified margins in billionths, rounded
down, are $72,8733845,32542229,24913720,20716517,12859145,23382830,33372489$
for exponents 1 through 8 respectively. The checker also tests
that a smaller proposed exponent fails this certificate and that
an indefinite matrix is rejected.
