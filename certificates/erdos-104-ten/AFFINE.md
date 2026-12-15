# An integer certificate for the remaining order

Use the signed unit labels $u_i$, with $u_{-i}=-u_i$. The order here is zero-based 78, whose first labels are $5,-6,3,-4,2$. Append the negated order to get one full turn. Write
$$
 H(a,b)=-\log_2\frac{|u_a-u_b|}{2}
$$
for distinct directions. In particular $H(a,-a)=0$. The noncancellation checks for the six-term rows ensure that each chord used below has positive length. Directions in the full order may still tie.

## A linear inequality from a balanced six-term relation

Take six signed labels $a,b,t,x_1,x_2,x_3$ and signs $s_y\in\{-1,1\}$ for which
$$
 \sum_y s_y=0,\qquad \sum_y s_y u_y=0.
$$
Choose arguments $\theta_y$ nondecreasing along the full order on one turn. The affine functional
$$
 L(u_y)=\cos((\theta_a-\theta_b)/2)-
         \cos(\theta_y-(\theta_a+\theta_b)/2)
       =2\sin((\theta_y-\theta_a)/2)\sin((\theta_y-\theta_b)/2)
$$
vanishes at $a,b$. Its value is negative strictly between these two positions and positive outside them, provided $y$ differs in direction from both endpoints. This condition is checked for $t,x_1,x_2,x_3$. The formula also covers coincident endpoints. Since $\sum s_y L(u_y)=0$, if the term at $t$ has the opposite sign to all three other nonzero terms then
$$
 \sum_{i=1}^3 2^{-D_i}=1,\qquad
 D_i=H(a,x_i)+H(b,x_i)-H(a,t)-H(b,t).
$$

For nonnegative integer weights $w_i$ with positive sum $m$, weighted AM–GM applied to $m2^{-D_i}/w_i$ with weights $w_i/m$, omitting zeros, yields
$$
 \sum_i w_iD_i\ \ge\ m\log_2 m-\sum_{w_i>0}w_i\log_2 w_i.
$$
Indeed the corresponding arithmetic mean is at most one. Each certificate entry supplies integers $q>0,h\ge0$ and verifies the exact comparison
$$
 2^h\prod_{w_i>0}w_i^{q w_i}\le m^{q m}.
$$
Thus $3q\sum_i w_iD_i-3h\ge0$. The harmless factor three matches the scaling of the original log equalities. No floating-point logarithm is evaluated.

## Equalities combined with the inequalities

For each noncancelling zero sum of six unit complex numbers $z_i$, let $e_j$ be their elementary symmetric functions. Since $e_1=0$ and $e_5=e_6\overline{e_1}=0$, subtracting the root polynomial at $z_i$ from its value at $-z_i$ gives
$$
 \prod_{j\ne i}(z_i+z_j)=e_3z_i^2.
$$
The five log equalities for a row equate $\sum_{b\ne a}H(a,-b)$ at each label after the first to its value at the first label. The signs of the stored multipliers use later minus first.

The two further relations have $2(u_a+u_b+u_c)+u_d-u_f=0$, with $(d,f)=(11,-16),(17,20)$ and $(a,b,c)=(2,-5,-13),(2,-5,10)$ respectively. The triple identity
$$
 \big|\,|u_a+u_b+u_c|^2-1\,\big|
   = |u_a+u_b|\,|u_a+u_c|\,|u_b+u_c|
$$
follows by expanding the norm and using the cosine addition formula. The left side equals $|u_d+u_f|^2/4$. The nonzero factors on the right imply $u_d+u_f\ne0$. Consequently
$$
 2H(d,-f)-H(a,-b)-H(a,-c)-H(b,-c)+3=0.
$$

## Checking the sign of the resulting linear combination

For completeness, the nonnegative arc decomposition used here follows from Ptolemy. For strictly ordered directions $v_i$ in the full turn, put $v_{i+n}=-v_i$, with $n=20$, and use $H_{ij}$ for their log chords. To every contiguous block $[i+1,j]$ of length $2\le j-i<n$ assign the weight
$$
 H_{i+1,j}+H_{i,j+1}-H_{i,j}-H_{i+1,j+1}\ge0,
$$
where the inequality is Ptolemy for $i,i+1,j,j+1$. A block of length $n$ gets weight $H_{i+1,j}\ge0$. Identify blocks differing by a half-turn. The sum of weights of blocks containing a given nonantipodal pair along its shorter arc is the log chord of the pair. This follows by telescoping the two differences, starting with pairs separated by $n-1$ steps where just one length-$n$ block contributes.

The checker forms a nonnegative combination of the 16 inequalities above plus a signed combination of the equalities, so its value must be nonnegative. For each of the $20\cdot19=380$ blocks it sums the resulting coefficients on all unordered pairs in that block. All 380 sums are nonpositive, 157 strictly negative. Therefore the variable part is nonpositive by the arc decomposition. This remains true with ties by approximating the order by strict orders preserving antipodes. Only log chords known finite enter the final combination. The approximants need not satisfy any of the incidence equations. The constant term is $-2124123310778302508711129352$, a contradiction.

## Replay

The function `affine.verify(order,W,rows,blocked)` runs inside `verify.py`. The file `affine.json` lists the 255 signed multipliers for the sorted six-term rows (five per row), then the two extra multipliers. Each of its 16 inequality entries contains the nonnegative multiplier, ordered six labels, their signs, three weights and $h$. All use $q=30$.
