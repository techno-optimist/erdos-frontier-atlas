# An averaged level of distribution for the odd terms

This argument upgrades the [basic sieve](escape.md) from level $X^{1-\epsilon}$
to $X^{(4+a)/3-\epsilon}$ for $N=\lfloor X^a\rfloor$ on averaging over term indices. It is enough
for $N=\lfloor X^{0.162}\rfloor$ using the sifting exponent 4.27.
The level uses primitive pairs and a multiplicative energy estimate in
$\mathbb Q(\sqrt5)$. The pairs of parameters are the sieve
variables.

Fix a modulus $M$ divisible by 10 and fixed residue classes $(u,v)$
modulo $M$, not both zero modulo any prime dividing $M$. Here
$(u,v)$ denotes the parameter pair called $(P,Q)$ in the basic sieve. Use all
**coprime** integer pairs in $(X/2,X]^2$ in these classes. Write
$$
 m_j=2+2520j,\quad n_j=2m_j+1,\qquad
 B_j=(F_{m_j}u+F_{m_j+1}v)(L_{m_j}u+L_{m_j+1}v)
$$
for Fibonacci and Lucas numbers $F,L$. For squarefree $d$ coprime to
$M$, let $A_j(d)$ count these pairs with $d\mid B_j$, and put
$$
 \mathcal X=\frac{X^2}{4M^2}\prod_{p\nmid M}(1-p^{-2}),\qquad
 g(d)=\prod_{p\mid d}\frac2{p+1}.
$$
**Claim.** For $N=\lfloor X^a\rfloor$, $0<a<1/5$, $D=X^{(4+a)/3-\epsilon}$,
any fixed $C\ge1$, $A>0$, $0<\epsilon<1/10$, we have
$$
  \sum_{j=1}^N \sum_{\substack{d\le D\\(d,M)=1}}
        \mu^2(d) C^{\omega(d)} |A_j(d)-\mathcal X g(d)|
                 \ll_{M,a,C,A,\epsilon} X^2 N (\log X)^{-A}.      \tag{1}
$$
All sums over moduli below are squarefree and prime to $M$.

## 1. Rank exceptions

For each prime $p\nmid M$ let $r(p)$ be its Fibonacci rank, and
$r(d)=\operatorname{lcm}_{p\mid d}r(p)$. We have $r(p)\mid p\pm1$.
Indeed with $\phi=(1+\sqrt5)/2$ and its conjugate $\bar\phi$, the
rank is the order of $\phi/\bar\phi$ in
$\mathbb Z[\phi]/p\mathbb Z[\phi]$, by Binet's formula. Frobenius
fixes or exchanges the two roots modulo $p$.

Among $d\le D$, except for moduli of total weight
$\sum C_1^{\omega(d)}/d\ll_A(\log X)^{-A}$ for any fixed $C_1\ge1$, $A>0$,
every divisor $b\mid d$ with $b\ge X^{9/10}$ has
$r(b)\ge X^{1/4}$. Here and below the discarded set may depend
on $A,C_1$. To see this, use
$\sum_{d\le D} t^{\omega(d)}/d\ll_t(\log X)^t$ for fixed $t\ge1$
by Mertens. Discard $d$ with more than $K\log\log X$ prime factors,
using $t=2 C_1$ and large fixed $K$. Put $Y=(\log X)^H$ with $H$
large. Discard $d$ having either

* a prime factor $p>Y$ with $r(p)<p^{1/3}$, or
* two distinct prime factors $p,q$ with $\gcd(r(p),r(q))>Y$.

In the first case, such primes in $[R,2R]$ divide
$\prod_{i\le(2R)^{1/3}} F_i$, so number $O(R^{2/3})$. Their total
reciprocal sum above $Y$ is $O(Y^{-1/3})$. In the second case the
sum of $1/(pq)$ over the bad prime pairs is at most
$$
 \sum_{Y<h\le D+1}\left(\sum_{p\le D,\ p\equiv\pm1\bmod h}1/p\right)^2
                     \ll (\log X)^2/Y.
$$
Summing the remaining factors of $d$ by Mertens gives the required
weight loss. For the other moduli take the lcm of the ranks of prime
factors of $b$ above $Y$. It is bounded below by their product divided by all pairwise
gcds, hence by $b^{1/3}X^{-o(1)}$ as asserted.

## 2. Primitive lattice counts

At every $p\mid d$ select one of the two linear forms in $B_j$.
These choices $\sigma$ give lattices $\Lambda_{j,d,\sigma}$ of
index $d$, by requiring the selected forms to vanish at their
respective primes. The two forms have determinant $\pm2$, so the
counts on coprime pairs are disjoint. Let $\lambda$ be the length of
a shortest nonzero vector of the lattice. The standard estimate
$\lambda^2\ll d$ follows by colliding two integer points of a
$\lceil\sqrt d\rceil$-sided square modulo the lattice.
For one such lattice the count is
$$
       \mathcal X\prod_{p\mid d}\frac1{p+1}
         +O_M\big(2^{\omega(d)}X\log X/\lambda\big).             \tag{2}
$$
Indeed, for $b\mid d$ the sublattice with both coordinates divisible
by $b$ has determinant $bd$, and minimum at least $\lambda$. Impose
also divisibility of both by $t$ prime to $Md$, then impose the
fixed classes modulo $M$. This is a translate of $tM$ times that
sublattice since $tbd$ is prime to $M$. Its count is $X^2/(4t^2M^2 b d)+O(1+X/(t\lambda))$.
For the elementary planar estimate use lines parallel to a shortest
vector of length $l$. Their spacing is determinant divided by $l$,
at least a constant times $l$ by the shortest-vector bound. Round the
count on each line with error at most one, and compare the sum of
chord lengths to its integral using total variation $O(X)$.

Apply Möbius inversion in $b$ and $t$. Only $t\le 3X/\lambda$ can
occur. Extending the main term over all $t$ costs $O_M(X/\lambda)$
per $b$, since $\lambda^2\ll d$. Multiplying the local factors gives
(2). Independently, the primitive count is always $O(X^2/d)$ per
lattice. Distinct positive primitive vectors have different slopes
in $[1/2,2]$ separated by at least $d/(4X^2)$ by their determinant,
and $d<X^2$.

## 3. A multiplicative energy estimate

Put $K=\mathbb Q(\sqrt5)$, $R=\mathbb Z[\phi]$. For a set $S$ of
distinct nonzero elements $\xi=w/\bar w$, $w=u+v\phi\in R$,
$|u|,|v|\le X^2$, the number of solutions
$$
                \xi_1\xi_2=\xi_3\xi_4,\qquad \xi_i\in S
$$
is at most $|S|^2 X^{o(1)}$. The bound is uniform in $S$.

The ring $R$ is norm Euclidean, since rounding the two coefficients
of a quotient gives remainder ratio $x+y\phi$ with $|x|,|y|\le1/2$,
and $|x^2+xy-y^2|\le3/4$. Use valuations at its prime elements up to
associates. For each $\xi$, the product
$\prod_\pi(1+|v_\pi(\xi)|)$ is $X^{o(1)}$. In fact
$\prod_\pi |\mathrm{Norm}(\pi)|^{|v_\pi(\xi)|}\le
|\mathrm{Norm}(w)|^2\ll X^8$.
For any fixed $\eta>0$, $1+k\le|\mathrm{Norm}(\pi)|^{\eta k}$
for all $k\ge0$ outside finitely many primes. There are only
finitely many principal ideals of bounded index. The remaining
finitely many factors cost $O_\eta((1+\log X)^{O_\eta(1)})$.
For each valuation vector there are $O(\log X)$ possible $\xi$
since they differ by units and both real absolute values are
between $X^{-O(1)}$ and $X^{O(1)}$. Indeed the logs of the absolute
values of units form a discrete subgroup, since bounded logs bound
both embeddings and hence the integer coefficients.

For a solution take the signed valuation vectors of
$\xi_1,\xi_2,\xi_3^{-1},\xi_4^{-1}$. They sum to zero. At each
prime distribute the positive amounts to the negative ones, as
integer flows on the six edges of a complete graph on four vertices.
At each vertex the incident amounts at a given prime have one sign
relative to that vertex, with zeros allowed. Count the edge labelings
with these vertex conditions, each edge label being a signed vector
of flows, in a fixed orientation. At a vertex the number of possible
triples of incident labels is at most
$$
       |S|\max_{\xi\in S}\prod_\pi (1+|v_\pi(\xi)|)^2
               \le |S|X^{o(1)},
$$
by the number of splits into three parts. The total number of
labelings is at most the product of the square roots of the four
bounds. This is repeated Cauchy–Schwarz applied to the sum of the
product of four vertex indicators. Each edge variable appears in
just two factors, so summing it replaces those factors by their
respective square norms in that variable, with square roots.
Each labeling permits only $O((\log X)^4)$ choices of the four
elements. This proves the estimate.

## 4. Short lattice vectors and fibers of reduction

Fix a nonexceptional $d$ of Section 1 and fixed local choices
$\sigma$ at its primes, independent of $j$. Set
$$
                 T=d X^{-1+\epsilon/2}.
$$
Set $\eta=\tfrac12\min(a,\epsilon)$. We claim that
only $N X^{-\eta+o(1)}$ indices $j$ have
$\lambda\le T$. Choose a shortest vector $(u_j,v_j)$ for each such
index. Its content $h=\gcd(u_j,v_j)$ divides $d$, since one can
divide out any prime factor outside $d$ or any repeated prime factor
and stay in the lattice. Group by $h$, with $X^{o(1)}$ groups.
Within a group put $b=d/h\ge d/T\ge X^{9/10}$, and let
$w_j=(u_j+v_j\phi)/h$.

At every prime $p\mid b$, the coefficient of $\phi$ in
$\phi^{m_j}w_j$ vanishes for a Fibonacci choice. For a Lucas choice
its trace vanishes. This follows by expanding $\phi^m$. Thus the
element is a scalar or a scalar times $\sqrt5$, respectively, in
$R/pR$. It is nonzero since the divided vector is primitive,
and is therefore a unit in either case. Consequently
$$
             \xi_j=w_j/\bar w_j\equiv
                \pm(\bar\phi/\phi)^{m_j}\pmod p
$$
with fixed sign at each prime. These $\xi_j$ are all distinct
within a group. Equality would force $r(b)\mid 2520(j-j')$,
impossible for different indices by Section 1.

If $j_1+j_2=j_3+j_4$ in this group, the products
$\xi_{j_1}\xi_{j_2}$ and $\xi_{j_3}\xi_{j_4}$ agree modulo $b$.
Every such product has the form $w/\bar w$, with
$w=w_{j_1}w_{j_2}$ having coefficients $O((T/h)^2)$. Its reduction
is defined since $\bar w$ is a unit modulo $b$. For each product
divide the coefficients of $w$ by their common divisor, choosing the
sign of the resulting primitive vector consistently. This divisor is
prime to $b$. Two primitive vectors represent the same product
exactly when they are parallel, by cross multiplication. Two products
with the same reduction modulo $b$ have representing vectors with
determinant divisible by $b$. In fact for $w=x+y\phi$, $w'=x'+y'\phi$,
the difference $w\bar w'-w'\bar w$ is $\pm\sqrt5$ times that determinant,
and $5\nmid b$.

Angles of distinct primitive directions representing products in
one fiber are therefore spaced modulo $\pi$ by at least a constant
times $b/(T/h)^4$. Thus each fiber contains at most
$$
              O(1+(T/h)^4/b)\ll1+T^4/d\le 1+X^{a-\epsilon}
$$
distinct products. In the smaller range $d\le X^{4/3-\epsilon}$,
each fiber is even a singleton for large $X$.

For a group of size $s$, counting equal index sums gives at least
$s^4/(2N)$ ordered quadruples by Cauchy–Schwarz. For each reduction
fiber square the sum of the multiplicities of its distinct products.
By Cauchy–Schwarz this costs at most the fiber size times the sum of
their squared multiplicities. Hence Section 3 bounds the quadruple
count by $(1+X^{a-\epsilon})s^2X^{o(1)}$, proving the claim.

## 5. Summation

For exceptional moduli use the uniform primitive bound of Section 2
and the exceptional weight estimate with $C_1=2C$. For each other
modulus and choice $\sigma$, use the same uniform bound on the
$N X^{-\eta+o(1)}$ exceptional indices of Section 4. For all remaining
indices the error in (2) is at most
$O_M(2^{\omega(d)}X^{2-\epsilon/2}\log X/d)$.
Summing over all $2^{\omega(d)}$ choices and using Mertens gives
(1).

The count $A_j(1)$ is $\mathcal X+O_M(X\log X)$ by (2), so using
the exact count as main normalization in (1) is also valid by the
same Mertens bound.

Use the [sieving limit in Ford, pp. 37–38](https://ford126.web.illinois.edu/sieve2023.pdf#page=37).
For the lower sieve $1-g(p)=(p-1)/(p+1)$ outside the fixed modulus.
This satisfies the dimension-two sieve condition and gives a
product of order $(\log z)^{-2}$. Use (1) with any fixed remainder
weight, for example $C=4$ in the [Diamond–Halberstam–Richert sieve](https://arxiv.org/pdf/1812.11280#page=5),
and $z=N^2(\log N)^3$. For $a=0.162$ one can take
$\epsilon=0.001$, since $2a\cdot4.27=1.38348<(4+a)/3-\epsilon$.
This gives a lower bound of order $\mathcal X N/(\log N)^2$ summed over
the indices. The unconditioned box still supplies an upper bound
for the second moment, and deleting large primes as in the basic
proof is unchanged.

In [the basic theorem](escape.md) this extends the allowed exponent
to $0<\delta<4/(6\cdot 4.27-1)$. Use $a=\delta$ in (1), reducing
$\epsilon$ if necessary. Count primitive parameters for the first
moment and normalize by the size of the full unrestricted parameter
box in the progression, counting all other parameters as failures.
The first moment estimate still holds since the mass $\mathcal X$
is a fixed positive proportion asymptotically. For the second moment
ignore primitivity and keep the elementary upper sieve through
$Z^{1/4}$. Indeed $(Z^{1/4})^{21/2}=X^{21\delta/4+o(1)}$ is below
$X^{1-\epsilon}$ for small enough $\epsilon$. All conclusions,
including rank exceeding $5040N$ for every prime factor of every
surviving term, follow as before.

Using only the elementary lower sieve in the appendix of the basic
theorem gives $0<\delta<2/31$ here. Its largest modulus is
$X^{21\delta+o(1)}<D$ for small enough $\epsilon$, and the extra
factor $O(\log\log X)$ in the remainder is harmless in (1).
In its independent model the local probability $2/(p+1)$ stays
below $2/p$, so the same block estimates hold.

## 6. A later interval reaches the power $3/32$ in the height

Allow the consecutive indices $1\le j\le N$ of the progression to
start at another place. We can then average over many **disjoint**
intervals, since the cost of avoiding shared factors depends only on
differences of indices.

**Proposed conclusion.** For all sufficiently large $X$, put
$N=\lfloor X^{3/16}\rfloor$. There is one interval of $N$ consecutive
integers in $[1,X^{4/5}]$ for which at least $c X^2$ distinct starts
as in [the basic theorem](escape.md) have at least
$cN/(\log N)^2$ pairwise coprime terms $x_{5+5040j}$ with $j$ in
that interval. All terms of each sequence are composite. In the
selected terms every prime factor exceeds $N^2(\log N)^3$ and
has rank exceeding $5040N$. In particular, at height at most $H$
there are $\gg H$ such examples for which any finite cover requires
$\gg H^{3/32}/(\log H)^2$ distinct primes.

Here are the changes to the proof. Set
$$
     W=N\lfloor X^{4/5}/N\rfloor,\qquad
               D=X^{8/5-\epsilon},\qquad 0<\epsilon<1/10.
$$
We claim (1) with the average extended to $1\le j\le W$, replacing
$N$ by $W$ also on the right. In Section 1 strengthen the rank
guarantee to $r(b)\ge b^{1/2-\epsilon/2}$ for all $b\mid d$ with
$b\ge X^{9/10}$. Indeed use the exceptional prime test
$r(p)<p^{1/2-\epsilon/4}$ instead. The reciprocal sum above $Y$
is now $O_\epsilon(Y^{-\epsilon/2})$ by the same product argument,
and one takes $H$ in the definition of $Y$ larger in terms of
$\epsilon$. The pairwise gcd and small prime losses are still
$X^{o(1)}$, absorbed by $b^{\epsilon/4}$.

In Section 4 put $T=d X^{-1+\epsilon/4}$. For each content $h$
with $b=d/h$ as there, split $[1,W]$ into intervals of lengths at
most
$$
              R=\min(W,\lfloor r(b)/2520\rfloor)
                              \gg b^{1/2-\epsilon/2}.
$$
There are $O(W/R)$ such intervals. On one interval all the
$\xi_j$ in the group are distinct. The count $s$ of short vectors
selected there for this group now satisfies
$$
     s^4/(2R)\le s^2 X^{o(1)}\big(1+T^4/(dh^3)\big)
$$
by exactly the fiber calculation of Section 4. Here
$$
 \frac{T^4}{dh^3 R}
 \ll \frac{d^{5/2+\epsilon/2}}{h^{5/2+\epsilon/2}X^{4-\epsilon}}
 \le X^{-7\epsilon/10-\epsilon^2/2}.
$$
Since $b\ge X^{9/10}$ also $1/R\ll X^{-2/5}$. Thus $s/R$ has a
power saving. Summing over the intervals and $X^{o(1)}$ contents
gives a power saving again. The long-vector bound in Section 5
still saves $X^{\epsilon/4}$ up to logarithms, proving the claim.

Use [Ford, Definition 2 and Table 1](https://ford126.web.illinois.edu/sieve2023.pdf#page=37)
with exponent $4.2666>4.2665$ in the first moment. This time choose
$\epsilon=10^{-5}$, since
$$
                (3/8)\cdot 4.2666=1.599975<8/5-10^{-5}.
$$
The sieve lower bound summed over $W$ has size at least
$c X^2 W/(\log N)^2$. One interval of length $N$ in the defining
partition of $W$ therefore has first moment at least
$c N/(\log N)^2$ after normalizing by the number of parameters in
the progression. Apply the second moment bound and the large-prime
deletion to just that interval. The elementary upper sieve works
there since $21(3/16)/4=63/64<1$. The product in the deletion
still stops at Fibonacci index $5040N$. This proves the conclusion.
Alternatively the exponent 4.27 gives $N=\lfloor X^{0.187}\rfloor$,
and the elementary lower sieve permits any exponent below $8/105$.

All these starts vary with $X$. No assertion here implies the
existence of one ordinary integral start escaping every finite cover.

## 7. The smoothness of sieve moduli gives a further gain

One can increase the guaranteed number of pairwise coprime terms
again at the cost of allowing the interval to lie later.
Take any fixed
$$
        3/16\le a<2/(2\cdot4.27+1).
$$
In particular $a=1/5$ and $a=0.209$ work. For
$N=\lfloor X^a\rfloor$ we obtain all the conclusions at the start
of §6, now with the common interval in $[1,X^{7/5}]$.
The height exponent $3/32$ there becomes $a/2$, in particular
$1/10$ or $0.1045$.

The idea is to use the energy argument only when the rank is large.
For a smaller rank, forget a medium-sized divisor of the modulus,
count directions for the remaining modulus, and then use a rank gain
from restoring the forgotten divisor.

Fix $2a\cdot4.27<\theta<\min(2-a,1.8)$ and let $D=X^\theta$.
Write $W=N\lfloor X^{7/5}/N\rfloor$. We need (1) with this $D$,
the average through $W$, and restriction to moduli composed of
primes at most $Z=N^2(\log N)^3$. This restriction suffices because
we sieve only these primes. In the abstract sieve formulation one
can take the sieving set of primes to be this finite set, with
$g(p)=0$ outside it. The dimension upper condition remains uniform.

Let $\tau>0$ be sufficiently small in terms of $a,\theta$.
As in §6 discard exceptional moduli so that on every remaining
modulus $d$ all primes $p>Y$ satisfy $r(p)\ge p^{1/2-\tau}$,
all pairwise rank gcds are at most $Y$, and $\omega(d)\le K\log\log X$.
Consequently, for any coprime $b',q$ with $b=b'q\mid d$ we have
$$
             r(b')/r(b)\le q^{-1/2+\tau}X^{o(1)}.               \tag{3}
$$
Indeed the loss due to small primes and to all pairwise gcds is
$X^{o(1)}$ as before. The exceptional weight is arbitrarily small
on the logarithmic scale by taking $K,H$ sufficiently large.

Use $T=dX^{-1+\tau}$ and group selected short vectors by their
content $h$ as in §4, with $b=d/h\ge X^{1-\tau}$. We show that
each group occurs at only a power-saving proportion of the $W$
indices. Fix the local choices of linear forms throughout.

* If $r(b)>W$, use the proof of §6 with
  $R=\min(W,\lfloor r(b)/2520\rfloor)\gg W$. The ratio
  $T^4/(dh^3R)$ is $O(X^{3\theta-4+4\tau-7/5})$, a power
  saving since $\theta<1.8$.
* If $r(b)\le W$, partition into intervals of length at most
  $r(b)$, using $O(W/r(b))$ intervals. We can choose $q\mid b$
  with $X^a\le q\le Z$. If some prime divisor is at least $X^a$,
  take that divisor. Otherwise multiply primes until first reaching
  $X^a$. Put $b'=b/q$. Among the primitive directions attached to
  short vectors in any one interval, there are at most $r(b')$
  possible reductions of $w_j/\bar w_j$ modulo $b'$ by the fixed
  signs in §4. For each reduction there are
  $O(1+(T/h)^2/b')$ directions by the same determinant spacing
  argument as in §4, now on single vectors. Each direction occurs
  at most $2520$ times in the interval, since two occurrences force
  $r(b)\mid2520(j-j')$. Hence the proportion of indices in this
  group over $[1,W]$ is at most
  $$
   O\left(\frac{r(b')}{r(b)}(1+(T/h)^2/b')\right)
    \le X^{o(1)}
        \left(q^{-1/2+\tau}+X^{\theta-2+2\tau}q^{1/2+\tau}\right).
  $$
  This is a power saving by $X^a\le q\le X^{2a+o(1)}$
  and $\theta+a<2$.

Summing as in §5 proves the required estimate. Apply the lower
sieve with exponent 4.27 and choose one interval of $N$ by the
same averaging as in §6. In the elementary upper sieve of the
[basic proof](escape.md) replace $U=Z^{1/4}$ by $U=Z^{1/5}$.
The product comparison is still by a fixed constant from Mertens,
and $U^{21/2}=X^{21a/5+o(1)}$ is below $X^{1-\epsilon}$ for
small fixed $\epsilon>0$. All other estimates carry over.

If one allows the common interval to lie in $[1,X^2]$, this last
proof can dispense with the multiplicative energy estimate altogether.
Indeed $r(b)\le\prod_{p\mid b}(p+1)\le X^{\theta+o(1)}$ then
ensures only the second case occurs.

**Five-prime refinement.** For the common interval in $[1,X^{3/2}]$
we can take
$$
                 3/16\le a<10/(11\cdot4.27),
$$
for instance $a=0.2128$ and height exponent $0.1064$.
Use $2a\cdot4.27<\theta<20/11$ and
$W=N\lfloor X^{3/2}/N\rfloor$. The case $r(b)>W$ still works
since $3\theta-4<16/11<3/2$.

For $r(b)\le W$, first suppose $b\le X^{7/4}$. Use the previous
choice of $q$, replacing $\theta$ in the last displayed error
bound by $7/4$ as that factor bounds $b$. This gives a power
saving by $7/4+a<2$. For larger $b$, the product of any four
prime factors is at most $X^{8a+o(1)}$ with $8a<1.71$. There are
at least five prime factors, and the ones at most $X^{\theta/5}$
have product at least $X^{7/4-1.71}$, because there are at most
four larger ones. Choose $q$ from these smaller primes with
$$
                  X^{0.01}\le q\le X^{\theta/5}.
$$
Use any single qualifying prime if available, or multiply primes
until first reaching $X^{0.01}$. Now $\theta+\theta/10<2$
provides the saving as required. The remaining estimates are
unchanged, including $21a/5<1$.

The refinement too uses no multiplicative energy when the interval
is allowed in $[1,X^2]$. An elementary version of §7 with this
longer search range and $a=0.09$ uses just §§1,2, the determinant
identity in §4, and the block sieve of the basic theorem. Use
$21a<\theta<2-a$, e.g. $\theta=1.9$. Since the lower sieve uses
moduli at most $X^{21a+o(1)}$ with primes at most $Z$, the second
case of §7 applies directly with $X^a\le q\le Z$.
