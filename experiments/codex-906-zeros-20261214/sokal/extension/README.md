# Three tests for two real exponents

Which powers of the two normalized zeros have only nonnegative coefficients?
[Three inequalities](cone.md) give a proposed necessary and sufficient test for **all** pairs of real exponents, including negative ones. The first comes from the singularity at 1, the second from degree 1 and the last from degree 6. The same calculations give an exact cone for nonnegative logarithmic coefficients.

The reciprocal laws also have [explicit crossing sets and an ordered optimal coupling after size biasing](three.md). The mass and tail ratios both approach their limiting value from above. [One more Airy term](asymptotic.md) gives the first correction for each ratio and the eventual signs of every fixed order of differences.

These arguments use the [second-zero result](../ratio/README.md), including the [derivative estimates](../ratio/estimates.md). From this directory run `python3 -IB replay.py` in addition to the base checks. The two C++ tests must each reject a displaced second zero before their unmodified runs count. The Python scripts check the finite coefficients, an alternative rational certificate and both new exterior inequalities. The direct sampling script is only a numerical diagnostic.

## Independent checks of the inputs

The following commands use only the standard Python library, from this directory.

    python3 -IB controls.py
    python3 -IB direct.py
    python3 -IB alternate.py

The first checks the finite series by a different formula. For $W=qZ_2=2+u$, divide the zero equation by $W/2$ to obtain
$$
 u=-2q/(2+u)-2\sum_{k\ge3}(-1)^k q^{b_{k-1}}(2+u)^{k-1}/k!.
$$
Use a dummy variable multiplying the right side and ordinary Lagrange inversion for $2/(2+u)$. Apply the same method to $Z_1-1$ and multiply, giving positive coefficients of $F$ through degree 41 and strictly negative coefficients of $M$ in degrees 3 through 40 and zero at degree 2. I also extracted the connected graph polynomials via deletion of the component containing label 1. Applying the binomial and logarithm series directly agrees with the cumulant implementation through order 13, degree 32. At degree zero its first table is the negative constant of $A_n$, hence $-1$ instead of the probability zero. This harmless convention is excluded from the positivity checks.

The second script is a numerical diagnostic. At 817 dyadic parameters $t$ from 0 to 128 it follows both roots from $q=-1$ by Newton's method on the defining series. It computes $(z\partial_z)^j E_q$ up to $j=6$ by summing that series in fixed point. The identity $D E_q=((z\partial_z)^2-z\partial_z) E_q/2$ and implicit differentiation in the log of the root give $D^2F,D^3M$ directly. This avoids both integration and local log-polynomial approximations. The two minimum corrected differences in this sample were approximately 0.11091 and 0.52103. The small-arc tests in the sample gave scaled lower values 0.13757 and 2.58417.

## Another exterior certificate

The third program checks the entire exterior arc by rational bounds on 244 closed intervals. It reads only the polynomial proposals and prescribed corrections from the supplied code, and uses the same two boundary counts for identification. It changes the truncations, rounding scheme and tolerances, and, importantly, checks the **combined Taylor expansion** of each corrected derivative to preserve cancellations with the trigonometric correction. The following details supplement the shared analytical estimates of [the root model](../ratio/estimates.md).

1. The real arc variable is $v$ with $q=q_0 e^{idv}$ as there. All components use scale $S=2^{192}$. Expand each retained exponential times its initial coefficient through degree $J=36$ by differentiating the exponential, rounding each coordinate to nearest at scale $S$. If the exponent is $P$ with $P(0)=0$, the only assumption for rounding is $\|P'\|\le32$ in coefficient one-norm. This gives absolute error at most $2\binom{J+32}{32}/S<2^{76}/S$ per coefficient, including the initial rounding. The factor $2^{76}/S$ is called `errunit`.
2. For the $k\le64$ moments take Cauchy radius 7 for the tail in $v$. Use the majorant $2^{\lceil 3\sum 7^j\|P_j\|/2\rceil}$ for each retained exponential. The $i$-th derivative costs a Taylor tail factor $2(J+1)^i/7^{J+1}$ for $0\le i\le3$, since the ratio of successive majorants is below $1/2$. All higher $k$ together cost at most $2\cdot65^{2i+a}8^{65}/65!$ for derivative order $i$ in $v$ and $a$ in the correction, $i+a\le4$. Indeed $d\le1/64$, and for $k\ge65$ the exponent derivatives in $v$ are bounded by $k^2/32,k,k$ respectively. Thus the exponential derivative factors cost at most $k^{2i}$ there. The remaining geometric ratio is below $1/2$.
3. Use $2^{52}$ as the higher-derivative bound on each correction disk, since $5\cdot 8!e^{8e}<2^{52}$. Require the disk radius times this bound below one quarter of the lower bound for the slope at zero, and use three quarters of that lower bound at the corrected point. Rouché and implicit differentiation are as in the original root model. All radius, branch identification and winding tests are applied to the new enclosures.
4. For the final tests put $h=2,3$ respectively. Represent the target as $G=C\exp(P+E)$ where $C,P$ are the modeled constant and logarithmic polynomial, and $E$ is the logarithmic root correction or difference of corrections. For $\eta_2$ include the extra term $-idv$ in $P$. Put $n=\|P\|$, $x,y,w$ the norms of its first three derivatives, and $t,X,Y,W$ the corresponding four upper bounds for the perturbation $E$. Require $n+t<1$. With
$$
 H_2(x,y,w)=x^2+y,\quad H_3(x,y,w)=x^3+3xy+w ,
$$
the error in the $h$-th $v$ derivative on replacing $G$ by $Ce^P$ is at most
$$
 \|C\|\frac{H_h(x+X,y+Y,w+W)-H_h(x,y,w)+t H_h(x,y,w)}{1-n-t}.
$$
This follows by the product rule and $|e^E-1|\le t e^t$. Expand $Ce^P$ independently by the nearest-integer recurrence and use the same Cauchy and coefficient errors as above. For the first inequality retain the real part of the second derivative. For the second retain minus the imaginary part of the third derivative for $\eta_2$ and subtract $10/9$ times the same for $\eta_1$, adding absolute errors with those weights. The resulting quantities equal $-d^2\Re D^2 F$ and $d^3\Re D^3M$ up to the preceding errors. Add each prescribed trigonometric correction multiplied by $d^h$, using its degree-five Taylor polynomial at $v=0$ and error $d^h\sum_j |c_j|(jd)^6/720$ for correction coefficients $c_j$. Accept exactly when the real constant term of this combined polynomial exceeds the sum of the other absolute coefficients and all errors.

The numbers of accepted intervals between successive first-radius knots were 122, 42, 28, 18, 8, 8, 6, 4, 4 and 4. Every bisection checks both closed children. The dyadic subdivision begins at the first-radius knots and uses monotonicity of both radius contours.
