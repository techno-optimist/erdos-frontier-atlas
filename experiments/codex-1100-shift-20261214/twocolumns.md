# A two-column improvement for long runs

Use the notation of [strings.md](strings.md), with all logarithms
natural. For fixed $r\ge2$, put
$$
 a=\frac1{r+1},\qquad s=1-2a,\qquad \delta=\frac{s^2}{r^2},
 \qquad U_r=H(a)-\delta\left(\frac12-\frac1{2r}-\frac{2s}{r^2}\right).
$$
Then
$$
 \log\gamma_r\le U_r,\qquad
 \limsup_{x\to\infty}
   \frac{\log(\max_{n\le x} f_r(n))\log\log x}{\log x}
 \le U_r.                                                       \tag{1}
$$
This improves the elementary entropy upper bound by
$(1/2+o(1))/r^2$ as $r$ grows. The coefficient in parentheses is
positive for every $r\ge2$, since $s/r^2\le 1/12$. For $r=2$ the
separate results for pairs give stronger bounds.

## 1. An incidence count for two positions

Consider a family of counted runs on $k$ atoms. Each entry is
represented by a subset and has a real value equal to its weight
sum plus a constant fixed for its position in the run. The weights
of the individual atoms are the same in all positions. Assume that
the runs are disjoint as intervals of values and that the subsets
within a run are pairwise disjoint. Assume also that column sizes
are fixed throughout this family. Choose any two positions in order,
with subsets $A,B$ of sizes $u,v$. Suppose their positive difference
of values always lies in $[h,2h)$. If there are $M$ such runs then
for every $0\le l\le k-u-v$,
$$
 M\binom{k-u-v}{l}\le
    \sqrt{2\binom{k}{l}\binom{k}{u+l}\binom{k}{v+l}}.           \tag{2}
$$

For each run choose an arbitrary $l$-subset $D$ outside $A\cup B$.
Record $Y=A\cup D$, $Z=B\cup D$. These records recover $D$ by
intersection and then $A$, determining the run. Bin values of
$Y$ and $Z$, including the respective position constants, into
$[ih,(i+1)h)$ for integers $i$. For $Y$ in bin $i$, $Z$ lies in
bin $i+1$ or $i+2$. Write $m_i$ for the number of records with
$Y$ in bin $i$ and $y_i,z_i$ for the counts of distinct sets of
the corresponding sizes in bin $i$.

For fixed $D$ any one $Y$-bin permits at most one run. Indeed,
before adding $D$ the first values of the chosen pair are separated
by at least $h$, and adding $D$ translates all of them equally.
Consequently $m_i\le\binom{k}{l}$. Also
$m_i\le y_i(z_{i+1}+z_{i+2})$. Bounding by the geometric mean
and summing by Cauchy–Schwarz gives (2).

## 2. Reductions

For $g_r(k)$ use the integer weights bounded by $k^{k/2}$ from
[limit.md](limit.md), with zero position constants. Choose starts
in one residue class modulo $r$ to obtain runs disjoint as intervals.
Group by column sizes and choose the two smallest columns, breaking
ties by position. Their order in (2) is the original order. Group
once more by the power-of-two interval of their span. There are
$O(k\log(k+1))$ possibilities by the weight bound. The overall
loss is polynomial in $k$ for fixed $r$.

For $n\le x$, first group by the exponents in each of the $r$ columns
of all primes at most $(\log x)^{1-\epsilon}$ for fixed
$0<\epsilon<1$. This costs a factor
$\exp(O_r((\log x)^{1-\epsilon}\log\log x))$.
For each remaining $p^e\parallel n$ use $e$ atoms, all of weight
$\log p$. Exponent $j$ is represented by the first $j$ of them.
Thus the runs are still disjoint within each row, by coprimality,
and the fixed small-prime contributions are the position constants.
The new atom count is $k\le\log x/((1-\epsilon)\log\log x)$.
Choose a start residue class and group by sizes and span as above.
There are $O(\log x)$ dyadic span intervals since different
divisors have log gaps at least $1/x$ and at most $\log x$.
All extra grouping costs have logarithm $o_r(\log x/\log\log x)$.

In either reduction the complementary subset left after all $r$
columns are removed identifies the row. The sum of the $r$ values
strictly increases from one row to the next, and the position
constants are fixed. Write $c$ for the fraction of atoms in this
complement and $p=(u+v)/(2k)$. For $k>0$ the choice of columns gives
$c\le1-rp$. A bounded $k$ permits only a bounded number of rows
within a group.

## 3. Estimating (2)

Let $L=\log r$ and $p_0=a+\delta/(2rL)$. If $p\ge p_0$ then
$c\le a-\delta/(2L)$, and the complementary label gives
$$
          \log M\le kH(c)\le k(H(a)-\delta/2)
$$
by concavity and $H'(a)=L$.

For $p\le p_0$, put $s_0=1-2p_0=s-\delta/(rL)$. Since
$1/(rL)<3/4$ and $s/r^2\le1/12$, we have $s_0\ge15s/16$.
In particular $\delta<s_0$ and $p_0+\delta<1/2$.
Take $l=\lfloor\delta k\rfloor$ in (2). The uniform estimate
$\log\binom{n}{m}=nH(m/n)+O(\log(n+1))$ and concavity give
$$
 \frac{\log M}{k}\le
 H(p+\delta)+\tfrac12 H(\delta)
              -(1-2p)H\left(\frac{\delta}{1-2p}\right)+o(1).
$$
The right side without the error increases on $[0,p_0]$, since
$yH(\delta/y)$ increases for $y>\delta$. At $p_0$ use
$H(p_0+\delta)\le H(a)+(p_0+\delta-a)L$ and
$$
 H(\delta)\le\delta\log(1/\delta)+\delta,\qquad
 s_0H(\delta/s_0)\ge\delta\log(s_0/\delta)+\delta-\delta^2/s_0 .
$$
This gives the upper bound
$$
 H(a)-\delta\left(\frac12-\frac1{2r}
                  -\log(s/s_0)-\frac{\delta}{s_0}\right)+o(1).
$$
Finally $\log(s/s_0)\le\delta/(rLs_0)$, so the two last subtractions
together cost at most $(7/4)(16/15)\delta/s<2s/r^2$.
Thus $\log M\le (U_r+o(1))k$ in every case. Undoing the grouping
proves the first assertion of (1). For the second it gives
$U_r/(1-\epsilon)$ as an upper bound, and we let $\epsilon$ decrease
to zero.
