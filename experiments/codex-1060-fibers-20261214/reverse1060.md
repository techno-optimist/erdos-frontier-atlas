# Counting with marked chains in opposite orders

Let $f(n)=\#\{k:k\sigma(k)=n\}$. We propose
$$
    \log(1+f(n))\le (C+o(1))\frac{\log n}{\log\log n}
$$
with $C=0.257978$ in general and $C=0.143884$ for odd $n$. The first three sections alone give $0.258945$ and $0.145485$ by a short Cauchy–Schwarz argument. The improvement uses random orderings and parity. These results do not settle the little-$o$ question in Erdős #1060.

## 1. Marked products of chains

Use Sections 1 and 2 of [the shifted-chain bound](P1060.md). Write $z=\log n/\log\log n$, $M=\log n/\log z$, $P=\{p>z:p\mid n\}$ for the large primes, $a_p=v_p(n)$ and $A=\sum_{p\in P}a_p\le M$. Fix the exponent choices at the other primes at cost $\exp(o(M))$. Write $e_p=v_p(k)$, so $\sum_{p\in P}e_p\le M/2$. Each product of chains in which shifts $1+e_p$ are ordered by divisibility contains at most one vector from the remaining fiber.

For $0<t\le1$, $t+t^2>1$, cover the range $0\le e\le a_p$ at each $p\in P$ as follows. All chains below are intersected with that range.

* Take two unmarked chains, both containing zero, of weights $t$ and $1-t$. Add to them respectively the positive exponents with odd part of $1+e$ equal to $1$ and $3$.
* A mark $j\ge2$ even gives the chain of positive exponents with odd part of $1+e$ equal to $j+1$, excluding zero. Give it weight
$$
       \delta_2=t+t^2-1,\qquad \delta_j=t^j\quad(j\ge4,\ \text{even}).
$$
Ignore empty marked chains. Each available exponent $e$ receives weight at least $t^e$ by looking at the least positive member in its group. In a marked chain $p^j\sigma(p^j)$ divides $p^e\sigma(p^e)$ since $1+j$ divides $1+e$.

In the odd-target variant $t=1$ and all $e$ are even as $k$ and $\sigma(k)$ are odd. Use the single unmarked chain $\{0,2,8\}$ and marked singletons $j$ for every even $j\ge4$ other than 8 with $\delta_j=1$. All allowed exponents receive weight one.

Encode any unmarked choice by $j=0$ and put $\delta_0=1$, its combined weight. In the product cover discard every vector of marks $m=(m_p)_{p\in P}$ unless
$$
                \prod_{p\in P} p^{m_p}\sigma(p^{m_p})\mid n.  \tag{1}
$$
This preserves all coverage on the fiber by the divisibility just shown. Hence the fiber for the fixed small exponents is bounded by
$$
             t^{-M/2} Z,\qquad Z=\sum_{m\text{ obeys (1)}}\prod_p\delta_{m_p}.
$$
All sums of marks below use just the allowed indices, including zero. In fact for the general variant the sum is over the integer divisors of $n$ that are squares supported on $P$ whose product with their divisor sum divides $n$, with the displayed weights.

## 2. Ordered summation

For a permitted mark $j$ and any prime $p$ put $m_{pq}(j)=v_q(\sigma(p^j))$ for $q\in P$. In particular $m_{pp}(j)=0$. Fix an order $\pi$ on $P$, and for each vector in (1) put
$$
   d_q=a_q-\sum_{p\text{ before }q}m_{pq}(m_p),\qquad
   J_q=\sum_{p\in P}m_{pq}(m_p).
$$
Then $m_q\le d_q$ by (1).

Here is the useful summation rule. Suppose $L>1$, $g(j),b(d)\ge0$ for allowed marks and nonnegative capacities, and
$$
                  \sum_{j\le d}\delta_j L^{-g(j)}\le L^{d-b(d)}
                  \quad (d\ge0).                               \tag{2}
$$
For every order we have
$$
   \sum_{m\text{ obeys (1)}} \left(\prod_p\delta_{m_p}\right)
     L^{\sum_{q\in P}(a_q-d_q+b(d_q)-g(m_q))}\le L^A .             \tag{3}
$$
Indeed after division by $L^A$ the factor at a vertex $q$ is
$\delta_{m_q} L^{-g(m_q)-d_q+b(d_q)}$.
Given all preceding choices, $d_q$ is fixed and the sum of the factors over admissible continuations at this vertex is at most one by (2). Sum from the last vertex back to the first.

Write
$$
            w_p=\log\sigma(p^{m_p})/\log z,\qquad
            R_p=w_p-\sum_{q\in P}m_{pq}(m_p).
$$
We have $w_p\ge m_p$, $R_p\ge0$ and $\sum_p R_p\le M-A$ by (1). Indeed $R_p$ accounts for all small-prime factors at their logarithmic weights and for large-prime factors at their excess over weight one, with multiplicity.

## 3. Two opposite orders

Use $g(j)=j/2$, $b(d)=0$. Reversing the order replaces $a_q-d_q$ by $J_q-(a_q-d_q)$. Thus the sum of the two exponents in (3) is
$$
       \sum_q J_q-\sum_p m_p =\sum_p(w_p-m_p-R_p)\ge -(M-A).
$$
Cauchy–Schwarz gives $Z\le L^{A+(M-A)/2}\le L^M$. The coefficient is $\log L-\frac12\log t$.

Use $(t,L)=(0.699146,1.083283)$ in general and $(1,1.1566001)$ for odd targets. The required inequalities (2) are checked with exact rationals in [reverse1060.py](reverse1060.py). Direct substitution at even $d\le40$ suffices. For even $d\ge40$ the sum is bounded by $1+t^2/(L-t^2)$, which works already at $d=40$. Odd capacities use the same sum as the preceding even one.

## 4. Averaging over all orders

We charge a little extra for certain marks. In general use
$$
        t=0.6995,\quad L=1.08251,\quad \rho=19/200,\quad E=\{2,4\}.
$$
For odd targets use
$$
        t=1,\quad L=1.15475,\quad \rho=1/14,\quad E=\{4,6\}.
$$
Take $g(j)=j/2+2\rho\mathbf1_{j\in E}$ and write $d_0=d-(d\bmod 2)$. In the general case set
$$
      b(d)=d-d_0+\tfrac{11}{20}(d_0-4)_+,
$$
and for odd targets set
$$
      b(d)=d-d_0+\tfrac25(d_0-4)\mathbf1_{d_0\ge8}.
$$
The same finite comparison proves (2), using the rational upper bounds $0.98505$ and $0.979655$ respectively on $L^{-2\rho}$ and clearing the powers in the right side. For even $d\ge40$ the right side is increasing, so the same tail check suffices.

Fix a vector of marks as in (1) and use a uniform random order. Let $r_q$ count the $p$ for which $m_{pq}(m_p)$ is odd. We claim
$$
            \mathbb E(a_q-d_q)=J_q/2,\qquad
            \mathbb E b(d_q)\ge\rho r_q.                       \tag{4}
$$
The first follows by reversing. For the second, the number $u$ of odd contributions arriving from vertices **later** than $q$ is uniform on $0,\ldots,r_q$. Then $d_q\ge u$ by (1), and $d_q$ has the parity of $a_q-J_q+u$. For $r=r_q$ the probability of odd $d_q$ is at least $r/(2r+2)$ if $r$ is even and equals $1/2$ otherwise. Add to this lower bound the uniform average over $0\le u\le r$ of the nondecreasing second term of $b(u)$. This gives (4) by the rational tests through $r=40$. For $r\ge40$ that term alone is at least $(2/5)(u-7)$, of mean $(2/5)(r/2-7)>\rho r$.

We next show, uniformly in the vector of marks, that
$$
  \sum_p\left[\tfrac12(w_p-m_p+R_p)+
       \rho\,\#\{q\in P:m_{pq}(m_p)\text{ odd}\}\right]
          \ge 2\rho\#\{p:m_p\in E\}-o(M).                      \tag{5}
$$
The proof is in Section 5. Assuming it, the expected exponent in (3) is at least
$$
 \sum_p\left[\tfrac12(w_p-m_p-R_p)-2\rho\mathbf1_{m_p\in E}\right]
      +\rho\sum_q r_q
 \ge -\sum_p R_p-o(M)\ge -(M-A)-o(M).
$$
By convexity of $L^x$, averaging (3) now gives $Z\le L^{M+o(M)}$. This proves the advertised coefficients.

## 5. Few exceptional square factors

In (5) all terms on the left are nonnegative. Suppose $m_p=e\in E$ and the summand is below $2\rho$. Since $4\rho\le 2/5$, both $w_p-e$ and $R_p$ are nonnegative with sum below $2/5$. Their difference is an integer, so they coincide and are each below $1/5$. The sum of the large-prime multiplicities in $\sigma(p^e)$ is exactly $e$, an even integer. If any multiplicity is odd then at least two are odd, contrary to the assumed deficit. Therefore
$$
 z<p<z^{1+1/(5e)},\qquad
   1+p+\cdots+p^e=D y^2,\qquad 1\le D< z^{1/5}
$$
with $D,y$ integers, taking $D$ to be the full small-prime part.

Here is an elementary uniform count, without primality restrictions. Put $e=2k$, $1\le k\le3$, and on $x\ge z$ let
$$
          F(x)=D^{-1/2} x^k(1+x^{-1}+\cdots+x^{-2k})^{1/2}.
$$
Then $F^{(k+1)}(x)=O(z^{-k-2})$ uniformly. Indeed the convergent Taylor expansion in $x^{-1}$ for $x$ sufficiently large starts with a polynomial of degree $k$ and then terms of degree at most $-1$, differentiable termwise there.

In an interval of length $z^{1/3}$ consider $k+2$ distinct integer arguments at which $F$ is integral. The determinant with rows $(1,x,\ldots,x^k,F(x))$ is an integer of absolute value
$$
             O\left(z^{(k+1)(k+2)/6-k-2}\right)=o(1).
$$
This follows from the divided-difference formula, namely the Vandermonde determinant times $F^{(k+1)}(\xi)/(k+1)!$. Thus all such points lie on a common polynomial of degree at most $k$ by interpolation, or there are at most $k+1$ points. A polynomial of degree at most $k$ can agree with $F$ at most $2k$ times since $1+x+\cdots+x^{2k}$ has only simple complex roots and cannot be $D$ times a polynomial square.

The number of exceptional arguments, summed over the three possible $e$ and all $D$, is therefore $O(z^{1/5+11/10-1/3})=O(z^{29/30})=o(M)$. Each loses at most $2\rho$. This proves (5).

## Checks

Run the following in this directory with Python 3.9 or later.

    python3 -IB reverse1060.py

The finite checks concern the local inequalities and the elementary parity average. They do not check the asymptotic proof.
