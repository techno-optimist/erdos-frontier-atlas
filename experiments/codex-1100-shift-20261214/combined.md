# The remaining prime powers

Continue the two experiments of [sides.md](sides.md), with the same
$\mu,\theta$ and natural logarithms. We bound the contribution to the
right side of (2) and the extra kernel term for every digit with
$e_i\ge2$. A trial law is used only to bound entropy. The actual
distribution within the layer can be very different.

## 1. Digits from 2 through 16

At a digit of exponent $e\ge2$ write $x=C_i$, $u=U_i$, $j=|x-u|$,
$a=\min(x,u)$. The two digits $Y_i,e-Z_i$ are $a,a+e-x$ in some
order, because $A_i B_i=0$. We give an upper bound on the cost of
the five entropies by choosing trial probabilities.

For a trial joint law $w$ of $x,u$, let $r$ be the equal mixture of
the laws of $a$ and $a+e-x$, let $v$ be the law of $j$, and take
the conditional laws of $u$ given $x,a$ and $x$ given $u,j$. Put
$$
 T_w(x,u)=
 \frac{\Pr_w(x,a)\Pr_w(u,j)}
 {w(x,u)^2 r(a)r(a+e-x)v(j)}.
$$
This is the reciprocal product of the five trial probabilities.
The sum of the five coordinate entropies in (2) is at most the
actual expectation of $\log T_w(x,u)$ by the cross-entropy bound.
The trial law only needs to cover the actual support.

For the correlated experiment take $w=\rho_i$, using the tables
below for $2\le e\le8$, divided by the sum of all entries.
The normalization does not affect positive definiteness, checked by
successive rational Schur complements. For $e=2,3,4$ the tables are
$$
 \begin{pmatrix}2745&958&235\\958&2149&402\\235&402&1915\end{pmatrix},\quad
 \begin{pmatrix}1604&653&647&71\\653&1266&395&337\\647&395&1289&276\\71&337&276&1086\end{pmatrix},
$$
$$
 \begin{pmatrix}
 1713&632&0&0&0\\632&1194&338&0&0\\0&338&1630&385&0\\
 0&0&385&1269&239\\0&0&0&239&1009
 \end{pmatrix}.
$$
For $e=5$ use three diagonal blocks of order two. The first two
are $\left(\begin{smallmatrix}1135&625\\625&1363\end{smallmatrix}\right)$
and the third is $\left(\begin{smallmatrix}1475&229\\229&573\end{smallmatrix}\right)$.
For $e=6,7,8$ use diagonal tables, all entries on the diagonal equal
to $1000$ except the last, respectively $385,360,340$. For $9\le e\le16$ take the
normalized diagonal table with entries $2,\ldots,2,1$. Write
$R(x,u)=T_w(x,u)K_i(x,u)^2$. By symmetry of the actual law the cost,
including the kernel term, divided by four is at most
$$
       A_e=\max_{w(x,u)>0}\frac18\log[R(x,u)R(u,x)].
$$

For the independent experiment use the trial law
$$
 w(x,u)=p_x\big(\mathbf1_{u=0}+p_{e-u}\big)/2,
$$
where $p=(0.52,0.33,0.15)$ for $e=2$ and $p$ is uniform otherwise.
Write $T=T_w$. To evaluate the mean of the cross-entropy bounds,
let $x=C_i$, $y=C'_i$ in the two uniform triples. They are independent
with a common, possibly nonuniform, distribution. Averaging over
$U=A',B'$ makes $u$ equal to $0,e-y$ with equal probabilities,
allowing equal values. Also average by interchanging $x,y$.
Thus the contribution divided by four is at most
$$
       B_e=\max_{x,y}\frac1{16}
         \log[T(x,0)T(x,e-y)T(y,0)T(y,e-x)].
$$
The law $p$ above is only a convenient trial for this maximum.

The strict upper bounds below are in units of $\log(e+1)$.
Each convex combination with weights $1-\mu,\mu$ is below $\theta$.

| Exponent $e$ | $A_e$ | $B_e$ |
|---|---:|---:|
| 2 | 0.880 | 0.910 |
| 3 | 0.870 | 0.920 |
| 4 through 16 | 0.886 | 0.890 |

## 2. Remaining digits

Put $b=e+1\ge18$. In the correlated experiment use the uniform diagonal
law, giving $K_i=b$ on its support. The difference and both conditional
entropy terms vanish. For $Y_i,e-Z_i$ use trial mass $1/2$ at $e$,
uniformly distributing the remainder over the other digits. At least
one of the two digits is $e$. Including the kernel, the contribution
divided by four is at most
$$
        (2\log b+\log(4e))/4\le\tfrac34\log b+\tfrac12\log2.
$$

In the independent experiment the averaged law of $u$ has probability
at least $1/2$ at zero. Hence the averaged conditional entropy of
$u$ given $x,a$ is at most $\log2+\tfrac12\log b$ by conditioning
reduction and concavity. Given $u,j$, at most two values of $x$ are
possible and there is only one when $u=0$. This costs at most
$\tfrac12\log2$ on average. The mixture of $Y_i,e-Z_i$ over both
choices of side and both coordinates has mass at least $1/4$ at
zero, since $u=0$ forces $a=0$. Their mean entropy is therefore at most $\phi(1/4)+\tfrac34\log b$
by concavity and the maximal entropy with the given mass at zero. Bounding the
entropy of $j$ by $\log b$ gives a total divided by four at most
$$
      \tfrac34\log b+\tfrac12 \phi(1/4)+\tfrac38\log2.
$$
The convex combination is below $\theta\log b$ at $b=18$ and remains
so for larger $b$ since $\theta>3/4$. This proves the uniform estimate (1) of [sides.md](sides.md).

## 3. Exact checks

Run the following in the directory containing powers.py, tighter.py
and combined.py.

~~~~
python3 -IB combined.py
~~~~

Positive definiteness is tested by rational Schur complements.
Logarithms are enclosed with rational arithmetic using
$$
 \left|\log x-2\sum_{j=0}^{N-1}\frac{y^{2j+1}}{2j+1}\right|
 \le\frac{2|y|^{2N+1}}{(2N+1)(1-y^2)},\qquad y=\frac{x-1}{x+1}.
$$
Use $N=64$ for the binary and supporting-line checks. For the higher
digits one may use $N=14$ after extracting a power of two to put
the argument in $[1,2]$. The script also checks the sign of the
quadratic remainder in the supporting-line proof. It evaluates the four affine margins, both local maxima for
every exponent from 2 to 16, all mixture bounds, and the tail and
base inequalities. In billionths the four binary margins rounded down
are $845,845,672,671$. The smallest local margin for the nonbinary
digits exceeds $0.000524$ and the tail margin exceeds $0.00745$.
The script rejects a mixture weight of $0.227$ and a uniform trial
distribution at exponent two.
