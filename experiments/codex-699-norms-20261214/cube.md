# A class-group obstruction and a prime-factor bound for the cubic quotients

Consider a bad pair $(n,j)$ in the cubic case of [Erdős #699](https://www.erdosproblems.com/699). Thus $4\le j\le n/2$ and $\binom n3,\binom nj$ have no common odd prime divisor. The argument uses only the initial prime-power conditions of the [cubic note](../codex-699-cubic-20261214/README.md) and the reduced multiplier in the [residue-group theorem](https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/cubic_residue_groups).

Write $n=2^hu$ with $u$ odd and $c=n-j$. Assume $h\ge5$ throughout. Define
$$
 v=\text{odd part of }\gcd(j,c),\qquad H=n/(2v),\qquad
 d=\text{reduced denominator of }jc/(n-1).
$$
In particular $v$ includes the full odd part of $n$ whenever this divides $j$. Put
$$
 M=Hv-1=AB,\quad B=\gcd(M,j-1),\qquad
 \frac{djc}{n-1}=A a v^2=d+B^2 s.                                  \tag{1}
$$

**Theorem.** Suppose $h\ge5$. Write $s=s_0 z^2$ with $s_0$ squarefree. If the odd part of $a$ is a cube, the group of invertible fractional ideals modulo principal ideals in $\mathbb Z[\sqrt{-d s_0}]$ has an element of exact order three. In particular this is required for $d=3$ and $a=1$ or $4$, and in these cases $s$ cannot be a square. This order has index at most two in the maximal order.

**Prime-factor bound.** Write the odd part of $a$ as $e^3 f$ with $f$ cube-free. Put $R=\operatorname{rad}(6fs)$ and $L=1728R^2$. Then $\log(n/6)<(2/3)L\log L$. In particular only finitely many bad pairs can have $s$ supported on a given finite set of primes and $a$ a cube outside that set. Neither quotient needs to be bounded.

**Finiteness with two fixed parameters.** For each fixed $(f,s_0)$ there are only finitely many bad pairs. Here the prime factors of $e$ and $z$ are arbitrary. Equivalently, for any finite set of primes there are only finitely many bad pairs for which $a$ is a cube and $s$ a square outside that set. The short proof in §4 is ineffective.

**Uniform gap.** For fixed $(d,f,s_0)$ the number of bad pairs with $n\le X$ is
$$
       O\big(2^{\omega(f)}|\operatorname{Cl}(K)[3]| \log\log(3X)\big),
       \qquad K=\mathbb Q(\sqrt{-ds_0}).
$$
Here $\operatorname{Cl}(K)[3]$ denotes the subgroup killed by three in the ideal class group of the maximal order. The implied constant is absolute and effective. The proof of this estimate does not require the subspace theorem.

**Uniform total count.** Using the quantitative subspace theorem, the total number of bad pairs at fixed $(d,f,s_0)$, with no upper limit on $n$, is
$$
               O\big(2^{\omega(f)}|\operatorname{Cl}(K)[3]|\big).
$$
The constant is again absolute and effective. In particular there are $O(Y)$ bad pairs with $f^2s_0\le Y$, across all row sizes. These counts do not give an effective bound on the largest row.

## 1. The square in the error term

By the row condition at the active odd prime powers, $v=u/g$ with $g\in\{1,3\}$, where $g=3$ is possible only if $3\parallel n$ and $3\nmid j$. Hence $H=g2^{h-1}$. The condition at $n-1$ gives $d\in\{1,3\}$, with $d=3$ possible only when $3\parallel n-1$ and $3\nmid jc$. At $M$, every full prime power divides either $j$ or $c$ or both $j-1,c-1$. The last alternative gives $B$ and the first two give $A$. These observations apply at an inactive factor three in $M$ as well, since the three residues exhaust the possibilities. They give the positive integral quotients in (1) by coprimality and
$$
 \frac{djc}{n-1}-d=\frac{d(j-1)(c-1)}{n-1}.
$$
When $d=3$, none of $a,A,s$ is divisible by three. When $g=3$, neither $a$ nor $A$ is divisible by three, since $3\nmid jc$ and $3\mid n$.

Taking $H-j/v$ modulo $B$ gives zero since $Hv\equiv j\equiv1\pmod B$ and $\gcd(v,B)=1$. Thus
$$
 l=\frac{H-j/v}{B}\in\mathbb Z_{\ge0},\qquad
 l^2 v^2=A^2-\frac{(2Hv-1)s}{d}.
$$
Indeed the second identity follows by subtracting $jc$ from $(Hv)^2=(AB+1)^2$ using (1). Substituting $a A v^2=d+B^2s$ now gives
$$
                   a A^3=d l^2+sH^2.                               \tag{2}
$$
This is the square hidden in the complementary near-integer approximation.

Put $C=2d/3$. Since $M\ge15$, we have $jc/(n-1)\le (M+1)^2/(2M+1)<2M/3$. Thus
$$
 av^2<CB,\qquad sB^2<CHv,\qquad a^2 s v^3<C^3 H .
$$
We have $2H=j/v+c/v$. Both summands have the same two-adic valuation $t<h-1$. Indeed $a<3H\le9\cdot2^{h-1}<2^{2h-2}$. The product of the summands is $Aa(n-1)/d$ and has two-adic valuation $\nu_2(a)$. If one were divisible by $2^{h-1}$ so would be the other, contradicting the bound on $a$. The common valuation follows by reducing the sum modulo $2^h$. Hence $\nu_2(a)=2t$ and $\nu_2(l)=t$ since $B$ is odd. In particular $l>0$.

Write $a=2^{2t}e^3 f$, $N=eA$, $l_0=l/2^t$, $H_0=H/2^t$ and $W=e2^t v$. Then
$$
 fN^3=d l_0^2+sH_0^2,\qquad 0<l_0<H_0,\qquad
 W^3\le e^3 f^2s W^3<C^3 H_0,\qquad N\le NB=H_0 W-e .                \tag{3}
$$
In particular $H_0>(H/C)^{3/4}$ since $W\ge H/H_0$. We have $\gcd(dfN,H_0)=1$ from the restrictions at three and parity, $\gcd(d,s)=1$ and $\gcd(fN,s)=1$ by (1), and $\gcd(fN,l_0)=1$ by (3).

## 2. An explicit ideal of order three

Suppose $f=1$. Put $\tau=\sqrt{-d s_0}$, $\mathcal O=\mathbb Z[\tau]$, $\alpha=d l_0+zH_0\tau$ and form the ideals
$$
 I=(d,\tau),\qquad J=(N,\alpha).
$$
We have $I^2=(d)$ since $\gcd(d,s)=1$, and
$$
                             I J^3=(\alpha).                         \tag{4}
$$
Here is a direct verification independent of unique factorization. In the inclusion $I J^3\subset(\alpha)$ it suffices to handle $I N^3$, since the other generators of $J^3$ contain $\alpha$. But $dN^3=\alpha\bar\alpha$ and $\bar\alpha\tau/d=l_0\tau+s_0 z H_0\in\mathcal O$. Conversely $\alpha\in I$. Modulo $J^3$, the equation $\alpha^2-2d l_0\alpha+dN^3=0$ gives $0\equiv\alpha^3\equiv(2d l_0)^2\alpha$. Since $\gcd(N,2d l_0)=1$ and $N^3\in J^3$, this implies $\alpha\in J^3$. The ideals $I,J^3$ are comaximal because $\gcd(d,N)=1$, proving (4).

Thus $(IJ)^3=(d\alpha)$ and $IJ$ is invertible. Suppose $IJ$ were principal. Since $IJ\subset I$, its generator would have the form $dX+Y\tau$ for integers $X,Y$. All units in $\mathcal O$ are cubes, as is clear from the norm equation $x^2+d s_0 y^2=1$ including $d s_0=1$. After multiplying by a unit we would have
$$
 (dX+Y\tau)^3=d\alpha .
$$
Taking norms and comparing the $\tau$ coefficients gives
$$
 N=dX^2+s_0Y^2,\qquad zH_0=Y(3dX^2-s_0Y^2).
$$
The parenthesis is odd by the first equality. Therefore $H_0/g\mid Y$ and $|Y|\ge H_0/g$. By (3),
$$
 H_0^2/g^2\le N<C H_0^{4/3}.
$$
This forces $(H/C)^{3/4}<H_0<(C g^2)^{3/2}$ and hence $H<C^3g^4$. But $H\ge16g$ and $C^3g^4\le 8g$ since $dg\le3$. Consequently $IJ$ represents a class of exact order three.

If $s_0=1$ and $d=1$, the Gaussian integers are Euclidean, giving an immediate contradiction. For $s_0=1$ and $d=3$, let $\mathcal E=\mathbb Z[(1+\sqrt{-3})/2]$. This is Euclidean by nearest-point rounding on the triangular lattice. The extended ideal $(IJ)\mathcal E$ is principal, and its generator can be multiplied by a unit to be $1$ modulo $2\mathcal E$ because $\mathcal E/2\mathcal E=\mathbb F_4$ and the units map onto its multiplicative group. Call this generator $\beta$. It lies in $\mathcal O$. Then $(IJ)\mathcal E\cap\mathcal O=\beta\mathcal O$, as $\beta y\in\mathcal O$ for $y\in\mathcal E$ forces $y\bmod 2\mathcal E\in\mathbb F_2$. Conversely the contraction equals $IJ$ since $2\mathcal E\subset\mathcal O$ and $IJ$ contains the odd integer $dN$. This contradicts nonprincipality and completes the square exclusion.

## 3. An effective bound without the cube hypothesis

Set $X=dfN$, $Y=d^2 f l_0$. By (3),
$$
       b=Y^2-X^3=-d^3 f^2 s H_0^2\ne0.
$$
The gcd of $X^3$ and $Y^2$ is sixth-power-free. Indeed primes dividing $d$ appear to exponent three in $X^3$, primes dividing $f$ occur to exponent at most four in $Y^2$, and primes dividing $N$ but neither $d$ nor $f$ are absent in $Y$.

[Von Känel and Matschke, Corollary H and §1.2.1](https://arxiv.org/pdf/1605.06079#page=14) give
$$
 \log |b|<U\log U,\qquad U=1728\prod_{p\mid b} p^{\min(2,\nu_p(b))}\le L.
$$
Since $n=2H_0 W/e<6H_0^{4/3}$ by (3) and $H_0^2\le |b|$, this proves the stated bound.

There is also an asymmetric bound. Take $S$ to be the primes dividing $sH_0$, so $S$ is disjoint from the primes dividing $df$. It follows that $X,Y$ have no common prime factor in $S$. Put
$$
 Q=1728\operatorname{rad}(sH_0)\operatorname{rad}(df)^2 .
$$
The factor of $|b|$ supported away from $S$ is $d^3 f^2\le\operatorname{rad}(df)^4$. Thus [Corollary 7.3 of the same source](https://arxiv.org/pdf/1605.06079#page=86) gives
$$
 \log X\le 2\log\operatorname{rad}(df)+2Q\log Q+
 \tfrac34 Q\log\log\log Q+6Q<4Q\log Q .
$$
The last inequality uses $Q\ge1728$. Since $X^3\ge H_0^2$, this implies $\log(n/6)<8Q\log Q$.

Along any sequence of bad pairs with $n\to\infty$, the largest prime $P$ dividing $6fs$ satisfies $P\ge(1/2-o(1))\log\log n$, by $\log R\le\sum_{p\le P}\log p\sim P$. More sharply, if $\operatorname{rad}(f)\le(\log n)^\eta$ for some fixed $0\le\eta<1/2$, the largest prime dividing $s$ satisfies
$$
 P^+(s)\ge(1-2\eta-o(1))\log\log n .
$$
Indeed $\log Q\ge(1-o(1))\log\log n$ and $\operatorname{rad}(H_0)\le6$, so $\log\operatorname{rad}(s)\ge (1-2\eta-o(1))\log\log n$, and the prime number theorem applies again.

## 4. Allowing new primes in the square and cube factors

Fix $f,s_0$ and one of the two possible values of $d$. Again write $\tau=\sqrt{-d s_0}$ and $\alpha=d l_0+zH_0\tau$. By (3),
$$
          \alpha\bar\alpha=dfN^3,\qquad \gcd(d l_0,zH_0)=1.
$$
For the gcd, a prime dividing both $l_0$ and $zH_0$ would divide $fN$ by (3), and $d$ is coprime to $zH_0$.

Work in the maximal order of $K=\mathbb Q(\tau)$. By unique factorization of ideals,
$$
                (\alpha)=\mathfrak a\mathfrak b^3,\qquad
                \operatorname{Norm}(\mathfrak a)=df.
$$
Indeed, a prime $p\mid fN$ is odd and prime to $d l_0$, so no prime above $p$ divides both $\alpha$ and $\bar\alpha$, whose sum is $2d l_0$. Thus $p$ splits, and the full exponent $\nu_p(f)+3\nu_p(N)$ goes to one prime above it. Any prime dividing $d$ occurs only once in the norm.

By finiteness of the ideal class group choose one integral representative $\mathfrak c$ in each class and write $\mathfrak b=(\gamma)\mathfrak c$. Then $\gamma\in\mathfrak c^{-1}$ and $(\alpha/\gamma^3)=\mathfrak a\mathfrak c^3$. There are only finitely many choices for $\mathfrak a,\mathfrak c$, and the unit group of this imaginary quadratic field is finite. Clearing a common denominator for the finitely many lattices $\mathfrak c^{-1}$ in the basis $1,\tau$, we obtain
$$
             \alpha=\delta(X+Y\tau)^3,\qquad X,Y\in\mathbb Z,
$$
with $\delta\in K^\times$ in a fixed finite set. We may insist on $\gcd(X,Y)=1$ by enlarging the set. In fact, if $D\delta\in\mathbb Z[\tau]$ then $\gcd(X,Y)^3$ divides both coefficients of $D\alpha$, hence divides $D$.

For each $\delta$ define rational binary cubic forms $F,G$ by
$$
 F(X,Y)+\tau G(X,Y)=\delta(X+Y\tau)^3 .
$$
Each is a product of three pairwise independent linear forms over the algebraic closure. In the independent coordinates $X+Y\tau,X-Y\tau$, each is a linear combination of their cubes with both coefficients nonzero. The crucial product of two absolute values satisfies
$$
 |F(X,Y)|_\infty\, |G(X,Y)|_2
      =d l_0\, |zH_0|_2\le d g\,l_0/H_0 <3 .
$$
Here $dg\le3$. Apply [Schlickewei's subspace theorem in Evertse's formulation, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1), with $r=3$, dimension $2$, places $\infty,2$, and exponent parameter $1$. Take the factors of $F$ at infinity and the factors of $G$ at two. The height exponent on the right of that theorem is $3-2-1=0$, so the displayed bound suffices. The primitive pairs lie on finitely many rational lines, hence are finite in number. Therefore $N$ is bounded, which by (3) bounds $H_0$ and $n$.

## 5. An effective gap within each ideal class

Retain the notation of §4, fixing $g$ as well. We first bound the number of pairs at a fixed $\alpha$, which determines $N$, $l_0$ and $zH_0$. By (1) and (3),
$$
 fN W^2-s_0 T^2=d,\qquad T=zB,\qquad
 W<C\sqrt{N/f}.
$$
For the last inequality use $e^3 f^2 s W^3<C^3H_0$ and $H_0^2\le fN^3/s$. If $W_i<W_j$ are two possibilities, then
$$
 d(W_j^2-W_i^2)
    =s_0(T_j W_i-T_i W_j)(T_j W_i+T_i W_j)
    \ge\sqrt{fNs_0}\,W_i W_j .
$$
Indeed the first parenthesis is a positive integer, and $T\ge\tfrac12\sqrt{fN/s_0}\,W$ since $d\le3$ and $T\ge1$. Hence $W_i<dC/(f\sqrt{s_0})\le6$, so at most six different $W$ occur. Given $W$, the integer $T$ is fixed. The ratio $B/H_0=T/(zH_0)$ determines $H_0$ by its two-adic valuation because $B$ is odd and the odd part of $H_0$ is $g$. Thus $e=H_0 W-NB$ is fixed, and we recover $n=2H_0 W/e$ and $j=(H_0-Bl_0)W/e$.

For counting distinct $\alpha$, the ideal $\mathfrak a$ of §4 has at most $2^{\omega(f)}$ choices by the splitting there. The class of $\mathfrak b$ satisfies $[\mathfrak b]^3=[\mathfrak a]^{-1}$ and hence has at most $|\operatorname{Cl}(K)[3]|$ choices. Fix $\mathfrak a$ and this class. As its representative $\mathfrak c$ choose one of the ideals $\mathfrak b$ under consideration, of odd norm $N_*$. For each index $i$ choose $\gamma_i$ with $\mathfrak b_i=(\gamma_i)\mathfrak c$. The generators $\alpha_i/\gamma_i^3$ of $\mathfrak a\mathfrak c^3$ have at most six possible values. Also $N_*\gamma_i$ is integral of odd norm $N_* N_i$.

Separate the indices according to the generator, the residue of $N_*\gamma_i$ modulo $2\mathcal O_K$, and the sector of $\arg\gamma_i$ in a partition of the circle into twelve equal arcs. For two indices of the same type put
$$
 \Gamma=N_j\gamma_i/\gamma_j,\qquad
 (\Gamma)=\mathfrak b_i\bar{\mathfrak b}_j,\qquad
 \Gamma^3=\alpha_i\bar\alpha_j/(df).
$$
Then $\Gamma$ is integral, $\Gamma\equiv1\bmod 2\mathcal O_K$ since $N_*\gamma_j$ is a unit modulo two, and $|\arg\Gamma|\le\pi/6$. Write $\Gamma=x+y\tau$, with $x,y$ integers since $2\mathcal O_K\subset\mathbb Z[\tau]$. Its norm $N_i N_j=x^2+d s_0 y^2$ is odd. Write $H_i$ for the value of $H_0$ at index $i$ and $\ell_i$ for $l_0$. Comparing the coefficients of $\tau$ gives
$$
 f y(3x^2-d s_0 y^2)=z_i H_i\ell_j-z_j H_j\ell_i .
$$
The parenthesis and $f$ are odd. If $y=0$, then $\alpha_i,\alpha_j$ are positive rational multiples of each other, hence equal by primitivity of the coefficients. Otherwise $|y|\ge\min(H_i,H_j)/g$.

Suppose $\alpha_i\ne\alpha_j$ and $N_i\le N_j$. Since $|\sin\theta|\le|\sin3\theta|$ for $|\theta|\le\pi/6$, we have
$$
 |y|\sqrt{d s_0}\le\sqrt{N_i N_j}
 \left(\frac{d\ell_i}{|\alpha_i|}+\frac{d\ell_j}{|\alpha_j|}\right).
$$
Indeed the sine of $3\arg\Gamma$ is that of $\arg\alpha_i-\arg\alpha_j$. Using $|\alpha_i|^2=dfN_i^3$ gives
$$
 \tfrac13\sqrt{f s_0}\,\min(H_i,H_j)
 \le \ell_i\frac{\sqrt{N_j}}{N_i}+\ell_j\frac{\sqrt{N_i}}{N_j}
 < 2\sqrt{N_j}.
$$
For the last inequality use $N-Wl_0=e(j-1)/B>0$. Whenever $N\ge2^{16}$, we have $H_0>(N/2)^{3/4}>6\sqrt N$ by (3). Thus if $N_i\ge2^{16}$, the minimum is $H_i$, and the second summand is smaller than $H_i/6$. Since $\ell_i<H_i$, it follows that
$$
                   N_j>\frac{f s_0}{36}N_i^2>N_i^{3/2}.
$$
This proves the gap. As $N\le n^2$ by $e^3\le a<3H$ and $A<n/2$, each type contributes $O(\log\log(3X))$ distinct $\alpha$ above the threshold. Below it, $W<C\sqrt{N/f}$ gives $f<4N$, and hence $H_0^2\le fN^3<4N^4$, bounding $n$ absolutely. Combining with the multiplicity bound proves the uniform estimate.

## 6. Removing the height cutoff from the count

Within a nonempty type of §5 choose a base index $*$ of minimal $N_*$, setting $P=2N_*$. The reference index here may differ from the class representative used to define the type. For each other index use $\Gamma$ of §5 with $j=*$ and write $\Gamma=h'(X+Y\tau)$ for primitive integers $X,Y$ and $h'>0$. We have
$$
        N N_*=(h')^2(X^2+D Y^2),\qquad
        \alpha=\alpha_*\frac{(h')^3}{N_*^3}(X+Y\tau)^3,\qquad D=d s_0.
$$
Since the coefficients of $\alpha$ are coprime, $(h')^3\mid N_*^3$. Put $T=\max(|X|,|Y|)$ and write
$$
          F(X,Y)+\tau G(X,Y)=\alpha_*(X+Y\tau)^3 .
$$
Then $|F(X,Y)|_\infty |G(X,Y)|_2\le 3 N_*^3$ by §4. Also $f<4N_*$, so $|\alpha_*|=\sqrt{dfN_*^3}<P^2$ and $D<P^4$. If $T<P^{1000}$, then $N\le N_*(1+D)T^2<P^{2006}$. By the gap $N_j>N_i^{3/2}$ of §5 this range contains only an absolute number of distinct $\alpha$, starting at $\max(N_*,2^{16})$ and counting the bounded range below $2^{16}$ separately.

For $T\ge P^{1000}$ we check the hypotheses of [Evertse and Ferretti, Theorem 3.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf#page=12). We give coarse explicit exponents to keep all thresholds uniform.

At infinity use the three factors $X-\beta Y$ of $F$ and at two those of $G$, in each case leaving out an integer leading coefficient $A\ne0$. Both forms have integer coefficients bounded by $P^{10}$ by expansion. Every root $\beta$ has degree at most three, all its archimedean absolute values are $\le 1+P^{10}\le P^{11}$ by the root bound, and $A\beta$ is integral. Consequently the inhomogeneous height of each linear form is $\le P^{21}$ by the product formula. At the two places in use we have $|\beta|_v\le P^{11}$ and $|\beta-\beta'|_v\le P^{12}$.

At either place the three roots of the chosen cubic are separated by at least $P^{-100}$. Indeed the nonzero integer discriminant $A^4\prod_{\beta<\beta'}(\beta-\beta')^2$ (product over unordered pairs) has archimedean size $\le P^{112}$ and hence absolute value at least $P^{-112}$ at both places. Bounding $|A|_v^4$ by $P^{40}$ and the other two squared differences by $P^{48}$ proves the claim. By inverting any two of the linear forms, at least two of the three values $|X-\beta Y|_v$ are at least $P^{-120}\|(X,Y)\|_v$ for the local maximum norm.

Choose a factor $L_v$ of smallest absolute value at each place and let $q_v=|L_v(X,Y)|_v/\|(X,Y)\|_v$. As the local norms are $T,1$ and $|A|_2\ge P^{-10}$, we have
$$
 q_\infty q_2\le P^{490}\,|F(X,Y)|_\infty |G(X,Y)|_2 T^{-3}
             \le P^{494}T^{-3}\le T^{-5/2}.
$$
Thus there exist nonnegative integers $k_\infty,k_2$ summing to nine with $\min(1,q_v)\le T^{-k_v/4}$. This follows by rounding down the two exponents $-4\log_T\min(1,q_v)$, whose sum is at least ten. For $k_v>0$ use $L_v,Y$ as the two linear forms with exponents $-k_v/4,0$. For $k_v=0$ use $X,Y$ with exponents zero.

These are determinant-one systems with at most four forms in each system and an absolute number of possible systems. The base field in the cited theorem is $\mathbb Q$, the two places are $\infty,2$, and all coefficients have degree at most three. The exponent sum is $-2-1/4$, and the Galois maximum in (3.7) is immaterial since the vectors are rational. Their projective height $T$ exceeds the threshold (3.9) by the height bounds above. The theorem therefore covers all these primitive vectors by an absolute effective number of rational lines. Each line gives at most two primitive vectors and at most one positive direction for the coefficients of $\alpha$, hence at most one $\alpha$ by coprimality. The multiplicity and type counts of §5 complete the proof.

## 7. Summing over the two parameters

For fixed $d$, distinct admissible $s_0$ give distinct imaginary quadratic fields of absolute discriminant at most $4d s_0$. By the [Davenport–Heilbronn theorem, stated as Theorem 1(a) in Bhargava and Varma](https://www.math.toronto.edu/~ila/BV.pdf#page=1), the sum of $|\operatorname{Cl}(K)[3]|$ for $s_0\le Z$ is $O(Z)$. Thus the number of bad pairs with $f^2 s_0\le Y$, without a row cutoff, is
$$
        O\left(\sum_{f\le\sqrt Y} 2^{\omega(f)}Y/f^2\right)=O(Y),
$$
since $2^{\omega(f)}$ is bounded by the divisor function.

For example, (3) gives
$$
             f^2s_0\,e^6 z^2 (2^t v)^4 < C^3 n/2 .
$$
Among $n\le X$ this bounds the number of bad pairs with $e^6z^2(2^t v)^4\ge L$ by $O(X/L)$, even when the large parameter is supplied by the cube or square factors.

## Translation to the fixed multiplier

In the fixed-multiplier cubic note let $v_* =u/\gcd(u,3)$, and write $a_*,s_*$ for its parameters. Then
$$
 a_*=(3/d)(v/v_*)^2 a,\qquad s_*=(3/d)s .
$$
In particular $d=3$ gives $a_*=a$, $s_*=s$ and the required order when $f=1$ is $\mathbb Z[\sqrt{-3s_0}]$. This is a necessary condition and does not exclude every small quotient.
