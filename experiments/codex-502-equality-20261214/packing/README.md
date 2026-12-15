# Packing labels into a two-distance set

For a clean way to draw many points at two distances, take $m$-element subsets of $v=n+1$ labels. Require each pair of labels to occur at most once. Put a 1 on each selected label and 0 elsewhere. These incidence vectors lie on a sphere in the $n$-dimensional hyperplane with coordinate sum $m$. Two vectors are at squared distance $2m-2$ if their blocks meet, and $2m$ otherwise.

**Proposed converse.** For fixed $m\ge2$ in all sufficiently large dimensions, the largest Euclidean sets with these two distances are precisely the incidence drawings of maximum packings, up to isometry. No common sphere is assumed. The threshold depends on $m$.

For integers $w$ write
$$
  b=\left\lfloor\frac{w-1}{m-1}\right\rfloor,\quad
  J(w,m)=\left\lfloor\frac{wb}m\right\rfloor,\quad
  P(w,m)=J(w,m)-\mathbf1_{\{m-1\mid w-1,\ m\nmid wb\}} .
$$
For sufficiently large $w$ this is the known packing maximum by [Caro and Yuster](https://math.haifa.ac.il/raphy/papers/pack.pdf#page=2). The proposed step here is from arbitrary points to a packing.

| Constraint in dimension $n$ | Eventual maximum | Proof |
|---|---|---|
| Two given distances | $P(n+1,m)$ | [Recover the labels](packing.md) |
| No incidence representation on $n+1$ labels | $P(n,m)+1$ | [The first extra dimension](stability.md) |
| No common sphere | $J(n-1,m)$ plus a computable periodic correction | [The second extra dimension](nonspherical.md) |

The first two maxima force sphericity. For $m=2$ the first maximum already follows for $n\ge9$ by [Bu et al.](https://arxiv.org/abs/2610.40367). For the nonspherical question the answer at $m=2$ is $\binom{n-1}{2}+3$ with a unique maximizer up to isometry. The correction for $m=3$ uses six residue classes and that for [$m=4$](fourth.md) uses twelve. Run `python3 -IB patterns.py` to check the lower patterns for all three ratios. The script verifies intersection constraints, a rank obstruction to sphericity and the costs of prescribed uncovered pairs. It rejects three damaged inputs. It does not construct the large designs, prove the upper bounds or find dimension thresholds.

## Growing ratios

* Separating [twelve residual lengths](layers.md) in the [sampled-center proof](central.md) gives the leading term $(n+1)^2/(m(m-1))$ throughout $n+1\ge C m^{6.54}$ for a sufficiently large absolute $C$. In this range, a deficit of at most $(n+1)/(4m(m-1))$ from the Johnson bound forces a packing. Every set of size at least $J(n,m)$ is spherical. Run `python3 -IB layers.py` to test the spectral parameters in the refinement.
* The earlier [uniform estimate](power.md) gives the sharp leading term $(n+1)^2/(m(m-1))$ throughout $2\le m\le n^{1/12-\epsilon}$. The [deletion estimate](deletion.md) measures how many points must be removed to obtain a packing. For fixed $m$ the order is at most the deficit from $J$ divided by the dimension, up to a constant depending on $m$.
* A [sampled center](sample.md) gives a different bound. When $m$ tends to infinity but $m=o(n^{100/443})$, the maximum is $o(n^2)$. It uses a density result by [Yip](https://arxiv.org/pdf/2610.01657v2#page=31). This leaves a gap to the full range of ratios in [Erdős #502](https://www.erdosproblems.com/502).

See also the [equality problem](../README.md) and the [parity argument](../parity/README.md) for low dimensions.
