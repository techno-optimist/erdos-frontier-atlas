"""Small direct checks for the runs of pairwise disjoint subsets."""
from math import comb


def require(condition, label):
    if not condition:
        raise ValueError(label)


def subsets(weights):
    sums = [0]
    for w in weights:
        sums += [x+w for x in sums]
    return sums


def disjoint(run):
    seen = 0
    for entry in run:
        if entry & seen:
            return False
        seen |= entry
    return True


def check(r, t):
    d = r+1
    k = d*t+r
    L = (d**t-1)//r
    B = 1 + comb(d, 2)*L
    J = ((d+1)**t-1)//d
    leading = [B*(d+1)**j + a*d**j for j in range(t) for a in range(d)]
    H = 1 + sum(leading) + 2*(r-1)*L
    leading.extend(H-i*L for i in range(r))
    values = subsets([(w << k)+(1 << h) for h, w in enumerate(leading)])
    order = sorted(range(1 << k), key=values.__getitem__)
    for a, b in zip(order, order[1:]):
        require(values[a] < values[b], 'ties')
    blocks = [[] for _ in range(L+1)]
    for a in order:
        x = (values[a] >> k) - H - B*J
        if 0 <= x <= L:
            blocks[x].append(a)
    for run in blocks:
        require(len(run) == r and disjoint(run), 'predicted block')

    columns = [set() for _ in range(d)]
    count = 0
    for i in range(len(order)-r+1):
        run = order[i:i+r]
        if not disjoint(run):
            continue
        count += 1
        comp = (1 << k)-1-sum(run)
        for s, label in zip(columns, run+[comp]):
            require(label not in s, 'repeated label')
            s.add(label)
    require(count >= L+1, 'lower bound')
    require(count**d * r**(r*k) <= d**(k*d), 'entropy bound')
    require(count <= d * sum(comb(k, i) for i in range(k//d+1)), 'size bound')
    stripped = [a*d**j for j in range(t) for a in range(d)]
    require(subsets(stripped).count(0) > 1, 'negative control')
    print(f'r={r} t={t} k={k} predicted={L+1} actual={count}')


def digits(r, t):
    d = r+1
    L = (d**t-1)//r
    for x in range(L+1):
        for j in range(t):
            labels = {((x+i*L)//d**j) % d for i in range(r)}
            require(len(labels) == r, 'digit repetition')


def main():
    for r in range(2, 7):
        for t in range(1, 4):
            if (r+1)*t+r <= 14:
                check(r, t)
    for r in range(2, 10):
        digits(r, 5)
    print('PASS carry tests, predicted runs, label bounds and negative controls')


if __name__ == '__main__':
    main()
