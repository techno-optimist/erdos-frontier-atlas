# The quadratic rate via a norm and a trace

**Claim for review.** A strictly increasing sequence of positive integers satisfying

$$
 \frac{a_n^2}{a_{n+1}}=1+\frac2n+o(n^{-2})
$$

has irrational reciprocal sum. In fact the polynomial disagreement result of the [common reduction](README.md) holds also for $k=2$.

## From an integer polynomial to a two-level obstruction

Use [the common reduction](README.md) with $k=2$. If the sum is rational there are arbitrarily long primitive integer blocks
$u_n=P(n)$, $v_n>0$ with
$$
 P(X)=A X(X+1)+b,\quad 2A\in\mathbb Z_{>0},\quad b=\pm1,\qquad
 v_n(v_n+P(n+1))=P(n)v_{n+1}.
$$
Choose a root $r$ of $P$ and put $K=\mathbb Q(r)$.

At almost every degree-one prime of $K$ choose an integer $n$ congruent to $r$ in the residue field, with the required neighbors in one primitive block. Arbitrarily long blocks permit this for every fixed residue class. Then $P(n)=0$ in the field and $v_n=-P(n+1)$ by the numerator update. Put $z=v_{n-1}$. One step backwards forces
$$
 z^2=-P(r-1)P(r+1)=-4Ab,
$$
using $P(r-1)=-2Ar$ and $P(r+1)=2A(r+1)$. By the Chebotarev argument of [Cook, Lemma 2.7](https://wcook04.github.io/practical-formal-verification/papers/erdos243-reciprocal-tail-reasoning-surface.pdf#page=6), $-Ab$ is a square in $K$. Indeed, a nonsquare gives a nontrivial quadratic extension of $K$ and hence a positive density of inert primes of $K$. Degree greater than one accounts for density zero, since the sum of reciprocal norms of such primes converges.

A rational root would force $b=-1$ and $A=d^2$ with $d$ a positive integer. The discriminant condition then requires $d^2+4$ to be an integer square, impossible by the difference of squares. Thus $K$ is quadratic with discriminant square class $1-4b/A$.

A nonzero rational number is a square in this field only when it or its quotient by $1-4b/A$ is a rational square. Every rational square in $\tfrac12\mathbb Z$ is an integer square. If $b=1$, this requires $4-A$ to be a positive square, giving just $A=3$. For $b=-1$ the possibilities are
$$
 A=d^2 \quad\text{or}\quad A=d^2-4
$$
for some integer $d$.

**Use a second backward step when $b=-1$.** Both roots $z=\pm2\sqrt A$ are in $K$. For almost every degree-one prime, one sign must allow a solution of
$$
 v_{n-2}^2-2Ar\,v_{n-2}-2A(1-2r)z=0.
$$
Thus at least one of the two quantities
$$
 D_z=A^2r^2+2A(1-2r)z
$$
must be a square **in the field $K$ itself**. If both were nonsquares, the compositum of the two quadratic extensions would have an automorphism changing both square-root signs. This works whether the extensions coincide or are distinct. Chebotarev then supplies a degree-one prime, outside all finite exceptions, making both nonsquares simultaneously. This contradicts the required solution. This argument allows the successful sign modulo a prime to vary from prime to prime.

## Bounding the second square using its trace

Since $\sqrt A\in K$, we know that $U=D_z/A=Ar^2+2(1-2r)z$ is a square in $K$. Choose the sign of $d$ to give the successful $z$. Write $T=\operatorname{Tr}_{K/\mathbb Q}U$ and $N=N_{K/\mathbb Q}U$. Substituting $Ar^2=1-Ar$ and using $N_{K/\mathbb Q}(a+cr)=a^2-ac-c^2/A$ gives the table.

| $A$ | $z$ | $\lambda$ | $s$ | $T$ | $N$ |
|---|---|---:|---:|---|---|
| $d^2$ | $2d$ | 6 | 2 | $d^2+16d+2$ | $4d^3+48d^2-63$ |
| $d^2-4$ | $2A(2r+1)/d$ | −6 | −2 | $d^2-8d-2$ | $4d^3-48d^2-24d+257$ |

For $W^2=U$, the norms give $N=(N_{K/\mathbb Q}W)^2$, a rational square and an integer. Then $e=|\operatorname{Tr}_{K/\mathbb Q} W|$ satisfies
$$
 e^2=T+2N_{K/\mathbb Q}W=T+2\varepsilon\sqrt N,\qquad \varepsilon=\pm1 .
$$
A rational number with integral square is an integer, so both $\sqrt N$ and $e$ are integers.

For $d\le-16$ both norm polynomials are negative. Suppose $d\ge10\,000$ and set $H=d+\lambda+2\varepsilon\sqrt d$. Then
$$
 H^2-e^2=36-s+2\varepsilon\big(2(d+\lambda)\sqrt d-\sqrt N\big).
$$
Here $4d(d+\lambda)^2-N$ is $144d+63$ or $168d-257$. Rationalizing bounds the last term in absolute value by $(168d+257)/((d-6)\sqrt d)<2$. Thus $32<H^2-e^2<40$. We have $H\ge0.97d$ and hence $e\ge0.96d$. Dividing by $H+e$ gives $0<H-e<21/d$. The integer $f=e-d-\lambda$ differs from $2\varepsilon\sqrt d$ by a strictly positive distance below $21/d$. These two numbers have the same sign, so
$$
 0<|f^2-4d|<\frac{21}{d}\left(4\sqrt d+\frac{21}{d}\right)<1.
$$
The left side is an integer. This contradiction leaves $-15\le d<10\,000$.

With $A>0$, testing only that $N$ is square gives $d=-8,4$ in the first row and $d=16,44,52$ in the second. We retain all five cases for the next test. The two cubics also give the elliptic curves [5859d1](https://github.com/JohnCremona/ecdata/blob/master/intpts/intpts.00000-09999#L36789) and [189b2](https://github.com/JohnCremona/ecdata/blob/master/intpts/intpts.00000-09999#L672) under $x=d+4$ and $x=d-4$, respectively, with $2y+1=\sqrt N$. The published integral points agree. Their completeness is unnecessary for the argument.

## Small obstructions

Here is a direct way to finish using the **integer** recurrence. Start at the indicated root $n=t\bmod p$ with $V=\{-P(t+1)\}$. For $j=t-1,t-2,\ldots$ replace $V$ by
$$
 \{x\in\mathbb F_p:\ x(x+P(j+1))\in P(j)V\}.
$$
This keeps every possible residue for $v_j$, even if zero. The index denotes a residue, so the actual recurrence can start arbitrarily late. Each row reaches the empty set within the displayed number of steps.

| $A$ | $b$ | $p$ | $t$ | Steps |
|---:|---:|---:|---:|---:|
| 3 | 1 | 7 | 1 | 2 |
| 16 | −1 | 11 | 4 | 5 |
| 64 | −1 | 13 | 3 | 3 |
| 252 | −1 | 19 | 6 | 3 |
| 1932 | −1 | 11 | 5 | 1 |
| 2700 | −1 | 11 | 4 | 5 |

Run `python3 -IB quadratic.py`. The program checks both trace and norm identities at twenty inputs per branch, tests the full finite range, verifies the six impossibilities and rejects damaged inputs. The table identities are direct expansions. For a separate replay using shorter backward windows, run `python3 -IB quadratic_replay.py`. The conclusion treats this secondary rate only. No unrestricted conclusion for Erdős #243 follows.
