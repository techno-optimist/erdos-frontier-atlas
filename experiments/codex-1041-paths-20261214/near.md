# Lifting from any odd admissible degree

The [multiplier proof](multipliers.md) works without $3\mid m$. We
show this by treating the cubic coefficient as a function of the
ratios of the three indices to $m$. The arithmetical extension is
$$
 n=u\cdot5^a9^b11^c13^d15^j17^e19^r21^s23^t8^f,\qquad
 u\in\{7,9\},\quad a,b,c,d,e,j,r,s,t\ge0,\quad f\in\{0,1\}.
$$
In particular every multiplier works from [the degree-seven
construction](seven.md). Run both replays from the same directory.

~~~sh
python3 -IB multipliers.py
python3 -IB near.py
~~~

## 1. A symmetric trilinear coefficient

Fix one of the ten multipliers $q$. Use $a,b,F,g,Z,H_T,M(p)$ as in
Sections 1 and 2 of [the multiplier proof](multipliers.md), so in this
calculation $a=\lfloor(q-1)/2\rfloor$, $b=\lfloor q/2\rfloor$ and
$H_T=|T|^{-2p}$ depends on the mode. Let $D(p)$ be the determinant of
the **real** system from $M(p)$, using real rows at all real and
upper-half-plane points, followed by imaginary rows at upper-half-plane
points. Conjugation of the omitted rows shows that this is an invertible
system for the real unknowns whenever $0<p\le1/2$.

For $0<p<1/2$ use the real solution $R(p)$ of
$M(p)R=-\mathbf 1$ and define
$$
 U_p=1+\sum_{j=1}^a R_j(p)T^j,\qquad
 W_p=\sum_{j=1}^b R_{a+j}(p)T^j,
 \qquad L_p=pU_p+TU_p',\quad N_p=-pW_p+TW_p' .
$$
For $p+r+s=1$ with all three arguments in $(0,1/2)$ let
$Y(p;r,s)$ be entry $a+1$ of the real solution with matrix $M(p)$
and right side
$$
 -\frac{N_r N_s}{2F''(T)T^3}
   +H_T\overline{\left(\frac{L_rL_s}{2F''(T)T}\right)}
 \qquad (T\in Z).
$$
The symmetric coefficient is
$$
 C(p,r,s)=-\frac{1}{6g^2}\left[
 \prod_{t=p,r,s}\big((1-t)R_{a+1}(t)\big)
 -\frac{4 f_2}{g}prs
 +\sum_{\rm cyc}
   \big((1+p)R_1(p)rs-2g p(1-p)Y(p;r,s)\big)
 \right].
 \tag{1}
$$
There are three product factors and three cyclic summands, counting repeats.

For clarity, take real inputs and write the polynomial variation
through degree two as
$\sum x_k A_k+\sum x_j x_l B_{jl}$ with ordered pairs and symmetric
$B_{jl}$. For $p=k/m$ and $T=z^m$,
$$
 A_k=z^kU_p+z^{-k}W_p,\qquad
 A_k'=m\big(z^{k-1}L_p+z^{-k-1}N_p\big).
$$
These formulas follow from the first-order Fourier equations.
Suppose $k+j+l=m$ with each index between $1$ and $(m-1)/2$,
and set $r=j/m$, $s=l/m$. The quadratic forcing at an outer point
is $A_j'A_l'/(2Q_0'')$ with $Q_0''=i m^2 z^{-2}T^2 F''(T)$.
The exponents $j-l$ and $l-j$ do not give modes $\pm k$ since
$2j,2l<m$. The sum and negative sum use
$z^{j+l}=z^{-k}T$ and $z^{-j-l}=z^k/T$. Taking the real-part Fourier
equation in mode $k$ and dividing by $iz^k/2$ now gives the system
defining $Y$. In particular the coefficient of $z^{m-k}$ in $B_{jl}$
is $-iY(p;r,s)$.

Apply the cubic residue formula (2) in [the multiplier proof](multipliers.md).
In $-A_k' B_{jl}'/Q_0'$ only the powers $k,m-k$ before differentiation
can contribute, since $B_{jl}$ has no low free terms. In
$A_k'A_j'A_l'/(6Q_0'^2)$ the powers before differentiation must sum to
$m$ or $2m$. For $m$ all three are low. For $2m$ either one low power
has been increased by $m$, or the three powers are $m-k,m-j,m-l$.
No mixed sign pattern can sum to a multiple of $m$ since twice any
of $k,j,l$ lies strictly between 0 and $m$. The correction to the
leading reciprocal square is $-4 f_2 T/g$. Symmetrizing the ordered
triples gives exactly $mC(p,r,s)$ for each ordered triple in the
real restriction of $\mathcal B_m$. In particular
$3C(1/3,1/3,1/3)=\mathcal B_3(1)$ as a check.

For every odd $m\ge7$ choose $k$ nearest $m/3$, and use the indices
$k,k,m-2k$. They lie in the required range and $x=k/m$ belongs to
$[2/7,2/5]$, since $|k-m/3|\le1/3$. It remains to show
$C(x,x,1-2x)\ne0$ throughout that interval.

## 2. A polynomial approximation after clearing denominators

Put $x=(12+2t)/35$, $y=1-2x$ and
$$
 E(t)=D(x)^2 D(y) C(x,x,y),\qquad -1\le t\le1 .
$$
We give explicit coefficient bounds to avoid any assumption about
interpolation errors. The function $E$ is a sum of terms
$P(t)e^{\lambda t}$ with $\deg P\le4$, $\lambda$ real, $|\lambda|<3$.
The sum of all absolute polynomial coefficients in this expansion
can be bounded by $10^{160}$. Here are details.

For the fixed polynomial the interval checks give
$$
 1/30<|T|<5/4,\quad |F''(T)|>1/16,\quad
 1/10<|g|<2,\quad |f_2|<4,\quad
 \sum_{T\in Z}|\log |T|^2|<12 .
$$
Use the sum of absolute polynomial coefficients, added over the
exponential terms, as the coefficient bound. It is submultiplicative.
Each determinant $D$ and each numerator $DR_i$ from Cramer's rule
uses at most $22!$ terms, each a product of at most 22 entries.
The powers of the points are bounded by $(5/4)^{11}<12$. The constant
exponential factors together are below $e^5$ since each row supplies
at most one factor $H_T$ and both $x(0),y(0)<0.4$. A conjugate pair
has two rows and its logarithm occurs twice in the displayed bound.
Thus each determinant numerator has bound at most
$22!\,12^{22} e^5<10^{47}$. It follows that $DL_p$ and $DN_p$
in their respective modes have bound
$(1+11\cdot12\cdot12)10^{47}<10^{51}$ and degree at most one,
since the affine arguments have coefficient sums below 1.

In Cramer's rule for $Y(p;r,s)$ multiply the replaced column
by $D(r)D(s)$. The product numerators in that column have bound
$10^{102}$, and both fixed reciprocal factors are at most
$8\cdot30^3$. Allow $10^{108}$ for this column, leaving its possible
$H_T$ factor in the row accounting for $D(p)$. The full numerator
$D(p)D(r)D(s)Y(p;r,s)$ therefore has bound below $10^{155}$ and
degree at most two. Taking real or imaginary rows cannot increase
these bounds because the exponents are real. In (1) the extra factors
$p(1-p)$ raise this bound to degree four. All remaining
factors in (1), the cyclic sum and $1/(6g^2)$ fit within the stated
$10^{160}$. The three groups of rows have argument slopes
$2/35,2/35,-4/35$, so each absolute frequency is at most
$12(2+2+4)/35<3$.

Replace every exponential by its Taylor polynomial through order 140.
The resulting real polynomial $P_*$ has degree at most 144 and
$$
 \max_{[-1,1]}|E-P_*|
  \le 2\cdot10^{160}\frac{3^{141}}{141!}<10^{-12},
$$
by the geometric tail. The replay need only evaluate $E$, without
constructing $P_*$.

## 3. From 401 samples to the interval

Let $c=7E(0)/8$. For all ten multipliers the replay verifies
$|c|>10^{-6}$ and
$$
 |E(t)/c-1|<1/5
 \quad\text{at}\quad
 t=\pm\frac{200^2-j^2}{200^2+j^2},\qquad 0\le j\le200.
$$
These are cosine samples at angles $2\arctan(j/200)$ and their
reflections about $\pi/2$. Each angle in $[0,\pi]$ is within
$1/200$ of a sample by the derivative bound for arctangent.

Use the trigonometric Bernstein inequality
$\|U'\|_\infty\le d\|U\|_\infty$ for a real trigonometric polynomial
of degree at most $d$, proved in [multipliers.md](multipliers.md).

Apply this to $U(\theta)=P_*(\cos\theta)/c-1$. Its absolute value
at samples is below $0.201$. By evenness and periodicity its supremum
$M$ is attained in $[0,\pi]$. Consequently
$M\le0.201+(144/200)M$, so $M\le0.72$.
Including the approximation error gives $|E/c-1|<0.73$ throughout
$[-1,1]$. This proves the required nonvanishing.

The script uses the same root enclosures as [multipliers.py](multipliers.py),
real interval LU elimination with pivoting, and the exponential series
through order 54 for arguments of absolute value at most 5. Its
geometric tail is below $2\cdot5^{55}/55!<2^{-100}$. Printed
approximations do not enter any decisions.

## 4. Propagating the angle budget from seven

For the [degree-seven example](seven.md) the two directions satisfy
$|\xi+\eta|=2\cos(3\pi/7)=2\sin(\pi/14)<1/2$. Each lift rotates both
directions by the same angle, so the magnitude of their sum is
unchanged. Use projection threshold $0.15+1/m$ and retain
$r<0.03|c|$ for the slit comparison in the notation of the starting
pattern. Its limiting projection ratio exceeds $0.33$ by
[the degree-seven proof](seven.md).

In Section 5 of [the multiplier proof](multipliers.md) the relative
angle shift is at most $\pi/(2m)+o(1)$, so the normalized projection
drop is at most $\pi/(4m)+o(1)$. This is less than
$(1-1/q)/m$ for small enough lift parameter. The new threshold is
therefore preserved and always exceeds the slit loss. The angle
argument for the degree-nine starting pattern already applies.
This proves the stated family.
