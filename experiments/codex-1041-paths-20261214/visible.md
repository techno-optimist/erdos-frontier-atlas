# A finite degree-seven example with path length above 2.00005

We give an explicit monic polynomial with seven simple zeros in the open unit disc. There is one pair of zeros that can be joined inside its open unit lemniscate, and every such path has length greater than $2.00005$. The same bound holds for one-dimensional Hausdorff measure of connected sets joining two zeros inside the lemniscate.

The underlying construction and the negative answer to [Erdős problem 1041](https://www.erdosproblems.com/1041) in degree seven are due to [ani](https://www.erdosproblems.com/forum/thread/1041#post-8861). See also [Will Cook's account](https://github.com/wcook04/plectis-erdos/blob/main/paper/1041/erdos-1041-lemniscate-newton-flow.tex) and the [degree-nine argument](paths.md). Here the lower coefficients are adjusted numerically to keep five critical values just outside the unit disc at a finite scale. The slit has a visibly curved preimage on that scale. The proof below uses rational inequalities only. Run `python3 -IB visible.py` with Python 3.9 or later to check them.

## Polynomial

Take $s=3/1000$, $\rho=1-10^{-25}$ and
$$
(x_1,x_2,x_3)=10^{-8}(13019240,-11562774,-20469680),\qquad
(h_1,h_2,h_3)=10^{-8}(-65233648,217090269,-198897689).
$$
Define
$$
Q(T)=-iT^7+\sum_{k=1}^3\left((x_k-i h_k)T^k
             +s^{7-2k}(-h_k+i x_k)T^{7-k}\right),
\qquad
F(i s T)=-1+s^7 Q(T),\qquad f(\rho z)=\rho^7 F(z).
$$
Then $F$ and $f$ are monic. The high and low coefficients of $F$ are negative conjugates, so its roots are invariant under $z\mapsto1/\bar z$. On $|z|\le1.01$ the perturbation $F(z)-(z^7-1)$ has modulus below $10^{-9}$ by the triangle inequality. Rouché around each seventh root of unity at both radii $10^{-8}$ and $2\cdot10^{-8}$ gives exactly one zero in each disc. For the comparison, the linear term of $z^7-1$ has modulus seven times the radius and exceeds the perturbation plus the sum of absolute higher terms. The reciprocal conjugate of the root in the smaller disc is in the larger disc, so each root has modulus one. Thus the roots of $f$ have modulus $\rho$.

## Critical points

The centers in this table are complex integers divided by $10^8$.

~~~
-110491617 -   767457 i
 -17220666 +102314144 i
 -14591099 - 98339154 i
  70351689 + 15915213 i
  50255001 - 16195551 i
  21696692 -  2927196 i
~~~

With $r=10^{-6}$ and $Q(a+t)=\sum e_j t^j$ at any center $a$, direct substitution gives
$$
 |e_1|+\sum_{j=3}^7 j|e_j|r^{j-1}<2|e_2|r.
$$
The discs are disjoint. Thus each contains one simple critical point of $Q$. Enclosing its value by $e_0$ with radius $\sum_{j=1}^7|e_j|r^j$ gives real parts below $-9\cdot10^{-6}$ for the first five. At the last point $c$ we get
$$
 .020610<\Re Q(c)<.020612,\qquad
 .05888<\Im Q(c)<.05889.
$$
The script uses the maximum and sum of the two absolute coordinates as lower and upper bounds on modulus. Since $\rho^{-7}<1+10^{-24}<1+9\cdot10^{-6}s^7$, the only critical point of $f$ in $\Omega=\{|f|<1\}$ is $i\rho s c$. Its value $v=\rho^7(-1+s^7Q(c))$ is strictly inside the unit circle by the bounds just given.

## Two real polynomial tests

We use the following exact sign test throughout. For a polynomial $\sum_{j=0}^n a_j t^j$ on $[0,R]$ the Bernstein coefficients after rescaling to $[0,1]$ are
$$
 b_k=\sum_{j\le k}\binom{k}{j}a_j R^j/\binom{n}{j}.
$$
If all are positive then so is the polynomial, by the nonnegative basis $\binom{n}{k}x^k(1-x)^{n-k}$ summing to one. For a list of polynomials it suffices on each piece to have one polynomial pass this test. Otherwise bisect and repeat, using de Casteljau averaging on the coefficients. The script clears denominators, multiplying by a positive power of two common to each half during subdivision.

**Joined pair.** In the $T$ plane take $a=.217-.029i$ and directions
$$
 d_1=.433884+.900969i,\qquad d_2=-.781831-.623490i.
$$
The sign test gives
$$
 2\Re Q(a+td_j)-s^7|Q(a+td_j)|^2>0,\qquad 0\le t\le1/s
$$
in eight and seven pieces respectively. Consequently the two segments map into $\Omega$ under $T\mapsto i\rho s T$. Each $i d_j$ is within $10^{-5}$ of a seventh root of unity, by the same linear Rouché comparison for $z^7-1$ centered now at $i d_j$ with its constant term also on the error side. The two seventh roots are distinct. Each endpoint before contraction, $i d_j+i s a$, is within $.01$ of the corresponding seventh root. Throughout that $.01$-disc,
$$
 |F|\le(1+.01)^7-1+10^{-9}<1,
$$
so the contracted endpoint can be joined to the respective zero $\rho z_j$ of $f$. Here $|z_j|=1$ and $|z_j-i d_j|<.000011$.

**Slit enclosure.** Cut the value disc along $\{\lambda v:1\le\lambda<1/|v|\}$. Its preimages are given by
$$
 Q(T)=(1-\lambda)/s^7+\lambda Q(c).
$$
From the bounds on $Q(c)$ and $\rho^{-7}$,
$$
 \lambda-1\le\frac{10^{-24}+.020612s^7}{1-.020612s^7}<.020614s^7.
$$
Hence all right sides lie in
$$
 [-.00001,.02062]+i[.05887,.0589].
$$
Let $W=[.105,.36]+i[-.2,.06]$. On each edge $T=A+t(B-A)$ of $W$ test the four polynomials saying that $Q(T)$ lies to the left, right, below or above this last value box. At every point at least one inequality holds strictly. The four edges in the order left, top, right, bottom use respectively two, six, one and three pieces. Thus no slit preimage crosses $\partial W$.

## Length

As in the degree-nine argument, the covering over the value disc punctured at $v$ is generated by a single transposition, since the sole critical point over the disc is simple. Filling in that fibre leaves one degree-two component and five single ones. The pair identified by the segments must be the roots in the double component. The two inverse branches of the slit in this component start together at $c$ in the $T$ coordinate and remain in $W$ by the edge test. Off the slit this component splits into two sheets, so any path joining the roots meets $i\rho s W$.

For every $T\in W$,
$$
 \sum_{j=1}^2 |\rho z_j-i\rho s T|
 \ge\rho\left(2-s\Re\left[T(\bar d_1+\bar d_2)\right]-.00002s\right)
 >2.00005.
$$
Indeed $|z_j|=1$, $|T|<1/2$, and the maximum of the displayed real part is attained at $.105+.06i$. This proves the path bound.

For a connected set $E\subset\Omega$ of finite one-dimensional Hausdorff measure there are paths in $\Omega$ between its two roots of length at most $\mathcal H^1(E)+\varepsilon$ for every $\varepsilon>0$. Indeed partition $E$ by dyadic intervals $[2^k,2^{k+1})$ for distance to the complement of $\Omega$. These Borel cuts give additive Hausdorff outer measure even for arbitrary $E$. Cover each piece by sets of diameter below $2^{k-2}$ with sum of diameters at most its measure plus a chosen error, with total error below $\varepsilon/2$. Drop sets not meeting the piece, take convex hulls and thicken slightly to get convex open covers inside $\Omega$, increasing the total diameters by less than $\varepsilon/2$. Connectedness gives a finite chain of distinct overlapping sets between the roots, since otherwise the two classes of reachable and unreachable sets would separate $E$. Joining consecutive intersection points by segments inside the chain gives the stated bound. The uniform strict numerical margin above therefore also proves the Hausdorff measure claim.
