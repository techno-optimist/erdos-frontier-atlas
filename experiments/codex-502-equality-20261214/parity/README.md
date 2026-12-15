# 277 is the maximum size of a two-distance set in dimension 23

P502 and P503 · Research draft for independent review · 14 December 2026

**Theorem.** Among subsets of $\mathbb R^{23}$ with exactly two distances between distinct points, the largest size is $g(23)=277$. Consequently the largest set in this dimension in which every triangle is isosceles has size $\mathrm{iso}(23)=278$, by [Yi, Theorem 1.3](https://arxiv.org/pdf/2611.05421v2#page=15).

[Ge, Koolen and Munemasa](https://arxiv.org/abs/2504.18110v4) constructed the 277-point example. [Yi, Section 6](https://arxiv.org/pdf/2611.05421v2#page=15) gave the upper bound 299. We propose an upper bound of 277 by keeping a single bit of each squared distance. Together with the lower example, the argument for $g(23)$ below is self-contained. The [general argument](parity_odd.md) and [the remaining residue class](parity_three.md) also give $\mathrm{iso}(n)=n(n+1)/2+1$ for every odd $25\le n\le45$, using Yi's Corollary 1.5. This concerns finite cases of [Erdős #502](https://www.erdosproblems.com/502) and [#503](https://www.erdosproblems.com/503). Their exact general maxima remain open.

**Idea.** Suppose there are 278 points and translate one to the origin. After scaling, half the squared distances are either 1 and 2, or 2 and 3. For 2 and 3 their second binary digit is always one. For 1 and 2 the sum of their first two digits is one modulo two. We find a way to compute this bit on differences using a quadratic form on just 276 binary coordinates. The 277 nonzero points then have to be linearly dependent in exactly one way. Evaluating the form on their sum gives a contradiction.

## 1. Only two distance ratios need to be tested

Take 278 points from a hypothetical larger set. They cannot be equidistant since a regular simplex in dimension 23 has at most 24 vertices. Scale so the two squared distances are $\gamma-1,\gamma+1$, where $\gamma>1$. Write $N=278$, let $D$ be the matrix of squared distances and put $G=\gamma J-D$ with $J$ the all-ones matrix. Then $G$ has diagonal $\gamma$ and off-diagonal entries $\pm1$. Its rank is at most 25, since $D_{ij}=\|x_i\|^2+\|x_j\|^2-2x_i^\top x_j$. On the space perpendicular to the constants, the quadratic form of $G$ is that of twice the ordinary Gram matrix. Hence there are at most 24 positive eigenvalues.

The trace is positive. Cauchy–Schwarz on these eigenvalues gives
$$
 N^2\gamma^2=(\operatorname{tr} G)^2
 \le24\operatorname{tr}(G^2)=24N(\gamma^2+N-1).
$$
Thus $\gamma^2\le24\cdot277/254<49$. This is the relative bound of [Yi, Lemma 8.4](https://arxiv.org/pdf/2611.05421v2#page=21) in the present case.

For the integrality step in the Larman–Rogers–Seidel argument, the integer matrix $A=\gamma I-G$ has eigenvalue $\gamma$ of multiplicity at least $N-25>N/2$. Its other algebraic conjugates would have the same multiplicity, so $\gamma$ is rational and hence an integer. The integer matrix $(A+J-I)/2$ has eigenvalue $(\gamma-1)/2$ by taking an eigenvector for $\gamma$ perpendicular to the constants. Thus $\gamma$ is odd. The only possibilities are 3 and 5.

## 2. From distances to a quadratic form over the integers

Translate one point to the origin and label the other 277 points $x^{(1)},\ldots,x^{(277)}$. Their integer span is an even integral lattice $L$ of rank $n\le23$. Indeed their inner products are integers by polarization, and their squared norms are even. They belong to the dual of the lattice spanned by any maximal independent subfamily, which gives discreteness. In a basis of $L$ write
$$
 Q(x)=\|x\|^2/2=\sum_{i=1}^n a_i x_i^2+\sum_{i<j} b_{ij}x_i x_j,\qquad
 B(x,y)=Q(x+y)-Q(x)-Q(y).
$$
All coefficients are integers. Because $B$ is alternating modulo two, a basis can be chosen in which $B\bmod2$ is the direct sum of $r/2$ hyperbolic pairs and a zero block. This follows by repeatedly splitting off a pair with pairing one and passing to its orthogonal complement. The basis change lifts to a unimodular integer matrix since row interchanges and row additions generate the invertible matrices over $\mathbb F_2$. Write $I=\{1,\ldots,r\}$ for the active coordinates, $\mathcal P=\{(1,2),(3,4),\ldots,(r-1,r)\}$ for the pairs and $i'$ for the mate of $i\in I$. Thus $b_{ij}$ is odd exactly on the pairs in $\mathcal P$. In particular $r\le22$.

Write $[a]=\binom a2\bmod 2$ for integers, including negative ones. The identities in the binary calculation are over $\mathbb F_2$, with ordinary integer operations inside the brackets. The elementary rules are
$$
 [a+b]=[a]+[b]+ab,\qquad
 [-a]=[a]+a,\qquad
 [ab]=a[b]+b[a],\qquad [a^2]=0 .
 \tag{1}
$$
For half squared distances $2,3$ the value of $[Q]$ is always one. For $1,2$ use $[Q]+Q$ instead.

## 3. A quadratic lift of dimension at most 276

Define a vector $\Phi(x)=(v,t,w)$ over $\mathbb F_2$ by
$$
 v_i=x_i\bmod2\quad (i\le n),\qquad
 t_i=[x_i]+Q(x)v_i\quad (i\in I),\qquad
 w_{ij}=v_i v_j\quad(i<j,\ i,j\in I).
$$
The ambient vector space has dimension
$$
 n+r+\binom r2\le23+22+231=276.
$$
We write $w_{ji}=w_{ij}$. We will construct a quadratic form $H$ on this vector space, with polar form $\omega(u,u')=H(u+u')+H(u)+H(u')$, such that
$$
 H(\Phi(x))=[Q(x)],\qquad
 H(\Phi(x)+\Phi(y))=[Q(x-y)]
 \tag{2}
$$
for all lattice vectors. In the formula for $H$, linear terms over $\mathbb F_2$ can equivalently be written as squares.

Let $U$ be the list of linear forms $a_i v_i$ for all $i$, followed by $w_{ij}$ for the pairs in $\mathcal P$. Its sum on $\Phi(x)$ is $Q(x)\bmod2$. Define
$$
 \begin{aligned}
 H_0(v,t,w)={}&\sum_i[a_i]v_i+\sum_{i<j}[b_{ij}]v_i v_j
       +\sum_{i\in I} t_i v_{i'}+\sum_{k<l}U_k U_l,\\
 H_1(v,t,w)={}&\sum_{(i,j)\in\mathcal P}(v_i v_j+w_{ij})\\
      &+\sum_{\substack{(i,j),(k,l)\in\mathcal P\\i<k}}
        (w_{ik}w_{jl}+w_{il}w_{jk}),\qquad H=H_0+H_1.
 \end{aligned}
$$
The correction $H_1$ is zero on $\Phi(x)$, since each displayed pair of monomials has the same value. Moreover $\sum_{i\in I}t_i v_{i'}=\sum_{i\in I}[x_i]v_{i'}$ there, since the two copies of $Q(x)v_i v_{i'}$ cancel. Applying (1) to the terms of $Q(x)$ now gives $H_0(\Phi(x))=[Q(x)]$. This proves the first identity of (2).

## 4. Checking the polar form

Use $v,t,w,U$ for the coordinates and list at $x$, and $\tilde v,\tilde t,\tilde w,\tilde U$ for those at $y$. The polar of the last sum of $H_0$ is
$$
 Q(x)Q(y)+\sum_i a_i v_i\tilde v_i
       +\sum_{(i,j)\in\mathcal P} w_{ij}\tilde w_{ij}.
$$
The polar of the first sum of $H_1$ is $B(x,y)$. Adding the polar of the second sum of $H_1$ to the last sum of the preceding display gives
$$
 \sum_{\substack{i<j\\ i,j\in I}}w_{ij}\tilde w_{i'j'} .
$$
Indeed pairs of mates account for the diagonal terms and each two different hyperbolic pairs give four cross terms. Consequently
$$
 \begin{aligned}
 \omega(\Phi(x),\Phi(y))
 ={}& Q(x)Q(y)+B(x,y)+(Q(x)+Q(y))B(x,y)\\
 &+\sum_i a_i v_i\tilde v_i+\sum_{i<j}[b_{ij}](v_i\tilde v_j+v_j\tilde v_i)\\
 &+\sum_{i\in I}([x_i]\tilde v_{i'}+v_i[y_{i'}])
    +\sum_{\substack{i<j\\i,j\in I}} w_{ij}\tilde w_{i'j'} .
 \end{aligned}
$$
The last two lines are precisely $[B(x,y)]$ by (1), applied to
$$
 B(x,y)=\sum_i 2a_i x_i y_i+\sum_{i<j}b_{ij}(x_i y_j+x_j y_i).
$$
Here $[2a_i]=a_i\bmod2$, and the only odd coefficients of the expanded bilinear form correspond to the directed terms $x_i y_{i'}$ for $i\in I$. By (1) once more, the entire polar equals
$$
 [Q(x-y)]+[Q(x)]+[Q(y)]
$$
since $Q(x-y)=Q(x)+Q(y)-B(x,y)$. This proves the second identity in (2).

## 5. The final parity obstruction

When $\gamma=5$ put $H_*=H$. When $\gamma=3$ put
$$
 H_*=H+\sum_i a_i v_i^2+\sum_{(i,j)\in\mathcal P}v_i v_j.
$$
The added term computes $Q(x)\bmod2$ on a lift and $Q(x-y)\bmod2$ on the sum of two lifts. Consequently $p_i=\Phi(x^{(i)})$ satisfies $H_*(p_i)=1$ and $H_*(p_i+p_j)=1$ for $i\ne j$ in both cases. The polar $\omega_*$ of $H_*$ therefore has $\omega_*(p_i,p_j)=1$ for distinct indices. The polar Gram matrix is the all-ones matrix plus the identity in size 277. Its only nonzero kernel vector is the all-ones vector. Since the 277 vectors $p_i$ lie in dimension at most 276, some linear dependence exists. Its coefficient vector must be in this kernel. Thus $\sum_i p_i=0$. Polarization gives
$$
 0=H_*(0)=\sum_i H_*(p_i)+\sum_{i<j}\omega_*(p_i,p_j)
       =277+\binom{277}{2}=1\quad\text{in }\mathbb F_2 .
$$
This contradiction proves the upper bound.

## 6. Realizing 277 points

Here are explicit coordinates for the construction of [Ge, Koolen and Munemasa, Theorem 1](https://arxiv.org/pdf/2504.18110v4#page=3). Take eleven mutually orthogonal planes, and one additional orthogonal axis. In each plane take a centered equilateral triangle with vectors $v_a$ indexed by $a\in\mathbb F_3$ and satisfying
$$
 v_a^\top v_b=3\,\mathbf 1_{a=b}-1.
$$
For example use $(3e_a-\mathbf1_3)/\sqrt3$ in the zero-sum plane in three coordinates.

Form a ternary code $C$ by multiplying the 243 polynomials of degree below five over $\mathbb F_3$ by
$$
 1+2t+2t^2+2t^3+t^4+t^6
$$
and reading the eleven coefficients from degree zero to ten. The weight enumerator is $1+132z^6+110z^9$. One elementary way to check it is the following finite calculation. Count the number of nonzero entries for each of the $3^5$ input choices and tally the resulting weights.

```text
For each (a,b,c,d,e) in {0,1,2}^5
    initialize an array w of eleven zeros
    for i from 0 to 4 and j from 0 to 6
        add (a,b,c,d,e)[i] times (1,2,2,2,1,0,1)[j] to w[i+j] modulo 3
    count the nonzero entries of w
```

The set consists of the origin, 33 points of type $X$ and 243 points of type $Y$. The first coordinate below is on the extra axis.
$$
 \begin{aligned}
 X_{a,i}&=(\sqrt2,0,\ldots, v_a,\ldots,0)
                  &&\text{with the vector in plane }i,\\
 Y_w&=(4\sqrt2/3,-v_{w_1}/3,\ldots,-v_{w_{11}}/3)
                  &&(w\in C).
 \end{aligned}
$$
Their squared norms are 4 and 6. Two distinct $X$ points have squared distance 6 in the same plane index and 4 otherwise. For two $Y$ points it is $2/3$ times their Hamming distance, hence 4 or 6 by linearity and the weight count. Finally $X_{a,i}^\top Y_w=3-\mathbf1_{a=w_i}$ gives the same two squared distances across the types. This proves the lower bound.

## Checks and scope

Run `python3 -IB verify.py` with Python 3.9 or later. It checks all 38,226 squared distances after clearing denominators. Exactly 21,912 are 4 and 16,314 are 6. It also evaluates the two lift identities as Boolean polynomials, keeping the low and high bits of every input and every free coefficient symbolic. The computation uses 45 coordinates with each of the 23 possible even ranks from zero to 44. Pad smaller dimensions with inactive zeros. A missing term in the correction and a changed generator must both be rejected. A direct evaluation with small residues and larger samples is available in [check_parity.py](check_parity.py).

The arithmetic checks supplement the proof. This is a local AI-assisted draft without formal verification or external peer review. No priority claim is intended.
