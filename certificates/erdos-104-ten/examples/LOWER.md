# Ten points carrying 25 distinct unit circles

The files here certify three realizations of two different patterns of incidences. They establish the lower bound a(10) ≥ 25 independently of the upper-bound search.

## Run the check

With Python 3.9 or later in this directory, run

    python3 -IB verify25.py
    python3 -B compare25.py

The first command checks the main example. The second checks all three and compares them. No external packages or network access are required. All decisions are made with exact integer and rational arithmetic. The approximate norms printed at the end provide scale.

## How the certificates work

In each JSON file, the rows of the matrix express 35 plane vectors as integer combinations of ten vectors. Rows 0 to 9 specify the ten points, and row 10+j specifies the center of the unit circle for triple j. The ten basis vectors are (1,0) followed by nine pairs whose x coordinates and then y coordinates form a vector z of 18 unknowns.

For every listed incidence, subtract the point row and the center row. Up to overall sign this gives 19 different integer vectors, including the first coordinate vector, whose length is one by construction. Each of the other 18 rows a=(a₀,b) gives an equation

    Fₐ(z) = (a₀ + b·x)² + (b·y)² − 1 = 0,     z=(x,y).

Let c be the exact rational vector of numerators divided by the stated denominator and let r be the stated radius. Use the maximum norm and its induced matrix norm. The checker inverts J=F′(c) by exact Gauss-Jordan elimination and computes M=‖J⁻¹‖∞, e=‖F(c)‖∞ and C=max ‖b‖₁. In the closed box ‖z−c‖∞≤r, each derivative row differs from its central value by at most 4C²r in the sum norm. Thus the map z ↦ z−J⁻¹F(z) has Lipschitz constant bounded by q=4MC²r. The checker verifies q<1 and Me+qr<r. The contraction principle gives a fixed point in the box, hence a simultaneous solution to all 75 incidence equations.

For every tested difference row (a₀,b), the Euclidean error from its central position is at most 2r‖b‖₁. Exact squared-distance comparisons verify positive separation of all point pairs and all center pairs. They also exclude all 175 unlisted point-center incidences. In the main example the minimum point separation exceeds 17/100 and the minimum center separation exceeds 1/10.

## Three examples

- `witness25.json` adapts the [24-circle matrix and triples by fransys-code](https://github.com/fransys-code/unit-circles-nine-points/blob/main/data/config_10_points_24_circles.json), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We added triple [0,1,2] and a tenth vector giving its center, and solved afresh for all directions. The original coordinates are not used. The source and modifications are recorded in the JSON file.
- `witness25-alt.json` uses the same pattern after relabeling 0 through 9 by [0,3,9,1,2,4,5,7,6,8]. In this example every point pair has distance greater than 7/40, while points 7 and 9 of the first example have distance below 7/40.
- `witness25-second.json` has point degrees 6,6,7,7,7,7,8,9,9,9. The other two examples have degrees 5,6,7,7,7,8,8,9,9,9. This separates the two incidence patterns under all point and circle permutations.

The latter two patterns were found by deleting [0,1,3] or [2,4,5], respectively, from zero-based record 695 of the independently generated ≥26 census. Exact rhombus reduction gave integer coefficient matrices, and numerical root searches supplied starting vectors. The existence checks need only the JSON records and verifier.
