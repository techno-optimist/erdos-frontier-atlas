# Equality in the absolute bound for Euclidean two-distance sets

P502 and P503 · Research note for review · 14 December 2026

**Theorem.** A set in $\mathbb R^n$ with two distinct distances between different points has at most $N=\binom{n+2}{2}$ points. Equality holds only for three equally spaced points on a line and [Lisoněk's 45 points](https://doi.org/10.1006/jcta.1997.2749) in dimension eight, up to similarities.

The upper bound is due to Blokhuis. The main step here is an identity that any equality case must satisfy. If $a<b$ are the two squared distances and $\gamma=(a+b)/(b-a)$, then
$$
 \gamma^2=\frac{(n+4)^2}{n+8}=n+\frac{16}{n+8}.
$$
For $n\ge2$ the left side is an integer by a short rank argument. This leaves only $n=8$, and the proof recovers the configuration.

This gives a proposed negative answer to Problem 11.1 of [Hyunjun Yi, *Isosceles sets and two-distance sets in Euclidean space*](https://arxiv.org/pdf/2611.05421#page=30). For example, 325 points in dimension 24 are impossible under the two-distance condition. The maximum $g(n)$ in [Erdős #502](https://www.erdosproblems.com/502) satisfies $g(n)\le \binom{n+2}{2}-1$ for $n\ge9$. For [Erdős #503](https://www.erdosproblems.com/503), write $M(n)$ for the maximum on a sphere. By Yi's Theorem 1.4,
$$
 \mathrm{iso}(n)=\max\{g(n),M(n)+1,M(n-1)+3\}.
$$
The spherical bound $M(n)\le N-1$ gives $M(n-1)+3\le N-n+1$. Thus for $n\ge9$, the isosceles maximum is $N$ precisely when $M(n)=N-1$. The exact general maxima remain open.

**Related results.** A separate [binary argument](parity/README.md) gives $g(23)=277$ and $\mathrm{iso}(23)=278$. Its [odd-dimensional extension](parity/parity_three.md) gives $\mathrm{iso}(n)=n(n+1)/2+1$ in every odd dimension 25 through 45. A [two-layer argument](pyramids.md) treats Yi's Problem 11.2. A [packing theorem](packing/README.md) gives an exact maximum for every fixed squared ratio $(m-1)/m$ once the dimension is sufficiently large. The [sampled-center argument](packing/sample.md) excludes growing parameters through $m=o(n^{100/443})$ from competing with the Johnson construction. All are research drafts for review.

**Idea.** Remove the affine part of every quadratic function on the points. At the absolute bound the remaining space has just the right dimension for an invertible matrix identity. The interaction between the affine and quadratic parts then forces two geometric facts. The best fitting sphere is centered at the centroid, and the second moment about that point is the same in every direction. These facts give the identity above. We use Yi's quadratic interpolation and residual norm ideas from Section 8. The proof below includes the needed details.

This is a local research draft produced with AI assistance. It has no external peer review or formal verification. We make no priority claim.

## 1. Quadratics orthogonal to affine functions

Scale so that $a=\gamma-1$ and $b=\gamma+1$. Put
$$
 q=\frac{\gamma^2-1}{4}>0,\qquad u=\frac{2q}{n+2}.
$$
Let $X$ have rows $x_i^\top$, and write $e$ for the all-ones column in $\mathbb R^N$. Use the trace inner product on $\mathrm{Sym}_n$, and write $Y:\mathrm{Sym}_n\to\mathbb R^N$ for evaluation, $(YA)_i=x_i^\top A x_i$. A star denotes the adjoint. We use $I$ for the identity in dimension $n$.

First, the evaluation of all polynomials of degree at most two is onto, as in [Yi, Lemma 8.2](https://arxiv.org/pdf/2611.05421#page=20). For a set of any size, use the expansion (1) below before translation with $s=0$, $h=YI$ and $c=\gamma$. Its derivation needs no orthogonality. If $v$ is perpendicular to all columns of $[e\ X\ Y]$, taking the quadratic form in $v$ gives $q\|v\|^2=0$. Hence there are at most $N$ points. From now on assume equality, so this evaluation map is bijective and $[e\ X]$ has full column rank.

Write $P$ for the orthogonal projection off $\operatorname{span}(e,X)$. Translate the origin so that $r=YI$ satisfies $r=se+h$, where $s$ is a scalar and $h=Pr$. This is possible because translation by a vector $v$ subtracts $2Xv$ and adds a constant to $r$, without changing the affine space of functions. The centroid may still be nonzero at this stage. Set
$$
 Z=PY,\qquad Y=Z+eJ^*+XL^*,
$$
where $J\in\mathrm{Sym}_n$, $J^*A=\langle J,A\rangle$ and $L:\mathbb R^n\to\mathrm{Sym}_n$. Thus $ZI=h$, $\operatorname{tr} J=s$ and $L^*I=0$.

Put $c=\gamma-2s$, $R=\operatorname{diag}(h)X$, $h^2=(h_i^2)_i$ and $w=h^2-2ch+(c^2-1)e/2$. Applying $(t-a)(t-b)/4$ entrywise to the matrix of squared distances gives
$$
 q I_N=YY^*+\tfrac12hh^\top+cXX^\top
          -RX^\top-XR^\top+\tfrac14(we^\top+ew^\top).
 \tag{1}
$$
Indeed $t-\gamma=h_i+h_j-c-2x_i^\top x_j$, and the polynomial is $q$ on the diagonal and zero elsewhere.

Compress (1) to the range of $P$. Both $\mathrm{Sym}_n$ and this range have dimension $n(n+1)/2$. Thus $Z$ is an isomorphism onto that range, and
$$
 qP=Z\big(\mathrm{Id}+\tfrac12 I\otimes I\big)Z^*,
 \qquad Z^*Z A=q\left(A-\frac{\operatorname{tr} A}{n+2}I\right),
 \tag{2}
$$
by inversion, where $(I\otimes I)A=(\operatorname{tr} A)I$. In particular
$$
 Y^*h=uI,\quad H=h^\top h=nu,\quad X^\top R=uI,\quad e^\top R=0.
 \tag{3}
$$
The first two identities also follow from Yi's residual norm calculation in Lemma 8.3 and its matrix version.

## 2. Recovering the affine coefficients

Multiplying (1) on the left by $P$ and on the right by $I_N-P$ and comparing the coefficients of $X^\top$ and $e^\top$ gives
$$
 PR=ZL,\qquad P(h^2)=-4ZJ+2ch .
 \tag{4}
$$
In particular $X^\top h^2=R^\top h=L^* Z^*h=0$ since $L^*I=0$. Also
$$
 Y^*R = Z^*ZL+uL=(q+u)L.
$$
The left side has entries $\sum_i h_i x_{ia}x_{ib}x_{ic}$, symmetric in all three indices. Thus $L_{ab,c}$ is a fully symmetric tensor. This provides more than the symmetry in $a,b$ built into the definition.

Let $\mu=X^\top e/N$ and let $S=(X-e\mu^\top)^\top(X-e\mu^\top)$, which is positive definite. Use the dual affine columns
$$
 K=(X-e\mu^\top)S^{-1},\qquad z=e/N-K\mu.
$$
They satisfy $K^\top X=I$, $K^\top e=0$, $z^\top X=0$, $z^\top e=1$, $K^\top K=S^{-1}$ and $K^\top z=-S^{-1}\mu$. Moreover
$$
 K^\top R=u S^{-1},\quad z^\top R=-u\mu^\top S^{-1},
 \quad K^\top w=-H S^{-1}\mu.
$$
The last equality uses $X^\top h^2=0$ and $e^\top h^2=H$.

Applying $K^\top(\cdot)K$ and $K^\top(\cdot)z$ to (1) yields
$$
 L^*L=(q+2u)S^{-1}-cI,\qquad
 L^*J=-(q+u-H/4)S^{-1}\mu .
 \tag{5}
$$
In the mixed equation the contribution from $ew^\top+we^\top$ after division by four is $-H S^{-1}\mu/4$.

Compute $R^\top R$ in two ways. By (3)–(4), $R=ZL+uK$, so
$$
 R^\top R=qL^* L+u^2 S^{-1}.
$$
Alternatively $R^\top R=Y^*h^2$. The decomposition of $Y$ and (2)–(4) give
$$
 Y^*h^2=HJ-4Z^*ZJ+2cuI
       =-(n+4)uJ+2u(\gamma-s)I.
$$
Using (5) therefore gives
$$
 (q+u)^2 S^{-1}+(n+4)uJ=\big(2u(\gamma-s)+qc\big)I .
 \tag{6}
$$

## 3. The center must be the centroid

Let $B=X^\top X/N=J+L\mu$. In the identity
$$
 x_ix_i^\top=J+Lx_i+Z_i,\qquad (ZA)_i=\langle Z_i,A\rangle ,
$$
multiply on the right by $x_i$ and average. The contribution of $Z_i x_i$ vanishes since $X^\top Z=0$. Full symmetry of $L$ identifies the average of $(Lx_i)x_i$ with $L^* B$. The left side averages to $s\mu$ since $X^\top h=0$. Thus $L^*B=(sI-J)\mu$.

Substitute $B=J+L\mu$ and (5). This gives
$$
 \left(J+\frac{n+4}{4}u S^{-1}\right)\mu=(\gamma-s)\mu .
$$
Multiply by $(n+4)u$ and compare with (6) applied to $\mu$. The coefficients of $S^{-1}$ agree since $q+u=(n+4)u/2$. The difference on the scalar side is
$$
 ((n+4)u-2u)(\gamma-s)-qc=q\gamma>0.
$$
Hence $\mu=0$ and $S=NJ$.

## 4. The covariance must be scalar

Work in an orthonormal eigenbasis of $J$ with positive eigenvalues $j_a$. The tensor $\sum_i x_{ia}x_{ib}x_{ic}=Nj_c L_{ab,c}$ is symmetric. Since $L$ is itself symmetric, $L_{ab,c}$ vanishes unless $j_a=j_b=j_c$. Put $L_{ab}=(L_{ab,c})_c$. In each eigenspace the sum of $L_{aa}$ is zero by $L^*I=0$ and this support property.

For distinct indices $a,b$ compute $\sum_i x_{ia}^2 x_{ib}^2$ by taking the product of the two diagonal quadratics, and again by squaring the off-diagonal quadratic. From $Y=Z+eJ^*+XL^*$ and (2),
$$
 Nj_a j_b+L_{aa}^\top S L_{bb}-\frac{q}{n+2}
 = L_{ab}^\top S L_{ab}+\frac q2 .
 \tag{7}
$$
Here $x_ax_b$ uses the symmetric matrix with entries $1/2$ at $ab,ba$.

Suppose there are two distinct eigenvalues $j<j'$. Taking one index in each block gives $Njj'=(q+u)/2$. For $a,b$ in the $j$ block, (7) becomes
$$
 \|L_{ab}\|^2-L_{aa}^\top L_{bb}=j-j'.
$$
Sum over $b\ne a$ in that block of dimension $d$. The traceless property and full symmetry give
$$
 (L^*L)_{aa}=\sum_{b:\,j_b=j}\|L_{ab}\|^2=(d-1)(j-j')\le0.
$$
This also holds for $d=1$. But by (5) this entry equals $(q+2u)/(Nj)-c$, strictly greater than the corresponding nonnegative entry at $j'$. This contradiction proves $J=jI$, $s=nj$.

## 5. Two scalar equations

With $\mu=0$, $z=e/N$. Applying $z^\top(\cdot)z$ to (1) gives $q/N=nj^2+H/(2N)+(c^2-1)/4$. Since $q-H/2=u$, the scalar form of this equation and that of (6) are
$$
 \begin{aligned}
 n(n+1)j^2-n\gamma j+q-u/N&=0,\\
 (n+4)\left((n+1)j^2+\frac{(n+4)u}{4N}\right)
     &=\frac{n+6}{2}\gamma j .
 \end{aligned}
$$
Eliminating $j^2$ gives $j=(n+4)q/(N\gamma)$. Substitute into the first scalar equation and multiply by $4N^2\gamma^2/(qn(n+1))$. This gives
$$
 (n+8)\gamma^2=(n+4)^2.
$$

## 6. Which dimensions and configurations survive?

Let $D$ be the squared distance matrix and put $A=D-\gamma(ee^\top-I_N)$, with $e$ the all-ones vector. This is an integer matrix with zero diagonal and off-diagonal entries $\pm1$. Now
$$
 A-\gamma I_N=re^\top+er^\top-2XX^\top-\gamma ee^\top
$$
has rank at most $n+2$. For $n\ge2$ this is less than $N$. Thus $\gamma^2$ is a rational eigenvalue of the integer matrix $A^2$ and must be an integer. The identity just proved implies that $n+8$ divides 16, leaving only $n=8$. In dimension one the three points must be equally spaced, and they do attain the bound.

For $n=8$ we have $N=45$, $\gamma=3$, $q=2$, $j=8/45$, $s=64/45$ and $c=7/45$. By (4), $P(h^2)=(2c-4j)h$. Since $X^\top h^2=0$ and the centroid is zero, this gives
$$
 h_i^2=(2c-4j)h_i+H/N.
$$
The roots are $-8/15,2/15$. As the sum of the $h_i$ vanishes, there are nine points of squared norm $8/9$ and 36 of squared norm $14/9$. Each group has centroid zero because $X^\top e=X^\top h=0$.

The squared distances are 2 and 4. The inner group has diameter less than 2 and hence is a regular simplex. Identify the space with the zero-sum hyperplane in $\mathbb R^9$. After an isometry, the simplex consists of $p_i=\mathbf 1_9/9-e_i$ for the nine standard basis vectors $e_i$. For any outer point $y$, the inner products $p_i^\top y$ are $2/9$ or $-7/9$. They sum to zero, so exactly two are negative. Since $p_i^\top y=-y_i$, this forces the outer points to be
$$
 y_{ij}=e_i+e_j-2\mathbf 1_9/9,\qquad 1\le i<j\le9.
$$
There are exactly 36 choices. They all occur. Two outer points have squared distance 2 if the pairs share an index and 4 otherwise. These coordinates therefore realize the claimed configuration and prove uniqueness up to similarity.

## Scope and sources

This is a proof by real linear algebra and a final integrality argument. Numerical searches play no part in it. A separate exact check of the algebra and the equality examples accompanies the note. Such checks cannot replace review of the proof.

- A. Blokhuis, *Few-distance sets*, CWI Tract 7, 1984. The classical absolute bound.
- P. Lisoněk, [*New maximal two-distance sets*](https://doi.org/10.1006/jcta.1997.2749), J. Combin. Theory Ser. A 77 (1997), 318–338. The dimension-eight example.
- H. Yi, [*Isosceles sets and two-distance sets in Euclidean space*](https://arxiv.org/abs/2611.05421v2), November 2026. Theorem 1.4, Lemmas 8.1–8.3, Proposition 8.5 and Problem 11.1.
- B. Bu et al., [*Johnson optimality and uniqueness for distance ratio $1:\sqrt{2}$*](https://arxiv.org/abs/2610.40367), October 2026. A stronger bound for this particular distance ratio when $n\ge9$.
