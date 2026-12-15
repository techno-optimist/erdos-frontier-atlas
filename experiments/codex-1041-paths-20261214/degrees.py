"""A finite divisibility check for the 13-smooth corollary in smooth.md."""
from functools import lru_cache
from itertools import product


def check(test):
    if not test:
        raise ArithmeticError("degree not certified")


# All these starts are odd or have zero middle coefficient.
starts = {7, 9, 11, 13, 14, 15, 16, 18, 20, 21, 22, 25, 26, 28, 30, 32, 36, 44, 50, 52}
for q in (27, 33, 39):
    for m in (q//3, 2*q//3, 4*q//3):
        check(m in starts)
        starts.add(q*m)


@lru_cache(None)
def available(n):
    if n in starts:
        return True
    return any(n % q == 0 and available(n//q)
               for q in (5, 7, 9, 11, 13, 14, 15, 16, 21))


def certified(n):
    return available(n) or (n % 8 == 0 and available(n//8))


if __name__ == "__main__":
    odd_parts = {3**j * 5**a * 7**b * 11**c * 13**d
                 for j in (0, 1, 3)
                 for a, b, c, d in product((0, 1), repeat=4)}
    check(len(odd_parts) == 48)
    common = {3*x*y*z for x in (1, 9) for y in (1, 11) for z in (1, 13)}
    for k in range(8):
        outside = {d for d in odd_parts if not certified(d * 2**k)}
        check(outside <= common | {1, 5, 15, 21})
        if k >= 4 and k != 6:
            check(outside <= common)
        print("k =", k, "odd parts outside this construction", sorted(outside))
