# Eliminating the remaining case in odd dimension

This appendix strengthens [the odd-dimensional bound](parity_odd.md) to $D+1$ also when $n\equiv3\bmod8$. It assumes the quadratic lift constructed in [the binary argument](README.md), with the modification for $k\equiv1\bmod4$ when needed.

**Claim.** For every odd $n$, a two-distance set with squared distances $2k,2(k+1)$, $k\equiv 1,2\bmod4$, has size at most $D+1$ for $D=n(n+1)/2$.

Only $n=2s+1$ with $s\equiv1\bmod4$ remains. Suppose there are $N=D+2$ points, labeled $x_0=0,x_1,\ldots,x_{N-1}$. Put $p_i=\Phi(x_i)$ and write $H,\omega$ for the quadratic form and its polar, incorporating the modification for $k\equiv1\bmod4$. Throughout, weight means the number of ones in a binary vector. Sums in formulas for weights are binary unless displayed as integer counts or stated otherwise.

## 1. The form in the equality case

The polar Gram matrix on $p_1,\ldots,p_{N-1}$ is $J+I$ of rank $N-2=D$. The inequalities on the dimension of the lift must all be equalities. In particular the lattice has rank $n$, the active part has rank $2s=n-1$, $\omega$ is nonsingular and the $p_i$ span. Their only dependence among the nonzero indices is $\sum_{i=1}^{N-1}p_i=0$.

Denote the active binary coordinates by $v=(v_1,\ldots,v_{2s})$ and the last coordinate by $z$. The coefficient of $z$ in $Q\bmod2$ is 1. Otherwise in the formula for $H$ the only nonlinear terms involving $z$ are $v_i z$. These can all be removed by adding appropriate multiples of $z$ to $t_{i'}$, since the $t$ variables occur only in $\sum_i t_{i'}v_i$. Then $z$ is in the radical of the polar, an impossibility. By adding the radical basis vector to selected active basis vectors, and repeating the lift in this basis, arrange that
$$
 Q\bmod2=q(v)+z,\qquad q(v)=\sum_{a=1}^s v_{2a-1}v_{2a}.
$$
This basis change preserves the hyperbolic pairs of $B\bmod2$. Write $J_0$ for their permutation matrix. In particular $q$ has polar $J_0$.

Put $W_a=w_{2a-1,2a}$ and $U=(W_1,\ldots,W_s,z)$. The form $H$ is an orthogonal sum of the following three blocks after an invertible linear change of the $t$ coordinates.
$$
 \sum_i v_i t_{i'},\qquad
 \sum_{\substack{(i,j),(k,l)\in\mathcal P\\ i<k}}
 (w_{ik}w_{jl}+w_{il}w_{jk}),\qquad
 H_U=\sum_{a=1}^s W_a+\nu z+\sum_{a<b}U_aU_b .
 \tag{1}
$$
Here $\nu\in\mathbb F_2$, and the last sum uses all $s+1$ entries. Indeed, every residual term involving $v_i$ can be absorbed into $t_{i'}$, writing $v_i=v_i^2$ for linear terms. No change to $v,z,w$ is needed. The first two blocks consist of hyperbolic planes, that is, terms $xy$ on disjoint pairs of variables.

We show that $\nu=0$. For any even $d$ let $F_d(u)=\sum_i u_i+\sum_{i<j}u_i u_j$. Its signed sum is
$$
 \mathcal S(F_d)=\sum_{u\in\mathbb F_2^d}(-1)^{F_d(u)}
 =\operatorname{Re}((1+i)^{d+1}).
$$
This follows by grouping according to the weight of $u$. Thus the sign reverses when $d$ is increased by 4 modulo 8. Signed sums multiply for orthogonal sums and each hyperbolic plane contributes $+2$. The first $D$ of the $p_i$ with nonzero indices are a basis with $H(p_i)=1$ and $\omega(p_i,p_j)=1$ for $i\ne j$. Hence $H$ is equivalent to $F_D$. If $\nu=1$, the third block in (1) is $F_{s+1}$, impossible since $D-(s+1)=2s(s+1)\equiv4\bmod8$. This proves $\nu=0$.

## 2. Weights and intersections

For any linear functional $f$ of the lift coordinates, let $\widehat f$ be the unique vector with $\omega(\widehat f,\cdot)=f$, and use the same letter $f$ for the binary vector of its evaluations at $p_0,\ldots,p_{N-1}$. Its weight is even by $\sum p_i=0$. In fact
$$
 \widehat f=\sum_{j:\, f(p_j)=1}p_j,\qquad
 \operatorname{wt}(f)/2\equiv H(\widehat f)\pmod2,\qquad
 \sum_j f(p_j)g(p_j)=\omega(\widehat f,\widehat g)
 \quad\text{in }\mathbb F_2 .
 \tag{2}
$$
Pair the first identity with each $p_i$ to check it. The second follows from $m+\binom m2\equiv m/2\bmod2$ for even $m$.

Let $P$ denote the vector with entries $P_j=Q(x_j)\bmod2$, the evaluation of the linear functional $\sum U_a$. The polar on the $U$ block is $J+I$, which is its own inverse because $s+1$ is even. Thus $\widehat P$ is all ones on this block and zero elsewhere. Equations (1)–(2) give the following facts.

* The weights of $P$, all $v_i$, and all products $v_i v_j$ are divisible by 4. For $P$ use $s+\binom{s+1}2\equiv0\bmod2$. The coordinate $v_i$ and each unpaired $w_{ij}$ have dual a single coordinate in a hyperbolic plane. For a mate product $W_a$, the dual is all ones on the $U$ block except at $a$, giving $s-1+\binom{s}2\equiv0\bmod2$.
* Every $\sum v_i v_j v_l$ and $\sum P v_i$ is even. The sums run over all points, and this follows from orthogonality of the $v$-functionals to the $w$- and $U$-functionals under the dual pairing in (2). Repeated indices reduce to the preceding weight statements.
* In contrast, $\sum P v_i v_j\equiv (J_0)_{ij}\bmod2$, since the functional $w_{ij}$ evaluates to 1 on $\widehat P$ exactly for a mate pair. For $i=j$ use $\sum P v_i\equiv0$.

For an active coefficient vector $a$ put $L_a=a^\top v$, viewed as a length-$N$ binary vector. It follows that
$$
 \operatorname{wt}(L_a)/4\bmod2 \text{ is linear in }a,\qquad
 \operatorname{wt}(P L_a)/2\bmod2=q(a)+\text{a linear form in }a .
 \tag{3}
$$
Indeed expand a sum modulo two as an integer by inclusion-exclusion, so the coefficients in successive degrees are $1,-2,4,-8,\ldots$. In the first formula all terms after degree one vanish modulo 8, by the weights and triple sums just proved. In the second, the pair intersections give exactly $q(a)$ after division by 2, and all higher terms vanish modulo 4 before division.

## 3. The same count is linear

Write $v(x_i)$ for the active part at $x_i$, put $a_i=J_0v(x_i)$ and let $d_i$ count the points $x_j$ for which $Q(x_i-x_j)$ is odd. One has
$$
 d_i=\operatorname{wt}(P+L_{a_i}+P_i\mathbf1),\qquad d_0=\operatorname{wt}(P).
$$
Before the optional complement by $P_i\mathbf1$, the weight is $d_0+\operatorname{wt}(L_{a_i})-2\operatorname{wt}(P L_{a_i})$, a multiple of 4. Since $4\mid N$, all $d_i$ are multiples of 4. Complementation of a weight $w$ divisible by 4 changes the weight by $N-2w\equiv N\bmod8$. Thus (3) gives a linear form $\ell$ with
$$
 \frac{d_i-d_0}{4}\equiv\frac N4P_i+\ell(v(x_i))+q(v(x_i))\pmod2 .
 \tag{4}
$$
We used $q(J_0v)=q(v)$.

On the other hand the nonzero distances under $Q$ are two consecutive integers. Hence $\sum_j Q(x_i-x_j)$ equals a constant independent of $i$ plus $\epsilon d_i$, where $\epsilon=1$ for even $k$ and $-1$ for odd $k$. With $T=\sum_j x_j$, subtraction of the corresponding expression for $i=0$ yields the integer identity
$$
 \epsilon(d_i-d_0)=NQ(x_i)-B(x_i,T).
$$
In particular $B(x,T)/4$ is integer-valued on the whole lattice because all the generators $x_i$ give integers. Its reduction modulo two is linear in $v,z$. Comparing the preceding equality divided by 4 with (4), and using $\epsilon\equiv1\bmod2$, shows that $q(v(x_i))$ is a fixed linear form in $v(x_i),z(x_i)$ for every point. But this says the nonzero lift-functional $\sum_{a=1}^s W_a$ agrees with a linear combination of other coordinates on a spanning family. This final contradiction proves the claim.

## Additional consequences

The argument of [the odd-dimensional bound](parity_odd.md) now gives $g(n)\le n(n+1)/2+1$ for every odd $5\le n\le45$. For every odd $25\le n\le45$, including $27,35,43$, [Yi, Corollary 1.5](https://arxiv.org/pdf/2611.05421v2#page=4) therefore yields $\operatorname{iso}(n)=n(n+1)/2+1$.
