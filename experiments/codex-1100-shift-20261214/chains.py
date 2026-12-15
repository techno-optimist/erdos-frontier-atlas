"""Exact product bound for all one-bit radix 2 and two-bit radix 3 chains."""
from itertools import product
from pathlib import Path

N, L, H = (0, 0), (1, 0), (1, 1)  # feasible extra carry flag, actual carry
PAIRS = ((N, N), (L, N), (N, H), (L, H), (L, L), (H, H))
STATES = tuple((u, v, i) for i in (0, 1) for u, v in PAIRS)
RULES = tuple((m, h, t) for m in (1, 2) for h in range(2**m)
              for t in range(m + 1))
SIZE, DEN = 242, 10**6
D = 10**30


def require(condition, message):
    if not condition:
        raise ValueError(message)


def moves(state, x, m, h):
    f, c = state
    r, s = m + 1, 2**m - 1
    flag = int(x <= s - r + f)
    for a in range(flag + 1):
        n = max((x + r*a - e for e in range(f + 1)
                 if 0 <= x + r*a - e <= s), key=lambda d: d ^ h)
        if x + r*a - n == c:
            yield (flag, a), n


def transfer(m, h, t):
    r = m + 1
    matrix = [[0] * len(STATES) for _ in STATES]
    for row, (u, v, i) in enumerate(STATES):
        for x in range(r):
            y = (t - i - x) % r
            j = (x + y + i - t) // r
            for (p, a), (q, b) in product(moves(u, x, m, h), moves(v, y, m, h)):
                if a & b == a and (p, q) in PAIRS:
                    matrix[row][STATES.index((p, q, j))] += 1
    return matrix


# Polynomials in z = lambda^(-1/6), stored in ascending powers,
# reduced using 2 z^18 = 1 - 20 z^6 + 13 z^12.
def anchor(b):
    entries = [(7, -8, 6), (13, -12, 2), (11, 2, 0), (4, -1, -8)]
    row = [[0] * 18 for _ in STATES]
    if b == 'B':
        entries.reverse()
    for i, coeff in zip((0, 1, 2, 6), entries):
        row[i][::6] = [16*x for x in coeff]
    return row


def apply(row, move):
    m, matrix = move
    out = [[0] * (18 + m) for _ in STATES]
    for poly, line in zip(row, matrix):
        for j, count in enumerate(line):
            if count:
                for k, c in enumerate(poly):
                    out[j][k + m] += c * count
    for poly in out:
        for k in reversed(range(m)):
            a, b = divmod(poly.pop(), 2)
            require(b == 0, 'lost polynomial denominator')
            poly[k] += a
            poly[k + 6] -= 20*a
            poly[k + 12] += 13*a
    return out


def root_bounds():
    # z=1/theta, 3/5 < z < 62/100. P decreases on this interval.
    def sign(t):
        y = t**6
        return D**18 - 20*y*D**12 + 13*y**2*D**6 - 2*y**3

    lo, hi = 3*D//5, 62*D//100
    require(sign(lo) > 0 > sign(hi), 'initial bracket')
    while hi - lo > 1:
        mid = (lo + hi)//2
        if sign(mid) > 0:
            lo = mid
        else:
            hi = mid
    return [(lo**k * D**(17-k), hi**k * D**(17-k)) for k in range(18)]


def bound(poly, powers, upper):
    return sum(a * p[int(upper == (a > 0))] for a, p in zip(poly, powers))


def dominated(image, choices, rows, lower, powers):
    require(all(0 <= i < len(rows) and w > 0 for i, w in choices),
            'bad witness index or coefficient')
    require(sum(w for i, w in choices) <= DEN, 'bad mass')
    for j, poly in enumerate(image):
        if len(choices) == 1 and choices[0][1] == DEN:
            if poly == rows[choices[0][0]][j]:
                continue
        lhs = DEN * bound(poly, powers, True)
        rhs = sum(w * lower[i][j] for i, w in choices)
        if lhs > rhs:
            return False
    return True


def verify(lines):
    ops = [(m, transfer(m, h, t)) for m, h, t in RULES]
    require(len(lines) == SIZE * (1 + len(ops)), 'line count')
    for seed, word in [('A', '0303c'), ('B', '30309')]:
        row = anchor(seed)
        for ch in word:
            row = apply(row, ops[int(ch, 16)])
        require(row == anchor(seed), 'seed is not fixed')
    rows = []
    for label in lines[:SIZE]:
        require(1 <= len(label) <= 9 and label[0] in 'AB', 'bad label')
        row = anchor(label[0])
        for g in label[1:]:
            row = apply(row, ops[int(g, 16)])
        rows.append(row)
    powers = root_bounds()
    lower = [[bound(p, powers, False) for p in row] for row in rows]
    require(min(map(min, lower)) >= 0 and lower[0][0] >= D**17, 'bad seed rows')
    n = mass = width = 0
    for i, row in enumerate(rows):
        for j, move in enumerate(ops):
            raw = [int(h) for h in lines[SIZE + len(ops)*i + j].split()]
            if len(raw) == 1:
                choices = [(raw[0], DEN)]
                n += 1
            else:
                require(raw and len(raw) % 2 == 0, 'bad witness')
                choices = list(zip(raw[::2], raw[1::2]))
                mass = max(mass, sum(w for _, w in choices))
                width = max(width, len(choices))
            require(dominated(apply(row, move), choices, rows, lower, powers),
                    f'failed dominance {i} {j}')
    print(f'{len(rows)} rows, {len(ops)} generators, {len(rows)*len(ops)} checks')
    print(f'{n} singleton bounds, other witnesses use <= {width} rows, mass <= {mass}/{DEN}')


def main():
    lines = Path(__file__).with_name('chains.txt').read_text().splitlines()
    verify(lines)
    broken = lines.copy()
    broken[SIZE] = '0 1'
    try:
        verify(broken)
    except ValueError as exc:
        require(str(exc) == 'failed dominance 0 0', 'wrong control failure')
    else:
        raise ValueError('accepted near-zero witness')
    print('rejected corrupted witness')


if __name__ == '__main__':
    main()
