# Three large divisors rule out low projection degree

In the cubic case of Erdős #699 write $n=2Hv$, $c=n-j$, $v\mid j,c$, $M=Hv-1=AB$, $B=\gcd(M,j-1)$, and
$$
             L=H-j/v=B\ell .
$$
Use either the reduced or the fixed multiplier convention. Assume $4\mid n$, $4\le j\le n/2$, and that $\binom n3$ and $\binom nj$ have no common odd prime. Then $M$ is odd. Write $X$ for an upper bound for $n$, and restrict to a fixed $H$ and $V\le v<2V$.

**Projection lemma.** Let $F(v,L)$ be irreducible over $\mathbb C$, of bounded total degree and of degree one or two in $L$. There are $O_\epsilon(X^\epsilon)$ pairs of the indicated kind on $F=0$. The constant depends only on the degree bound and $\epsilon$. The proof needs no assumption on the coefficients of $F$ and does not require the parameter $a$ to be fixed.

## All three residues have large moduli

The prime-power conditions at the odd factors of $n-2$ split
$$
                 M=A_j A_c B,\quad A=A_j A_c
$$
into pairwise coprime integers with $A_j\mid j$, $A_c\mid c$, $B\mid j-1,c-1$. This also holds for an inactive factor three, since $j\bmod3$ is necessarily $0,1$ or $2$. Put $d_0=\gcd(3,n-1)$. The prime-power conditions at $n-1$ similarly give
$$
           (n-1)/d_0=D_jD_c,\quad D_j\mid j,\quad D_c\mid c
$$
with $\gcd(D_j,D_c)=1$. Both factors are coprime to $M$ and $v$. The two labels refer to the least base-$p$ digits in Kummer's theorem, as in the [cubic reduction](../codex-699-cubic-20261214/README.md).

Since also $\gcd(v,M)=1$, write $j=v p A_j D_j$, $c=v q A_c D_c$ with $p,q$ positive integers. Then
$$
           c-1=D_j(d_0 D_c-v p A_j).
$$
The parenthesis is a positive multiple of $B$, hence $D_c\ge B/d_0$. This gives $A_c\le2d_0H/B$ since $c\le2Hv$. Interchanging the two labels yields the same bound for $A_j$. Consequently
$$
        A_j,A_c\ge\frac{Hv-1}{2d_0 H}\ge \frac{v}{12}.
$$
Also $jc=v^2pq A(n-1)/d_0$ and $jc/(n-1)<M$ for $n\ge8$, so $B>v^2/3$. In particular **each** of the three factors of $M$ is at least $V/12$. They have the distinct associated residues
$$
 L\equiv 0\pmod B,\qquad L\equiv H\pmod{A_j},\qquad
 L\equiv -H\pmod{A_c}.
$$

## A fixed divisor

Let $D=\deg F$. If the projected points number at most $D^2$ we are done, as $(v,L)$ determines $n,j$. Otherwise $F$ can be scaled to have integer coefficients bounded by $X^{O_D(1)}$. Indeed the matrix of monomials of total degree at most $D$ evaluated at these integral points has kernel of dimension one by Bézout. A maximal minor construction gives the bound.

Since $F$ is irreducible and depends on $L$, the polynomial $F(1/H,Y)$ is nonzero. It has degree at most two, so choose one $r\in\{0,H,-H\}$ with
$$
                     0\ne R=H^D F(1/H,r)\in\mathbb Z.
$$
The corresponding modulus $b\in\{B,A_j,A_c\}$ divides $R$ by $Hv\equiv1\bmod b$ and $L\equiv r\bmod b$. Since $|R|\le X^{O_D(1)}$, the divisor bound gives $O_{D,\epsilon}(X^\epsilon)$ possibilities for $b$. Each $b$ fixes $v$ modulo $b$ because $b\mid Hv-1$. As $b\ge V/12$, each progression contains at most thirteen possible values of $v$. For each such $v$, $F(v,Y)$ is nonzero by irreducibility and supplies at most two possible $L$. This proves the lemma.

## Application to an auxiliary curve

An irreducible bounded-degree auxiliary curve in $(A,B,\ell)$ has image closure of bounded degree under $(v,L)=((AB+1)/H,B\ell)$, by intersecting the source with the inverse image of a generic line, a polynomial of degree two. If the image is vertical, then $v$ is fixed. At fixed $a,d$ the conditions $AB=Hv-1$ and
$$
              d L^2=dH^2-a A(2Hv-1)
$$
give $O_\epsilon(X^\epsilon)$ possibilities by the divisor bound. The same argument covers an image point. If the image equation has degree at most two in $L$ the projection lemma applies.

Otherwise set $k=\deg_L F\ge3$. The [rectangular bound](adic.md) in Section 3 gives $O_\epsilon(V^{1/k}X^\epsilon)$ pairs. Only this last case needs a determinant estimate on a curve. The use of $L$ distinguishes the three residues simultaneously.
