"""Check the twelve open spectral conditions in layers.md by exact arithmetic."""
from fractions import Fraction

bins = [0, 123, 213, 301, 397, 500, 549, 585, 597, 601, 755, 897, 1000]


def steps(i, j, exponent=4540):
    a = Fraction(exponent + i, 1000)
    b = Fraction(j, 1000)
    for t in range(40):
        if not (4 + b < a < 6 and b > 0):
            raise ValueError((i, j, t, a, b))
        if 4 * b < (a - 4) ** 2:
            return t
        r = 2
        while 3 + r*b + Fraction(1, r) < a:
            r += 1
        if 3 + (r-1)*b + Fraction(1, r-1) >= a:
            raise ValueError((i, j, t, a, b, r))
        b = Fraction(1, r)
        a -= b
    raise ValueError((i, j, 'too many steps'))


if __name__ == '__main__':
    if bins[0] != 0 or bins[-1] != 1000 or bins != sorted(set(bins)):
        raise ValueError('bad bins')
    print([steps(i, j) for i, j in zip(bins, bins[1:])])
    # Changing 4.54 to 4.53 makes one of the original intervals fail.
    try:
        steps(755, 897, 4530)
    except ValueError as error:
        if error.args != ((755, 897, 3, Fraction(2521, 600), Fraction(1, 4)),):
            raise
        print('Rejected changed exponent at step 3')
    else:
        raise ArithmeticError('bad interval was accepted')
