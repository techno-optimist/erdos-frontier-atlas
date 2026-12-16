# The second exponential term from a shifted split

This refines [the strongly unequal cost estimate](asymmetric.md). Retain its notation and let
$$
 b=\log2,\qquad c_0=b/3,\qquad L=K+2/\sqrt K,\qquad
 P=K-1/\sqrt K,\qquad \omega=e^{-c_0L}.
$$
Then in either degree regime
$$
 \boxed{\quad
 \frac{F_\theta(x)}{F_*}
    =1-\frac{2\omega}{b}
      +\left(\frac4{b^2}+\frac2b+\frac{4L}{3b}-\frac{P^2}{9}\right)
                        \omega^2
      +O(K^4\omega^3).\quad}                                        \tag{1}
$$
The largest new contribution, $-K^2\omega^2/9$, comes from moving the odd root away from its one-split optimum. The upper estimate must allow different root values at every stage, including a shift in the opposite direction at the very top of the tree.

## 1. The two signs

Set $\alpha=K\omega$, $E=K^4\omega^3$, and as before $g_c(k)=2e^{-c(k+2/\sqrt k)}$. For $c=c_0+O(\omega)$ write
$$
 \begin{aligned}
 H(c)&=b-3c+\log(1+g_c(K)),\\
 R(c)&=cP\,\frac{g_c(K)}{1+g_c(K)},\\
 W(c)&=H(c)+\frac{R(c)^2}{12c}.
 \end{aligned}
$$
Here $R(c)>0$ and $R(c)\sim2c_0\alpha$. Let $c_\diamond$ be the zero of $W$ near $c_0$. There is a unique one in $[c_0,c_0+\omega]$ for large $K$, since $W(c_0)\sim2\omega$ and $W'(c)=-3+o(1)$ uniformly there. The useful fact about $W$ is
$$
       \max_{u\in\mathbb R}\left(H(c)-\frac{3c}4u^2
                         \ \pm\frac{R(c)}2u\right)=W(c)             \tag{2}
$$
for either sign. We show for the critical mass parameter
$$
                     c_*=c_0F_*/F_\theta(x)=c_\diamond+O(E).       \tag{3}
$$
Throughout the comparison take $c=c_\diamond\pm B E$ with $B$ a fixed large constant. All estimates used to choose $B$ have constants independent of $B$ once $K$ is sufficiently large. Indeed $c$ is then in $[c_0,c_0+\omega]$ and $|H(c)|=O(\alpha^2)$ with an absolute constant.

For any fixed $A>0$, uniformly for $|s|\le 3A\alpha$,
$$
 \begin{aligned}
 \log(1+g_c(K e^{-s}))
    &=\log(1+g_c(K))+R(c)s+O_A(E),\\
 g_c(K e^{-s})
    &=g_c(K)+R(c)s+O_A(E).                                        \tag{4}
 \end{aligned}
$$
Both second derivatives are $O(K^2\omega)$ since $K e^{-s}=K+o(1)$. Their first derivatives at zero differ by $O(K\omega^2)$. These facts give (4).

## 2. A repeated pattern

In the [rare-branch construction](asymmetric.md) choose the repeated odd root value $X=e^u$, its two even children $X^{-1/2}$, and at each such child use an old copy rooted at $X$ and an odd vertex $Z=K/\sqrt X$ with two even leaves of value $Z^{-1/2}$. Start with a leaf at $X$. Every product is exact. The affine mass recurrence exceeds one after finitely many steps if
$$
                   2e^{-c(X+2/\sqrt X)}(1+g_c(Z))>1 .
$$
For $u=R(c)/(3c)$ the logarithm of its left side is
$$
           H(c)-\frac{3c}4u^2+\frac{R(c)}2u+O(E)=W(c)+O(E)
$$
by (4) and Taylor expansion. This is positive at $c=c_\diamond-BE$ for large fixed $B$, proving the lower bound in (3).

## 3. Upper weights allowing unrelated shifts

Take $c=c_\diamond+BE$ and use the upper weights $V(Y),U(X)$ from [§3 of the first estimate](asymmetric.md). Keep its fixed constants $M=8,Y_0=100$ and the old multiplier $B(Y)$, with just the following replacement on a small interval, writing $k=K/Y$:
$$
                   B(Y)=1+g_c(k)+E\qquad (|\log Y|\le A\alpha).
                                                                    \tag{5}
$$
As in the first estimate, $C_1$ is the constant multiplying the correction $k^2 e^{-2ck}$ in the old near-one region outside (5). We take $A$ sufficiently large after $C_1$. The letter $B$ without an argument denotes the constant in the shift of $c$. We show that these weights work. As before $V(Y)=\min(1,e^{-2cY}B(Y))$ and $U(X)$ is the larger of $e^{-cX}$ and the supremum of $e^{-cX}(V(Y)+V(Z))$ over $XYZ\ge1$.

### Away from the small interval

The crude bounds for small or large variables in the odd-parent estimate are unchanged. On its compact set put
$$
                D^2=(X-1)^2+(Y-1)^2+(Z-1)^2 .
$$
For $D\ge1/K$ its fixed quadratic gap absorbs all multiplier errors. For $D<1/K$ the same estimate there now bounds the odd mass by
$$
                    1-a_0D^2+O_{C_1}(\alpha D+\alpha^2),
$$
where $a_0>0$ is absolute. Indeed $2e^{-3c}(1+g_c(K))=e^{H(c)}=1+O(\alpha^2)$, and (5) only reduces the original multiplier for sufficiently large $K$. Thus for $D\ge A\alpha/2$ the odd mass is at most $1-a_1 D^2$ on the compact set for an absolute $a_1>0$ if $A$ is chosen large after $C_1$. In these comparisons the leaf option on the compact set has a fixed gap.

### Inside the small interval

For $D<A\alpha/2$ the two child multipliers use (5). Set
$$
       u=\log X,\quad
       \log Y=(d-u)/2+v,\quad \log Z=(d-u)/2-v,\quad
       d=\log(XYZ)\ge0 .
$$
Then $|u|,|v|,d=O_A(\alpha)$, and
$$
 \log\big(e^{-cX}(V(Y)+V(Z))\big)
   \le H(c)-\frac{3c}4u^2-\frac{R(c)}2u
                 -c(1-2c)v^2-\frac c2d+O_A(E).                  \tag{6}
$$
For detail, the unmodified sum with multipliers one has logarithm
$$
 b-cX-c(Y+Z)+\log\cosh(c(Y-Z))
 =b-3c-cd-\frac{3c}4u^2-c(1-2c)v^2+O_A(d\alpha+\alpha^3).
$$
To add the two multipliers take the weighted average with weights proportional to $e^{-2cY},e^{-2cZ}$, then its logarithm. By (4) and (5) this adds at most
$$
       \log(1+g_c(K))+R(c)(d-u)/2+O_A(E),
$$
since the normalized weights differ from $1/2$ by $O_A(\alpha)$ and $\alpha^3\le E$. Absorb the errors proportional to $d$ in $-cd$. This proves (6).

By (2), the first three terms on the right of (6) have maximum $W(c)=-(3+o(1))BE$. For $B$ large this gives $U\le1$. Moreover, for $u\ge0$ the linear term in (6) is nonpositive and $H(c)\le W(c)$. Thus the old bound
$$
                   U(X)\le1-a\min((X-1)^2,1)\qquad (X\ge1)
$$
still holds with absolute $a>0$ independent of $C_1,A,B$. We may decrease the previous $a$ by an absolute factor as necessary. The large-argument estimate $U(Z)\le g_c(Z)(1+2e^{-2cK})$ from [§3](asymmetric.md) is unchanged. Its proof uses the comparison with two tiny children, where the multiplier did not change.

### Even parents

Outside (5) use the same even-parent estimates as before. They use only the bounds on $U$ just established. In particular $C_1$ can first be fixed using the absolute gap $a$. The cap by one in $V$ is harmless as before since for improving pairs the child sum is at most $1+2e^{-ck/M}$ for $Y\le Y_0$.

For $|\log Y|\le A\alpha$, take $X\le Z$, $XZ\ge k=K/Y$. We need to show
$$
                    U(X)+U(Z)\le1+g_c(k)+E .                      \tag{7}
$$
For a sum above one we have $X<M$, so $Z\ge k/X\ge k/M$. For $X\le1$ use $U(X)\le1$ and $U(Z)\le g_c(k)(1+2e^{-2cK})$, sufficient since $g_c(k)=O(\omega)$. For $X\ge1+1/k$ use the old quadratic gap as before.

For $1<X<1+1/k$ and $w=X-1$, the old mean value bound gives
$$
          U(Z)\le g_c(k)+O(\alpha w)+O(\omega^3) .
$$
In invoking the odd estimates below, $D$ denotes the distance for the odd root $X$ and its two even children, distinct from the current even parent $Y$ and odd sibling $Z$. The constants here are absolute since $k=K+o(1)$ for fixed $A$ and $g'_c$ is $O(\omega)$ on $[k-1,k]$. Any contribution to $U(X)$ with $D\ge A\alpha/2$ on the compact set therefore gives (7), since $D\ge w$ and the gap $a_1D^2$ absorbs this error for large $A$. A fixed gap suffices for the remaining choices outside that set and for the leaf option.

It remains to combine a contribution from (6) with the large child. Here $u=O_A(\alpha)$ and (4) shows
$$
                U(Z)\le g_c(k)+R(c)u+O_A(E),
$$
by applying the second line of (4) at $s=\log Y+u$ and $s=\log Y$. In (6) discard the nonpositive $v,d$ terms and exponentiate. This costs an error $O_A(\alpha^4)=O_A(E)$ beyond the linear Taylor approximation since $H(c)=O(\alpha^2)$. The resulting sum is at most
$$
       1+g_c(k)+H(c)-\frac{3c}4u^2+\frac{R(c)}2u+O_A(E)
                \le 1+g_c(k)+W(c)+O_A(E).
$$
The sign of the linear term has switched. By (2) the maximum has not changed. Taking $B$ large after $A$ proves (7). This completes the upper bound in (3).

## 4. Expansion

At $c=c_\diamond$ we have $c-c_0=2\omega/3+O(K^2\omega^2)$ from $W=0$. Consequently
$$
 \log(1+g_c(K))=2\omega-(2+4L/3)\omega^2+O(E),\qquad
 \frac{R(c)^2}{12c}=\frac{c_0P^2}3\omega^2+O(E).
$$
Substituting in $W=0$ and using (3) gives
$$
 c_*=c_0+\frac23\omega+
           \left(\frac{c_0P^2}9-\frac{4L}9-\frac23\right)\omega^2
                                      +O(E).
$$
Since $F_\theta(x)/F_*=c_0/c_*$, this proves (1).

## Optional diagnostic

Run the [high-precision check](shifted.py) with Python 3.9 or later.

~~~
python3 -IB shifted.py
~~~

At eight parameters from $K=32$ through $512$ it solves two scalar equations, $W(c)=0$ and the mass threshold from §2 with the stated shift. Each gives a predicted ratio $c_0/c$. Its difference from the explicit terms in (1) is less than $0.01 K^4\omega^3$ in magnitude in all examples. Reversing the sign of the final $P^2$ term fails the same comparison in every case. The calculation uses decimal arithmetic at 185 and 215 digits. It checks the expansion against the two formulas. It neither computes the true optimal ratio nor certifies the asymptotic error bound.
