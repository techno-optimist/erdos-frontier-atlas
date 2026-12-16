"""Online exchange constructions in EXCHANGE.md, with direct edge replays.

A parent array starts with -1 at the root. For v>0 its entry is in range(v).
A tail witness is (edges, root, residual). Its vertices are the decreasing
degree labels of H_M, and residual lists an injection of H_(M-2) avoiding
the specified root. The empty single-vertex tail is allowed.
"""
from collections import Counter
from itertools import combinations, product
from math import isqrt
from random import Random


def require(flag, problem):
    if not flag:
        raise ValueError(problem)


def wythoff(s):
    # floor(s*phi), floor(s*phi**2), without floating point.
    i = (s + isqrt(5*s*s)) // 2
    return i, i+s


def pairs(t, j, mode, cap):
    """Available parent and tip labels when r=0, or expressed from the end."""
    if mode == 'phi':
        for s in range(1, t+1):
            i, b = wythoff(s)
            if b > cap:
                break
            yield b, i
    else:
        first = t-cap
        for p in range(first+(j-first) % 2, t, 2):
            gap = 2*(p//2)+1
            if p+gap >= t:
                break
            yield t-p, t-p-gap


def label_rows(parent, r, j, t, used, mode, depth, cap):
    """Return one index per non-root vertex, with sentinel 0 at the root."""
    require(parent[0] == -1, 'missing root')
    a = len(parent)-1
    require(cap <= a <= t, 'wrong number of rows')
    levels = [0]
    for v, u in enumerate(parent[1:], 1):
        require(0 <= u < v, 'bad parent')
        levels.append(levels[u]+1)
    inner = sorted({u for u in parent if u > 0})
    moving = [v for v in range(1, a+1) if levels[v] >= 2]
    m = len(moving)
    available = set(range(r+1, r+a+1))
    assigned, gaps = [0]*(a+1), set()

    def assign(v, candidates):
        for i in candidates:
            if i not in available:
                continue
            if parent[v]:
                b = assigned[parent[v]]
                if b <= i or b-i in gaps or i in used[j+b]:
                    continue
                gaps.add(b-i)
            available.remove(i)
            assigned[v] = i
            return
        raise ArithmeticError('no legal row')

    if mode in ('phi', 'parity'):
        require(max(levels) <= 2 and len(inner) == m, 'expected a spider')
        for v, (b, i) in zip(moving, pairs(t, j, mode, cap)):
            assign(parent[v], [r+b])
            assign(v, [r+i])
        require(len(gaps) == m, 'too many long arms')
    elif mode == 'two':
        require(cap == t//2 and max(levels) <= 2 and 20*m <= t,
                'outside height-two bound')
        candidates = (b for b in range(r+3*t//8+1, r+t//2+1)
                      if 5*len(used[j+b]) <= t)
        for v in inner:
            assign(v, candidates)
        for v in moving:
            assign(v, range(r+1, r+3*t//10+1))
    elif mode == 'tree':
        d = depth
        require(max(levels) <= d and cap == t//2 and 240*d*m <= t,
                'outside depth bound')
        if m:
            blocks = []
            for x in range(r+1, r+3*(t//6)+1, 3):
                triple = range(x, x+3)
                if all(240*d*len(used[j+i]) <= 18*t for i in triple):
                    blocks.append(triple)
            width = t//(12*d)
            require(len(blocks) >= width*d, 'too few triples')
            by_level = [[] for _ in range(max(levels)+1)]
            for v in sorted(set(inner) | set(moving)):
                by_level[levels[v]].append(v)
            for level in range(1, len(by_level)):
                choices = []
                for _ in range(width):
                    triple = blocks.pop()
                    choices.append(next(i for i in triple
                                        if (i-j) % 3 == level % 2))
                for v in by_level[level]:
                    assign(v, choices)
    else:
        raise ValueError('unknown schedule')

    rest = iter(sorted(available))
    for v in range(1, a+1):
        if not assigned[v]:
            require(parent[v] == 0, 'unplaced child')
            assigned[v] = next(rest)
    return assigned


def check_tail(size, tail):
    """Check the input witness in linear time, without building H_size."""
    edges, root, rest = tail
    image = {u: i for i, u in enumerate(rest)}
    require(root in range(size) and root not in image and
            len(image) == len(rest) == max(0, size-2) and
            all(u in range(size) for u in image), 'invalid tail injection')
    # For each label in the smaller half, test all its
    # neighbours at once via the largest image of a prefix. The self-pair
    # causes no problem if we maintain the two largest distinct images.
    best, second = -1, -1
    for k, u in enumerate(rest):
        if u > best:
            second, best = best, u
        elif u > second:
            second = u
        v = rest[-1-k]
        other = second if best == v else best
        require(v+other < size, 'tail residual outside the half')
    require(len(edges) == size-1, 'tail size')
    neighbours = [[] for _ in range(size)]
    for u, v in edges:
        require(0 <= u and 0 <= v and u != v and u+v < size,
                'tail edge outside the half')
        require(image.get(u, size)+image.get(v, size) >= size-2,
                'tail edge in residual')
        neighbours[u].append(v)
        neighbours[v].append(u)
    seen, todo = {root}, [root]
    while todo:
        for v in neighbours[todo.pop()]:
            if v not in seen:
                seen.add(v)
                todo.append(v)
    require(len(seen) == size, 'disconnected tail')


class Array:
    def __init__(self, n, mode, depth=lambda t: 3, cap=None):
        require(n >= 1, 'empty host')
        self.n = n
        self.q = n//2
        self.Q = self.q-1+n % 2
        self.c = [None] + list(range(self.q+1))
        self.y = [None] + [n-s for s in range(1, self.Q+1)]
        self.mode = mode
        if cap is None:
            cap = (lambda t: t) if mode in ('phi', 'parity') else (lambda t: t//2)
        self.cap, self.depth = [], []
        for t in range(self.Q+1):
            u, d = cap(t), depth(t)
            require(type(u) is int and 0 <= u <= t and
                    (t == 0 or u <= self.cap[-1]+1), 'invalid cap function')
            require(type(d) is int and d >= 2 and
                    (t == 0 or d >= self.depth[-1]), 'invalid depth function')
            self.cap.append(u)
            self.depth.append(d)
        self.r = self.j = 0
        self.pending = {}
        self.used = [set() for _ in range(self.Q+1)]

    def stage(self):
        return self.Q-self.r-self.j

    def star(self):
        require(self.mode != 'phi', 'this schedule requires no row deletions')
        i = self.r+1
        leaves = []
        for j in range(self.j, self.q-i+1):
            leaves.append(self.c[self.q+1-j])
            if i+j <= self.Q:
                leaves.append(self.pending.pop((i, j), self.y[i+j]))
        require(leaves, 'no row left')
        self.r += 1
        return [self.c[i]]+leaves, [(self.c[i], z) for z in leaves]

    def attach(self, a, tail):
        """Install the intact tail and relabel its unused vertices for later."""
        edges, root, rest = tail
        left, right, top = self.r+a+1, self.q-self.j, self.j+self.r+a
        # The local labels of H_M are in host degree order.
        labels = self.c[left:right+2] + self.y[top+1:][::-1]
        size = len(labels)
        spare = set(range(size))-set(rest)-{root}
        check_tail(size, tail)
        d = right-left+1
        if size >= 3:
            self.c[left:right+1] = [labels[u] for u in rest[:d]]
            self.y[top+2:] = [labels[u] for u in rest[d:]][::-1]
            self.y[top+1] = labels[spare.pop()]
        elif size == 2:
            self.c[right] = labels[spare.pop()]
        self.c[right+1] = labels[root]
        return ([labels[u] for u in range(size) if u != root],
                [(labels[u], labels[v]) for u, v in edges])

    def column(self, parent, tail):
        t, j = self.stage(), self.j
        a = len(parent)-1
        require(self.r+j < self.q, 'no column left')
        row = label_rows(parent, self.r, j, t, self.used,
                         self.mode, self.depth[t], self.cap[t])
        extra, edges = self.attach(a, tail)
        hub = self.c[self.q-j+1]
        # Simultaneously change the hub edges for vertices of depth >= 2.
        for v, i in enumerate(row[1:], 1):
            if not parent[v]:
                continue
            b = row[parent[v]]
            k = j+b-i
            require((b, j) not in self.pending, 'parent leaf overwritten')
            require(k > j and i+k <= self.Q and (i, k) not in self.pending,
                    'invalid target')
            self.pending[i, k] = hub
            self.used[j+b].add(i)
        vertices = [hub]
        for v, i in enumerate(row[1:], 1):
            z = self.pending.pop((i, j), self.y[i+j])
            vertices.append(z)
            u = self.y[row[parent[v]]+j] if parent[v] else hub
            edges.extend(((self.c[i], u), (self.c[i], z)))
        self.j += 1
        return vertices+[self.c[i] for i in row[1:]]+extra, edges


def half(n):
    return {(i, j) for i in range(n) for j in range(i+1, n-i)}


def strict_tail(size, rng):
    """Random strict steps from compositions, as in the chain theorem."""
    if size <= 2:
        return (list(half(size)), rng.randrange(size), [])
    points = [0]+[i for i in range(1, size-2) if rng.randrange(2)]
    moved = [s+int(2*s > size-2) for s in points]
    inverse = list(range(size))
    for u, v in zip(moved, moved[1:]+[size-1]):
        inverse[v] = u
    rest = inverse[1:-1]
    root = rng.choice([moved[-1], size-1])
    edges = half(size)-{tuple(sorted((rest[i], rest[j])))
                        for i, j in half(size-2)}
    return sorted(edges), root, rest


def check_request(vertices, edges, request):
    """Read the resulting edges back in the request's original labels."""
    n = len(vertices)
    reverse = {v: i for i, v in enumerate(vertices)}
    require(len(reverse) == n and len(edges) == n-1, 'wrong size or repeated label')
    if request is None:
        require(all(vertices[0] in e for e in edges), 'not a star')
        return
    parent, (tail, root, _) = request
    a = len(parent)-1
    expected = set()
    for v in range(1, a+1):
        expected.update(((parent[v], a+v), (v, a+v)))
    where = list(range(2*a+1, n))
    where.insert(root, 0)
    expected.update(tuple(sorted((where[u], where[v]))) for u, v in tail)
    actual = {tuple(sorted((reverse[u], reverse[v]))) for u, v in edges}
    require(expected == actual, 'tree shape')


def replay(n, mode, requests, depth=lambda t: 3, cap=None):
    """Check shapes and each physical edge against the definition of H_n."""
    state = Array(n, mode, depth, cap)
    marked = [bytearray(n-i) for i in range(n//2)]
    total = 0
    for step, request in enumerate(requests):
        vertices, edges = (state.star() if request is None
                           else state.column(*request))
        require(len(vertices) == n-2*step, 'wrong request order')
        check_request(vertices, edges, request)
        for u, v in edges:
            if u > v:
                u, v = v, u
            require(0 <= u < v and u+v < n, 'outside the host')
            require(not marked[u][v], 'duplicate edge')
            marked[u][v] = 1
        total += len(edges)
    require(total == n*n//4 and not state.pending, 'incomplete packing')
    return total


def spider(t, m):
    require(2*m <= t, 'projected spider too large')
    return [-1]+[0]*(t-m)+list(range(1, m+1))


def spider_words(n, mode, rng):
    """Every admissible word of choices under the uniform spider bounds."""
    budgets = []
    for order in range(n, 1, -2):
        t = (order-1)//2
        if mode == 'phi':
            budgets.append(range(sum(wythoff(i)[1] <= t
                                     for i in range(1, t+1))+1))
        else:
            budgets.append([None]+list(range((t+1)//4+1)))
    for word in product(*budgets):
        yield (None if m is None else
               (spider((order-1)//2, m), strict_tail(2-order % 2, rng))
               for order, m in zip(range(n, 1, -2), word))


def branch_words(n, mode, rng):
    for step, order in enumerate(range(n, 1, -2)):
        if step % 11 == 8 or (mode == 'tree' and step >= 80):
            yield None
            continue
        t = (order-1)//2
        a = (t//2 if mode == 'two' and step % 3 == 0 else
             max(t//2, t-rng.randrange(6)))
        m = t//(20 if mode == 'two' else 720)
        parent = [-1]+[0]*(a-m)
        if m:
            count = (1, m, rng.randrange(1, m+1))[step % 3]
            for k in range(m):
                if mode == 'tree' and step % 2 == 1 and k:
                    parent.append(a-m+1)
                else:
                    parent.append(1+k % count)
        yield parent, strict_tail(order-2*a, rng)


def glued_spiders(n, mode, rng):
    for step, order in enumerate(range(n, 1, -2)):
        if mode == 'parity' and step % 7 == 3:
            yield None
            continue
        t = (order-1)//2
        a = 3*t//4
        m = (sum(wythoff(s)[1] <= a for s in range(1, a+1)) if mode == 'phi'
             else max(0, (t+1)//4 - (t-a+1)//2))
        yield spider(a, m), strict_tail(order-2*a, rng)


def clean(q, t=2, spent=frozenset()):
    """Try all directed switches for floor(t/2) long arms at each t."""
    if t > q:
        return True
    for choices in combinations(combinations(range(t), 2), t//2):
        if len({u for pair in choices for u in pair}) != 2*len(choices):
            continue
        if len({i-p for p, i in choices}) != len(choices):
            continue
        slots = {(t, p) for p, i in choices}
        slots.update((t-i+p, p) for p, i in choices)
        if slots.isdisjoint(spent) and clean(q, t+1, spent | slots):
            return True
    return False


def controls():
    failures = 0
    for action in (
            lambda: replay(5, 'parity', []),
            lambda: Array(9, 'phi').column(spider(4, 2), ([], 0, [])),
            lambda: Array(7, 'phi').star(),
            lambda: Array(7, 'two').column(spider(3, 1), ([], 0, [])),
            lambda: Array(7, 'tree').column([-1, 2, 0], ([], 0, [0])),
            lambda: Array(7, 'parity', cap=lambda t: t if t > 1 else 0),
            lambda: check_tail(4, ([(0, 1), (0, 2), (0, 3)], 0, [2, 3])),
            lambda: check_tail(4, ([(0, 1), (0, 2), (1, 2)], 0, [1, 2])),
            lambda: check_request([0, 1, 2, 3, 4],
                                  [(0, 1), (0, 2), (0, 3), (0, 4)],
                                  (spider(2, 1), ([], 0, [])))):
        try:
            action()
        except ValueError:
            failures += 1
    require(failures == 9, 'control unexpectedly accepted')
    require(clean(3) and not clean(4), 'clean switch threshold')


def main():
    rng = Random(743)
    counts = Counter()
    for t in range(1001):
        for j in range(2):
            capacity = len(list(pairs(t, j, 'parity', t)))
            require(capacity == (t+2-j)//4, 'parity capacity')
    for n in range(2, 16):
        for mode in ('phi', 'parity'):
            for requests in spider_words(n, mode, rng):
                counts[mode] += 1
                replay(n, mode, requests)
    for n in (360, 361, 4608):
        mode = 'two' if n < 1000 else 'tree'
        count = replay(n, mode, branch_words(n, mode, rng))
        print(mode, 'n', n, 'edges', count)
    for mode in ('phi', 'parity'):
        for n in (360, 361):
            count = replay(n, mode, glued_spiders(n, mode, rng),
                           cap=lambda t: 3*t//4)
            print(mode, 'glued n', n, 'edges', count)
    controls()
    print('spider words', dict(counts), 'rejected controls', 9)


if __name__ == '__main__':
    main()
