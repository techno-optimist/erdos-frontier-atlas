# Constraints from three shifts

In the notation of [the short-gap argument](README.md), the following strengthened conclusion holds for all integer Sidon sets of size $n\ge2$.
$$
 G(A)\ge 30.062-160 n^{-1/4}.
$$
The stability terms also persist. The key is that the transfer from differences to sums works in both directions to leading order. This lets us penalize medium gaps using a triangle inequality for translates of the difference set.

## 1. Transferring the full array of correlations

Write $S=A+A$, $J=2\cdot A=\{2a:a\in A\}$, and $E=(A-A)\setminus\{0\}$. Write $N_k(u)=\sum_j u(j)u(j+k)$, identifying a set with its indicator. The ordered sum and difference multiplicities are
$$
 U=2\mathbf1_S-\mathbf1_J,\qquad V=\mathbf1_E+n\mathbf1_{\{0\}}.
$$
They have identical autocorrelations, by expanding and regrouping quadruples. Thus for every $k\ne0$,
$$
 0\le 4N_k(S)-N_k(E)\le6n.                                           \tag{1}
$$
Indeed $N_k(V)-N_k(E)\in[0,2n]$ and $4N_k(S)-N_k(U)\in[0,4n]$.

A general consequence is that for any finitely supported real vector $(b_i)$,
$$
 \sum_j\left|\sum_i b_i\mathbf1_S(j+i)\right|^2
 \ge \frac t2\sum_i b_i^2-\frac{3n}{2}\left(\sum_i|b_i|\right)^2 ,
$$
since $4t-|E|\ge2t$ on the diagonal and the matrix of difference correlations is positive semidefinite. We use a constraint that also exploits the binary entries. For distinct nonzero $a,b$, the two subsets $E\cap(E-a)$ and $E\cap(E-b)$ have intersection of size at most $N_{b-a}(E)$. Hence by (1)
$$
 N_a(S)+N_b(S)-N_{b-a}(S)\le |E|/4+3n=t/2+5n/2.                     \tag{2}
$$

## 2. Counting runs of unit gaps

Put $\phi(d)=(4-d)_+^2$, $n_j=\#\{i:d_i=j\}$ and $\eta=1/3$. The charge in Section 2 of the short-gap note leaves a remainder
$$
 R=\sum_i\phi(d_i)-5N_1(S)-3N_2(S)-N_3(S).
$$
Each maximal run of $r\ge1$ unit gaps contributes at least 3 to $R$, since at the starting point of its last unit gap the sum two units ahead is missing. The run contributes at least $(r-3)_++(r-4)_+$ pairs at distances 4 and 5 from inside the run. Single gaps of lengths 4 and 5 give additional pairs, disjoint from those inside the runs. Since $2r-(r-3)_+-(r-4)_+\le7$ and $7\eta\le3$, we have
$$
 R\ge\eta\big(n_4+n_5+2N_1(S)-N_4(S)-N_5(S)\big).
$$
Apply (2) with $a=4,b=5$. This yields
$$
 \sum_i\big(\phi(d_i)-\eta\mathbf1_{\{4,5\}}(d_i)\big)
 \ge (5+\eta)N_1(S)+3N_2(S)+N_3(S)-\eta(t/2+5n/2).                   \tag{3}
$$
The new positive coefficient of $N_1$ supplies an extra triangle of length 2 on $E$ via (1).

## 3. The envelope and Schur test

Use the original $M,Q,v,\lambda$ with these changes:
$$
 \begin{aligned}
 a_\eta(q)&=\min_{d\ge1\ {\rm integer}}
 \frac{d^2+q-\phi(d)+\eta\mathbf1_{\{4,5\}}(d)}{2d},\\
 \rho&=26/64,\qquad W_\eta(x,y)=W(x,y)+\eta\mathbf1_{\{|x-y|\le\rho\}},\\
 K_\eta(x,y)&=Q(x+y)-W_\eta(x,y),\qquad
 R_\eta(x)=M\lambda v(x)-\int K_\eta(x,y)v(y)\,dy,\qquad
 Z_\eta=\int v/R_\eta .
 \end{aligned}
$$
For $q\ge16$ the active candidate among $d\le3$ is $d=3$, giving $(q+8)/6$. The candidates for $d=4,5$ are $(3q+49)/24$ and $(3q+76)/30$. For $d\ge6$ take the two integers bracketing $\sqrt q$, clipped below at 6. The envelope is nondecreasing, continuous, and lies between $\sqrt q$ and $\sqrt q+1$. For the lower bound use the original gap inequality. For the upper bound take $d=\lceil\sqrt q\rceil$, whose excess over $\sqrt q$ is at most $(1+\eta)/(2d)$.

Use (3) after summing the new envelope inequality, and take the extra window $h=2,p=1$ with multiplier $\eta$ and radius $\rho$. This gives the additional density penalty $\eta\rho$. The same Schur test works since $K_\eta>0$ and $R_\eta=R+\eta J_\rho$. In the limit this proves
$$
 L\ge Z_\eta^{-1}(1+\|f-f_{*,\eta}\|_1^2)-\eta/2
       +c_\eta\delta+M\lambda(\delta-\|f\|_2^2),
$$
where $f_{*,\eta}=v/(Z_\eta R_\eta)$ and
$$
 c_\eta=4\int_0^2 a_\eta(Q(s))\,ds-47/16-\eta\rho-M\lambda .
$$
Run [presscheck.py](presscheck.py) beside [gaps.py](gaps.py) with Python 3.9 or later. The script replays the original checks and certifies $Z_\eta^{-1}>30.219$ and $c_\eta>0.010$ by rational lower sums. It uses 512 cells on the half-interval for the Schur estimate, and the squared mesh $(j/524288)^2$ with right endpoint values on $[0,1]$ for the envelope integral, doubled by symmetry. The five original and one added window use the same endpoint estimates. All other estimates are unchanged. Since $\delta\ge1$, this proves the claimed asymptotic bound.

## 4. Finite errors

Use [the finite proof](finite.md), denoting its smoothing width by $\sigma=3u^3/2$ to distinguish it from $\eta$. The truncation, variation and coupling estimates there are unchanged for $a_\eta$. The new window has $h=2$ and shifts at most one. Its extra error, including $5\eta n/(2t)$ in (3), is bounded by
$$
 \eta\left((4\sigma+2/D)B+2/n+1/(2n^2)+5n/(2t)\right)\le0.15u .
$$
Indeed use $D\ge0.49u^{-8}$, $B\le1.56$ and $u\le1/5$. In the stated range of the finite proof the resulting estimate is
$$
 G(A)\ge 30.062+53 E_0+30.219\|f-f_{*,\eta}\|_1^2-160u ,
$$
because $30.219-1/6+0.010>30.062$ and
$$
 3.52+73.92+0.81+2.82+37.44+0.80+0.15+(53.1+0.010)\cdot0.76<160.
$$
This proves the finite result as well.

## 5. Independent replay

[The audit](audit.py) also checks these strengthened estimates using the alternative integral bounds of the first note. It uses 768 cells on the half interval and 16,384 quadrature steps per endpoint for the Schur calculation. The envelope is evaluated on a cubic mesh with 196,608 cells on each side, comparing all five small candidates with the exact discrete minimum for larger gaps. It obtains bounds exceeding 30.21917 and 0.01075. All 145 small Sidon sets from the audit pass (1) at all relevant shifts and the checks of (2) at shifts 4 and 5 and of (3).
