# Why the displacement matters

The [two calibrated trees](shift.md) were chosen by checking curvature at a point $y<0$. Here is a second numerical test. Both examples would **fail the sign test at zero**, as well as at the opposite displacement.

In the [limit notation](limit.md) write $f$ for the density of $S$ and $H(x)=\pi^2(f(x)f''(x)-f'(x)^2)$. The following are outward bounds.

| Parameter | $y$ | $H(y)$ | $H(0)$ | $H(-y)$ |
|---|---:|---|---|---|
| Shifted binary | $-0.044$ | $(0.000106,0.000161)$ | $(-0.000137,-0.000082)$ | $(-0.000863,-0.000808)$ |
| Shifted ternary | $-0.146$ | $(0.000048,0.000099)$ | $(-0.001363,-0.001312)$ | $(-0.005477,-0.005425)$ |
| Ternary at $p=0.67001$ | $-0.146$ | $(0.002548,0.002599)$ | $(0.001029,0.001080)$ | $(-0.003342,-0.003290)$ |

The last row checks the far endpoint of the [parameter interval proof](../edge/arc.md). Checking two endpoints alone does not establish positivity between them.

## A different numerical route

The [script](cross.py) uses the conditional-root recursion with explicit tree joins and 190 rational bisection steps to enclose the activities for the first two rows. It then follows the [Simpson approach](bounds.md) using the arithmetic and transform functions in [curvature.py](curvature.py). It uses no moment-series or parameter-derivative code.

The lower bounds $b-1>0.215$ for binary and $b-1>0.341$ for ternary, where $b=dp^2$, still imply the small-argument remainder $12|t|^3$ at the innermost frequency, by the exponential moment check there. Fifty transform recursions give the conditional transforms at mesh points in $[0,8]$ with step $1/128$. For the displacement multiply by $\exp(-\mathrm i t y)$ using twenty Taylor terms beyond the constant. The error per coordinate is below $1.2^{21}/21!<10^{-16}$ using the real-phase remainder. The opposite displacement uses the conjugate phase.

To bound the integration error, condition on the center. Each centered branch has exponential moments at most
$$
        \exp\left(\frac{t^2}8(1+1/(b-1))\right).
$$
Indeed the [conditional bound](limit.md) covers the noise given the branch root state. The random variation between the two conditional means has range at most one and adds the first term via Hoeffding's lemma. The sum $T$ of the centered branches therefore satisfies $E e^{tT}\le e^{V t^2/2}$ with
$$
                  V=(d+1)(1+1/(b-1))/4<17/4.
$$
Integrating the bound $\Pr(|T|>x)\le 2e^{-x^2/(2V)}$ gives $E T^4\le16V^2<(21/5)^4$. The absolute shift from $T$ to any of $S-y,S,S+y$ is below two in either center state. Thus each fourth moment is below $(31/5)^4<1600$ by the triangle inequality in $L^4$. The same bound applies to the lower absolute moments.

The fourth derivatives of all three integrands through order two are bounded by $1600(8^2+8\cdot8+12)$ as in [the original quadrature argument](bounds.md). The Simpson error on $[0,8]$ is therefore below $4\cdot10^{-5}$. For the tail use the seed annuli from [shift.md](shift.md) with modulus below $0.14$ at mesh points. Allow $2/128$ to extend to the whole annulus, then use the same bound $0.17$ and the same shells as there. This costs less than $4\cdot10^{-6}$. The program includes both errors in every integral before computing the determinant.

## Replay

~~~
python3 -IB cross.py
~~~

The three pairs of output bounds per row are in the order $H(y),H(0),H(-y)$. The program independently checks the signs at the selected arguments within the same mathematical framework. The limiting-law argument is still required to deduce breaks in finite graphs.
