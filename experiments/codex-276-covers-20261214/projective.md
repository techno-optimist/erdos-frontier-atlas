# A projective-box estimate for the odd-term sieve

This extends the five-prime argument in [the level proof](energy276.md), §7.
The new inputs are an elementary polynomial multiplicity argument
and simultaneous changes of coordinates on rational directions.
They work at both split and inert primes.

**Proposed gain.** In the conclusion of §6 there, take
$$
       3/16\le a<\frac{12}{13\cdot 4.27},\qquad
       N=\lfloor X^a\rfloor ,
$$
and allow the common interval in $[1,X^{8/5}]$. For example one
can take $a=0.216$, giving $\gg H$ starts of height at most $H$
requiring $\gg H^{0.108}/(\log H)^2$ primes in any finite cover.
With the common interval in $[1,X^2]$ the proof needs no
multiplicative energy over the quadratic number field.

## 1. Intersections of two transformed multiplicative subgroups

Let $p$ be a large prime, $k\to\infty$, $k\le p^{2/3}$, and $H$
the group of $k$th roots of unity in $\overline{\mathbb F}_p$.
For any fractional linear transformation $T$ over that field with
$T\{0,\infty\}\ne\{0,\infty\}$,
$$
                  |\{x\in H:T(x)\in H\}|\ll k^{2/3}.              \tag{1}
$$
We give the argument to include arbitrary coefficients.
Write $T=A/B$ for relatively prime linear or constant polynomials,
interchanging numerator and denominator if needed so that $A$
has a finite nonzero root $x_0$. Set
$$
 I=D=\lfloor k^{2/3}/4\rfloor,\qquad J=\lfloor k^{1/3}\rfloor.
$$
Consider linear combinations $\Psi$ of
$$
              x^{i+jk} T(x)^{lk},
         \qquad 0\le i<I,\quad 0\le j,l<J.
$$
These functions are linearly independent. Otherwise use the least
$l$ with nonzero coefficients, divide by $T^{lk}$ and look at
$x_0$. A nonzero combination of the $I J\le k$ monomials
$x^{i+jk}$ would vanish to order at least $k$ there. This is
impossible since their exponents are distinct and less than $p$,
by the Vandermonde determinant from powers of $x\partial_x$.

Put $P=xAB$. For every term $F=x^{i+jk} T^{lk}$, the function
$P^d F^{(d)}/F$ is a polynomial of degree at most $2d$.
Indeed $PF'/F$ has degree at most two, and the induction step on
the polynomial $C_d$ is $P C_d'+(PF'/F-dP')C_d$.
At the points in (1), $F=x^i$, so $P^d\Psi^{(d)}$ there is given
by a polynomial of degree at most $I-1+2d$. Making all these
polynomials identically zero for $0\le d<D$ takes at most
$D I+D(D-1)< I J^2$ linear conditions. There is therefore a
nonzero $\Psi$ vanishing at the points to multiplicity at least
$D$, since $P$ is nonzero there and $D<p$. Multiplication by
$B^{(J-1)k}$ gives a nonzero polynomial of degree $O(k^{4/3})$,
proving (1).

## 2. Rational directions in a box

Let $U\ge V\ge1$ be real, $L=p^{1/12}$, and $f$ any invertible
fractional linear map over $\overline{\mathbb F}_p$.
Suppose $S$ consists of distinct points of $\mathbb P^1(\mathbb F_p)$
having integer representatives $(x,y)$ with
$|x|\le U$, $|y|\le V$ and satisfying $f(x/y)\in H$.
We claim
$$
            |S|\ll p^{o(1)}
             \left(\frac{UV}{L}+(UVL)^{1/2} k^{1/3}\right).       \tag{2}
$$
The bound is uniform in $U,V,f$. Write $\alpha,\beta$ for the distinct
preimages of $0,\infty$ under $f$. For fractional linear maps $M,M'$
over $\mathbb F_p$, (1) implies
$$
                |M S\cap M' S|\ll k^{2/3}
$$
unless $M\{\alpha,\beta\}=M'\{\alpha,\beta\}$. Indeed conjugate
$(M')^{-1}M$ by $f$.

Put $Q=U/V$. If $Q\ge L$, use translations by integers between
1 and $L$. Only equal translations can be exceptional, since
a nontrivial translation has order $p>2$ and just one fixed
point. Their images lie in a common box of $O(UV)$ integer pairs.
By Cauchy–Schwarz
$$
          (L|S|)^2\ll UV\left(L|S|+L^2 k^{2/3}\right),
$$
which is sufficient.

Otherwise consider the maps
$$
             M(z)=\frac{az+b}{z+d}
                 =a+\frac{B}{z+d},\qquad B=b-ad,
$$
with integers $1\le a\le L/Q$, $1\le b\le 10L$ and
$1\le d\le 10Q$. Remove $B=0$, and remove any $d$ with
$-d=\alpha$ or $\beta$ in the field. There remain $\asymp L^2$
distinct invertible maps. Their images of $S$ have representatives
bounded by $11LV,11U$ respectively, giving $O(UVL)$ integer pairs.

There are at most $L^2 p^{o(1)}$ ordered exceptional pairs of
maps. To prove this bound, first require equality of the two
images in order. Unordered equality costs at most twice the
resulting pair count, by grouping ordered images with their
reversals and applying $(s+t)^2\le2(s^2+t^2)$.

If $\alpha,\beta$ are both finite, the polynomial
$$
 (a-a')(z+d)(z+d')+B(z+d')-B'(z+d)
$$
vanishes at both. When $a=a'$ it is identically zero, forcing
equal maps. Otherwise evaluate at $z=-d$ to obtain
$$
                B(d'-d)=(a-a')(\alpha+d)(\beta+d)\ne0
                     \quad\text{in }\overline{\mathbb F}_p .
$$
For fixed $a,a',d$ the left side is an integer of absolute value
$O(L^2)=o(p)$. It is thus uniquely determined if a solution exists,
and has only $p^{o(1)}$ factorizations by the divisor bound.
These fix $B,d'$ and then $B'$ by equality at $\alpha$.
There are $O((L/Q)^2 Q)=O(L^2)$ triples $a,a',d$ to try.

If $\beta=\infty$, say, we have $a=a'$ and
$$
                B(d'-d)=(B'-B)(\alpha+d).
$$
Here $B=B'$ forces equal maps. Otherwise fix $a,d,B'-B$,
again $O((L/Q) Q L)=O(L^2)$ choices, and use the same divisor
bound. This proves the exceptional pair estimate.

A second Cauchy–Schwarz count of image multiplicities gives
$$
        (L^2 |S|)^2\ll UVL
            \left(L^2 p^{o(1)} |S| + L^4 k^{2/3}\right),
$$
proving (2). In particular if $UV\le p^{0.581}$,
$k\ge p^{0.499}$, then $|S|\ll k p^{-0.0002}$ for large $p$.
Indeed $0.581-1/12<0.498$ and
$(0.581+1/12)/2-(2/3)0.499=-0.0005$.
The same conclusion for $k>p^{2/3}$ follows simply by the box size.

## 3. Application to the level proof

Use $2a\cdot4.27<\theta<24/13$ and set
$W=N\lfloor X^{8/5}/N\rfloor$,
$D=X^\theta$, $T=dX^{-1+\tau}$ with $\tau$ sufficiently small
and positive. Use the notation and exceptional set of §7 of the
level proof. The case $r(b)>W$ gives a saving exactly as there
since $3\theta-4<20/13<8/5$. For $r(b)\le W$ and
$b\le X^{7/4}$ use the same argument with a divisor between
$X^a$ and $Z$, since $7/4+a<2$.

First handle $\theta\le 1.845$ and take $\tau\le 10^{-5}$,
decreasing it further if necessary. Suppose
$r(b)\le W$ and $b>X^{7/4}$. There are at most four primes of
$b$ larger than $X^{\theta/5}$. Their product is at most
$X^{8a+o(1)}\le X^{1.74}$ since every prime divides the
sieve product through $Z$ and $8a<1.74$.
The remaining prime factors have product at least $X^{0.01}$.
If all of these are below $X^{0.005}$, choose a divisor
$X^{0.005}\le q\le X^{0.01}$ by multiplying until first crossing
the lower threshold. The small-rank argument of §7 there then
saves a power since $\theta+0.005<2$.

Otherwise choose a single prime
$$
                  X^{0.005}\le p\le X^{\theta/5},
                         \qquad b'=b/p .
$$
Work on an interval of length at most $r(b)$ as in §7, and fix
the content $h$ and the local choices of forms. Group indices
also by their residue modulo $r(b')$. The primitive divided vectors
for one residue lie in a common lattice $\Lambda'$ of determinant
$b'$ since the fixed reduction of $w/\bar w$ at each prime of $b'$
specifies a line by §4 there. More explicitly, the prescribed line
at one index stays the same under a difference of $r(b')$ in
the index since $\phi^{2520r(b')}$ is a unit scalar at each such
prime. The vectors have lengths at most $T/h$.

Let $l$ be the length of a shortest vector of $\Lambda'$.
Complete it to an integral lattice basis, adjusting the second
vector by multiples of the first to have parallel component at
most $l/2$ in modulus and perpendicular component $b'/l$.
Then $l^2\ll b'$. If all selected vectors are parallel there is
only one direction. Otherwise their coordinates in this basis
obey bounds $U,V$ with
$$
             U,V\ge1,\qquad UV\ll(T/h)^2/b'
                   = b p X^{-2+2\tau}
                   \le p^{6-10/\theta+10\tau/\theta}.
$$
Indeed take the bounds $O((T/h)/l)$ and $O((T/h)l/b')$ and
permute if necessary so $U\ge V$. The last exponent is less
than $0.581$ for $\theta\le1.845$.
Consequently different rational directions remain different
modulo $p$ since any nonzero determinant has magnitude
$\le2UV<p$ for large $p$.

In these basis coordinates the ratio $w/\bar w$ modulo $p$ is a
fractional linear map. Use one root of the polynomial of $\phi$
in $\overline{\mathbb F}_p$ and the other for its conjugate.
The determinant is nonzero because $p\nmid5b'$. By the fixed
sign at $p$ in §4 of the level proof, after multiplying the map
by that sign the values lie in the subgroup generated by
$\bar\phi/\phi$, of order $k=r(p)$. This works also when the
polynomial splits modulo $p$, since the two components are
inverses. Here $k\ge p^{1/2-\tau}$ by the exceptional prime test.
Estimate (2) therefore bounds the number of directions by
$O(k p^{-0.0002})$, including in the parallel case.

Each direction occurs at most 2520 times per interval, since
repetition forces $r(b)\mid2520(j-j')$. There are at most
$r(b')$ residue groups, and
$$
              \frac{k r(b')}{r(b)}
                 =\gcd(k,r(b'))\le X^{o(1)}
$$
by the pairwise rank exceptions. Thus after summing over
$O(W/r(b))$ intervals the proportion of indices is
$O(X^{o(1)}p^{-0.0002})$, a power saving.

For any $1.845<\theta<24/13$, the same proof works upon adjusting
the decimals in the final estimate of §2. Indeed
$6-10/\theta<7/12$, so choose a fixed $\mu$ strictly between these
values and take $\tau$ small enough to have
$$
 6-10/\theta+10\tau/\theta<\mu,\qquad
 \mu-1/12<1/2-\tau,\qquad
 (\mu+1/12)/2<(2/3)(1/2-\tau).
$$
Using $UV\le p^\mu$ and $k\ge p^{1/2-\tau}$ gives a power saving
in (2) for this choice too.

All summation, sieving and deletion steps are unchanged from §7
of the level proof, since $21a/5<1$. For $a=0.216$ the choice
$\theta=1.845$ works since $8.54a=1.84464$.
With $W=N\lfloor X^2/N\rfloor$ instead, the case $r(b)>W$
never arises for large $X$, eliminating the multiplicative energy
argument.
