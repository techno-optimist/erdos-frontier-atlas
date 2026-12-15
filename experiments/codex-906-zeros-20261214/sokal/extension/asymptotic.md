# Approach to the limiting ratio of the two reciprocal laws

Use the notation of [the second-zero comparison](../ratio/README.md), with $c_j=2^{-1/3}a_j$ for the positive Airy parameters $a_j$. Let $\Delta f_n=f_{n+1}-f_n$ in this note. For either of the ratios
$$
       R_n=\frac{b_{2,n}}{b_{1,n}},\qquad
       S_n=\frac{\Pr(X_2>n)}{\Pr(X_1>n)},
$$
the limit $A=2c_2/c_1$ is approached **from above**, eventually strictly decreasing. More precisely put
$$
           H=\frac{43}{90}(c_2-c_1)\frac{\Gamma(-5/3)}{-\Gamma(-7/3)}>0.
$$
Then, with $T=R,S$ respectively and $H_T=H,5H/7$ respectively,
$$
  T_n=A\left(1+H_T n^{-2/3}+O(n^{-1})\right),\qquad
  (-1)^k\Delta^k(T_n-A)\sim A H_T(2/3)_k\,n^{-2/3-k}
$$
for each fixed $k\ge0$, where $(x)_k$ denotes the rising factorial. There is no claim that a single starting index works for all $k$.

## One more Airy term

Put $s=\epsilon^{1/3}$ for $\epsilon=-\log q$ and $b=2^{1/3}$. In the notation of [the Airy correction](../correction.md), write $w=-iv$ in the exponent and $Y(\lambda)=\operatorname{Ai}(-\lambda)$. Multiplication by $w$ in the leading integral is differentiation in $\lambda$. Expanding the normalized integral through $s^2$ gives
$$
 \begin{aligned}
 {\cal E}(\lambda)
 =Y&+bs(5\lambda^2Y/12+Y'/6)\\
 &+b^2s^2\left(\lambda Y'''/6+Y^{(5)}/60+
             \lambda^2Y^{(4)}/8+\lambda Y^{(6)}/24+Y^{(8)}/288\right)
       +O(s^3).
 \end{aligned}
$$
Indeed the terms added to the leading exponent at orders $bs$ and $b^2s^2$ are respectively $-\lambda w^2/2-w^4/12$ and $\lambda w^3/6+w^5/60$. The derivative control to all finite orders in [the coefficient proof](../coefficients.md) applies unchanged at each fixed Airy zero, so this expansion and higher finite truncations hold with differentiated remainders.

Using $Y''=-\lambda Y$, at $\lambda=a_j$ the second-order parenthesis equals $-23\lambda^2Y'/120$. The root expansion is therefore
$$
 \lambda_j=a_j-bs/6+47 b^2 a_j^2s^2/180+O(s^3),\qquad
 u_j=1+c_js^2-s^3/6+47c_j^2s^4/90+O(s^5).
$$
Here $u_j=e^{1+\epsilon/2}\epsilon Z_j$. In particular the $s^4$ coefficient of $\log u_j$ is $c_j^2/45$.

## Coefficients

We have $\eta_j=je\epsilon e^{(j-1/2)\epsilon}/u_j$. With $x=1-q$, up to terms polynomial in $x$ through degree two,
$$
       1-\eta_j=je\left(c_j x^{5/3}-\frac{43}{90}c_j^2x^{7/3}\right)
                      +O(x^{8/3}).
$$
Consequently
$$
 b_{j,n}=\frac{je c_j}{\Gamma(-5/3)} n^{-8/3}
    \left(1+\frac{43c_j\Gamma(-5/3)}{-90\Gamma(-7/3)}n^{-2/3}
                +O(n^{-1})\right).
$$
The tail generating function is $\eta_j/(1-q)$. Its corresponding formula is
$$
 \Pr(X_j>n)=\frac{-je c_j}{\Gamma(-2/3)} n^{-5/3}
    \left(1+\frac{-43c_j\Gamma(-2/3)}{90\Gamma(-4/3)}n^{-2/3}
                +O(n^{-1})\right).
$$
The ratio of the relative correction terms is $5/7$ by the gamma recurrence.

For rigor in taking differences, these coefficient calculations give full expansions to every finite order in $n^{-1/3}$. Indeed subtract enough terms in powers of $x^{1/3}$ that the remainder and its required derivatives on the circle match continuously at zero and the next derivative is integrable. Integrating by parts as in the coefficient proof makes the coefficient error arbitrarily small in inverse powers of $n$. For each nonintegral exponent use the explicit gamma ratio there with Stirling's expansion to the desired finite order. Both quotients therefore have such expansions as well. Before taking $k$ differences, keep enough terms to leave remainder $O(n^{-k-1})$. This gives the stated asymptotics.

For comparison, $F=z_1/z_2$ and $L=\log(2F/q)$ from [the power theorem](../ratio/powers.md) have equal leading coefficient asymptotics
$$
 [q^n]F\sim[q^n]L\sim\frac{c_2-c_1}{-\Gamma(-2/3)}n^{-5/3},
 \qquad
 [q^n](F-L)\sim\frac{(c_2-c_1)^2}{2\Gamma(-4/3)}n^{-7/3}.
$$
Indeed the first nonintegral term in $\log F$ is $-(c_2-c_1)x^{2/3}$ and exponentiating contributes its square divided by two. These statements are asymptotic and do not replace the finite sign proofs.
