# What injectivity alone can prove

Use the convention that divisors are positive. For a positive integer \(n\), take any family of coprime ordered pairs
\((a,b)\) of divisors of \(n\) for which all first coordinates are
distinct, all second coordinates are distinct, and all products \(ab\)
are distinct. These assumptions include the counted pairs of every
regular injection in [Tenenbaum (1991), Theorem 2](https://tenenb.perso.math.cnrs.fr/PPP/Hilbert.pdf#page=3).
That theorem already gives a power saving with
\(c=1/(2+36\log(3/2))\) in \(3\tau(n)^{1-c}\).

Put
\[
        \alpha=\log_2 3-2/3=0.918295834\ldots.
\]
[Régis de la Bretèche (2000)](https://doi.org/10.1016/S0019-3577(00)80008-7)
proved the optimal exponent for this class, using Baranyai's theorem for
sharpness. Here is a short derivation with a greedy lower construction.
The family has size at most \(\tau(n)^\alpha\).
The exponent is sharp even for that regular-injection class. This
does not imply sharpness for consecutive divisors. In fact [mark.md](mark.md)
gives a strict improvement when the pairs have to be consecutive.

## A three-factor inequality

Because \(a,b\) are coprime, \(ab\mid n\). Put
\[
  W(d)=\prod_{p\mid d}t_p,\qquad t_p>0 .
\]
In the sum over the family, write
\(1=W(a)^{1/3}W(b)^{1/3}W(ab)^{-1/3}\).
Hölder's inequality and the three injectivities give the bound
\[
  \bigg(\Big(\sum_{d\mid n}W(d)\Big)^2\sum_{d\mid n}W(d)^{-1}\bigg)^{1/3}
      =\prod_{p^e\parallel n}\big((1+et_p)^2(1+e/t_p)\big)^{1/3}.
\]
For \(e=1\), \(t_p=1/2\) gives \(3/2^{2/3}=2^\alpha\).
For \(e\ge2\), take \(t_p=3/(4e)\). The cube of the factor is
\[
           \frac{49}{16}(1+4e^2/3)<(e+1)^{27/10}.
\]
Check at 2 by raising to the tenth power. The derivative of the log
of the left side with respect to \(\log(e+1)\) is
\(8e(e+1)/(4e^2+3)\le8/3\), equivalent to \(8e^2-24e+24\ge0\). Thus the strict bound follows, and
\(9/10<\alpha\). These comparisons are rational.

## Matching the exponent

Take the product of \(3r\) distinct primes, \(r\ge1\), and consider
ordered partitions \((A,B,C)\) of the prime set into three sets of
size \(r\). In any one of the three positions, each possible \(r\)-set
occurs in \(\binom{2r}{r}\) partitions. Greedily retain a partition
and delete every partition agreeing with it in at least one position.
Each choice deletes at most \(3\binom{2r}{r}\), so we retain at least
\(\binom{3r}{r}/3\). Take the products of primes in \(A,B\) as the
two divisors. Distinct \(C\)'s give distinct pair products, as required.

To fit Tenenbaum's definition, prescribe the injection on these first
coordinates and send each other divisor \(d\) to \(2nd\). The latter
values are distinct and outside the divisor set. Among them only
\(d=1\) can be coprime to its image, with product \(2n\), outside the divisor set.
The prescribed products are distinct proper divisors. The resulting
map satisfies the regularity condition.
By Stirling's formula
\[
 \binom{3r}{r}=\exp\big((3r)\alpha\log2+O(\log r)\big),\qquad
 \tau(n)=2^{3r}.
\]
Thus the exponent cannot be decreased under those hypotheses alone.

## Arithmetic consequences of actual adjacency

For \(1=d_1<\cdots<d_\tau=n\), put
\[
    H(n)=\sum_{i<\tau}\frac1{d_{i+1}-d_i},\qquad
    \widehat H(n)=\sum_{i<j}\frac1{d_j-d_i}.
\]
By (1) of [mark.md](mark.md), with \(\beta_*=0.8842925\) and \(\beta=.8842926\),
we have \(f(n)\ll(1+\log\tau)^2\tau^{\beta_*}\) for all integers.
We get
\[
      H(n)\le\widehat H(n)\ll\tau^\beta.
\]
Indeed consecutive divisors of gcd \(g\), after division by \(g\),
give distinct consecutive coprime pairs among divisors of \(n/g\)
for that fixed \(g\). Any intervening divisor there would multiply
back to an intervening divisor of \(n\). Hence
\[
 H(n)\le\sum_{g\mid n} f(n/g)/g
       \ll (1+\log\tau)^3\tau^{\beta_*},
\]
using \(d_i\ge i\). For a span of \(r\) consecutive gaps,
Cauchy–Schwarz bounds the reciprocal of their sum by \(r^{-2}\)
times the sum of their reciprocals. Each gap belongs to at most
\(r\) such spans, so summing gives
\(\widehat H(n)\le(1+\log\tau)H(n)\). Absorb the logarithms with
the strict margin \(\beta_*<\beta\).

For comparison see the earlier all-pairs estimate of
[Tenenbaum (1991), Theorem 1](https://tenenb.perso.math.cnrs.fr/PPP/Hilbert.pdf#page=2)
and the sharper estimate recorded in the [review of de la Bretèche](https://portal.mardi4nfdi.de/wiki/On_a_class_of_arithmetic_functions_related_to_the_divisors_of_an_integer).
The earlier question of a power saving for the consecutive sum
appears in [Balog, Erdős and Tenenbaum (1990), (1.5)](https://tenenb.perso.math.cnrs.fr/PPP/Arith%2Bconsec-div.pdf#page=2).
Neither the conjectural subpower bound nor an explicit finite cutoff
for \(\widehat H(n)<\tau(n)\) follows here.

Each of \(F=f,H,\widehat H\) satisfies
\[
 \sum_{n\le x} F(n)\ll x(\log x)^{1.84586-1},\qquad
 \log \max_{n\le x} F(n)\le
 (\beta\log 2+o(1))\frac{\log x}{\log\log x}.
\]
For the first, expand \(\tau(n)^\beta=\sum_{d\mid n}h(d)\) with
multiplicative \(h(p^e)=(e+1)^\beta-e^\beta\), \(0<h(p^e)\le1\).
The upper bound after summation is
\(x\prod_{p\le x}(1+(2^\beta-1)/p+O(p^{-2}))\) up to an absolute
factor. The needed estimate \(\sum_{p\le x}1/p\le\log\log x+O(1)\)
also follows directly. Use \(x\log x\ge\log(\lfloor x\rfloor!)
\ge\sum_{p\le x}\lfloor x/p\rfloor\log p\) to get
\(\sum_{p\le x}(\log p)/p\ll\log x\). Changing \(1/p\) to
\(p^{-1-1/\log x}\) thus costs \(O(1)\) in total, and the new sum is
at most \(\log\zeta(1+1/\log x)\le\log(1+\log x)\).

For the maximum, let \(y=\log x/(\log\log x)^3\). Primes at most
\(y\) contribute \(O(y\log\log x)\) to \(\log \tau(n)\) since
\(e\le\log_2 x\). For larger primes use \(e+1\le2^e\) and
\(\sum_{p>y}e_p\le\log x/\log y\). This proves the display.
Since \(2^\beta<1.84586\), the mean estimate follows with the indicated
exponent. For the maximum we may use any fixed exponent strictly above
\(\beta_*\), then take the infimum. The resulting upper coefficient is
\(\beta_*\log2<.612945\) by [the rational check](mark.py).
The mean bound for \(f\) can be compared with the exponent
\(3/2^{2/3}-1\) in [Erdős and Tenenbaum (1989), (1.7)](https://www.renyi.hu/~p_erdos/1989-37.pdf#page=3).
For \(H\) much more is known on average. This last application
just records what the common pointwise bound implies.
