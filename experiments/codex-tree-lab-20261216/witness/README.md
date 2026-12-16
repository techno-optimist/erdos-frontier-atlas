# Consecutive breaks in explicit trees of maximum degree three

A **break** at rank $k$ means $i_{k-1}i_{k+1}>i_k^2$, where $i_j$ counts independent sets of size $j$. The following individual trees have whole runs of breaks. Each run has a strict log-concavity inequality at both neighboring ranks. Thus these blocks cannot be extended at either end. The check leaves open what happens elsewhere in the coefficient list.

Start from a path of **eight vertices** rooted at an endpoint. Repeat $h$ times the operation of joining a new root to two copies of the current rooted tree, using a fresh edge to each old root. Finally join a center to three disjoint copies of the current tree by their roots. Its order is $27\cdot2^h-2$ and its independence number is $14\cdot2^h-1$. The checker also computes these recursively.

| Height | Vertices | Independence number | First break | Last break | Consecutive breaks |
|---:|---:|---:|---:|---:|---:|
| 12 | 110590 | 57343 | 53583 | 53599 | 17 |
| 13 | 221182 | 114687 | 107153 | 107197 | 45 |
| 14 | 442366 | 229375 | 214327 | 214409 | 83 |
| 15 | 884734 | 458751 | 428640 | 428787 | 148 |
| 16 | 1769470 | 917503 | 857349 | 857596 | 248 |
| 17 | 3538942 | 1835007 | 1714677 | 1715089 | 413 |
| 18 | 7077886 | 3670015 | 3429541 | 3430210 | 670 |
| 19 | 14155774 | 7340031 | 6859047 | 6860131 | 1085 |
| 20 | 28311550 | 14680063 | 13718578 | 13720317 | 1740 |
| 21 | 56623102 | 29360127 | 27437092 | 27439871 | 2780 |
| 22 | 113246206 | 58720255 | 54875420 | 54879841 | 4422 |
| 23 | 226492414 | 117440511 | 109750715 | 109757733 | 7019 |
| 24 | 452984830 | 234881023 | 219504545 | 219515656 | 11112 |
| 25 | 905969662 | 469762047 | 439008832 | 439026399 | 17568 |

## Explore the ratios

[A slower fall](fall.html) shows all fourteen heights offline. The [independent integer replay](stride.md) checks the page data and proves that every step in each listed block reduces the count by a factor strictly between 78 and 80. This fast decrease is compatible with an increasing ratio of consecutive counts.

## Replay

[conditional.cpp](conditional.cpp) requires a C++17 compiler supporting unsigned 128-bit integers, such as Clang or GCC. From this folder the fast build checks all fourteen rows in a few seconds on a recent laptop.

~~~
c++ -std=c++17 -O3 -DUSE_NTT conditional.cpp -o conditional-fast
./conditional-fast 25
~~~

A shorter implementation of the convolution uses only direct multiplication. It supports heights 12 through 22.

~~~
c++ -std=c++17 -O3 conditional.cpp -o conditional
./conditional
./conditional 22
~~~

The default runs through height 16. The direct replay up to 22 can take about a minute. Each output line records a row that has passed, with a uniform error in units of $2^{-b}$ for the reported bit count $b$. The code first checks the fixed-point arithmetic and the exact two-vertex path distribution. At each reported height it checks every interior sign and both opposite exterior signs. An undecided inequality fails the run. All checks stay active in optimized builds.

## Why normalized probabilities are enough

Use $\lambda=7932290571/100000000$ for direct multiplication and $\lambda=149603/1886$ for the fast build. Both are exact rationals. Draw an independent set with probability proportional to $\lambda$ to the power of its size. Write $P_k=i_k\lambda^k/Z$, where $Z$ is the sum of the weights. The signs of $P_{k-1}P_{k+1}-P_k^2$ and $i_{k-1}i_{k+1}-i_k^2$ agree exactly, since both products in the first expression carry $\lambda^{2k}/Z^2$. Each chosen $\lambda$ places appreciable probability near the requested ranks. No calibration assumption or limiting theorem is needed.

Keep the root vacancy probability $b$, the ordinary size distribution $T$, and the size distribution $A$ conditional on the root being vacant. Write $*$ for convolution and $S$ for the shift adding one to the size. Upon attaching a fresh root to $d$ copies the recursions are

$$
 b'=\frac1{1+\lambda b^d},\qquad
 A'=T^{*d},\qquad
 T'= b'A'+(1-b')\, S(A^{*d}).
$$

Indeed a vacant root leaves the copies unrestricted. Choosing it forces all their roots vacant and increases the size by one. Start from a formal empty branch with $b=1$ and both rows concentrated at zero. Eight steps with $d=1$ build the path, $h$ steps with $d=2$ build the branches, and one step with $d=3$ supplies the center. The two maximal sizes, unrestricted and given vacancy, obey the same alternatives with addition and maximum replacing convolution and mixture.

## A pointwise error independent of the missing mass

Let $U=2^{92}$ in the direct build or $2^{108}$ in the fast build. All probability entries are represented in units of $1/U$. For a true distribution $P$ store a nonnegative integer row $a$ with $\sum a_j\le U$ and a bound $e$ satisfying $|UP_j-a_j|\le e$ for **every integer** $j$. Outside the stored interval take $a_j=0$. Trimming zeros from the ends changes nothing in this statement.

- For rows $a,c$ approximating $P,Q$ with errors $e_a,e_c$, the exact convolution of the two represented rows in probability units differs from $P*Q$ by at most $(e_a+e_c)/U$ at each rank. Expand the difference as $(a/U-P)*Q+(a/U)*(c/U-Q)$ and use $\sum Q_j=1$, $\sum a_j/U\le1$. In the direct checker each product $a_i c_j/U$ is rounded down before addition. The number of products at a given rank is at most the length of the shorter row. Add that length to $e_a+e_c$, counting a doubled off-diagonal contribution twice. The fast build uses [four exact modular transforms](transform.md) and rounds once per output rank instead, adding just one unit to $e_a+e_c$. Either rounded row still has sum at most $U$.
- Bound $Ub$ between integers by an interval. Multiply endpoints outward for $b^d$, using the floor and the floor plus one, capped above by $U$. The map $z\mapsto1/(1+\lambda z)$ decreases. Apply it to opposite endpoints by long division giving rigorous floor and ceiling bounds on $Ub'$.
- For a mixture use the integer midpoint $m$ rounded down of this new interval and radius $r$ equal to the upper endpoint minus $m$. Mixing the rows at the exact weight incurs at most the larger row error in these units. Changing the weight to $m/U$ costs at most $r$ more because two probability entries differ by at most one in modulus. Rounding down each of the two products costs at most two more. Equivalently change the weight on the true rows first and then mix the approximations. The resulting row still has sum at most $U$.

For a candidate break, lower both outer entries by $e$ and raise the middle one by $e$. Require both reduced outer entries positive. A strict product inequality with those worst-case entries proves the break. Reverse the choices for strict log-concavity and check that the reduced middle entry is positive. The code compares products after applying the same nondecreasing floor division by $U$ to both sides. A strict result survives removal of that floor.

## Arithmetic range

The multiplication routine splits each operand into two pieces. With $B=\sqrt U$, write $a=xB+u$ and $b=yB+v$ with low digits $u,v<B$. Then

$$
 \left\lfloor\frac{ab}{U}\right\rfloor
 =xy+\left\lfloor \frac{xv+yu+\lfloor uv/B\rfloor}{B}\right\rfloor.
$$

All operands are below $2U$, so even the intermediate sums fit in 128 bits. Row sums and convolution partial sums are bounded by $U$ by nonnegativity and the mass invariant. For an activity $a/b$, the code checks $(a+b)U<2^{127}$ and $(2a+b)U<2^{128}$ at compile time. A doubled remainder in long division is therefore below $2^{128}$ and the products in the two-vertex check are also below $2^{128}$. Every stored error is checked below $U$ and a single update adds only a bounded number of such values and a row length. All tested orders are below $2^{30}$, well inside the rank type. The [modular arithmetic note](transform.md) checks the arithmetic range for the fast convolution separately.

This certificate uses only integer operations. Its finite inequalities are independent of any proof about an infinite sequence of heights.
