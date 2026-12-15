# Counterexamples in unbounded degree

**Theorem.** For every $n=9\cdot5^j$, $j\ge0$, there are monic
degree-$n$ polynomials $f$ arbitrarily close to $z^n-1$ whose
zeros lie in the open unit disc and for which any path in
$\{|f|<1\}$ joining distinct zeros has length greater than 2.
The same lower bound holds for the one-dimensional Hausdorff measure
of any connected set joining such a pair there.

This extends the degree-nine construction in [paths.md](paths.md),
which gives the initial case and credits ani's original degree-seven
answer to Erdős problem 1041. We give a procedure multiplying the
degree by five. It inserts a small copy of the old critical points at
the origin of a new polynomial and adjusts the other critical values
to have a common, strictly negative real part.

## 1. A sufficient condition

For odd $m$ call a polynomial of the following form admissible if it
satisfies the three requirements below.
$$
 P(w)=w^m+\sum_{k=1}^{(m-1)/2}a_k w^k .
$$
1. All critical points are simple. Exactly one, $c\ne0$, has
   $\Re P(c)>0$. All others have strictly negative real part of
   their critical value.
2. For some $0<r<|c|/10$, $P(w)-P(c)$ has just two zeros counted
   with multiplicity in $|w-c|<r$, and on the circle
   $|P(w)-P(c)|>\Re P(c)$.
3. Two different $m$-th roots of unity $\xi,\eta$ have their
   radial rays, from some sufficiently large radius onward, in the
   same component of $\{\Re P>0\}$, with
   $$
   -\Re\big[c(\bar\xi+\bar\eta)\big]/|c|>\tfrac12+2/m.
   \tag{1}
   $$

These are open conditions on the coefficients. Indeed the two rays
are joined by a compact path and their tails remain in the positive
region by uniform leading-term dominance. Conjugating all coefficients
also preserves the conditions, with both directions conjugated.

The polynomial $P$ of [paths.md](paths.md) is admissible for
$m=9$. Its critical disc there has $r=10^{-3}$, the quadratic
comparison gives requirement 2, and the two shifted rays can be
joined to the unshifted rays far out where the leading term dominates.
The left side of (1) is within $0.001$ of $\sqrt3/2$.

For any admissible $P$, the argument of [paths.md](paths.md)
applies with the degree $9$ replaced by $m$. More explicitly, set
$$
 \rho=1-s^{m+1},\qquad
 f_s(\rho z)=\rho^m\left[z^m-1+
       \sum_{k=1}^{(m-1)/2}s^{m-k}
            (a_k z^k-\bar a_k z^{m-k})\right].
$$
The zeros are simple of modulus $\rho$ and differ from the
$m$-th roots of unity by $o(s)$. Under $z=sw$ the bracket is
$-1+s^m(P(w)+o(1))$ with coefficientwise convergence.
Requirement 1 gives just one simple branch over the unit disc and
hence one component of degree two. Requirement 3 identifies its pair
by the compact path and the ray segments out to radius $1/s$.
Indeed for large $x\le 1/s$ the scaled polynomial on either ray
is $x^m(1+O(1/x))$, uniformly as $s\to0$, so the bracket has
modulus less than 1. Requirement 2 gives the same slit argument,
since the slit length divided by $\rho^m s^m$ tends to $\Re P(c)$.
By the strict boundary inequality its two local preimages stay inside
$|w-c|<r$ and exhaust the double component's degree over the slit.
Thus the lower bound for length or Hausdorff measure becomes
$$
  2+s\big(-\Re[c(\bar\xi+\bar\eta)]-2r\big)+o(s)>2.
$$

## 2. Equalizing the outer critical levels

Let $m\ge3$ be odd and write
$$
 G(u)=u^5+5iu^2+gu,\qquad g=-15/4,\qquad P_0(w)=G(w^m).
$$
The critical points of $G$ are $d=iT$, where
$$
 T\in\{\alpha,\beta,\gamma,\bar\gamma\},\qquad
 \alpha,\beta=(1\pm\sqrt3)/2,\qquad \gamma=(-1+i\sqrt5)/2.
$$
Indeed $G'(iT)=5(T^2-T-1/2)(T^2+T+3/2)$, and
$G(iT)=-3i(T^2+T)$ at these points. All these values are purely
imaginary. Thus $P_0$ has $4m$ simple critical points away from
zero and a critical point of multiplicity $m-1$ at zero.

Set $\ell=(m-1)/2$. For small $x=(x_1,\dots,x_\ell)\in\mathbb C^\ell$
there is a unique small perturbation
$$
 P_x=P_0+\sum_{j=1}^{2m+\ell}b_j w^j,\qquad
 b_k=x_k\ (1\le k\le\ell),\qquad \Re b_m=0,
 \tag{2}
$$
such that all $4m$ outer critical values have the same real part
$h(x)$. The coefficients and $h$ depend real analytically on $x$.

To prove this by the implicit function theorem, there are $4m-1$
real unknown coefficients and one unknown real level. At a simple
critical point $w$ the first variation of the critical value is
just the variation of the polynomial evaluated at $w$. We prove that
the homogeneous linear system has zero kernel. Write the variation
as $\sum b_j w^j$ with low coefficients zero. Average its real
part over the $m$ solutions of $w^m=d$. This gives
$\Re(b_m d+b_{2m}d^2)=h$ at all four $d$. With $b_m=i b$
and $b_{2m}=c+i e$ for real $b,c,e$, the conjugate pair of
$T$'s forces $e=0$. The real pair forces $b=-c$, $h=-c/2$
whereas the nonreal pair gives $h=c/2$. Hence all vanish.

For $1\le k\le\ell$, the $k$-th Fourier mode of the same equations,
after division by a nonzero factor $w^k/2$, is
$$
 b_{m+k} d+b_{2m+k}d^2+
 |d|^{-2k/m}\left(\overline{b_{m-k}}\bar d+
                       \overline{b_{2m-k}}\bar d^2\right)=0.
 \tag{3}
$$
Substitute $d=iT$, absorb nonzero constants into the four unknowns,
divide by $T$ and put $p=k/m$. The equations become
$$
 a+bT+H_T(\bar T/T)(c+e\bar T)=0,\qquad
 H_T=(3/(2|T|^2))^p .
$$
At the nonreal pair $H_T=1$,
$\bar T/T=(2T-1)/3,\ \bar T^2/T=(4+T)/3$.
Hence $3a=c-4e,\ 3b=-2c-e$.
The two remaining equations for $c,e$ have rows
$(1-2T+3H_T,-4-T+3T H_T)$ at $T=\alpha,\beta$.
Writing $A=(6-3\sqrt3)^p,\ B=(6+3\sqrt3)^p$ for these $H_T$,
the determinant is
$$
 9\big[\sqrt3(1-AB)+2(B-A)\big]>0.
$$
In fact $A<1<B,\ AB>1$ and $B-A-(AB-1)=(1-A)(1+B)>0$.
This proves invertibility.

## 3. The sign of the common level

Let $S_m(x)$ denote the sum of real parts of the $m-1$ central
critical values of $P_x$, counting multiplicities. The sum over
**all** critical values is zero, even as a complex sum. Indeed for
a polynomial $F=w^n+\sum_{k\le(n-1)/2} a_k w^k$ without constant
term, at a critical point $F=F-wF'/n$ has only these low powers.
Each of their sums over the roots of $F'$ vanishes by Newton's
identities and the missing highest coefficients. Consequently
$$
 h(x)=-S_m(x)/(4m).
$$
The central sum is real analytic, for example by the residue formula
on a small fixed circle about zero enclosing the central critical points
and no others,
$$
 S_m(x)=\Re\,\frac1{2\pi i}\oint
               P_x(w)\frac{P_x''(w)}{P_x'(w)}\,dw.
 \tag{4}
$$
It is invariant under $x_k\mapsto\omega^k x_k$ for $\omega^m=1$
by rotating the variable, using uniqueness in (2). It changes sign
under $x_k\mapsto(-1)^{k+1}\bar x_k$ by applying
$P_x(w)\mapsto-\overline{P_x(-\bar w)}$, which fixes $P_0$
and preserves the normalization in (2).

Assign both $x_k$ and $\bar x_k$ weight $m-k$. There are no
linear terms by rotation, and the only possible quadratic terms
$|x_k|^2$ vanish by the sign symmetry. All terms of ordinary degree
at least four have weight $>2m$. A mixed cubic can survive rotation
only when two indices sum to the third, so its weight is at least
$3m-2\ell>2m$. The remaining cubics have three indices summing to
$m$ and weight $2m$. Thus for fixed $y$,
$$
 S_m((\tau^{m-k}y_k)_k)=
       \tau^{2m}\mathcal B_m(y)+O(\tau^{2m+1}),\qquad \tau\downarrow0.
 \tag{5}
$$
Here $\mathcal B_m$ is real-valued, consisting of monomials
$y_a y_b y_c$ and their conjugates with $a+b+c=m$. Because $m$
is odd the sign symmetry gives
$\mathcal B_m(\bar y)=-\mathcal B_m(y)$.

For $m$ divisible by 3 the cubic $\mathcal B_m$ is nonzero.
Indeed, write $m=3d$, set $x_d=i\lambda$ for real $\lambda$
and all other $x_k=0$. Then $P_x(w)=Y_\lambda(w^d)$, where
$Y_\lambda$ is (2) for $m=3,\ x_1=i\lambda$. This composition
satisfies the coefficient and level conditions, so uniqueness applies.
The central sum is $d$ times that for $Y_\lambda$, since the
additional $d-1$ critical points at zero have value zero. The
calculation in Section 5 gives
$$
 [\lambda^3]\, S_3(i\lambda)\in(2.152,2.153).
 \tag{6}
$$

## 4. Passing from $m$ to $5m$

Suppose $m\ge9$ is odd, divisible by 3, and has an admissible $P$.
We may perturb its coefficients $a=(a_k)$ slightly within the open
admissible set to arrange $\mathcal B_m(a)\ne0$, since a nonzero
real polynomial cannot vanish on an open set. Conjugating if necessary,
arrange $g\mathcal B_m(a)>0$. Put
$$
 b=|g|^{-1/m} e^{i\pi/m},\qquad y_k=b^{-k}a_k,\qquad
 x_k=\tau^{m-k}y_k.
$$
Every monomial of the cubic picks up the real factor $b^{-m}=g$.
Hence (5) gives $S_m(x)>0$ for small positive $\tau$, and all
outer levels are negative.

On the central scale we have coefficientwise convergence
$$
 \tau^{-m}P_x(\tau b z)\ \longrightarrow\ P(z).
$$
Indeed the free terms and $g w^m$ give exactly $P$, and every
dependent coefficient in (2) is $O(\tau^{m-\ell})$ multiplying
a power of degree at least $\ell+1$. This convergence identifies
all $m-1$ central critical points, each simple. Together with the
outer sign it gives requirement 1, with selected point
$c_\tau=\tau b(c+o(1))$. Requirement 2 follows by the same strict
boundary comparisons on a circle about $c_\tau$ with radius
$\tau|b|r$, using Rouché's theorem.

We check how the two rays continue to infinity. Let $u(t)$, $t>0$,
be the inverse branch $G(u(t))=t$ with $u(t)\to0$ as $t\downarrow0$.
It exists along the whole positive axis since no critical value is
positive real and $G$ is proper. It starts with $u(t)\sim t/g$
and remains in the left half-plane because $G(i\mathbb R)\subset
i\mathbb R$. Its continuous argument starting at $\pi$ therefore
ends at $\theta=4\pi/5$ or $6\pi/5$, by the leading term at infinity.
For either $\nu=\xi,\eta$ lift this path to
$$
 w_\nu(t)=\nu |u(t)|^{1/m}\exp(i\arg(u(t))/m).
$$
The lifts lie in $\{\Re P_0>0\}$, start in the directions of
$b\nu$, and end in the directions
$\nu'=\nu e^{i\theta/m}$, which are $5m$-th roots of unity.

For clarity, these lifted directions remain connected for $P_x$.
On the central scale a fixed compact path for $P$ connects
$R\xi,R\eta$ for any fixed sufficiently large $R$. Its rescaling
connects $\tau b R\xi,\tau b R\eta$ in $\{\Re P_x>0\}$.
On the rays in the directions of $b\nu$, between
$|w|=\tau |b|R$ and a small fixed radius $\delta$, $g w^m$
is positive real and dominates the remaining terms. Indeed relative
to $|w|^m$ the free terms are $O(1/R)$, the higher terms of
$G(w^m)$ are $O(\delta^m)$, and the terms with dependent
coefficients are $O_R(\tau)$ by (2). First choose $R$ large
and $\delta$ small, then $\tau$ small.
At radius $\delta$, a short circular arc connects each ray to its
lift $w_\nu(t)$ in $\{\Re P_0>0\}$ by the limiting direction at
zero. Continue the lift to a large fixed radius and use another
short arc to reach the final ray, by the limiting direction at
infinity. These compact portions persist for $P_x$, and the final
radial tails stay positive by uniform leading-term dominance.

Finally the relative angle between $c$ and either ray changes by
at most $\pi/(5m)+o(1)$, since $|\theta-\pi|=\pi/5$. The left
side of (1) drops by at most $2\pi/(5m)+o(1)$, less than
$2/m-2/(5m)$ for small $\tau$. Thus the new polynomial is
admissible. Iteration starting at 9 proves the theorem subject to (6).

## 5. A cubic coefficient in degree fifteen

Here $m=3,\ P_0(w)=G(w^3)$, and
$$
 Y_\lambda=P_0+\lambda A+\lambda^2 B+O(\lambda^3).
$$
At an outer critical point $w$, $w^3=iT$, the first and second
coefficients of the perturbed critical value are
$$
 A(w),\qquad B(w)-\frac{A'(w)^2}{2P_0''(w)} .
$$
This follows by using the first displacement $-A'(w)/P_0''(w)$.
At first order the average equations have zero right-hand side
and the $w^3,w^6$ coefficients vanish as in Section 2.

With $H=|T|^{-2/3}$, write
$$
 A(w)=iw+p w^2+q w^4+i r w^5+i s w^7.
$$
The real numbers $p,q,r,s$ solve
$$
 (-\bar T H,\ T,\ \bar T^2 H,\ -T^2)(p,q,r,s)^{\mathsf T}=-1 .
 \tag{7}
$$
Indeed this gives the vanishing first Fourier mode of the real part
of $A$ on each triple, by (3) with the extra coefficient $i$
in degree one. It suffices to take the two real rows and the real
and imaginary parts at $\gamma$. The resulting real system is
invertible by Section 2, so the displayed form of $A$ is justified
by uniqueness.

Put $L=1+4qT-7sT^2,\ M=2p-5rT,\ N=10-20T^3$.
Then $A'(w)=iL+wM$ and $P_0''(w)=9iw^4 N$.
On the triple $w^3=iT$, $A'^2/(2P_0'')$ thus has coefficients of
$w,w^2$ equal to $-M^2/(18NT)$ and $-iL^2/(18NT^2)$
respectively, apart from a constant mode. Write the nonconstant
modes of $B$ as
$$
 i p' w^2-i q' w^4-r' w^5+s' w^7 .
$$
There is no degree-one term at this order. For $p',q',r',s'$
use exactly the matrix (7) with new right-hand side
$$
 -\frac{M^2}{18NT}+ H\ \overline{\left(\frac{L^2}{18NT}\right)}.
 \tag{8}
$$
In fact the first Fourier mode for any $D_1 w+D_2 w^2$, after taking
real parts and dividing by $w/2$, is $D_1-i\bar T H\,\bar D_2$.
This gives (8) and the displayed form of the solution. The constant
modes $w^3,w^6$ of $B$ are unnecessary below.

For (4) put $Q=Y_\lambda-P_0$ and write the logarithmic derivative as
$$
 \frac{Y_\lambda''}{Y_\lambda'}=\frac{P_0''}{P_0'}
      +\left[\log(1+Q'/P_0')\right]'.
$$
The first term times $Y_\lambda$ has zero residue since
$Y_\lambda(0)=0$. Integrate the other term by parts on the small
fixed circle, where the logarithm is given by its power series for
small $\lambda$. The cubic coefficient of the integral in (4)
is the residue at 0 of
$$
 \frac{A'^3}{6P_0'^2}-\frac{A'B'}{P_0'} .
$$
Using $P_0'=3w^2(g+10i w^3+5w^{12})$, this residue is real and equals
$$
 \frac{8p^3-12q-20/g}{54g^2}+\frac{2p'}{3g}.
 \tag{9}
$$

For reproducibility, `python3 -IB lift.py` evaluates these two real
four-by-four systems by Cramer's rule with rational interval operations.
The determinant lies between $0.476$ and $0.477$. The first
solution is approximately
$(-9.05765946,-9.80497734,11.25469489,7.88569011)$,
and $p'$ is approximately $-55.23203351$.
The script checks its enclosures of $\sqrt3,\sqrt5,H$ by squaring
or cubing, carries the intervals through (7)–(9) and gives (6).
