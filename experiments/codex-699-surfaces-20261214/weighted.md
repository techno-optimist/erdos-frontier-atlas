# A mixed projection of degree at least eighteen

Use the notation of the [three-divisor projection lemma](three.md). Fix $H,a,d$ in the cubic reduction, with either the reduced or the fixed multiplier. The points under consideration satisfy
$$
 n=2Hv,\quad 4\le j\le n/2,\quad
 L=H-j/v=B\ell,\quad AB=Hv-1,\quad
 \frac{djc}{n-1}=a A v^2=d+B^2s,\qquad c=n-j.
$$
Let $l$ be $\ell$ divided by a fixed positive integer, for example $2^t$, with $l$ integral at the points counted.

**Proposition.** Suppose $n\le X$, $V\le v<2V$, $1\le s\le S$ and $0\le l\le R$. The number of pairs whose $(v,L)$ lie on any one algebraic curve of bounded degree is
$$
              O_\epsilon\left(X^\epsilon \max(V,S,R^{1/3})^{1/6}\right).
$$
All constants may depend on the degree bound. We may cap $V,S,R$ at $O(X)$ by the original equations.

## 1. Fixed divisors and bounded-degree changes of variables

Pass to an irreducible component over $\mathbb C$. The three-divisor lemma covers vertical lines and all components of degree at most two in $L$. On the others write
$$
 u=Hv,\quad w=L/H,\quad M=u-1,\quad D=2u-1,\quad
 J=u(1-w)=j,\qquad K=dH^2/a .
$$
Here $u$ is a scaled variable local to this note. In the function field of the component the formulas
$$
 A=K(1-w^2)/D,\qquad B=M/A,\qquad
 \ell=HwA/M,\qquad s=(a A v^2-d)A^2/M^2                       \tag{1}
$$
recover those quantities at every point counted, since $jc=u^2(1-w^2)$.

Up to $O_\epsilon(X^\epsilon)$ pairs we may assume an irreducible equation $F(u,w)=0$ with rational coefficients of height $X^{O(1)}$ satisfies
$$
          F(1,0)=F(1,1)=F(1,-1)=F(1/2,1)=F(1/2,-1)=0.         \tag{2}
$$
Indeed the minor argument of the projection lemma gives the height bound. The first three substitutions use $B,A_j,A_c$ as there. For the last two use $D=d_0D_jD_c$ with $d_0=\gcd(3,n-1)$. Recall $D_j,D_c\ge B/d_0>v^2/9$. Modulo these divisors $L$ has residues $H,-H$ respectively. If an equality fails, the corresponding divisor divides a fixed nonzero integer of size $X^{O(1)}$ by substitution into the unscaled equation and clearing powers of $2H$. Since the divisor divides $2Hv-1$, each possible value gives $O(1)$ values of $v$.

Each fixed $s$ gives only $O(1)$ pairs. Indeed $a v^2<dB$ by $jc/(n-1)<M$, and
$$
   sB^3+dB=a v^2(Hv-1),\qquad
   0<(aH/s)^{1/3}-B/v<\frac{2d}{3sBv}\le\frac6{v^3}.
$$
The reduced fractions $B/v$ are separated by at least $1/(4V^2)$ and determine the pair by the equations and $j\le n/2$. This handles constant $s$.

On the smooth projective model let $p_P(f)=\max(0,-\operatorname{ord}_P f)$ be the pole order of a function at a point. The degree of a nonconstant function is the sum of its pole orders, also the sum of its zero orders. Write $k=\deg u=\deg_w F\ge3$. All functions in (1) have bounded degree by their formulas and Bézout.

We will also discard the case $\deg s=1$ when $u$ and $s$ have no common pole. Then $u$ is a nonconstant rational function of $s$, bounded at $s=\infty$, hence not a polynomial. Write $u=P_1(s)/P_2(s)$ with coprime integer polynomials, $\deg P_2\ge1$, and coefficients bounded by $X^{O(1)}$. To justify the coefficient bound, the image equation in $(s,u)$ has bounded degree by (1) and Bézout and is linear in $u$. Apply the minor argument to the integral pairs $(s,u)$, since boundedly many of them suffice already. Now $P_2(s)$ divides the fixed nonzero resultant. The divisor bound and the fixed-$s$ observation give $O_\epsilon(X^\epsilon)$ pairs.

## 2. The pole count

Consider the integer
$$
        \mathcal D=\sum_P\max\{3p_P(v),\ 3p_P(s),\ p_P(\ell)\}.
$$
We claim that $\mathcal D\ge18$ except in cases covered by fixed divisors.

By (2) there are distinct zeros of $A$ above $u=1$ with $w=1,-1$, so $\deg A\ge2$. The following consequences of (1) account also for any additional branches over $u=1$.

* At a pole of $A$ of order $r$ away from $u=0$, the pole order of $s$ is at least $3r$. It equals $3r$ except above $u=1$, where it is larger by twice the zero order of $M$. At infinity the factors $v^2$ and $M^2$ have the same pole order.
* At a pole of $A$ over $u=0$, its order $r$ is even, $w$ has pole order $r/2$, and $\ell$ has pole order $3r/2$.
* At any pole of $u$ of odd order, $A$ cannot be a unit, since then $w^2=1-AD/K$ would have a pole of odd order.

Assume $\mathcal D<18$. Then $k\in\{3,4,5\}$. A finite pole of $A$ away from $u=0$ would contribute at least nine in addition to $3k$, impossible. Let $r$ be the total pole order of $A$ above $u=0$ and $p$ its total pole order above $u=\infty$. We have $p\le1$ since $\deg s<6$. Thus $r\ge2$ is even. The contribution of $\ell$ over zero rules out $k=5$, and for $k=4$ forces $r=2$.

If $k=3$, the three points above $u=1$ in (2) are distinct and unramified, so $A$ has precisely two zero locations over $u=1$. A zero of $A$ of order $b$ over either such location contributes $2(b-1)$ zeros to $s$, counted with multiplicity. Every other zero contributes at least $2b$, including at a pole of $u$ of order $e$ where the contribution is at least $\min(3b,2e+2b)$. Hence
$$
             \deg s\ge 2(r+p-2)\qquad(k=3).
$$
If $r\ge4$ and $p=1$ this gives $\deg s\ge6$. If $r\ge4$ and $p=0$, all poles of $s$ are finite and $\mathcal D\ge 3k+3\deg s\ge21$. Therefore $r=2$ also for $k=3$.

If $p=0$, then $s$ has no pole at infinity. For $k=4$ this forces $\deg s\le1$, a case settled in §1. For $k=3$ the odd total pole order of $u$ forces a zero of $A$ at infinity, impossible since the two zeros over $u=1$ exhaust $\deg A=2$.

We are left with $r=2,p=1$. There is a single simple pole $Q$ of $A$ over infinity, and the pole order $e$ of $u$ there is odd by $w^2=1-AD/K$. If $e=1$, the contributions from $Q$, the other poles of $u$, and the pole of $A$ over zero give $\mathcal D\ge9+3(k-1)+3\ge18$. Hence $e=3$. For $k=4$ the other pole of $u$ has order one and must be a zero of $A$. In particular the total finite pole order of $s$ is at most $5-k$, since at infinity $\mathcal D$ already receives $9+3(k-3)=3k$.

## 3. The one remaining configuration

Let $P$ be the double pole of $A$ over $u=0$. Then $B$ has a double zero, while $s$ has pole order at most two. Consequently $a A v^2-d$ vanishes to order at least two. Thus $u$ has a simple zero at $P$. Since
$$
            a A v^2-d=d(J-1)(2u-J-1)/D,
$$
and $J,2u-J$ are regular at $P$, one of $J-1,2u-J-1$ vanishes there to order at least two. Interchange $j,c$ and replace $w$ by $-w$ if needed, relabeling their divisors as well. Then
$$
                      w=1-1/u+O(u)\quad\text{at } P.            \tag{3}
$$

The only finite pole of $w$ is its simple pole at $P$. The pole at $Q$ has order two, and when $k=4$ the remaining point at infinity has $w$ regular because $A$ vanishes there. Thus $\deg w=3$. Normalize
$$
             F(u,w)=u w^k+f_{k-1}(u)w^{k-1}+\cdots+f_0(u).
$$
Indeed $\deg_u F=\deg w=3$, and the leading coefficient in $w$ has just one finite zero, simple and at zero. This follows by intersecting the image in $\mathbb P^1\times\mathbb P^1$ with $w=\infty$ and counting the pole orders on its branches. The finite coefficients still have height $X^{O(1)}$.

Every root $w$ at infinity has growth $O(|u|^{2/3})$ by the orders just found. Taking the sum of the $k$ roots therefore gives $\deg f_{k-1}\le1$. At zero we have $f_{k-1}(0)=1$ by (3). We also have $f_{k-1}(1)=0$. For $k=3$ this follows from (2). For $k=4$, the zeros of $A$ over $u=1$ with $w=1,-1$ are simple and there are no others, since the third zero is at infinity. These two points are unramified over $u=1$, since ramification there would make $B$ vanish and $s$ have a pole of order at least two, exceeding the finite budget $5-k=1$. Every other point above $u=1$ has $w=0$, since a finite value other than $0,1,-1$ likewise gives a pole of $s$ of order at least two. The sum of the four roots with multiplicities is therefore zero.

It follows that $f_{k-1}=1-u$. At $u=1/2$ all roots are $1$ or $-1$ because $A$ has no pole there. Their sum is $-1$, impossible for $k=4$.

For $k=3$ the growth at infinity also gives $\deg f_1\le2$ by the second elementary symmetric function. Equation (3) gives $f_1(0)=0$, since $w^2(uw+1-u)=O(1)$ there. By (2), $f_1(1)=-1$ and $f_1(1/2)=-1/2$. Hence $f_1=-u$, so the equation becomes
$$
      (uw+1-u)(w^2-1)+M D(c_1u+c_2)=0
$$
with rational coefficients of height $X^{O(1)}$, using $f_0(1)=0$ and $f_0(1/2)=-1/2$. By (1) this gives
$$
                      (J-1)/B=-K(c_1 u+c_2).
$$
Clear denominators as $q_0(J-1)=B(q_1u+q_2)$ with integers of size $X^{O(1)}$ and $q_0\ne0$. If $q_1+2q_2\ne0$, then $D_c$ divides it since $D_c\mid J-1,D$ and $\gcd(B,D_c)=1$. Otherwise $D_j\mid 2q_0$ since $D_j\mid J,D$. Either suffices by the progression argument of §1. This completes the proof of the degree claim.

## 4. Projection

Choose nonnegative bounded integers $\lambda,\mu,\nu$ so that
$$
                    f=\lambda v^3+\mu s^3+\nu l
$$
has degree $\mathcal D$. At each pole of the three functions just avoid the one linear condition of cancellation of its highest-order term. There are boundedly many such conditions, and one may for instance try $(1,t,t^2)$ with $t$ running over more than twice that number of integers.

Project to $(f,v+b L)$ for a bounded nonnegative integer $b$ chosen so $v+bL$ generates the field over $\mathbb C(f)$. Indeed the extension has degree $\mathcal D$, and each pair of distinct embeddings over $\mathbb C(f)$ excludes at most one $b$ because $v,L$ generate the field. The image equation has degree $\mathcal D$ in the second variable and bounded total degree by clearing denominators in a generic linear combination and applying Bézout. Each image point has at most $\mathcal D$ preimages. The coordinates are integral at the points counted and bounded by $O(\max(V^3,S^3,R))$ and $O(X)$ respectively.

For the [rectangular estimate](adic.md) in Section 3 let $Y$ be an integer strictly above the bound on $f$ with $Y\asymp\max(V^3,S^3,R)$. Translate the first coordinate to $Y+f\in[Y,2Y)$ and bound the second by $H'=C X^3\ge Y$ with a sufficiently large constant $C$. Here the counted points use the original labels, so $L\ge0$. Translation leaves the vertical degree unchanged. Taking the auxiliary exponent small enough gives $O_\epsilon(X^\epsilon\max(V^3,S^3,R)^{1/\mathcal D})$ points. Since $\mathcal D\ge18$, this proves the proposition.
