# Runs of pairwise coprime consecutive divisors

For $r\ge2$ let $f_r(n)$ count the runs of $r$ consecutive divisors
of $n$ in increasing order that are pairwise coprime. Count each run
by its starting position, allowing overlaps. This is the function of
[Erdős and Tenenbaum, pp. 289–290](https://www.renyi.hu/~p_erdos/1989-37.pdf#page=5).
Let $g_r(k)$ be its maximum for squarefree $n$ with $k$ prime factors,
and $\gamma_r=\lim_{k\to\infty}g_r(k)^{1/k}$, whose existence is
proved in [longlimit.md](longlimit.md). Thus $g_2=g$. Write
$d=r+1$ and $H(b)=-b\log b-(1-b)\log(1-b)$.

We have
$$
      d^{1/d}\le\gamma_r\le \exp H(1/d)=\frac{d}{r^{r/d}},
        \qquad\text{so}\qquad
      \log\gamma_r\sim\frac{\log r}{r}\quad(r\to\infty).         \tag{1}
$$
The finite estimates below give the same bounds for the lower and
upper limits independently of the existence proof. For small $r$ the
lower construction need not be optimal. For instance [overlap.md](overlap.md)
is stronger for pairs.

## 1. One omitted choice at each digit

For $t\ge1$ put $L=1+d+\cdots+d^{t-1}$. We show
$$
                      g_r(dt+r)\ge L+1.                         \tag{2}
$$
As in [limit.md](limit.md), it suffices to construct positive integer
weights with distinct subset sums and count runs of $r$ pairwise
disjoint subsets. Scaling by the number of atoms and applying
Bertrand's postulate realizes their order by prime logarithms.

Use $t$ ordinary groups of $d$ atoms, labelled $(j,a)$ with $0\le j<t$,
$0\le a<d$. Define the **leading** weights
$$
           w_{j,a}=B(d+1)^j+a d^j,\qquad
           B=1+\binom d2 L .
$$
The total of all the second terms is $B-1$, so the quotient by $B$
of any ordinary sum records the group sizes in radix $d+1$. Put
$J=\sum_{j<t}(d+1)^j$. For each $0\le Y<d^t$, precisely one ordinary
subset has leading sum $BJ+Y$. It takes one atom in each group,
labelled by the corresponding base-$d$ digit of $Y$.

Let $S$ be the sum of all ordinary leading weights. Take $r$ special
atoms of leading weights
$$
                  H_0-iL\quad(0\le i<r),\qquad
                  H_0=1+S+2(r-1)L.
$$
Subsets with exactly one special atom have leading sum in
$[H_0-(r-1)L,H_0+S]$. This interval lies strictly above ordinary
sums and strictly below sums with at least two special atoms.
Give the $dt+r$ atoms distinct indices $h=0,\ldots,dt+r-1$ and
replace each leading weight $w$ by
$$
                        2^{dt+r}w+2^h.
$$
All subset sums are now distinct, and each leading value still forms
a consecutive block.

For $0\le X\le L$, the leading value $H_0+BJ+X$ occurs exactly
$r$ times. With special atom $i$ it requires the unique ordinary
choice at
$$
                   Y_i=X+iL\le rL=d^t-1 .
$$
It remains to check that these choices are pairwise disjoint.
Writing $x_j$ for digit $j$ of $X$, the corresponding digit of
$Y_i$ is the reduction modulo $d$ of
$$
             x_j+i+c_i,\qquad
             c_i=\left\lfloor
                  \frac{(X\bmod d^j)+i(1+d+\cdots+d^{j-1})}{d^j}
                 \right\rfloor .
$$
At $j=0$ the inner sum is empty. The carries $c_i$ are nondecreasing
in $i$ and lie in $\{0,1\}$, since $i<r=d-1$. The unreduced digits
are therefore strictly increasing, with span at most $r<d$. Their
reductions remain distinct. This holds at every digit, so the $r$
subsets in the block are pairwise disjoint. The $L+1$ choices of $X$
prove (2).

Adjoining larger primes one at a time, each larger than the product
so far, preserves these runs. Taking $t=\lfloor(k-r)/d\rfloor$ gives
$g_r(k)\gg_r d^{k/d}$, proving the lower bound in (1).

## 2. The endpoint and complementary labels

For a fixed $n$ consider all counted runs. Give each run $d$ divisor
labels, namely its $r$ entries and $n$ divided by their product.
The last is an integer by pairwise coprimality. For every fixed
position the labels are distinct across runs, since each entry
strictly increases with the start and the last label strictly decreases.

For $n=\prod_p p^{e_p}$ choose any $u_p>0$ and give each divisor
$a$ weight $\prod_{p\mid n}u_p^{v_p(a)}$. The product of weights of
all $d$ labels on one run is $\prod_{p\mid n}u_p^{e_p}$.
By Hölder's inequality applied to the $d$ columns of weights, using
the injectivity just proved, we get
$$
 f_r(n)\le\prod_{p\mid n}
       u_p^{-e_p/d}(1+u_p+\cdots+u_p^{e_p}).                   \tag{3}
$$
For squarefree $n$ set $u_p=1/r$. This gives $g_r(k)\le e^{kH(1/d)}$.
One can also save a polynomial factor at fixed $r$. Every run has
a label of size at most $k/d$ as a subset of the primes, whence
$$
            g_r(k)\le d\sum_{j\le k/d}\binom{k}{j}
                    \ll_r k^{-1/2}e^{kH(1/d)}
$$
by a geometric sum and Stirling's formula. Finally the logarithms of
the two bounds in (1) differ by $(r/d)\log(1+1/r)=O(1/r)$.

For the size-constrained problem, (3) also shows, for every fixed $r$,
$$
 \limsup_{x\to\infty}
 \frac{\log\bigl(\max_{n\le x}f_r(n)\bigr)\log\log x}{\log x}
                       \le H(1/d).
$$
Indeed take $u_p=1$ for $p\le(\log x)^{1-\epsilon}$ and $u_p=1/r$
otherwise, with $0<\epsilon<1$ fixed. The first primes contribute
$O((\log x)^{1-\epsilon}\log\log x)$ to the logarithm. For the
remaining primes use $1+u+\cdots+u^e\le(1+u)^e$ and
$\sum e_p\le\log x/((1-\epsilon)\log\log x)$ over that range.
Let $\epsilon$ decrease to zero.

## 3. Checks

Run

~~~~
python3 -IB strings.py
~~~~

For small parameters the program sorts every actual subset sum, checks
each predicted block, tests disjointness and label injectivity, and
verifies both finite upper bounds. It also tests deeper carry sequences
directly and checks that removal of the group-size terms destroys
uniqueness.
