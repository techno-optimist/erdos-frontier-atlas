# A large congruence modulus on the surface

Take the [cell notation](README.md). We prove that the number of pairs in a cell with $x\ge14/65$ is
$$
       O_\epsilon\left(H^{u+\alpha/8+x/3+\epsilon}\right).
$$
For general context see [Browning and Verzobio, Counting integer points on affine surfaces with a side condition](https://arxiv.org/abs/2408.11453). We give our argument because the large power of two and the projection to the two small intervals play particular roles.

## 1. Coordinates near a point modulo two

Fix $a$. Write $a'=a/2^{2t}$, $l=\ell/2^t$ and $H'=H/2^t$. The affine surface in $(A,B,l)$ is
$$
   dB^2l^2+a'A(2AB+1)=d(H')^2. \tag{1}
$$
It is absolutely irreducible. As a quadratic in $l$ over $\mathbb C(B)(A)$ it would split only if the quadratic $d(H')^2-a'A(2AB+1)$ in $A$ were a square up to a constant factor. Its two roots are distinct since the discriminant is nonzero as a function of $B$. The polynomial (1) is primitive over $\mathbb C[A,B]$.

Put $\tau=\log_H(2^t)$ and $c=1-b-\tau$, so $l\ll H^c$. All three weights $\alpha,b,c$ are bounded above and bounded away from zero. Indeed $b\ge 2x+u$, $b\le(1+3x+u)/3$ and $\tau\le u/2$ up to rounding. Hence $c\ge 2/3-x-5u/6\ge 1/4+x/4$ using $2u\le1-3x$. In particular $H'$ is even for $H$ sufficiently large, and all three variables on the left of (1) are odd.

Use $l$ and $z=AB+1=Hv$ as local coordinates over the two-adic integers. On multiplying (1) by $B$ we obtain
$$
 dB^3l^2 + a'(z-1)(2z-1)-d(H')^2 B=0.
$$
The derivative with respect to $B$ is odd. Partition $l$ into residue classes modulo $2^m$ for
$$
 r=\alpha/8+\eta,\qquad m=\lceil r\log_2 H\rceil,\qquad \eta>0 .
$$
In a nonempty class choose one solution as the center. Both $A$ and $B$ have expansions in the displacements of $l,z$ with two-adic integer coefficients, valid on the whole class of solutions. In fact solve for $B$ degree by degree starting with its value at the center, dividing at each step by the derivative there. The resulting series converges for even displacements, gives a root, and there is at most one odd root since the difference quotient between any two odd $B$ is odd. Use $A=(z-1)/B$.

## 2. Comparing two bounds on a determinant

Fix a sufficiently large real number $T$ independent of $H$. Use as columns the monomials $A^i B^j l^k$ such that
$$
 \alpha i+b j+c k\le T,\qquad j<2\ \text{or}\ k<2 .
$$
No nonzero linear combination of them is divisible by (1), using a lexicographic monomial order with $l$ first. Write $N$ for their count, $\Sigma$ for the sum of their weights, and put
$$
          D=\frac{2b+2c}{\alpha b c}.
$$
By counting the four boundary layers $j=0,1$ and $k=0,1$ and subtracting overlaps, we have
$$
   N=\tfrac12 D T^2+O(T),\qquad \Sigma=\tfrac13 D T^3+O(T^2).
$$
Indeed two nonnegative indices of weights $p,q$ contribute $T^2/(2pq)+O(T)$ points and total weight $T^3/(3pq)+O(T^2)$ by summing along one axis. The errors are uniform here.

For $N$ points in this class, the determinant of these evaluations has absolute value at most $O_T(H^\Sigma)$. On the other hand it is divisible by two to the power
$$
  \min\left\{\sum_{(i,j)\in I}(mi+(h-1)j):
          I\subset\mathbb Z_{\ge0}^2,\ |I|=N\right\}.
$$
Indeed expand each column in the two displacements. The evaluations of any fixed power product form a vector divisible by $2^{mi+(h-1)j}$. Two equal power products in the expansion give identical vectors. One may work modulo any fixed power of two before passing to the limit.

For fixed $\eta>0$ and all sufficiently large $H$, $h-1\ge(1-\epsilon_0)\log_2 H$ for arbitrarily small fixed $\epsilon_0>0$. Thus a nonzero determinant has magnitude at least $H^\Lambda$ with
$$
 \Lambda=\frac{2\sqrt{2r(1-\epsilon_0)}}{3}N^{3/2}+O_\eta(N)
$$
by the same two-index estimate for the $N$ lightest products. In contrast
$$
 \Sigma=\frac{2\sqrt{2/D}}{3}N^{3/2}+O(N),\qquad
 \frac1D=\frac{\alpha b c}{2(b+c)}
       \le \frac{\alpha(b+c)}8\le\frac\alpha8 .
$$
Choose $\epsilon_0$ small enough that $r(1-\epsilon_0)>\alpha/8+\eta/2$, then $T$ sufficiently large and finally $H$ sufficiently large. These choices are uniform in the cells. The determinant vanishes.

Consequently the points in a class lie on one further hypersurface of bounded degree, independent of (1) in the sense just proved. This applies also if there are fewer than $N$ points. By Bézout the common locus is covered by a bounded number of curves of bounded degree. Its projection
$$
            (v,L)=((AB+1)/H,\,2^t B l)
$$
is contained in a bounded number of curves and points of bounded degree. As usual take the algebraic closure of the image. A generic line pulls back to a polynomial of degree at most two, giving the asserted degree bound.

## 3. Counting along curves

The [three-residue lemma](three.md) handles the point images, vertical lines and all irreducible image curves of degree at most two in $L$, at cost $O_\eta(H^\eta)$. Here $n\ll H^{4/3}$, so the choices of exponent in divisor bounds can be adjusted. We include a short proof of the needed estimate for the remaining curves. It is the usual archimedean determinant argument, as in the [Bombieri–Pila survey by Bloom and Lichtman](https://arxiv.org/abs/2312.12890), keeping the two scales separate.

Let $F(v,L)$ be absolutely irreducible of bounded degree with $m_1=\deg_L F\ge3$. Then there are
$$
             O_\eta\big(V^{1/m_1}H^\eta\big)
$$
integer points in $V\le v<2V$, $0\le L\le H$. We can assume $F$ real up to scalar, since otherwise conjugation and Bézout suffice.

For a large fixed integer $k$ use the $N'=km_1$ columns
$$
 v^iL^j,\qquad 0\le i<k,\quad 0\le j<m_1 .
$$
Split the real curve into a bounded number of graphs $L=f(v)$ on intervals, with derivatives through order $N'$ of constant weak sign. Indeed split at the zeros of the leading coefficient and discriminant in $L$ and at intersections with the box boundary. Derivatives are rational functions of $(v,L)$ on the smooth graphs, by implicit differentiation. Their numerator degrees are bounded in terms of $k$ and the original degree. Each is either identically zero on the curve or has boundedly many zeros by Bézout. Handle the splitting fibers separately.

At distance at least $w$ from both endpoints we have $|f^{(q)}|\ll_{k,F^\circ} H w^{-q}$ for $1\le q<N'$, where $F^\circ$ denotes just the degree. Indeed the derivative is monotone, so on one side its magnitude is no smaller over length $w$. Bound it by the order-$q$ finite difference on that side with step $w/q$, divided by $(w/q)^q$, using the mean value theorem. Delete unit neighborhoods of the endpoints at bounded cost, then split into $O(\log H)$ intervals of length at most $w$ and distance at least $w$ from both endpoints, by dyadic distance.

On a subinterval of relative length at most $\rho$ in one such interval the determinant at $N'$ points is
$$
 \ll V^{N'(k-1)/2} H^{N'(m_1-1)/2}\rho^{N'(N'-1)/2}.
$$
To see this, divide each column by its scale $V^iH^j$. All derivatives through order $N'-1$ in the abscissa rescaled by $w$ are bounded, so iterated divided differences give the indicated Vandermonde factor. Take $\rho=V^{-1/m_1}H^{-\eta/2}$ and $k$ sufficiently large. The determinant has magnitude below one and vanishes. The resulting second polynomial is coprime to $F$ by its degree in $L$. Thus these subintervals each contribute boundedly many points, including when fewer than $N'$ points were available. Absorbing the logarithm proves the estimate.

Every projected point specifies $n$ and $j$. There are $O(H^u)$ choices for $a$, and $O(H^{\alpha/8+\eta})$ classes for each. Taking $\eta$ sufficiently small proves the claimed bound.
