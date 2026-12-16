# Parallel mean arguments

The notes can be read in this order.

1. [slots.md](slots.md) proves the sharp maximum of the hardness ratio at every order and degree cap, plus an effective sufficient activity. Matching slots reduce the problem to subdivisions and orientation forests. The several-vacancy argument bounds normalized coefficients by counting unions of rooted connected sets.
2. [polarize.md](polarize.md) compares all joint subtree counts at a fixed degree list or cap by reflecting matched branches. This gives a direct proof of the shape used in the first note, and compares every coefficient of a subdivision's independence polynomial.
3. [last_mean.md](last_mean.md) uses these two comparisons. Sections 1 and 2 derive the asymptotic infimum over all forest sizes from the full-tree recursion and a secant for log partition functions. Sections 3 through 5 locate all of the high-activity adjacent switches, uniformly in the degree cap. These arguments cover caps at least three.
4. [path_mean.md](path_mean.md) treats the degree-two case for all activities and gives the asymptotic transition and optimum.
5. [field.md](field.md) and [stack.md](stack.md) determine the asymptotic infimum over all sizes for every fixed finite cap of at least three with error exponentially small in log activity. The proofs are analytic and use no finite certificate. [hub.md](hub.md) gives the distinct second term for unrestricted degree.
6. [rotate.md](rotate.md) interpolates uniformly for arbitrary moving degree limits, and [third.md](third.md) gives a nonconstant oscillation just below the transition and without a degree limit.

Run `python3 -IB slots.py`, `python3 -IB polarize.py` and `python3 -IB highmean.py` for small independent checks. They use only the Python standard library.
