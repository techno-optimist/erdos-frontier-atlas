# Two-distance sets on two concentric spheres and the pyramid problem

*Research draft for review, 14 December 2026.*

Consider a two-distance set of $N=n(n+3)/2$ points in $\mathbb R^n$, one below the Euclidean absolute bound. Normalize its two squared distances to $\gamma-1,\gamma+1$, so $\gamma>1$.

**Two-layer identity.** Suppose $n\ge2$ and the points lie on two concentric spheres of distinct squared radii $r,s$, with both layers nonempty. Set
$$
 \delta=s-r,\qquad h=r+s-\gamma,\qquad c=h^2-1+4rs/n.
$$
Then
$$
 \boxed{\quad h c\left((n+4)(1-\delta^2/4)+\gamma(h-\gamma)\right)=0.\quad}
$$
The argument also permits one layer to consist of the origin.

**Pyramid theorem.** Suppose $n\ge4$. If one can add a point outside the hyperplane $\mathbb R^n\subset\mathbb R^{n+1}$ without introducing any new distance, then all the original points are equidistant from the added point. In particular the original set is cospherical. This gives a proposed negative answer to [Hyunjun Yi, Problem 11.2](https://arxiv.org/pdf/2611.05421v2#page=30). If both distances to the apex occur, then the apex forces $\delta=2$ and $h<\gamma$.

## 1. Nullity and the two layers

Let the center of the spheres be the origin. Denote the layers by $X,Y$, of sizes $x,y$ and squared radii $r,s$, respectively. Put $q=(\gamma^2-1)/4$, and let $A,B$ be the sums of $zz^\top$ over the two layers. Write $u,v$ for their vector sums.

Let $K$ be the Gram matrix of
$$
 zz^\top-\|z\|^2 I/n
$$
over all points. Its rank is at most $n(n+1)/2-1$. Thus its nullity is at least $n+1$. Write $G_{XX},G_{XY},G_{YY}$ for the blocks of the ordinary Gram matrix. Distinct pairs have inner products $(h-\delta\pm1)/2$ inside $X$, $(h+\delta\pm1)/2$ inside $Y$, and $(h\pm1)/2$ across the layers. Squaring gives
$$
 K_{XX}=qI+(h-\delta)G_{XX}-aJ/4,\quad
 K_{YY}=qI+(h+\delta)G_{YY}-bJ/4,\quad
 K_{XY}=h G_{XY}-cJ/4
$$
with $J$ an all-ones block and
$$
 a=(h-\delta)^2-1+4r^2/n,\quad b=(h+\delta)^2-1+4s^2/n,\quad c=h^2-1+4rs/n.
$$

For the rest of the identity proof assume $hc\ne0$. Let $W=\operatorname{diag}(W_X,W_Y)$ with rows of $W_X,W_Y$ given by $(z^\top,1)$ in the corresponding layer. Write
$$
 U=W_X^\top W_X=\begin{pmatrix}A&u\\u^\top&x\end{pmatrix},
 \qquad V=W_Y^\top W_Y=\begin{pmatrix}B&v\\v^\top&y\end{pmatrix}.
$$
Set $E=\operatorname{diag}((h-\delta)I,-a/4)$, $F=\operatorname{diag}((h+\delta)I,-b/4)$, $C=\operatorname{diag}(hI,-c/4)$. Then
$$
 K=qI+W\begin{pmatrix}E&C\\ C&F\end{pmatrix}W^\top .
$$
The nullity bound for $K$ implies that the space of pairs $(p,p')\in\mathbb R^{n+1}\times\mathbb R^{n+1}$ satisfying
$$
 qp+EUp+CVp'=0,\qquad qp'+CUp+FVp'=0
$$
has dimension at least $n+1$. Indeed $AB,BA$ for any compatible matrices have isomorphic eigenspaces for a nonzero eigenvalue, here $-q$, via multiplication by $A$ and $B$. Eliminating $Vp'$ determines $p'=C^{-1}Fp+C^{-1}(EF-C^2)Up/q$ uniquely. Therefore all $p$ occur. Substitution gives
$$
 VC^{-1}F+VC^{-1}(EF-C^2)U/q+C^{-1}EU+qC^{-1}=0.
 \tag{1}
$$

## 2. The third moments

Use the following notation, which needs no division by $ab-c^2$.
$$
 \alpha=q(h+\delta)/\delta^2,\quad \beta=q(\delta-h)/\delta^2,\quad m=qh/\delta^2,\quad
 e=(ab-c^2)/(4qc),\quad k=ex-b/c,\quad o=ey-a/c,
$$
$$
 L=A-\alpha I,\quad R=B+\beta I,\quad M=u^\top v.
$$
Equation (1), by its four blocks, says
$$
 RL=m^2I-mevu^\top,\qquad Ru=-mk v,\qquad Lv=-mo u,\qquad
 M/m=(ax+by-4q)/c-exy.
 \tag{2}
$$
In particular $1-ko=eM/m$.

Let $Z$ be the evaluation operator on traceless symmetric matrices, with rows $zz^\top-\|z\|^2 I/n$, so $K=ZZ^*$. Write $W=[W_1\ W_2]$ for the two column blocks in the definition of $W$, and put
$$
 H_X=Z^*W_1,\qquad H_Y=Z^*W_2,\qquad
 D=\operatorname{diag}(I/m,e),\qquad
 J_X=\begin{pmatrix}L/m&e u\\u^\top/m&k\end{pmatrix},\qquad
 J_Y=\begin{pmatrix}R/m&e v\\v^\top/m&o\end{pmatrix}.
$$
In the kernel equations before (1), $p'=-J_X^\top p$. Since all $p$ occur and the nonzero eigenvalue $-q$ gives an isomorphism of eigenspaces for the reversed matrix products, $\dim\ker K=n+1$. Thus $Z$ is injective. The kernel vector $W_1p-W_2 J_X^\top p$ is killed by $Z^*$. Also the equations work with the layers interchanged. This proves
$$
 H_X=H_Y J_X^\top,\qquad H_Y=H_X J_Y^\top .
 \tag{3}
$$

Define the two third moments as linear maps from vectors to symmetric matrices
$$
 P(z)=\sum_{a_0\in X}(a_0^\top z)a_0a_0^\top,\qquad
 Q(z)=\sum_{b_0\in Y}(b_0^\top z)b_0b_0^\top .
$$
For a matrix $S$, write $S^\circ=S-\operatorname{tr}(S)I/n$. Thus $H_X=[P^\circ,A^\circ]$, $H_Y=[Q^\circ,B^\circ]$. Put
$$
 f=(s-rb/c)/n,\qquad g=(r-sa/c)/n,\quad
 \lambda=f+e\alpha,\qquad \rho=g-e\beta,\qquad
 \mathcal F=eL+\lambda I=eA+fI,\quad
 \mathcal G=eR+\rho I=eB+gI .
$$
Taking first the last column of each identity (3), restoring the traces, gives
$$
 Q(u)/m=L-kR+dI,\quad P(v)/m=R-oL+d'I,
 \tag{4}
$$
where
$$
 d=(sM/m-xr+kys)/n+\alpha+k\beta,\quad
 d'=(rM/m-ys+oxr)/n-\beta-o\alpha.
$$
Direct substitution with (2) gives
$$
 \lambda-k\rho=e d,\qquad \rho-o\lambda=e d',\qquad
 d'+od=\rho M/m .
 \tag{5}
$$
Taking the other columns of (3) gives
$$
 P(z)=Q(Lz)/m+(u^\top z)\mathcal G,\qquad
 Q(z)=P(Rz)/m+(v^\top z)\mathcal F .
$$
For example the missing trace term for the first equation is $(r+so-sey)(u^\top z)I/n$ when using $eB$ in place of $\mathcal G$, since $Lv=-mo u$. As the third moments are fully symmetric, moving $z$ to another slot gives, for all $z$,
$$
 P(z)=LQ(z)/m+u z^\top\mathcal G,\qquad
 Q(z)=P(z)R/m+\mathcal F z v^\top.
 \tag{6}
$$

## 3. The fourth moment

Write $T=\begin{pmatrix}E&C\\ C&F\end{pmatrix}$ as in the formula $K=qI+WTW^\top$. We claim
$$
 Z^*Z=q\,\mathrm{Id}+H_X D H_Y^*
 \tag{7}
$$
on traceless matrices. Indeed,
$$
 ZH_X D=K W_1D
  =W\binom{(qI+EU)D}{CUD}
  =WT\binom{J_X}{I}.
$$
The last equality follows from $UD-J_X=\operatorname{diag}(\alpha I/m,b/c)$. Multiplication by $H_Y^*$ gives $WTW^\top Z=(K-qI)Z$ by (3). Injectivity of $Z$ proves (7).

Write $S\otimes T_0$ for $H\mapsto S\operatorname{tr}(T_0H)$ on symmetric matrices. The raw fourth moment operator $\mathcal T=\sum_{a_0\in X\cup Y}(a_0a_0^\top)\otimes(a_0a_0^\top)$ is
$$
 \mathcal T=q\,\mathrm{Id}+PQ^*/m+
 e A\otimes B+f I\otimes B+g A\otimes I+\eta I\otimes I,
 \qquad \eta=-q/n+4qrs/(n^2c).
 \tag{8}
$$
The traceless-to-traceless block is (7). Both the expression on the right and its adjoint take $I$ to $rA+sB$, which checks the other blocks. For example $PQ^*(I)/m=sP(v)/m$, so the scalar coefficient of $I$ on the right is
$$
 q+s(rM/m-ys+oxr)/n+fys+n\eta=0
$$
by (2). With $L,R$ instead of $A,B$ the last four terms in (8) become
$$
 e L\otimes R+\lambda I\otimes R+\rho L\otimes I+\mu I\otimes I,\qquad
 \mu=\eta+\alpha g-\beta f-e\alpha\beta .
 \tag{9}
$$

## 4. The skew part

For an arbitrary vector $z$, full symmetry of the fourth moment means that contracting one index from each pair with $u,z$ gives the same matrix as contracting with $z,u$. With the second free index as the row index and the first as the column index, (8) and (9) give
$$
\begin{split}
 0={}&(Q(z)P(u)-Q(u)P(z))/m
 + Rz\,u^\top\mathcal F-Ru\,z^\top\mathcal F\\
 &+\rho(zu^\top L-uz^\top L)
 +(\mu-q/2)(zu^\top-uz^\top).
\end{split}
\tag{10}
$$
Here the identity operator has tensor entries $(\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/2$.

For clarity write $[H,J]=HJ-JH$ and $\operatorname{sk}(H)=H-H^\top$. Expand $Q(z)P(u)$ using both equations (6). Substituting (2), then $\mathcal F=eQ(u)/m+k\mathcal G$ from (5), gives
$$
\begin{split}
 (Q(z)P(u)-Q(u)P(z))/m
 ={}&[P(z),L-kR] - P(z)v\,u^\top\mathcal F/m\\
 &+\mathcal Fz\,u^\top(-oQ(u)/m+(M/m)\mathcal G).
\end{split}
$$
By (4), (5) and $1-ko=eM/m$, the matrix in the last parentheses is $P(v)/m$. Also $P(z)v=P(v)z$. Using $P(v)/m=R-oL+d'I$ and $e d'+o\lambda=\rho$ reduces this to
$$
 [P(z),L-kR]+\mathcal Fz\,u^\top R-Rz\,u^\top\mathcal F
   +\rho(Lz\,u^\top-zu^\top L).
$$
Thus all but the last term of (10) sum to
$$
 [P(z),L-kR]+\operatorname{sk}\left(\mathcal Fz\,u^\top R+\rho Lz\,u^\top\right).
$$
By (6) and symmetry of $P(z),Q(z)$,
$$
 [P(z),L]=-\operatorname{sk}(L\mathcal Gz\,u^\top),\quad
 [P(z),R]=-m\operatorname{sk}(\mathcal Fz\,v^\top).
$$
Using $Ru=-mk v$ now gives
$$
 \operatorname{sk}((\rho L-L\mathcal G)z\,u^\top)
 =-e\operatorname{sk}(LRz\,u^\top)
 =-em^2(zu^\top-uz^\top)
$$
by the transpose of (2).

Finally $\alpha\beta+m^2=q^2/\delta^2$. Substitution of the definitions, using $2r=\gamma+h-\delta$ and $2s=\gamma+h+\delta$, gives
$$
 \mu-q/2-em^2
 =-q/n+4qrs/(n^2c)+\alpha g-\beta f-e q^2/\delta^2-q/2
 =\frac{q}{nc}\big((n+4)(1-\delta^2/4)+\gamma(h-\gamma)\big).
 \tag{11}
$$
To check the last simplification, multiply by $nc/q$, put $w=h+(\gamma+h)/n$, and use
$$
 \frac{(h+\delta)(rc-sa)-(\delta-h)(sc-rb)}{\delta^2}
    =2-\delta^2+h(\gamma+h),\qquad
 \frac{ab-c^2}{4\delta^2}=\frac{n+2}{2n}c-w^2+\frac{(n+2)^2\delta^2}{4n^2}.
$$
The second equality comes from $a,b=c+(1+2/n)\delta^2\mp 2w\delta$.

By (10) this scalar times $zu^\top-uz^\top$ vanishes for all $z$. If $u\ne0$ this proves the identity, since $n\ge2$. If $v\ne0$ interchange the layers and replace $\delta$ by $-\delta$.

## 5. Two centered layers

It remains to consider $u=v=0$. By (2) and (4) one has
$$
 ko=1,\qquad RL=m^2 I,\qquad L-kR+dI=0 .
$$
If $L$ is scalar then so is $R$. Hence $\operatorname{tr}(AB)=rsxy/n$. But the cross inner products have sum zero and each satisfies $w^2=hw+(1-h^2)/4$, giving $\operatorname{tr}(AB)=(1-h^2)xy/4$, contrary to $c\ne0$.

Otherwise take a simultaneous orthonormal eigenbasis of $L,R$ and distinct eigenvalues $\ell_i,\ell_j$ of $L$. They are the two roots of $\ell^2+d\ell-km^2=0$. The eigenvalue of $R$ at $j$ is $r_j'=m^2/\ell_j=-\ell_i/k$. From $P(z)=LQ(z)/m$ in (6) and symmetry of these matrices, $Q(z)$ and hence $P(z)$ commute with $L$ for every $z$. Full symmetry of both third moments shows that tensor entries with indices from different eigenblocks vanish.

Compare $\mathcal T_{iijj}$ and $\mathcal T_{ijij}$ in (8)–(9). The contributions from $PQ^*$ both vanish, because the vectors with entries $P_{iia}$ and $Q_{jja}$ have disjoint support and $P_{ija}=0$. Therefore
$$
 q/2=e\ell_i r_j'+\lambda r_j'+\rho\ell_i+\mu
 =\mu-e(\ell_i^2+d\ell_i)/k
 =\mu-em^2 .
$$
Here (5) gives $\lambda-k\rho=ed$. Thus (11) vanishes also in this case, proving the two-layer identity.

## 6. Application to pyramids

We record two elementary facts about two-distance sets. First, the classical absolute bound of Blokhuis in dimension $d$ is $(d+1)(d+2)/2$. For completeness, a dependence of the evaluation rows of the degree-at-most-two polynomials, with coefficient vector $b_0$, satisfies
$$
 \sum_i b_{0i}=0,\quad \sum_i b_{0i}z_i=0,\quad \sum_i b_{0i}z_iz_i^\top=0 .
$$
For the squared distance matrix $D_0$, the matrix with entries $((D_{0,ij}-\gamma)^2-1)/4$ equals $qI$. Its quadratic form on $b_0$ vanishes on expansion by the three displayed equations. Therefore $b_0=0$, proving the bound.

Second, in our range $\gamma$ is an odd integer, as in the Larman–Rogers–Seidel theorem. Indeed the symmetric integer matrix $D_0-\gamma(J-I)$ has zero diagonal and off-diagonal entries $\pm1$. It has eigenvalue $\gamma$ of multiplicity at least $N-n-2>N/2$ since $D_0-\gamma J$ has rank at most $n+2$. Every algebraic conjugate has at least this multiplicity, so $\gamma$ is rational and hence integral. The integer matrix $(D_0-(\gamma-1)(J-I))/2$ has eigenvalue $(\gamma-1)/2$ on the part of the preceding eigenspace orthogonal to the all-ones vector, proving oddness.

Suppose both distances to the apex occur. Project the apex onto the base hyperplane and use this projection as origin. If $t>0$ is the squared height, both squared radii $r=\gamma-1-t,\ s=\gamma+1-t$ occur. Thus $\delta=2$ and $h=\gamma-2t<\gamma$. The two-layer identity gives $hc=0$, forcing $-1\le h\le 1$.

Take the subspace of $\ker K$ whose sums in both layers vanish. Its dimension is at least $n-1$. For a vector $(l,l')$ in it, put $p=\sum_{z\in X}l_z z$ and $p'=\sum_{z\in Y}l'_z z$. The formula for $K$ gives
$$
 0=q(\|l\|^2+\|l'\|^2)+(h+2)\|p'+hp/(h+2)\|^2-4\|p\|^2/(h+2).
$$
Consequently the projection onto $l$ is injective and $l^\top G_{XX}l\ge q(h+2)\|l\|^2/4$ on a subspace of dimension at least $n-1$. Summing over an orthonormal basis of that subspace gives
$$
 xr\ge (n-1)q(h+2)/4>0,\qquad
 x\ge (n-1)\frac{(\gamma^2-1)(h+2)}{8(\gamma+h-2)}
 \ge \frac32(n-1).
$$
For $\gamma=3$ the fraction decreases to $3/2$ at $h=1$. For odd $\gamma\ge5$ its minimum is $(\gamma^2-1)/(8(\gamma-3))$ at $h=-1$, at least $3/2$ since $(\gamma-5)(\gamma-7)\ge0$.

Since $r>0$, we have $c>0$ at either $h=\pm1$. Consequently $-1<h<1$. In particular the points of $X$ have strictly negative pairwise inner products, so $x\le n+1$. Otherwise a nonzero affine dependence would give two equal positive linear combinations of disjoint sets of these vectors, which is impossible as their inner product would be negative. This contradicts $x\ge3(n-1)/2$ for $n\ge6$.

For $n=4,5$ the lower bound gives $x=n+1$. At $h=0$ the fraction in the lower bound is $(\gamma^2-1)/(4(\gamma-2))\ge2$, since $(\gamma-3)(\gamma-5)\ge0$. This would give $x\ge2(n-1)>n+1$. We must therefore have $c=0$. For $\gamma\ge5$ this is impossible since $4rs=(\gamma+h)^2-4>12>n$. For $\gamma=3$, the inner product $(h-3)/2$ inside $X$ is smaller than $-r$, so every off-diagonal entry of $G_{XX}$ is $(h-1)/2$. Singularity of this $(n+1)$-by-$(n+1)$ Gram matrix forces $r+n(h-1)/2=0$, giving $h=(n-1)/(n+1)$. Now $c=8/(n+1)>0$, again a contradiction.

As explained immediately after [Yi, Problem 11.2](https://arxiv.org/pdf/2611.05421v2#page=30), the result removes the hypothesis on $g(d-1)$ in Corollary 10.2.

## Scope and checks

This argument is a local AI-assisted draft for review. It is independent of the proof of equality in the absolute bound. No external review, formal verification or priority is claimed. The unrestricted maxima in Erdős [#502](https://www.erdosproblems.com/502) and [#503](https://www.erdosproblems.com/503) remain open.

Run `python3 -IB check_pyramids.py` from this directory. It checks both deletion types of Lisoněk's configuration, with all identities in exact rational arithmetic, and tests the singular parameter case separately. This is a check of the formulas used by the proof. The theorem relies on the argument above.
