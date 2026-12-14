# All degrees from 11 through 23

For every integer $11\le n\le 23$ there are monic polynomials arbitrarily close to $z^n-1$, with all zeros simple and in the open unit disc, for which all paths joining distinct zeros in the open unit lemniscate have length exceeding two. The same holds for the one-dimensional Hausdorff measure of connected sets joining two zeros. These are further degrees for [Erdős problem 1041](https://www.erdosproblems.com/1041), already answered negatively by [ani in degree seven](https://www.erdosproblems.com/forum/thread/1041#post-8861).

There are also counterexamples in all degrees
$$
 n=m L 8^e,\qquad m\in\{11,13,14,15,16,17,18,19,20,21,22,23\},\qquad e=0,1,
$$
where $L$ is an arbitrary product with repetitions of $5,9,11,13,15,17,19,21,23$, including the empty product. The degree-12 proof here uses its middle coefficient so we exclude it from this latter assertion.

Use [twelve.md](twelve.md) for degree 12 and [evenpaths.md](evenpaths.md) for 14 and 16. The ten remaining starting degrees have the exact replay

~~~sh
python3 -IB interval.py
~~~

It requires only Python 3.9+ and [evenpaths.py](evenpaths.py) in the same directory.

## The checks

Follow the notation and inequalities of [the even starting degrees](evenpaths.md). For each table in [interval.py](interval.py) let $m$ be the dictionary key. In the lists $a,b,d,w$ a pair encodes a Gaussian integer divided respectively by $10^{14},10^{12},10^8,10^4$. Define
$$
 Q(T)=iT^m+\sum_{k=1}^{\lfloor(m-1)/2\rfloor}a_k T^k,
 \qquad P(e^{i\pi/(2m)}T)=Q(T).
$$
Thus $P$ is monic, with zero middle coefficient in even degree.

Use $\delta=10^{-10}$ and $r=.002$. At each of the $m-1$ listed centers $b$ let $e_j$ be the coefficients of $Q(b+t)$. The same disjoint-disc checks and linear Rouché comparison for $Q'$ as in Section 2 of the even-degree note give one simple critical point in each disc of radius $\delta$. Set $E=\sum_{j=1}^m|e_j|\delta^j$. The bounds $\Re e_0+E<-5\cdot10^{-12}$ hold except at the last center. At that center the replay verifies $\Re e_0-E>10^{-11}$ and
$$
 |e_2|(r-\delta)^2>2E+\Re e_0+
     \sum_{1\le j\le m,\ j\ne2}|e_j|(r+\delta)^j .
$$
Hence the last critical point $c$ has positive real critical level and $.1<|c|<.4$. On $|T-c|=r$ the comparison with $e_2(T-b)^2$ shows $|Q(T)-Q(c)|>\Re Q(c)$ and gives two interior zeros counted with multiplicity.

The two polygons start at the last center and follow the indicated bend lists $w$ in order, ending with $1.8 d_j$ and $3d_j$. On every segment the Bernstein test in Section 2 of the even-degree note proves $\Re Q>0$. Each $d_j$ is within $10^{-6}$ of a root $u_j$ of $iT^m-1$. The two roots are distinct. Throughout $|d-d_j|\le10^{-6}$ and $t\ge3$,
$$
             |Q(td)/t^m-1|<.1 .
$$
For this tail check the script applies the previous bound starting at $1.8$ to $(3/5)^m Q(5T/3)$. Consequently the exact tail directions are joined in the desired component.

## A common angle estimate

Choose $H$ an upper bound on $|u_1+u_2|$, by rounding up to the next hundredth after adding $2\cdot10^{-6}$ to $|d_1+d_2|$. The direct bound using the center and direction errors is
$$
           -\Re[c(\bar u_1+\bar u_2)]/|c|>.06+2H/m .
$$
Indeed replacing $c,u_1,u_2$ in the numerator by the last center and the two listed directions incurs less than $2\cdot10^{-6}$ error. We have $r<.02|c|$. The same threshold with the rotated center and directions holds for $P$.

Use [the multiplier argument](multipliers.md), [the nonvanishing calculation](near.md) and [the even-input rule](neutral.md). Each lift to degree $qm$ rotates the two directions together, preserving $H$, and changes the relative angle by at most $\pi/(2m)+o(1)$. Thus the normalized projection loss is at most $\pi H/(2m)+o(1)$, smaller than $2H(1-1/q)/m$ for small enough lift parameter since $q\ge5$. The new threshold $.06+2H/(qm)$ is preserved, and always exceeds the normalized slit loss $2r/|c|<.04$ by strict persistence. This also works if one conjugates the input. Each fixed finite sequence of lifts therefore admits the reciprocal construction and the [two-sheet proof](paths.md).

## How the examples were found

A useful numerical starting point in degree $m+2$ was to multiply the low part of the real polynomial in degree $m$ by $T+\lambda$ and then replace the leading monomial by $T^{m+2}$. We adjusted the low coefficients so the nonreal stationary points had real values. If $z$ is stationary, the derivative with respect to the real coefficient of $T^j$ of the imaginary part of its value is simply $\Im z^j$. This made small Newton corrections cheap. After multiplying by $i$, a linear inequality search for a real perturbation selected the required level signs. This heuristic gave, in particular, the starting data for degrees 18 and 22 from 16 and 20. It is not an inductive construction. No conclusion for all larger degrees follows from the observed interval.

Numerical path sampling alone produced a false positive in degree 15. At parameter $.018$ on the segment to the proposed bend $-.1544-.1344i$, the exact real part is below $-10^{-11}$. The replay checks this failure separately. The proved path uses $-.16-.1344i$.
