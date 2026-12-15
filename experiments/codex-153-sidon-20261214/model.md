# A limitation of two-point tests

This model concerns a relaxation of the Sidon gap problem. It does **not** supply a Sidon set. It shows why macroscopic limit densities and all leading two-point transfer constraints, including positivity of the correlation matrices, are compatible with bounded mean squared gaps.

Put
$$
 f(x)=\tfrac35\big(x^{-1/4}+(1-x)^{-1/4}-1\big)\quad(0<x<1),
$$
extended by zero. It is a probability density in $L^2$. Fix $\delta\ge\|f\|_2^2$, even equality. Write $D=\lfloor\delta n^2\rfloor$, $t=n(n+1)/2$, $g=f*f$, $h=f*\tilde f$ with $\tilde f(x)=f(-x)$. There are sets
$$
 S\subset[0,2D]\cap\mathbb Z,\qquad
 E=-E\subset([-D,D]\cap\mathbb Z)\setminus\{0\}
$$
such that $0,2D\in S$, $D\in E$, $|S|=t$, $|E|=n(n-1)$ and all the following properties hold as $n\to\infty$.

* The uniform laws on $S/D$ and $E/D$ converge weakly to $g(x)\,dx$ and $h(x)\,dx$.
* For all nonzero integer shifts simultaneously,
$$
 \max_{k\ne0}|4N_k(S)-N_k(E)|=O(n\sqrt{\log n}).
$$
* The sum of the squared consecutive gaps of $S$ is $O(n^2)$.

One may also prescribe any $O(n)$ sites in advance to belong to the two sets, respecting the displayed ambient sets and symmetry. Thus large numbers of rigidly specified individual sites need not obstruct this relaxation.

## Construction

Let $p=g/(2\delta)$ and $q=h/\delta$, so $0\le p\le1/2$ and $0\le q\le1$ by Cauchy–Schwarz. These functions are continuous. Both are of bounded variation. To see the last claim, the $L^2$ function $f$ is a sum of two nonnegative monotone functions supported on $[0,1]$, one decreasing and the other increasing. Each is a positive superposition of indicators of intervals with a common endpoint by layer cake. The convolution of two interval indicators is a trapezoid with total variation twice the shorter length. For any two superpositions, integrating this upper bound gives
$$
 2\int_0^1 F_1(u) F_2(u)\,du<\infty,
$$
where $F_i$ are the decreasing rearrangements of the respective monotone pieces (their values at distance $u$ from their high endpoint). This follows by writing the shorter length as the integral of the indicator that both lengths exceed $u$. The argument also applies to reflections. Consequently all products $p(x)p(x+y)$ and $q(x)q(x+y)$ have bounded variation uniformly in $y$.

Choose sites of $S$ independently with probabilities $p(j/D)$. Independently choose positive sites of $E$ with probabilities $q(j/D)$ and reflect them. Force the required sites by changing their parameters to one. Before forcing, the expected counts are $n^2/2+O(1)$ for $S$ and for the positive part of $E$ by bounded variation. Adjust each expectation to its required integer value using a change $O(1/n)$ per unforced site in a fixed interior subinterval on which the corresponding probabilities are bounded away from zero and one. Such an interval exists for each by continuity, and contains $\gg n^2$ unforced sites. Finally condition each of the two counts to equal its expectation.

For completeness, in either array the probability of the conditioning event is $\asymp1/n$, and after excluding at most $cD$ sites the probability of any exact count in the remainder is $O(1/n)$, for sufficiently small fixed $c$. Indeed the characteristic function of the count has modulus at most $\exp(-c' n^2\theta^2)$ for $|\theta|\le\pi$ by multiplying the factors with $|\mathbb E e^{i\theta B}|^2=1-4p_B(1-p_B)\sin^2(\theta/2)$. This and Fourier inversion give the upper bound. For the lower bound at the integer expectation, center the variables and take $\theta=u/\sigma$, where the standard deviation $\sigma\asymp n$. On bounded $u$ the logarithm of the product is $-u^2/2+O(|u|^3/n)$ by Taylor expansion. The same integrable Gaussian majorant in $u$ allows passage to the limit in the inversion integral, giving probability asymptotic to $1/(\sigma\sqrt{2\pi})$.

## Correlations

Before conditioning, independence gives uniformly for $k\ne0$
$$
 \mathbb E N_k(S)=D\int p(x)p(x+k/D)\,dx+O(n),\qquad
 \mathbb E N_k(E)=D\int q(x)q(x+k/D)\,dx+O(n).
$$
Each array had total parameter changes $O(n)$, the unmodified quadrature error is $O(1)$ by the variation bounds, and at most one pair at a fixed shift can consist of reflected copies of the same random site. The two integrals differ by exactly the factor four since
$$
 4p*\tilde p=\delta^{-2} f*f*\tilde f*\tilde f=q*\tilde q .
$$
Changing a single independent variable affects each count by at most four. The bounded differences inequality therefore gives tails bounded by $2\exp(-c''s^2/n^2)$ for a deviation $s$. Apply this also to each prefix count of $S,E$. A union bound at $s=C n\sqrt{\log n}$ with large $C$ gives failure probability $o(n^{-2})$ before conditioning. Thus all these bounds hold with probability tending to one after conditioning. The prefix estimates imply weak convergence.

## Gaps

It remains to bound the expected sum of squared gaps after conditioning. We have
$$
 p(x)\ge c_1\sqrt{\min(x,2-x)} \quad(0\le x\le2)
$$
by integrating the product of the two endpoint powers on $[0,x]$ for $x\le1$, and by symmetry. Unforced parameters after adjustment retain such a lower bound with another constant. In particular within either half, counting sites inwards from the corresponding endpoint, an interval of $\ell$ consecutive sites beginning at index $j\ge1$ has probability at most
$$
 C\exp(-c_2\ell\sqrt{j/D})
$$
of being empty under the conditional law. For $\ell\le cD$, this follows by independence before conditioning and the ratio of the two probability bounds above. For longer intervals the unconditioned empty probability is at most $e^{-c_3D}$ because a fixed fraction of those sites are a positive fractional distance from the endpoint. The conditioning costs at most a factor $O(n)$, absorbed by decreasing $c_2$.

The expected number of empty intervals within a half is therefore
$$
 O\left(\sum_{j=1}^{D}\sqrt{D/j}\right)=O(D).
$$
Split the runs of unoccupied sites at the midpoint. A run of length $m$ contributes $m(m+1)/2$ empty intervals; splitting into two pieces decreases this number by at most a factor two. Each consecutive gap equals one plus a run length, allowing runs of length zero. Hence the conditional expected sum of squared gaps is $O(D)$. Markov's inequality and the high-probability correlation bounds yield deterministic choices with the claimed properties.

The true transfer has the sharper one-sided error $0\le4N_k(S)-N_k(E)\le6n$, and a genuine difference set has nonnegative Fourier transform after adding $n$ at the origin. Neither restriction is asserted for this model. The conclusion concerns tests at leading order, even for all shifts and with the correct cardinalities.
