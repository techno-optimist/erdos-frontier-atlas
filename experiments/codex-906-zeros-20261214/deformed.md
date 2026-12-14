# A uniform tail estimate for the deformed exponential

This is a companion to [the spiral calculation](spiral.md) for Erdős #906. It grew out of asking what happens when its local lattice becomes thin. It is an informal mathematical draft for review. We make no claim of priority.

Consider the [deformed exponential in Sokal's notation](https://icms.ac.uk/wp-content/uploads/archive/downloads/ALAN-SOKAL.pdf)
$$
  E_q(z)=\sum_{k=0}^\infty q^{k(k-1)/2}\frac{z^k}{k!},
  \qquad 0<|q|\le1,\qquad E'_q(z)=E_q(qz).
$$
For context see [Eremenko's list of Sokal's conjectures](https://www.math.purdue.edu/~eremenko/dvi/sokal.pdf), in particular Conjectures 2–4 on strict radial ordering, separation by a factor $1/|q|$ and simplicity. We use the normalization determined by the differential equation. The conclusions below concern the tail, with uniformity up to the unit circle in the indicated directions. They do not decide those conjectures for every zero.

**Theorem.** Let $\alpha$ be a fixed real number such that
$$
 m^2\|m\alpha\|_{\mathbb R/\mathbb Z}\longrightarrow\infty.             \tag{1}
$$
Fix $0<\rho_0<1$ and let $q=\rho e^{2\pi i\alpha}$ with $\rho_0\le\rho\le1$. For all sufficiently large integers $j$ there is a simple zero $z_j$ of $E_q$ with
$$
 z_j=-q^{-j}(j+\tfrac12)(1+o(1)),\qquad
 \frac{|z_{j-1}|}{\rho |z_j|}
     =1-\frac1{j+1/2}+o(1/j).                                        \tag{2}
$$
These zeros exhaust the tail. The errors and the thresholds can be chosen uniformly in $\rho$. The label $j$ here comes from the saddle point, with no stipulation about the numbering of the remaining finite set.

Condition (1) holds for almost every angle, since for every integer $A>0$ the sets $\{\alpha\in[0,1]:\|m\alpha\|\le A/m^2\}$ have summable measures. Separately, for all but at most countably many angles **every** zero is simple throughout the entire radius $0<\rho\le1$. This last assertion uses a different argument in Section 5.

## 1. Local coordinates for the entire radius

Write $s=-\log\rho$. For any large real $R$ and direction $\theta$ put
$$
 V=(R^{-1}+s)^{-1},\quad
 z=R e^{s(R-1/2)}e^{i\theta+w/\sqrt V},\quad u_k=(k-R)/\sqrt V .
$$
Thus $V$ is bounded below by a fixed positive constant and $V\le R$. Define
$$
 \begin{aligned}
 T(w)&=V^{-1/4}\sum_{k\in\mathbb Z}
 e^{\pi i\alpha k^2+i k(\theta-\pi\alpha)}
                  e^{-u_k^2/2+u_kw},\\
 H(w)&=\sqrt{2\pi R}\,V^{-1/4}
      e^{-R-sR^2/2-Rw/\sqrt V} E_q(z).
 \end{aligned}                                                        \tag{3}
$$
The real weight from $q$ and the radial shift is $e^{sR^2/2-s(k-R)^2/2}$. This proves that $H$ has the same sum as $T$ over $k\ge0$, with an additional factor
$$
 B_R(v)=\frac{\sqrt{2\pi R}\,e^{-R}R^{R+v\sqrt R}e^{v^2/2}}
                     {\Gamma(1+R+v\sqrt R)},\qquad
 v=(k-R)/\sqrt R=\sqrt{V/R}\,u_k .
$$

The period calculation in the [spiral note, Section 1](spiral.md#1-an-auxiliary-lattice) applies to $T$, with $V$ in the lattice periods and $R$ retained in the offset of $u_k$. The calculation uses only unit steps of $k$, so the change of offset does not affect it. In particular $|T(w)|e^{-(\operatorname{Re} w)^2/2}$ is periodic, its mean square is $\sqrt\pi$, and the simple zeros are
$$
 w_{j,l}=(j+1/2-R)/\sqrt V+i\sqrt V(\pi-2\pi\alpha j-\theta+2\pi l).
                                                                         \tag{4}
$$
If $\ell$ is the shortest nonzero lattice length, put $L=2\pi/\ell$. Then $L$ is bounded below by a positive absolute constant and
$$
 L=o(R^{1/6})                                                          \tag{5}
$$
uniformly. Indeed, for a shortest vector with integer indices $m,l$,
$|m|\le\ell\sqrt V$ and $\|m\alpha\|\le\ell/(2\pi\sqrt V)$. If $\ell R^{1/6}$ were bounded along some sequence, we would have $\ell\to0$, hence $V\to\infty$ and $|m|\to\infty$ by irrationality. But $m^2\|m\alpha\|\le\ell^3\sqrt V/(2\pi)$ would remain bounded.

## 2. Keeping relative control near a thin row of zeros

We record a local size $D>0$, depending on the chart (3). There are uniform constants such that
$$
 \begin{aligned}
 D&\ge c e^{-C L^2},\\
 |T(w)|&\le C D\exp(CL|w|+|w|^2/2) \qquad(w\in\mathbb C),\\
 |T(w)|&\asymp_A D\min(1,L\,\operatorname{dist}(w,T^{-1}(0)))
                                  \qquad (|w|\le A/L)
 \end{aligned}                                                         \tag{6}
$$
for any fixed $A$. Here is one proof that also explains the loss when the cell is long.

Use translated and rotated Euclidean coordinates $(x,y)$ for the **weighted modulus**, putting one zero at the origin and a shortest lattice vector along the vertical. The periods are then $(0,\ell)$ and $(L,\beta)$ for some $\beta$. For $|x|\le L/2$ set
$$
 U(x,y)=
 \exp(L|x|/2-x^2/2)
 \prod_{m\in\mathbb Z}
 \left|1-\exp\{-L|x-mL|+iL(y-m\beta)\}\right|,
$$
and extend periodically. The product part is already periodic by reindexing. The exponential prefactor extends with matching first derivatives. Near $x=0$ the prefactor $e^{L|x|/2}$ times the $m=0$ factor equals $2|\sinh(L(x+iy)/2)|$. Consequently $\Delta\log U$ equals $-1$ plus $2\pi$ times the same point masses as for the weighted modulus. This follows locally by harmonicity of the other logarithms, whose series converges locally uniformly off the rows. The logarithm of the ratio of the two moduli is harmonic on the torus and hence constant. Denote the weighted modulus by $c_0 U$.

The product over $m\ne0$ is bounded above and below by positive constants since the absolute exponents are at most $e^{-(|m|-1/2)L^2}$. The remaining factor is comparable to
$\min(1,L\,\operatorname{dist}((x,y),\Lambda))$, where $\Lambda$ is the lattice in these coordinates. This follows from $|1-r e^{it}|^2=(1-r)^2+4r\sin^2(t/2)$ and the fact that every other row is at distance at least $L/2$. The bounded lower bound on $L$ suffices for this comparison. Since the mean square is fixed, $c_0\ge c e^{-L^2/8}$. Choose $D$ to be $c_0$ times the periodic prefactor at the point corresponding to $w=0$. Its logarithm varies with Lipschitz constant at most $L/2$ before restoring the weight. This proves (6).

For $|w|\le A/L$ Cauchy's estimate on radius $j/(L+\sqrt j)$ gives
$$
 |T^{(j)}(w)|\le C_A D\, [C_A(L+\sqrt j)]^j\qquad(j\ge1).              \tag{7}
$$
The exponential in the second line of (6) on this circle is bounded by $C_A e^{C_A j}$, absorbed into the constant in the bracket.

## 3. The local error must be relative

An absolute error of order $R^{-10}$ would not suffice at the smallest allowed $D$. Instead we prove
$$
 H(w)=T(w)+O_A\big(D L^3/\sqrt R\big)\qquad (|w|\le A/L).             \tag{8}
$$
All constants below can depend on fixed $A$ and $\rho_0$. Put $b=R^{1/6}$. On the complex disk $|v|\le b$ we have $|B_R(v)|\le C$. To verify this, use Stirling's formula for $\log\Gamma(z+1)$ with error $O(1/|z|)$ in the sector $|\arg z|\le\pi/4$ at $z=R+v\sqrt R$. The linear and quadratic terms in the logarithm cancel, leaving $O((1+|v|^3)/\sqrt R)$. The same expansion on $|v|\le1$ gives $B_R(v)=1+O(1/\sqrt R)$. Thus if $B_R(v)=\sum b_jv^j$, then
$$
 |b_j|\le C b^{-j}, \qquad |b_0-1|+|b_1|+|b_2|=O(R^{-1/2}).
$$

Take $K=\lfloor\kappa b^2\rfloor$, with $\kappa>0$ a sufficiently small constant. Replacing $B_R$ by the Taylor polynomial through degree $K$ in the sum for $H$, and extending the polynomial sum to all integers $k$, gives
$$
 H(w)=\sum_{j=0}^K b_j(V/R)^{j/2}T^{(j)}(w)+O(e^{-c b^2}).            \tag{9}
$$
To justify the replacement, for $|v|\le b/2$ the pointwise Taylor error is $O(2^{-K})$. Summing the Gaussian costs at most a polynomial in $R$. In $|v|>b/2$, also $|u_k|>b/2$. The polynomial is bounded there by
$C(K+1)\max(1,(|u_k|/b)^K)$, absorbed by $e^{u_k^2/8}$ up to a polynomial factor for small fixed $\kappa$. These Gaussian tails are exponentially small in $b^2$, including all the newly added negative $k$.

For the tail of the exact sum with $k\ge0$, the weight is a Poisson probability of mean $R$ times $e^{-s(k-R)^2/2+\operatorname{Re}(w)u_k}$ and a polynomial prefactor. Since $|u_k|\le |v|+\sqrt s\,|k-R|$, completing the square bounds the extra exponential by $C_A e^{C_A|v|}$. For $|v|>b/2$ the Poisson tail with this weight is $O(e^{-c b^2})$. For instance use the centered moment generating function from the spiral calculation at $\pm(C_A+\epsilon b)$ with a sufficiently small fixed $\epsilon>0$. This proves (9).

The last error in (9) is negligible compared to $D R^{-1/2}$ by (5)–(6). For the terms of degree at least three, (7) gives after division by $D$ a bound by a constant times
$$
 \sum_{3\le j\le K}[C_A(L+\sqrt j)/b]^j=O_A((L/b)^3).
$$
Indeed choose $\kappa$ so the bracket is at most $1/2$ for large $R$, extract three powers and sum $(L+\sqrt j)^3\,2^{3-j}$. The lower-degree terms give $O_A((1+L^2)/\sqrt R)$. As $b^3=\sqrt R$, this proves (8). Cauchy's estimate on a slightly larger chart also bounds $H^{(j)}$ by $O_{A,j}(D L^j)$ for fixed $j$ there.

## 4. Localization, completeness and the radial gap

First take $R=j+1/2$, $\theta=\pi-2\pi\alpha j$. The model has a zero at the origin. Equations (5), (6), (8) and Rouché's theorem give exactly one simple zero $w_*$ of $H$ in a disk $|w|\le c_1/L$, for a fixed small $c_1>0$, and
$$
 |w_*|=O(L^2/\sqrt R)=o(1/L),\qquad |H'(w_*)|\asymp D L.             \tag{10}
$$
The derivative bound follows at zero for $T$ by (6), and then at $w_*$ for $H$ by Cauchy. This defines $z_j$. The first assertion of (2) follows since $V$ is bounded below.

Conversely start at any zero $z$ of large modulus and solve $|z|=R e^{s(R-1/2)}$ for $R$. It tends uniformly to infinity. Equations (6) and (8) at $w=0$ give a model zero within $O(L^2/\sqrt R)$. By (4) its label $j$ satisfies
$$
 R'=j+1/2=R+O(\sqrt V\,L^2/\sqrt R),\qquad
 \pi-2\pi\alpha j-\theta=O(L^2/\sqrt{V R})\pmod{2\pi}.
$$
The new variance $V'=(1/R'+s)^{-1}$ has $V'/V\to1$, and $\ell'/\ell\to1$ by comparing the two squared-length formulas term by term. The function $\log R+s(R-1/2)$ has derivative $1/V$, so in the chart centered at $R'$ the given zero is within $o(1/L')$ of its origin. Thus it is the zero in (10). All estimates are uniform. The disks in (10) for distinct large labels can be taken disjoint. Indeed let $R'\ge R$ and suppose the two charts overlap within the stated disks. Since $\ell\le2\pi\sqrt V$ we have $L\sqrt V\ge1$, and similarly at $R'$. Taking $c_1<1$ also ensures the exponential chart is injective there. Thus $\log(R'/R)\le2c_1$ and $1\le V'/V\le e^{2c_1}$. Comparison of the lattice lengths gives $L'\asymp L$. The derivative of $\log R+s(R-1/2)$ between the two centers is at least $1/V'$. Hence $R'-R=O(\sqrt V/L)=o(R)$ and the two variances and shortest lengths are asymptotic. In the chart for $R$ the separation of the two centers would then be, up to a factor $1+o(1)$, the length of a nonzero lattice vector, at least $2\pi/L$.

For the second assertion of (2) it is essential to compare neighboring zeros more precisely. In the chart at $j$ the derivative of $E_q$ vanishes exactly where
$$
 H(w)+\frac{\sqrt V}{R}H'(w)=0.
$$
Put $a=\sqrt V/R$. Taylor expansion at $w_*$ with (10) and $H''=O(D L^2)$ gives a root
$w_c=w_*-a+O(La^2)$ by Rouché on a circle of radius a sufficiently large constant times $La^2$ about $w_*-a$. Here $La=o(1)$. Since $E'_q(z)=E_q(qz)$, the point
$$
 q z_j\exp((w_c-w_*)/\sqrt V)
$$
is a zero. It is the zero labeled $j-1$. Its argument is within $o(1/(L\sqrt V))$ of $\pi-2\pi\alpha(j-1)$, and the difference of its log modulus from the center of that chart is
$w_*^{\rm re}/\sqrt V+O(R^{-2}+L\sqrt V/R^2)$ since
$\log(R/(R-1))=1/R+O(R^{-2})$. This places it inside the uniqueness region in (10). We obtain the stronger complex ratio
$$
 \frac{z_{j-1}}{q z_j}
 =\exp\!\left(-\frac1R+O(L\sqrt V/R^2)\right),
$$
which proves (2). In particular $|z_{j-1}|<|q|\,|z_j|$ in this uniform tail.

## 5. Exceptional parameters for multiple zeros

This argument is independent of (1). All mixed derivatives of $E_q(z)$ with respect to $q,z$ converge uniformly on $|q|\le1$, $|z|\le B$ for each finite $B$, taking derivatives from inside the disk. Direct differentiation gives the heat equation
$$
 q\partial_q E_q(z)=\tfrac12 z^2\partial_z^2 E_q(z).                 \tag{11}
$$
Suppose $z_0\ne0$ is a zero of multiplicity $m\ge2$ for $q_0\ne0$. If $q\to q_0$ through distinct parameters in the closed unit disk, choose either square root $t^2=(q-q_0)/q_0$. Then, locally uniformly in $\xi$,
$$
 \frac{E_q(z_0(1+t\xi))}{c t^m}
   \longrightarrow \sum_{j=0}^{\lfloor m/2\rfloor}
    \frac{m!}{2^j j!(m-2j)!}\xi^{m-2j},
 \qquad c=z_0^m E_{q_0}^{(m)}(z_0)/m!\ne0 .
$$
Indeed $(q_0\partial_q)^j$ at $q_0$ acts on the family by the falling product of the operator $(z^2/2)\partial_z^2$ with $j$ factors. Its highest derivative term is $(z^2/2)^j\partial_z^{2j}$. All lower derivatives vanish at the order needed in the scaled Taylor expansion. Taylor's formula in $q$ along the line segment is valid also at a boundary parameter by the uniform convergence of the derivatives.

The limit polynomial $P$ has only simple roots. It satisfies $P''+\xi P'-mP=0$, so a common zero with $P'$ would force the zero polynomial. Rouché on disjoint small circles gives $m$ distinct simple zeros, accounting for all zeros in a small fixed neighborhood of $z_0$. Thus multiple zeros cannot accumulate at this pair from other parameters. The parameter $q=0$ causes no difficulty because $E_0(z)=1+z$. Compactness shows there are only finitely many multiple-zero pairs with $|q|\le1$, $|z|\le B$, and at most countably many pairs in all. In particular, outside a countable set of directions there is no multiple zero anywhere on any radius in the parameter disk. This leaves open whether the exceptional set is empty.
