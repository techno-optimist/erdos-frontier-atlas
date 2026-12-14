"""Independent finite replay. Pascal sums, projective square test, exact real bounds."""
from fractions import Fraction
from itertools import accumulate


def primes(bound):
    flags = [True] * (bound + 1)
    for i in range(2, len(flags)):
        if not flags[i]:
            continue
        yield i
        for j in range(i*i, len(flags), i):
            flags[j] = False


def bound(k, odd):
    test = Fraction(-3 if odd else -1, 2)
    value = Fraction(1)
    for i in range(k):
        value *= (test+i) / (i+1)
    return abs(value.denominator - 1) // abs(value.numerator)


def windows(k, p):
    length = 1
    while length <= k:
        length *= p
    row = [1] * (length + 3)
    for _ in range(k):
        row = [x % p for x in accumulate(row)]
    return list(zip(row, row[1:], row[2:], row[3:]))


def tests(k, p):
    blocks = windows(k, p)
    squares = {t**2 % p for t in range(p)}
    values = {(t*(t+1))**2 % p for t in range(p)}
    primary, secondary = set(), set()
    for z in range(1, p):
        for left, before, center, after in blocks:
            if (1+z*center) % p:
                continue
            x, y, w = ((1+z*f) % p for f in (left, before, after))
            if not y or not w or (-y*w) % p not in squares:
                primary.add(z)
                break
            if x and (-x*x*w*pow(y, p-2, p)**3) % p not in values:
                secondary.add(z)
    return primary, primary | secondary


def replay():
    prime_list = list(primes(4912))
    for k in range(49, 4913):
        if sum(2*k < 3*p and p+1 < k for p in prime_list) < 4:
            raise AssertionError(k)
    initial = 0
    loose = []
    no_small_primes = []
    for k in range(3, 49):
        positive, negative = bound(k, False), bound(k, True)
        all_z = set(range(-negative, positive+1)) - {0}
        initial += len(all_z)
        strong, weak, restricted = all_z.copy(), all_z.copy(), all_z.copy()
        for p in primes(101):
            one, both = tests(k, p)
            strong = {z for z in strong if z % p not in both}
            weak = {z for z in weak if z % p not in one}
            if p > k:
                restricted = {z for z in restricted if z % p not in both}
        if strong:
            raise AssertionError((k, strong))
        loose.extend((k, z) for z in sorted(weak))
        no_small_primes.extend((k, z) for z in sorted(restricted))
    print(initial, 'signed candidates, no interval filter for k <= 48, all excluded')
    print('single square only, survivors:', len(loose), loose[:10])
    print('only primes exceeding k, survivors:', len(no_small_primes), no_small_primes[:10])
    if (3, 12) not in loose or (10, -561) not in no_small_primes:
        raise AssertionError('expected survivors disappeared')


if __name__ == '__main__':
    replay()
