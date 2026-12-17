"""Enumerate all smaller-star completions of the displayed fixed upper placements."""
from itertools import combinations


def require(ok):
    if not ok:
        raise ValueError('failed check')


def edge(i, j):
    require(i != j)
    return (i,j) if i < j else (j,i)


def path(*v):
    return {edge(a,b) for a,b in zip(v,v[1:])}


def start():
    red = path(1,6,4,2,5,3,7) | path(1,9,0,10) | {(1,8)}
    blue = path(2,6,3,4,5) | path(2,7,1) | path(2,8,0)
    return 11,red,blue


def degrees(n, edges):
    d = [0]*n
    for i,j in edges:
        d[i] += 1
        d[j] += 1
    return d


def shift(edges, k):
    return {(i+k,j+k) for i,j in edges}


def triple(state):
    n,red,blue = state
    u,v = [i for i,d in enumerate(degrees(n,blue)) if not d]
    red = shift(red,3) | {(x,3) for x in range(3)}
    red |= {(0,n+5),(1,n+4),(2,n+3)}
    blue = shift(blue,3) | {(x,4) for x in range(3)}
    blue |= {(1,n+3),(2,u+3),(2,v+3)}
    return n+6,red,blue


def single(state, spider):
    n,red,blue = state
    x = n-1 if spider else 0
    d = degrees(n,blue)
    y = min(i for i in range(n) if d[i] == 0 and i != x)
    b = min(i for i in range(n) if d[i] == 1 and i != x)
    red = shift(red,1) | {(0,x+1),(0,n+1)}
    blue = shift(blue,1) | {(0,b+1),(0,y+1)}
    return n+2,red,blue


def tree(n, edges, k, spider):
    live = {v for e in edges for v in e}
    require(len(live) == k and len(edges) == k-1)
    reached = {min(live)}
    while reached != live:
        next_set = reached | {v for e in edges if reached.intersection(e) for v in e}
        require(next_set != reached)
        reached = next_set
    if spider:
        require(sum(d > 2 for d in degrees(n,edges)) <= 1)


def remainder(state, spider):
    n,red,blue = state
    host = {(i,j) for i,j in combinations(range(n),2) if i+j < n}
    require(red.isdisjoint(blue) and (red | blue) <= host)
    tree(n,red,n,spider)
    tree(n,blue,n-2,spider)
    return host-red-blue


def completions(n, graph):
    # No four-anchor or fixed-centre restriction. Try all centre sets.
    lengths = set(range(2,n-4,2))
    neighbours = [set() for _ in range(n)]
    for i,j in graph:
        neighbours[i].add(j)
        neighbours[j].add(i)

    def fill(unused, left, stars):
        if not unused:
            require(not left)
            yield stars
            return
        x = min(unused)
        rest = unused - {x}
        free = neighbours[x] & rest
        # Edges to earlier centres already claimed are unavailable.
        forced = neighbours[x] - rest - {a for a in stars if x in stars[a]}
        for size in sorted(left):
            m = size-len(forced)
            if 0 <= m <= len(free):
                for choice in combinations(sorted(free),m):
                    child = dict(stars)
                    child[x] = forced | set(choice)
                    yield from fill(rest,left-{size},child)

    for vertices in combinations(range(n),len(lengths)):
        centres = set(vertices)
        if all(i in centres or j in centres for i,j in graph):
            yield from fill(centres,lengths,{})


def disjoint_cycles(stars):
    triangles = []
    for i,j,k in combinations(sorted(stars),3):
        if ((j in stars[i] and k in stars[j] and i in stars[k]) or
            (k in stars[i] and j in stars[k] and i in stars[j])):
            triangles.append((1 << i) | (1 << j) | (1 << k))
    possible = {0}
    for t in triangles:
        possible |= {m | t for m in possible if not m & t}
    return max(bin(m).count('1') for m in possible)//3


def check(state, spider):
    n = state[0]
    graph = remainder(state,spider)
    q = 1 if spider else (n-5)//6
    count = 0
    for stars in completions(n,graph):
        used = [edge(c,x) for c in stars for x in stars[c]]
        require(sorted(used) == sorted(graph))
        require(sorted(map(len,stars.values())) == list(range(2,n-4,2)))
        require(disjoint_cycles(stars) == q)
        count += 1
    require(count == 2**(q+1))
    print('spiders' if spider else 'groups', n, count, 'completions,', q, 'disjoint cycles')


def main():
    for n in range(11,20,2):
        for spider in (False,True):
            state = start()
            if not spider:
                while state[0]+6 <= n:
                    state = triple(state)
            while state[0] < n:
                state = single(state,spider)
            check(state,spider)


if __name__ == '__main__':
    main()
