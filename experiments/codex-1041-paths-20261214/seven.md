# A second sequence of degrees from ani's construction

This is the input for the seven-based family in [the angle argument](near.md), Section 4. Use the sufficient condition in [the fivefold construction](lift.md) with $r<0.03|c|$ and projection threshold $0.15+1/m$. We check the initial condition at $m=7$ and the direction bound $|\xi+\eta|<1/2$.

The construction is adapted from [ani's counterexample](https://www.erdosproblems.com/forum/thread/1041#post-8861) as recorded by [Will Cook, Section 2](https://github.com/wcook04/plectis-erdos/blob/main/paper/1041/erdos-1041-lemniscate-newton-flow.tex). We vary its small coefficient parameter independently of the final root contraction. For small $\lambda>0$, take
$$
 \begin{aligned}
 P_\lambda(iT)&=-i h(T)+\lambda D(T),\\
 h(T)&=T^7-\tfrac{329507}{1600}T^3+
           \tfrac{551827}{800}T^2-\tfrac{23013813}{32000}T,\\
 D(T)&=-T(T-1.8)(T+3.6).
 \end{aligned}
$$
In particular $P_\lambda(w)$ is monic and has no terms in degrees 4 through 6.

The roots of $h'$ comprise the conjugate pair solving $T^2+T+417/40=0$ and one real root in each interval
$$
 (-3.52,-3.51),\quad (0.823,0.824),\quad (1.80,1.81),\quad (1.88,1.89).
$$
Indeed the quadratic divides $h'$ and direct substitution gives opposite signs at each pair of endpoints. Hence all six roots are simple. Modulo the quadratic, $h$ equals the constant $-203624019/32000$ and $D$ equals $417/50+(3541/200)T$. Thus the real parts of the critical values at $\lambda=0$ all vanish. Their first derivatives with respect to $\lambda$ are $\Re D(T)$ by stationarity. This equals $-41/80$ at the nonreal pair and is negative at all real roots except the root $a\in(0.823,0.824)$, where it is positive. Thus for small $\lambda>0$ there is just one critical point $c_\lambda$ with positive real critical level, and $c_\lambda\to ia$.

Since this level tends to zero and the limiting critical point is simple, requirement 2 of the lift follows immediately. Indeed take a sufficiently small fixed circle about $ia$ on which $P_0(w)-P_0(ia)$ is bounded away from zero, enclosing only the double zero there. Translate its center to $c_\lambda$ and apply uniform convergence and Rouché's theorem. The radius can be as small as needed.

For the ray condition use $T=a+t d$ with $d=1+3i$ or $d=-2-i$. Then $\Im h(T)$ has no constant or linear term. Its coefficients starting at $t^2$ dominate those of the following polynomials times $t^2$, respectively.
$$
 \begin{aligned}
 &1100+3300t-1900t^2-180t^3+5300t^4+1900t^5,\\
 &750+2000t+460t^2-590t^3+250t^4+29t^5.
 \end{aligned}
$$
For the first polynomial use $3300t$ to absorb the negative terms on $[0,1]$ and $5300t^4$ thereafter. For the second, $460-590t+250t^2$ is positive. Hence $\Re P_0(iT)>0$ on both rays for $t>0$. The same holds for $P_\lambda$ including $t=0$ since $\Re D(a)>0$ near the common starting point, the leading term dominates at infinity uniformly for bounded $\lambda$, and the remaining pieces are compact.

The arguments of $d$ lie in $(\pi/4,\pi/2)$ and $(\pi,5\pi/4)$ respectively. The signs $\Im d^7>0$ therefore place the directions in the sectors centered at $5\pi/14$ and $17\pi/14$ of $\{\Im T^7>0\}$. After multiplication by $i$, the centers are $\xi=e^{6\pi i/7}$ and $\eta=e^{12\pi i/7}$. Join the shifted rays to the corresponding radial rays by circular arcs far out in these open sectors. Thus both radial tails lie in the same component of $\{\Re P_\lambda>0\}$.

Finally the limiting projection ratio is
$$
 -\Re\big[i(\bar\xi+\bar\eta)\big]
 =\sin(2\pi/7)-\sin(\pi/7)
 =2\cos(3\pi/14)\sin(\pi/14)>2(0.77)(0.22)>0.33>0.15+1/7 .
$$
The lower estimates follow from the quadratic cosine and cubic sine bounds with $3.14<\pi<22/7$. Also $|\xi+\eta|=2\sin(\pi/14)<1/2$. This proves the starting condition. Run the rational substitutions and the two coefficient tests with

~~~sh
python3 -IB seven.py
~~~
