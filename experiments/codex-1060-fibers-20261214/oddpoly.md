# A uniform elementary estimate for the square remainder

In the exceptional case of [the opposite-order count](reverse1060.md)
write $e=2k$ and $P_k(x)=1+x+\cdots+x^{2k}$. The following variant
of the interpolation argument allows the small part $D$ to range up
to $z^\theta$ for **every fixed $\theta<1$**, with any fixed finite
list of even exponents. Neither $x$ nor $D$ needs to be prime.

**Lemma.** For real $X\ge4$ and integers $D,k\ge1$, there are at most
$200\lceil4k\log X\rceil$ integers $x\in[X,2X]$ satisfying
$P_k(x)=D y^2$ for some integer $y$.

To prove it, put
$$
 m=\lceil4k\log X\rceil,\quad b=m-k+1,\quad N=m+1+b,
 \quad M=\tfrac12 m(m+1),\quad B=\tfrac12 b(b+1),\quad
 V=\tfrac12 N(N-1).
$$
On an interval of length $X/100$ in $[X,2X]$ take any $N$ distinct
such arguments and positive $y$. Form the integer determinant whose
columns are
$$
       1,x,\ldots,x^m,\qquad y,xy,\ldots,x^{b-1}y .
$$
Multiply the last $b$ columns by $\sqrt D$ and from each subtract
the polynomial part of
$$
     x^j\sqrt{P_k(x)}=x^{j+k}\sum_{n\ge0} c_n x^{-n},
 \qquad \sum c_n t^n=(1-t^{2k+1})^{1/2}(1-t)^{-1/2}.
$$
The degree of this part is $j+k\le m$. Also $|c_n|\le2$ since the
first factor has absolute coefficient sum two and the other has
coefficients at most one.

Expand the determinant in the resulting tails. A term using powers
$x^{-a_1},\ldots,x^{-a_b}$, $a_j\ge1$, vanishes unless the
$a_j$ are all distinct. After extracting $X^{M-\sum a_j}$, the
columns have become powers of $u=x/X\in[1,2]$. The determinant of
these powers has modulus at most
$$
           N!\,50^{-V}\,3^M\,2^{\sum a_j}.
$$
Indeed factor out the Vandermonde product, of modulus at most
$100^{-V}$, by replacing successive rows by divided differences on
the initial segments of the nodes. Each divided difference of order
$r$ is bounded by the supremum of the absolute $r$-th derivative
divided by $r!$. By Cauchy's estimate on circles of radius $1/2$
this costs $2^r$ times $3^j$ in a column of degree $j$, or $2^r$
times $2^{a_j}$ in a negative column. Multiplying these bounds in
the determinant expansion proves the claim.

In increasing order, the $b$ distinct positive indices are bounded
below by $1,\ldots,b$. Sum their excesses independently as geometric
series in $2/X$. Thus the original determinant is at most
$$
  D^{-b/2} N! b! 2^b\,50^{-V}\,3^M X^M
       (2/X)^B (1-2/X)^{-b}
 \le N! b! 4^b\,50^{-V}\,6^M X^{M-B}<1
$$
in absolute value. For the last inequality use $m\ge4$,
$3m/4\le b\le m$, $V\ge3m^2/2$, $M-B\le km$ and
$km\log X\le m^2/4$. Also $6^M<e^{1.2m^2}$ and
$$
 \log(N!b!4^b)\le(13m/4)\log(9m/4)+m\log4<2.2m^2
$$
by checking $m=4$ and dividing by $m^2$.

It follows that all rows on the interval satisfy one nontrivial
relation $A(x)+B_1(x)y=0$ with degrees at most $m,m-k$ respectively.
This holds also if there are fewer than $N$ rows. Thus each
argument is a root of $D A^2-P_k B_1^2$. This polynomial has
degree at most $2m$ and is nonzero, since $P_k$ has simple roots.
Summing over 100 intervals gives the lemma.

In particular for any fixed $C$ the number of possible $x$ in
$[z,z^C]$ summed over $1\le D<z^\theta$ is
$O_C(k z^\theta(\log z)^2)$. This is $o(z)$ for $\theta<1$ and
fixed $k$. The argument controls the count of the exceptional
square remainders. It does not change any separate parity or
valuation condition needed to reduce to those remainders.
