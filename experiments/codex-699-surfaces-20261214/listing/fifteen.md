# Mixed projection of degree at least fifteen without factoring fixed divisors

Keep \(H,a,d\) fixed as in the cubic reduction, with \(d\in\{1,3\}\). Use \(s\) for the integral quotient and \(S\) for its upper bound. At a point of interest
\[
 n=2Hv,\quad AB=Hv-1,\quad L=B\ell=H-j/v,\quad
 aAv^2-d=B^2s,\quad d(H^2-L^2)=aA(2Hv-1),
\]
where \(v,A,B,s\) are positive integers and \(0\le L<H\). Write \(l=\ell/2^t\) for a fixed \(t\) such that \(l\) is integral.

**Proposition.** On a nonvertical absolutely irreducible plane curve in \((v,L)\), use the displayed equations to define \(A,B,\ell,s\) rationally. Exclude curves on which the denominators vanish identically, since they have no desired points. Either \(s\) is constant, there are no desired points with \(Hv>2\), or
\[
 \mathcal D=\sum_P\max\{3p_P(v),3p_P(s),p_P(l)\}\ \ge 15,
\]
where \(p_P\) denotes pole order, zero for a regular function, on the smooth projective model. Consequently a generic projection
\[
       (v^3+b s^3+b^2l,\ v+cL)
\]
has image relation of degree at least fifteen in the second coordinate in the last case. No three-residue or fixed-divisor hypothesis is used.

For listing candidate rows in a dyadic cell the exceptions are elementary. A vertical component gives only its row parameter. For constant \(s\) and a fixed \(a\), the identity \(aA^3=d\ell^2+sH^2\) gives at most a bounded interval of integers \(A\) above \((sH^2/a)^{1/3}\), since \(\ell/A=L/(Hv-1)\le2/v\). Each determines \(\ell\ge0\), then \(B>0\) by the last displayed surface equation and then \(v\). The case \(Hv\le2\) lies outside the range \(n\ge8\).

## Normalization

Write
\[
 u=Hv,\quad w=L/H,\quad K=dH^2/a,\quad
 C=A/K,\quad Z=s/(dK^2),\quad T=\ell/(HK).
\]
Then
\[
 w^2=1-C(2u-1),\qquad
 T=\frac{wC}{u-1},\qquad
 Z=\frac{C^2(Cu^2-1)}{(u-1)^2}=C^3-T^2.                   \tag{1}
\]
Assume \(Z\) nonconstant. A nonzero constant \(C\ne1\) would give a pole of \(Z\) of order \(2e\) at each zero of \(u-1\) of order \(e\). Also \(u\) would be quadratic in \(w\), so \(\deg u=2\) and \(\mathcal D\ge18\). The choice \(C=1\) gives \(w^2=2-2u\), impossible at a real desired point with \(u>1\). Identically zero \(C\) was excluded. Henceforth \(C\) is nonconstant.

By (1) we have the exact local cost formula
\[
       h=\mathcal D/3
       =\sum_P\max\{p_P(u),p_P(Z),p_P(C)/2\}.                \tag{2}
\]
Indeed if \(p_P(Z)<3p_P(C)\), then \(p_P(T)=3p_P(C)/2\), and otherwise \(p_P(T)\le p_P(Z)/2\). The contributions in (2) are integers. To see this and track the costs, use the following facts.

* At a pole of \(C\) of order \(m\) away from \(u=0\), the pole order of \(Z\) is \(3m\), increased by \(2e\) if \(u-1\) vanishes to order \(e\).
* At a pole of \(C\) over \(u=0\), \(m\) is even since \(w\) has pole order \(m/2\). Here \(T\) has pole order \(3m/2\). If \(p_P(Z)<2m\), then \(Cu^2-1\) vanishes to order at least \(2m-p_P(Z)\), so \(u\) vanishes to order \(m/2\).
* At a pole of \(u\) of order \(e\), a pole of \(C\) of order \(m\) requires \(m+e\) even. A regular nonvanishing \(C\) requires \(e\) even.
* Away from poles of \(C\), any pole of \(Z\) lies over \(u=1\), and its order is even by \(Z=C^3-T^2\). Thus in the absence of such poles, every branch over \(u=1\) has either \(C=0\) or \(w=0,\ C=1\), by (1).

Suppose \(h\le4\) and write \(k=\deg u\). Then \(1\le k\le4\).

## The case \(k=1\)

Here \(u\) is a parameter. The only possible poles of \(C\) are a simple pole at infinity, a simple one at \(1/2\), and a double one at zero. In fact other finite nonzero simple poles contradict the square relation in (1), and at zero an order \(m\ge4\) would imply \(p_P(Z)=3m-2\). The two simple poles cannot coexist, nor can a pole at \(1/2\) coexist with a pole at zero, by (2).

If \(1/2\) is the only pole then \(w\) is constant. There is no room for a pole of \(Z\) at \(u=1\), so \(w=0\) or \(w=\pm1\). The latter gives \(C=0\), and \(w=0\) would give \(2u-1\mid dH^2\), hence \(2u-1\mid d\) at any desired point. If infinity is the only pole then \(w\) is linear with \(w(1/2)=\pm1\) and \(w(1)\in\{0,\pm1\}\). Each possible nonconstant linear polynomial violates \(|w|\le1\) for \(u>2\).

With a double pole at zero we have \(p_0(Z)\le3\) so
\[
          w=\varepsilon/u+b+cu,\qquad \varepsilon^2=1.
\]
If there is also a pole at infinity then \(p_0(Z)\le1\), so \(Cu^2-1=O(u^3)\). Substituting in (1) gives \(b=-\varepsilon,\ c=0\), a contradiction. Otherwise \(c=0\), and \(w(1/2)=\pm1\) gives \(b=-\varepsilon\) or \(-3\varepsilon\). The first forces \(C=1/u^2,\ Z=0\), and the second violates \(|w|\le1\) for \(u>2\).

## Poles over infinity for \(k\ge2\)

A finite pole of \(C\) away from zero costs at least three in addition to \(k\), so is impossible. At infinity \(C\) has at most one pole, simple if present. Call it \(Q\), and let \(e=p_Q(u)\), necessarily odd. Its cost together with the other poles of \(u\) is \(k-e+\max(3,e)\).

First suppose \(Q\) is the only pole of \(C\), so \(C\) is a parameter. The cost at infinity is at least three, hence \(Z\) has no finite poles. At each point above \(u=1\) where \(C=0\), the zero of \(u-1\) is simple since \(T\) is regular and \(w=\pm1\). At any other such point \(C=1,w=0\), and the zero is simple since
\[
          2C(u-1)=1-C-w^2
\]
has derivative \(-1\) in \(C\) there. Thus \(k\le2\), and equality requires both \(C=0\) and \(C=1\) to lie over \(u=1\). But when \(k=2\) we have \(e=1\) and the other simple pole of \(u\) requires \(C=0\), impossible.

If \(Q\) and a pole over zero coexist then necessarily \(k=e=3\) and the latter pole is a single double pole \(P\). We treat this case last.

## Only poles over zero for \(k\ge2\)

Assume \(C\) has poles only over zero. Their total order is two or four by (2). There are no poles of \(Z\) elsewhere, since a further pole would cost at least two in addition to \(k\) and the contribution over zero. The same holds for \(T\).

Introduce
\[
        E=(T^2u+Z)/C=Tw+C^2,\qquad E^2=T^2+CZ,              \tag{3}
\]
obtained by (1). We first show \(E-\sigma T\) cannot be constant for \(\sigma=\pm1\). A zero constant forces \(Z=0\). A nonzero constant \(b\) gives
\[
                 (CT+\sigma b)^2=C^5-b^2 C+b^2 .
\]
The right hand side is not a square in \(\mathbb C(C)\) by odd degree. Thus the map to this irreducible curve is dominant and extends to a surjective map of smooth projective models. The two nonsingular points over \(C=0\) have second coordinates \(\pm b\). Only \(\sigma b\) is possible since \(T\) is regular at every zero of \(C\), a contradiction.

If \(C\) has one double pole \(P\), there \(T\) has pole order three and \(Z\) has pole order at most two. By (3) a choice of sign makes \(E-\sigma T\) have pole order at most one at \(P\), since \(E+\sigma T\) then has order three and \(CZ\) order at most four. This difference has no other poles and is nonconstant, so is a parameter. After an affine change of parameter write \(C=t^2+c\). The function \(T\) is cubic in \(t\), and \(C^3-T^2=Z\) has degree at most two. Comparing the highest four coefficients gives \(T=\pm(t^3+3ct/2)\). Thus \(Z\) is even, and \(E^2=T^2+CZ\) is even, forcing the cubic polynomial \(E\) to be odd. Evaluation at \(t=0\) gives \(c^4=0\), hence \(Z=0\), impossible.

If there is just one pole of order four, \(T\) has pole order six there and \(CZ\) at most six. Hence \(E-\sigma T\) has no poles for a suitable sign, which was ruled out.

Otherwise there are two double poles \(P_1,P_2\), and \(k=2\). At each \(Z\) has pole order at most one. Thus \(u\) has a simple zero there, and \(Cu^2-1=O(u^3)\), so
\[
           w=\varepsilon_i(1/u-1)+O(u^2),\quad
           \varepsilon_i=\pm1.
\]
At either point \(E/T=w+C(u-1)/w\) has limiting value \(-\varepsilon_i\). Indeed
\[
       E/T=\frac{1-Cu}{w}
\]
by (1). As \(CZ\) has pole order at most three and \(T\) exactly three, (3) implies \(E+\varepsilon_i T\) is regular there. Equal signs would yield a forbidden constant. For opposite signs the trace of \(w\) over \(\mathbb C(u)\) is regular at zero and vanishes there. It has no finite poles and is \(O(|u|^{1/2})\) at infinity. It is therefore identically zero. Then \(w^2\), hence \(C\), belongs to \(\mathbb C(u)\). Its sole pole is double at zero and \(Cu^2-1=O(u^3)\), so \(C=1/u^2\) and \(Z=0\), again impossible.

## The remaining cubic

There is one double pole \(P\) of \(C\) above zero and one simple pole \(Q\) above infinity with \(k=p_Q(u)=3\). The cost forces \(p_P(Z)\le1\) and \(Z\) regular over \(u=1\). Thus \(w\) has poles only at \(P,Q\), of orders one and two. As above, after changing the sign of \(w\) if necessary,
\[
                 w=1/u-1+O(u^2)\quad\text{at }P.             \tag{4}
\]
Multiply the monic minimal polynomial of \(w\) over \(\mathbb C(u)\) by \(u\), obtaining
\[
      F(u,w)=u w^3+f_2(u)w^2+f_1(u)w+f_0(u)=0 .
\]
The symmetric functions have at worst a simple pole at zero since \(P\) is unramified there and the other roots are bounded. Thus the \(f_i\) are polynomials. At infinity all three roots have magnitude comparable to \(|u|^{2/3}\), giving
\[
                 \deg f_2\le1,\quad\deg f_1\le2,\quad\deg f_0=3.
\]

Let \(X,Y\) denote the multisets of three roots at \(u=1,1/2\) respectively. By the local conditions they are drawn from \(\{-1,0,1\}\) and \(\{-1,1\}\). Put \(w_0=1/u-1\). Then \(F(u,w_0)=O(u)\) by (4), since the error in \(w\) is \(O(u^2)\) and the derivative along the substitution is \(O(1/u)\). Write
\[
 f_2=-1+b u,\qquad f_1=c+d_1u+e u^2,\qquad f_0=g+h_1u+i u^2+j_1u^3 .
\]
Here the constant term of \(f_2\), then \(c=1-b,\ g=2(b-1)+c-d_1\), follow successively by setting the three coefficients at powers \(u^{-2},u^{-1},u^0\) equal to zero. Comparing the root sums gives \(b=1-\sum X=2-\sum Y\), leaving only four multiset pairs. The values \(f_1(1),2f_1(1/2)\) are the second elementary symmetric functions of \(X,Y\), determining \(d_1,e\).

Take the repeated root \(r\) in \(Y\). All branches with that limit satisfy \(w-r=O(u-1/2)\) since \(C\) is regular. Factoring \(F(u,r)\) by the three roots therefore gives \(F_u(1/2,r)=0\). Using \(f_0(1)=-\prod X\) gives
\[
 \frac{j_1}4=f_0(1)-g-f_0'(1/2)
             =-\prod X-g+r^3+br^2+(d_1+e)r .
\]
The four substitutions give the following table.

| \(X\) | \(Y\) | \(b\) | \(c\) | \(d_1\) | \(e\) | \(g\) | \(j_1/4\) |
|---|---|---|---|---|---|---|---|
| \(-1,-1,0\) | \(-1,-1,1\) | 3 | −2 | 3 | 0 | −1 | 0 |
| \(-1,0,1\) | \(-1,1,1\) | 1 | 0 | −1 | 0 | 1 | 0 |
| \(0,0,0\) | \(-1,1,1\) | 1 | 0 | −2 | 2 | 2 | 0 |
| \(0,1,1\) | \(1,1,1\) | −1 | 2 | −1 | 0 | −1 | 0 |

This contradicts \(\deg f_0=3\), proving the proposition.

For the projection statement, at each pole at most two values of \(b\) can cancel the leading term. Once these are avoided the first coordinate has degree \(\mathcal D\). Each pair of distinct embeddings over its function field excludes at most one value of \(c\), since \(v,L\) generate the curve field. Avoiding them gives the claimed degree in the second coordinate. Both parameter ranges may be bounded in terms of the input degree alone by Bézout, exactly as in the [degree-eighteen projection argument](../weighted.md).
