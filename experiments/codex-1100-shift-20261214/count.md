# An upper bound by counting pairs twice

All the weights in this argument may be real. Use \(w(A)=\sum_{i\in A}w_i\)
on a ground set of size \(k\), and \(W=w([k])\).
Suppose we have pairs \((A,B)\) with the following properties.

* \(A\cap B=\varnothing\).
* \(w(B)-w(A)=T\) is constant.
* The labels \(w(A)\) are all different.

The last two properties imply that the labels of the \(B\)'s are all
different as well. So are those of \(C=[k]\setminus(A\cup B)\), since
\(w(C)=W-T-2w(A)\). The bound below uses only these properties.
It even applies if extremality within a fiber is dropped entirely.

**Claim.** The number of pairs is at most
\((k+1)^2 L^k\) where \(L=1.852641\). In fact the base can be
replaced by an explicit constant strictly less than \(L\).
Thus the limit in [limit.md](limit.md) satisfies \(\gamma<L\).
For the last implication one can either use rounding or take products
of any successful finite construction. In a product the count is
raised to the same power as the number of copies, while the two
polynomial losses disappear on taking roots.

## The two encodings

Split by \((|A|,|B|)\) and fix a class of size \(m>0\). Write \(n=|C|\)
in this class and use its \(m\) complements as the family \(\mathcal C\).
Pick an ordered pair \(C,U\in\mathcal C\), allowing equality. The \(A,B\)
below belong to the first member \(C\). Put
\[
  Y=A\cup(C\cap U),\qquad Z=A\cup(C\setminus U),\qquad
  V=C\triangle U,\qquad D=U\setminus C .
\]
Writing \(K=W-T\), one has
\[
     w(Y)+w(Z)=K,\qquad 2w(Y)-K=w(U)-w(V).
\]
Group ordered pairs by \(\ell=w(Y)\). Inside one group, two encodings are available.

1. \(V\) determines the pair. Indeed \(w(U)=2\ell-K+w(V)\)
   identifies \(U\), then \(C=U\triangle V\).
2. \((Y,Z,D)\) also determines it. Indeed \(C=Y\triangle Z\)
   and \(U=(Y\setminus Z)\cup D\). For fixed \(Y,Z\), the \(D\)'s
   are subsets of the \(k-n\) places outside \(C\).
   Put \(r=|D|\). Since \(|U|=|C|=n\),
   \[
        |V|=2r,\qquad |Y|-|Z|=n-2r .
   \]

The second encoding pays for forgetting \(D\), and the first
encoding pays for matching the weight labels. We use both.

## A weighted upper estimate

Let \(0<z<1\), \(x,s>0\), and
\[
       P=\sum_{C,U\in\mathcal C}z^{|C\triangle U|}.
\]
For fixed \(\ell\), apply Cauchy–Schwarz to the factors
\(x^{|V|/2}\) and \(z^{|V|}x^{-|V|/2}\). The first squared sum is at
most \((1+x)^k\) by encoding 1. For the second use the identity
\[
 (z^2/x)^{|V|}=s^{|Y|}s^{-|Z|}s^{-n}(z^2s/x)^{2r}.
\]
Sum first over \(D\), then allow all sets \(Y,Z\) of the two prescribed
weights. With \(F_\ell(t)=\sum_{w(E)=\ell}t^{|E|}\), encoding 2 gives
the upper bound
\[
 s^{-n}\big(1+(z^2s/x)^2\big)^{k-n}
 F_\ell(s)F_{K-\ell}(1/s)
\]
for the second squared sum. Finally apply Cauchy–Schwarz to the sum
over \(\ell\) of the square roots of the last two factors. Each list
sums to at most its binomial total. We obtain
\[
 P^2\le \big[(1+x)(2+s+1/s)\big]^k
             s^{-n}\big(1+(z^2s/x)^2\big)^{k-n}.                 \tag{1}
\]

## A lower estimate and the constants

Use the following array of probabilities for two bits, indexed by \(0,1\).
\[
 H=\begin{pmatrix} b&u\\u&a\end{pmatrix}
   =\frac1{1000}\begin{pmatrix}465&149\\149&237\end{pmatrix},
 \qquad d=a+u,\qquad z^2=u^2/(ab).
\]
It is positive definite and its marginal probability of one is \(d\).
Generate two random sets by drawing the bit pairs independently across
coordinates. For the indicator \(f\) of \(\mathcal C\), the second moment
\(\mathbb E[f(C)f(U)]\) is at least \((\mathbb E f(C))^2\).
Indeed the joint matrix is the positive semidefinite tensor power
\(H^{\otimes k}\), so apply its quadratic form to \(f-\mathbb E f\).
The probability of one ordered pair in the family is
\(a^n b^{k-n} z^{|C\triangle U|}\). Thus
\[
    a^n b^{k-n}P\ \ge\ m^2 d^{2n}(1-d)^{2(k-n)}.                \tag{2}
\]

Use \(x=149/351,\ s=68/57\). Define
\[
 J=(1+x)(2+s+1/s),\qquad
 R_0=J\big(1+(z^2s/x)^2\big)\frac{b^2}{(1-d)^4},\qquad
 R_1=\frac J{s}\frac{a^2}{d^4}.
\]
By (1) and (2), \(m^4\le R_0^{k-n}R_1^n\).
For \(n/k\le134/347\), use the rational comparisons
\[
        R_0<R_1,\qquad R_0^{213}R_1^{134}<L^{1388}.
\]
Otherwise either \(A\) or \(B\) has fixed size at most \(213k/694\).
These sets are distinct, so with \(t=213/481\),
\[
 m\le (1+t)^k t^{-213k/694},\qquad (1+t)^{694}<L^{694}t^{213}.
\]
Both strict comparisons are exact integer checks in [verify.py](verify.py).
This gives a uniform base below \(L\) even before summing over the
at most \((k+1)^2\) classes.

The auxiliary values are just convenient rationals. They were found by
letting the two copies have positive correlation, adjusting its strength,
then balancing the label count against the direct bound on the smaller
side. [upper.md](upper.md) gives the entropy approach to this calculation.
