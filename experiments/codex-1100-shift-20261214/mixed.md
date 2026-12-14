# Prime powers and the actual gaps between divisors

Write \(f(n)=\tau_\perp(n)\), \(\tau=\tau(n)\) and
\[
 k=\#\{p:p\parallel n\},\qquad R=\prod_{p^e\parallel n,\ e\ge2}(e+1),
 \qquad \tau=2^k R.
\]
Put \(L_*=1.8526409,\ L=1.852641,\ \beta=\log_2 L\).
The claim is
\[
 f(n)\ll (1+\log\tau)^2 L_*^k R^{0.8894}
 \quad\Longrightarrow\quad f(n)\ll \tau^\beta .                  \tag{1}
\]
Here \(0.8894<\log_2 L_*<\beta<0.889584\). The strict slack absorbs
any fixed power of \(1+\log\tau\), at the cost of an unspecified constant.
See [regular.md](regular.md) for arithmetic consequences.

The proof keeps the actual gaps instead of making them exactly equal
by rounding. It pays only powers of \(\log\tau\) even when one prime has
a very large exponent. Its two encodings are the ones in
[count.md](count.md), with a correction for ambiguity at prime powers.

## 1. The family and the two labels

Let \(E\) be the vector of prime exponents in \(n\), and let \(w\) be
the additive weight on exponent vectors with coordinates \(\log p\).
A counted pair has exponent vectors \(A,B\), with \(A_iB_i=0\) and
\(C=E-A-B\ge0\). Put \(\delta=w(B)-w(A)>0\). Take a dyadic shell
\(h\le\delta<2h\). Any two different pairs in this shell have their
\(w(C)\) values at least \(2h\) apart. Indeed the two intervals in
logarithms have disjoint interiors, and the sums of their endpoints
differ by at least the sum of their lengths.

There are \(O((1+\log\tau)^2)\) occupied shells. From every other
dyadic index (fix its parity) choose one gap in each occupied shell.
Each chosen gap is more than twice the preceding one, so all subset
sums of these \(s\) gaps are different. But each is a linear combination
of the \(\log p\)'s with integer coefficients of absolute value at most
\(se\) for \(p^e\parallel n\). Hence
\[
 2^s\le\prod_{p^e\parallel n}(2se+1)
       \le\tau(2s+1)^{\log_2\tau}.
\]
Use \(1+\log_2(2s+1)\le4\sqrt{s}\) for \(s\ge1\) and repeat with opposite
parity. The elementary inequality follows at 1 and by differentiation.

Fix a nonempty shell of size \(m\) and identify
it with its family of vectors \(C\). For two members \(C,U\), set
\[
 D=\min(C,U),\quad V=|C-U|,\quad Y=A+D,\quad Z=A+C-D ,
\]
coordinatewise. Here \(A,B,\delta\) belong to \(C\). Then
\[
   w(Y)+w(Z)=K_C=w(E)-\delta,\qquad
   2w(Y)-K_C=w(U)-w(V).                                       \tag{2}
\]
Given \(Y,Z\), the identity \(Y+Z=E+A-B\) recovers \(A,B\) by taking
positive and negative parts of \(Y+Z-E\). Thus it recovers \(C,D\).

Group ordered pairs by the integer \(\ell=\lfloor w(Y)/h\rfloor\).
For fixed \(\ell,V\), (2) puts \(w(U)\) in an interval of length \(3h\),
so there are at most two choices of \(U\). For fixed \(Z\), (2) likewise
leaves at most three possible bins \(\ell\). Both assertions hold
regardless of prime powers.

## 2. The local inequality for a prime of exponent \(e\ge2\)

All the indices in this section range from \(0\) to \(e\). Let \(K\)
be a symmetric nonnegative positive semidefinite matrix with positive
row sums. Write
\[
 H_{cu}=\frac{K_{cu}\sum_{i,l}K_{il}}
                 {(\sum_i K_{ci})(\sum_i K_{ui})}.
\]
Then \(H-\mathbf1\mathbf1^\top\succeq0\) by Cauchy–Schwarz in the
quadratic form of \(K\). Use positive numbers \(S_{cu}\) with
\(S_{cu}S_{uc}=1\), and let \(G_{cu}=H_{cu}S_{cu}\).

Let \(x,y,z\) be probability vectors and use numbers
\(\alpha_{cu}>0\) with
\[
       \sum_{c:\ |c-u|=v,\ K_{cu}>0}\alpha_{cu}\le1
       \qquad\text{for every }u,v.                            \tag{3}
\]
We only need \(x_v>0\) for differences used by \(K\). The vectors
\(y,z\) are positive. The local requirement is, for
\(0\le d\le c\), \(a\in\{0,e-c\}\),
\[
 \sum_{\substack{u:\min(c,u)=d\\ K_{cu}>0}}
       \frac{G_{cu}^2}{x_{|c-u|}\alpha_{cu}}
       \le (e+1)^{3.542}\ y_{a+d}z_{a+c-d}.                 \tag{4}
\]
The options for \(a\) are exactly the allowed digits of \(A\) once
\(C_i=c\) is specified.

**Small exponents.** [laws.py](laws.py) gives rational data for
\(e=2,3,4,5\). The lists are the upper triangle of \(K\) in row
order, \(x,y\) before normalization, the ambiguous shares for \(c<u\)
in row order, and the strict upper triangle of \(S\). Take \(z\)
to be \(y\) reversed. Shares and tilts are in units of \(1/10000\).
Ambiguity occurs when \(c<u\) and \(2u-c\le e\), with the other
share at \(2u-c,u\) equal to one minus the recorded share. Unique
options have share one. Reversing a tilt takes its reciprocal.
The data came from numerical optimization. [power_check.py](power_check.py)
verifies positive definiteness by rational elimination and checks every
instance of (3) and (4) using exact powers, \(3.542=1771/500\).

| \(e\) | Inequalities (4) | Strict upper bound on maximum ratio to \(y z\) |
|---:|---:|---:|
| 2 | 9 | 47.703575 |
| 3 | 16 | 122.274753 |
| 4 | 25 | 250.834553 |
| 5 | 36 | 447.262649 |

**Remaining exponents.** Put \(b=e+1\ge7,\ t=1/\sqrt b\).
Use a diagonal \(K\) with diagonal entries \(1/t\) below index \(e\)
and 1 at \(e\), with all tilts and shares one and \(x_0=1\). Put
\(z_0=1/(1+et^2)\), \(z_i=t^2z_0\) for \(i>0\), and reverse it for \(y\).
Only \(d=c=u\) contributes. The maximum ratio in (4) to \(y z\) is
\[
 \big[(1+et^2)(1+e/t)\big]^2
   =\big[(2-1/b)(1+(b-1)\sqrt b)\big]^2.
\]
At 7 the expression inside the square is below \(7^{1.771}\),
checked with \(\sqrt7<2.64576\). Its logarithmic derivative with
respect to \(\log b\) is at most
\(1/13+3/2+1/6<1.771\), which proves (4) for the entire tail.

## 3. Binary coordinates

Use the same local conditions, except that the factor \((e+1)^{3.542}\)
on the right of (4) is now \(R_c\), with \(R_0,R_1\) from [count.md](count.md).
Use that note's matrix \(K=\left(\begin{smallmatrix} b&u\\u&a\end{smallmatrix}\right)\),
\(d_1=a+u,\ \zeta^2=u^2/(ab),\ x'=149/351,\ s=68/57\). Write
\[
 Q_0=b/(1-d_1)^2,\quad Q_1=a/d_1^2,\qquad
 H_{cu}=\sqrt{Q_cQ_u}\,\zeta^{|c-u|}.
\]
Here \(c,u\) as subscripts are bits. Take
\[
 x=(1,x')/(1+x'),\quad y=(1,s)/(1+s),\quad z=(s,1)/(1+s),
 \qquad S_{cu}=\sqrt{Q_c/Q_u}\,\lambda^{u-c},\quad
 \lambda^2=\zeta^2s^2/x' .
\]
All shares are one as \(U_i,V_i\) determine \(C_i\) in binary.
To check the four cases, set \(J=(1+x')(2+s+1/s)\).
When \(c=0\), both choices of the digit of \(A\) give the ratio
\(Q_0^2J(1+\zeta^4s^2/x'^2)=R_0\).
When \(c=1\), both \(d=0\) and \(d=1\) give \(Q_1^2 J/s=R_1\).

## 4. Multiplying the local inequalities

For member \(C\) of a shell let \(j(C)\) count its ones on binary
coordinates and put
\[
     W(C)=R_0^{k-j(C)} R_1^{j(C)} R^{3.542}.
\]
Consider the sum over all ordered pairs in the shell
\[
       P=\sum_{C,U}\frac{1}{\sqrt{W(C)}}\prod_i G^{(i)}_{C_i U_i}.
\]
Average with the reversed orientation. By the arithmetic-geometric
mean inequality the product of the tilts drops out and
\[
 P\ge\sum_{C,U} W(C)^{-1/4}W(U)^{-1/4}\prod_i H^{(i)}_{C_i U_i}
 \ge\left(\sum_C W(C)^{-1/4}\right)^2 .                       \tag{5}
\]
For the second step expand each normalized matrix as the all-ones
matrix plus a positive semidefinite remainder. The tensor product
dominates the all-ones matrix in positive semidefinite order. Apply
this to the vector \(W(C)^{-1/4}\) extended by zero outside the shell.

For the upper bound restrict to nonzero summands. In each bin from
Section 1 use Cauchy–Schwarz with first squared factor
\[
            \prod_i x^{(i)}_{V_i}\alpha^{(i)}_{C_iU_i}.
\]
For fixed \(V\) there are at most two \(U\)'s. For given \(U,V\)
sum over \(C\) by (3), then use that the product \(x\) is a
probability distribution. The first squared sum is at most 2.

For the second squared factor fix \(Y,Z\), hence \(C,D\).
Sum over \(U\) using (4). Allowing independent choices at the
different coordinates can only increase this sum. The product
of local costs cancels the denominator \(W(C)\) exactly,
leaving the bound
\[
             \prod_i y^{(i)}_{Y_i}z^{(i)}_{Z_i}.
\]
Thus the sum in bin \(\ell\) is at most \(\sqrt{2p_\ell q_\ell}\),
where \(p_\ell\) is the product-\(y\) probability of the possible
\(Y\)'s in that bin, and \(q_\ell\) the product-\(z\) probability
of the possible \(Z\)'s. As each \(Y\) occurs in one bin at most
and each \(Z\) in at most three, Cauchy–Schwarz gives
\(P\le\sqrt6\). With (5) this yields
\[
              \sum_C W(C)^{-1/4}\le 6^{1/4}.                   \tag{6}
\]

## 5. Mixing with the two sides

Set \(t=213/481\) and
\[
    L(C)=R(1+t)^k t^{-(k-j(C))/2}.
\]
Use the uniform distribution at each nonbinary coordinate and
probabilities \((1,t)/(1+t)\) at each binary coordinate. Then
\(1/L(C)\) is the geometric mean of the product probabilities of
\(A\) and \(B\). Both maps from \(C\) to a side are injective.
Cauchy–Schwarz gives \(\sum_C 1/L(C)\le1\).

Take \(0<\theta<1\) such that
\[
        (1-\theta)\log(R_1/R_0)+2\theta\log t=0.
\]
In fact \(\theta<1/30\), since \(R_1/R_0>1\) and
\((R_1/R_0)^{29}t^2<1\).
In \(W(C)^{(1-\theta)/4} L(C)^\theta\) the dependence on \(j(C)\)
cancels. Evaluate the resulting expression at \(j=134k/347\)
even if this is not an integer. Both binary factors before mixing
are below \(L_*^k\) when \(k>0\), and equal one at \(k=0\),
by the two rational comparisons in [count.md](count.md) with the
slightly smaller base \(L_*\). The exponent of \(R\) is at most
\(0.8855+0.1145/30<0.8894\).
All constant comparisons are in [power_check.py](power_check.py).

Finally, Hölder's inequality gives
\[
 \frac{m}{L_*^k R^{0.8894}}\le
  \sum_C W(C)^{-(1-\theta)/4} L(C)^{-\theta}
   \le \left(\sum_C W(C)^{-1/4}\right)^{1-\theta}
       \left(\sum_C 1/L(C)\right)^\theta
   \le 6^{1/4}.
\]
Sum over shells to obtain (1). For exact translations with injective
labels use \(w(Y)\) as bin index. Both ambiguity factors in Section 1
then become one, and no shell decomposition is needed.
