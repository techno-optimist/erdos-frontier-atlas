# Exact modular multiplication of probability rows

The fast build of [conditional.cpp](conditional.cpp) uses [modular.hpp](modular.hpp) for each convolution. The [conditional-law proof](README.md) is unchanged, except that $U=2^{108}$ and an exact integer convolution is divided by $U$ **after** all products at a rank are summed. Thus each convolution adds just one unit of pointwise rounding error.

## Four separate rings

The input rows contain nonnegative integers each summing to at most $U$. Every coefficient of their ordinary polynomial product lies between zero and $U^2=2^{216}$. The code uses four explicit moduli $p,q,r,s$, each strictly between $2^{62}$ and $2^{63}$. Their product exceeds $2^{248}$. The inverse checks for $p$ modulo $q$, $pq$ modulo $r$, and $pqr$ modulo $s$ certify the coprimality needed for unique reconstruction. No primality assumption enters.

For each modulus $m$ the program verifies $m\equiv1\bmod 2^{30}$ and a root $\omega$ with $\omega^{2^{29}}=-1\bmod m$ by repeated squaring. For any required power of two $n\le2^{30}$, use $w=\omega^{2^{30}/n}$. Thus $w^n=1$ and $w^{n/2}=-1$ for $n\ge2$. All these elements are units. The inverse of $n$ is checked by multiplication.

Pad the two inputs to the same power of two $n$ at least the product length. A forward radix-two transform evaluates the polynomial at $w^j$, in bit-reversed order. Indeed for each pair of coefficients $a,b$ with indices $i,i+n/2$, its contribution at $w^{2j}$ is $(a+b)(w^2)^{ij}$, and at $w^{2j+1}$ is $(a-b)w^i(w^2)^{ij}$. Recurse on the two halves with $w^2$. The length-one transform is the identity. Reversing the stages replaces each such output pair $c,d$ by $c+d w^{-i}, c-d w^{-i}$, recovering $2a,2b$. The total factor $n$ is divided out once at the end. Since evaluating a product multiplies the values and the product fits in the padded length, this inverted pointwise product is the ordinary convolution modulo $m$.

## Arithmetic in a ring

For speed each residue is stored multiplied by $R=2^{64}$ modulo $m$. The checker verifies $km=-1\bmod R$ for its precomputed $k$. To multiply encoded residues $a,b<m$, set $t=ab$, $j=tk\bmod R$. Then $t+jm$ is divisible by $R$ and $(t+jm)/R\equiv ab/R\bmod m$. This preserves the encoding. The quotient is below $2m$, so at most one subtraction of $m$ is required. Multiplying an ordinary input by $R^2\bmod m$ with the same routine encodes it. Multiplying the final transformed values by the ordinary inverse of $n$ decodes them while removing the inverse-transform factor.

The only intentional wraparounds are the unsigned arithmetic modulo $2^{64}$ used to obtain and apply $k$ and low-limb extractions. The sum $t+jm$ is below $2^{126}+2^{127}<2^{128}$. Two reduced residues sum to less than $2^{64}$. The order and inverse checks use ordinary 128-bit products and division.

## Recovering the scaled coefficient

Let $a,b,c,d$ denote the four ordinary residues of one coefficient. The routine computes the unique mixed-radix expansion
$$
 e=(b-a)p^{-1}\bmod q,\qquad L=a+pe,
$$
$$
 f=(c-L)(pq)^{-1}\bmod r,\qquad
 g=(d-L-pqf)(pqr)^{-1}\bmod s .
$$
The result $C=L+pq(f+rg)$ lies in $[0,pqrs)$ and has the four required residues. Since the exact coefficient is in that range, it equals $C$.

To obtain $g$, the code forms $L+pqf$ split at bit 64 and reduces the pieces modulo $s$. The two factors $pq$ and $f+rg$ in the final expression are each below $2^{126}$ and their high 64-bit limbs are below $2^{62}$. Schoolbook multiplication in base $2^{64}$ therefore needs at most two products below $2^{126}$ plus two carries below $2^{64}$ in the middle column. The low column is at most $(2^{64}-1)^2+(2^{64}-1)<2^{128}$. The high column is below $2^{124}+2^{64}$. All intermediate columns fit. The checker keeps the high bits corresponding to $\lfloor C/2^{108}\rfloor$. In particular the result fits since $C\le2^{216}$.

The modular smoke tests compare both self-convolution and mixed convolution with direct multiplication on small rows chosen to have exact scaled products. The two builds also check overlapping blocks at heights 12 through 22 using different rational activities and precision.
