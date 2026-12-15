# Arithmetic companion to the equality argument

Use Python 3.9 or newer with the standard library. From this directory run

    python3 -IB verify.py
    python3 -IB check8.py

The first program checks the scalar eliminations as identities by rational interpolation. Clearing the two scalar equations after substituting for the auxiliary variables gives degrees below 12 in both the dimension and the distance ratio. The program uses 13 distinct positive dimensions and 13 distinct ratios with nonzero denominators. Checks involving a free scalar mean or covariance use two or three arguments respectively, since those identities have degrees at most one and two. The equations in the manuscript also follow by direct expansion.

The program computes the projected Gram matrix on the two equality examples, verifies the two radii and pair labels, and rejects deleted and displaced points. The second program works directly in the sum-zero subspace of nine coordinates. It checks second and third moments, including the transverse weighted moment that forces full tensor symmetry. It also checks the two-sphere rank identity from an earlier approach on this example.

The proof of the universal bound is in [README.md](README.md). These replays test specific algebra and examples. Their success cannot certify the general theorem or the values of the maximum in all dimensions.
