# Exact local bound in the critical range

Write $Y=H^{1/64}$. Use $F$ for a positive scale and $f(t)=F(t/S)^{1/3}$. Assume
$$
|\log_Y S-19|,\quad |\log_Y F-49|,\quad |\log_Y E+30|\le 0.001.
$$
A point here is an integer pair $(s,A)$ with $S\le s<2S$ and $|A-f(s)|\le E$. For large $Y$ there is at most one point for each $s$. Put $\lambda_k=F/S^k$. All constants are absolute, and $Y$ is sufficiently large.

**Local claim.** A set of such points in an interval of length $Y^{4.01}$ satisfying
$$
Q(s)A=P(s),\qquad \deg P\le4,\qquad 0\ne Q,\quad \deg Q\le2
$$
has bounded cardinality. The coefficients may be real. Cancel common factors, discarding at most two points where cancellation could fail. The proof first handles $\deg Q\le1$, then uses that case for $\deg Q=2$.

## Divided differences and initial spacing

Denote divided differences of the observed $A$ by $A[x_0,\ldots,x_k]$. If all abscissae in the set are separated by at least $U$, the contribution to a $k$th divided difference from rounding errors is at most $(k+1)E U^{-k}$. The contribution from $f$ is its $k$th derivative at an intermediate point divided by $k!$. In particular for five arbitrary distinct abscissae the fourth divided difference has magnitude comparable to $\lambda_4$ since $E=o(\lambda_4)$. Multiplying it by their Vandermonde gives a nonzero integer. Thus any five distinct abscissae have span at least $Y^{2.699}$, since $\lambda_4\le Y^{-26.995}$ and $10(2.699)<26.995$. Taking every fourth point in sorted order supplies separation $U=Y^{2.699}$, losing only a constant factor.

## Polynomial case

When $Q$ is constant the fourth divided difference excludes degree at most three on five points. For degree four, write $c$ for the leading coefficient of $P/Q$, so $|c|\ll\lambda_4$. Use the twelve integer columns $s^i A^j$ with $0\le i<4$ and $0\le j\le2$. On twelve distinct points their degrees after substitution run from zero to eleven, so by triangularity their determinant is equal in absolute value to $|c|^{12}$ times the absolute Vandermonde. This tends to zero as $66(4.01)-12(26.995)<0$, a contradiction.

## A determinant for a rational graph

Let $b=\deg Q\in\{1,2\}$. Choose an anchor $x_0$ in the set and a scale $L$ much larger than the interval width $W=Y^{4.01}$. Put $q_0=Q(x_0)\ne0$ and $t=(s-x_0)/L$. Suppose that, as polynomials in $t$, the following two expressions have uniformly bounded coefficients for some polynomial $C$ of degree at most three.
$$
\frac{Q(s)}{q_0},\qquad
\frac{P(s)-Q(s)C(s)}{q_0\lambda_4 L^4}.
\tag{1}
$$
It follows that $|Q(s)|\asymp |q_0|$ at all the points, by the constant term and $W/L=o(1)$.

Fix $r=100$, $N=(3+b)r+b$. On $N$ distinct points take the integer columns
$$
s^i\quad(0\le i\le 3r+b-1),\qquad
s^i A^j\quad(0\le i<b,\ 1\le j\le r).
\tag{2}
$$
Their determinant is nonzero. Clearing each row by $Q(s)^r$ gives polynomials of degree at most $N-1$ that are linearly independent. Indeed a relation reduced modulo $Q$ forces the polynomial multiplying $P^r$ to vanish since its degree is below $b$ and $P$ is coprime to $Q$. Divide by $Q$ and repeat.

Replacing $A$ by $A-C(s)$ and $s$ by $s-x_0$ leaves the determinant unchanged. For the first replacement, every additional monomial $s^iA^j$ has strictly smaller $A$-degree than its original column and weight $i+3j\le3r+b-1$. Whenever $j>0$ and $i\ge b$, use $Q(s)A=P(s)$ to rewrite $s^b A$ in terms of lower powers of $s$ times $A$ and a polynomial of degree at most four. This does not increase the weight. Reduction terminates and places each added term in the span of earlier columns in increasing $A$-degree. The second replacement is triangular in each group.

Multiply each translated row by $(Q(s)/q_0)^r$. The resulting columns are polynomials in $t$ of degree at most $N-1$, with coefficients
$$
O_r\bigl(L^i(\lambda_4 L^4)^j\bigr)
$$
for the column indexed by $(i,j)$, by (1). The determinant factors into a coefficient determinant and a Vandermonde in the $t$ coordinates. Undoing the row multiplication gives
$$
1\ll_r (W/L)^{N(N-1)/2}\,
L^{(3r+b-1)(3r+b)/2+rb(b-1)/2}
(\lambda_4 L^4)^{br(r+1)/2}.
\tag{3}
$$
For $b=1$ and $L=Y^{16}$ this is impossible, and likewise for $b=2$ and $L=Y^{6.15}$. Indeed substituting $\lambda_4\le Y^{-26.995}$ makes the exponent on the right at most $-52322.75$ and $-13157.99$ respectively. We now verify (1) at those scales.

## Linear denominator

Select the separated subset from the initial spacing argument and use six of its abscissae $x_0,\ldots,x_5$. The fifth divided difference of $QA=P$ is zero. Write $Q(s)=q_0+q_1(s-x_0)$. The product rule gives
$$
q_0 A[x_0,\ldots,x_5]+q_1 A[x_1,\ldots,x_5]=0.
$$
Consequently
$$
|q_1/q_0|\ll S^{-1}+ E U^{-5}/\lambda_4\ll Y^{-16}
$$
since $U=Y^{2.699}$. This verifies the first part of (1).

For the second part choose $C$ to interpolate the first four points. With $Z(s)=\prod_{i=0}^3(s-x_i)$, the polynomial $P-QC$ equals $Z$ times a constant of size $O(|q_0|\lambda_4)$ by evaluation at $x_4$. This proves (1) for the linear case. Thus there are $O(1)$ points on any such linear-denominator relation in the full width $W$.

## Improve the separation for the quadratic case

Every interval of width $Y^{3.70}$ contains $O(1)$ points even without the given rational relation. For seven points use the columns $1,s,\ldots,s^4,A,sA$. Normalize $s$ by $S$ and $A$ by $F$, and put $R=Y^{3.70}/S$, $\delta=E/F$. The absolute determinant is
$$
\ll S^{11} F^2 (R^{21}+\delta R^{15}+\delta^2 R^{11}).
$$
Indeed expand the rows into their smooth values and their errors supported in the last two columns. With zero or one error rows the smooth minors are bounded by the corresponding Vandermonde order via divided differences of smooth functions with uniformly bounded derivatives on $[1,2]$. With two error rows the remaining smooth minor costs $R^{10}$, and the error minor costs $O(\delta^2 R)$ by the two-column Vandermonde. More error rows contribute zero. The displayed upper bound tends to zero. Even at the endpoints of the allowed box we have $S^{11}F^2\le Y^{307.013}$, $R\le Y^{-15.299}$, $\delta\le Y^{-78.998}$.

Hence every seven-row minor vanishes, giving a common relation with $\deg P\le4$ and $\deg Q\le1$. If there are at least seven points the relation must have $Q\ne0$ by the root bound for a quartic. The previous cases prove the asserted interval bound. Selecting every sufficiently large fixed number of points in order now gives separation $U=Y^{3.70}$.

## Quadratic denominator

Take seven points of that separated subset. Write
$$
Q(s)=q_0+q_1(s-x_0)+q_2(s-x_0)(s-x_1).
$$
Use the fifth and sixth divided differences of $QA=P$ to obtain
$$
\begin{pmatrix}
 A[x_1,\ldots,x_5]&A[x_2,\ldots,x_5]\\
 A[x_1,\ldots,x_6]&A[x_2,\ldots,x_6]
\end{pmatrix}
\binom{q_1}{q_2}
=-q_0\binom{A[x_0,\ldots,x_5]}{A[x_0,\ldots,x_6]}.
$$
The matrix determinant has magnitude comparable to $\lambda_4^2$. For orders $k=3,4,5$ the observed divided differences are
$$
\binom{1/3}{k}\frac{f(x_0)}{x_0^k}+o(\lambda_k)
$$
uniformly, as $W=o(S)$ and $E U^{-k}=o(\lambda_k)$. The determinant's leading coefficient is
$$
\binom{1/3}{4}^2-\binom{1/3}{3}\binom{1/3}{5}
=-10/59049\ne0.
$$
For order six use the upper bound $O(\lambda_6+E U^{-6})$. Cramer's rule gives
$$
|q_1/q_0|\ll S^{-1}+\lambda_3 E U^{-6}/\lambda_4^2\ll Y^{-6.15},
\qquad
|q_2/q_0|\ll S^{-2}+ E U^{-6}/\lambda_4\ll Y^{-12.30}.
$$
The first bound uses $-7.996-29.999-22.2+54.010=-6.185$. This proves the first part of (1) for $L=Y^{6.15}$.

Again interpolate a cubic $C$ at $x_0,\ldots,x_3$. Now $P-QC=Z(s)(c_4+c_5(s-x_4))$ with
$$
c_4=Q(x_4) A[x_0,\ldots,x_4],\qquad
c_5=Q(x_5) A[x_0,\ldots,x_5]+Q[x_4,x_5] A[x_0,\ldots,x_4].
$$
Consequently $|c_4|\ll |q_0|\lambda_4$ and $|c_5|\ll |q_0|\lambda_4/L$ since $L\ll S$ and the scaled coefficients of $Q/q_0$ are bounded. This verifies (1) and completes the local claim using (3).
