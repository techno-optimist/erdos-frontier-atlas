"""Direct checks of redistributions in lower.md without using gate.py.

Enumerate sets of vertices, keeping exact conditional sums for each group.
All charges are in units of one thousandth, multiplied by a common
denominator to make equal splitting integral. Requires Python 3.9+.
"""
from collections import Counter
from itertools import product
import json
from math import lcm


def need(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def all_independent(vertices, neighbors):
    sets = [frozenset()]
    for v in vertices:
        sets += [s | {v} for s in sets if s.isdisjoint(neighbors[v])]
    return sets


def check(parent, chosen=None):
    n = len(parent)
    vertices = set(range(n))
    children = [{j for j in vertices if parent[j] == i} for i in vertices]
    neighbors = [children[i] | ({parent[i]} & vertices) for i in vertices]
    full = all_independent(vertices, neighbors)
    total_size = sum(map(len, full))
    scale = lcm(*range(1, n+1))
    groups, outcomes, examples = 0, 0, 0
    for a in full if chosen is None else [frozenset(chosen)]:
        need(a in full, 'invalid test set')
        b = vertices - a
        # For each v in A, group v with its children. Use singleton
        # groups for the vertices of B that have no parent in A.
        single = {v for v in b if parent[v] not in a}
        held_out = {v: neighbors[v] for v in a}
        held_out.update({v: {v} for v in single})
        signed = Counter()
        examples += 1
        states = size_twice = 0
        for u in all_independent(b, neighbors):
            outcomes += 1
            blocked = {v for v in a if not u.isdisjoint(neighbors[v])}
            above = {v for v in a if not u.isdisjoint(children[v])}
            weight = 1 << (len(a)-len(blocked))
            states += weight
            size_twice += weight * (2*len(u) + len(a) - len(blocked))
            score = {v: 943*scale*(v in above) for v in a | single}
            for v in b:
                owner = v if v in single else parent[v]
                kids = children[v] & a
                free = kids - above
                other = kids & above
                m, x = len(kids), len(free)
                score[owner] -= 57*scale*x
                if v not in u:
                    continue
                score[owner] += 1000*scale*(x-2)
                # Apply transfers exactly as written in the table.
                if x == 1:
                    score[owner] += 329*scale
                    for w in free:
                        score[w] -= (329 if m == 1 else 121)*scale
                    for w in other:
                        score[w] -= 208*scale//len(other)
                if x == 2 and m > 2:
                    amount = (26 if m == 3 else 67)*scale
                    for w in free:
                        score[w] -= amount
                    for w in other:
                        score[w] += 2*amount//len(other)
                if x == 3:
                    score[owner] += 3*59*scale
                    for w in free:
                        score[w] -= 59*scale
            lost = int(0 in a and 0 not in above)
            net = 1000*(len(blocked)-2*len(u))-57*(len(a)-lost)
            need(sum(score.values()) == net*scale, 'conservation')
            for v, amount in score.items():
                signed[v, u-held_out[v]] += weight*amount
        need(states == len(full) and size_twice == 2*total_size, 'mixture')
        need(2000*total_size >= 943*len(full)*len(a), 'lower bound')
        need(all(x <= 0 for x in signed.values()), 'conditional expectation')
        groups += len(signed)
    return examples, outcomes, groups


def main():
    tests = []
    # Every rooted tree through six vertices admits such a labelling.
    for n in range(1, 7):
        for p in product(*(range(i) for i in range(1, n))):
            tests.append(check((-1, *p)))
    # Force groups with 3, 4 and 5 children in A. Each child can be
    # blocked from below independently of every other one.
    for count in (3, 4, 5):
        p = (-1,) + (0,)*count + tuple(range(1, count+1))
        tests.append(check(p, range(1, count+1)))
    examples, outcomes, groups = map(sum, zip(*tests))
    print(json.dumps({'surface': 'S:triage:993', 'parent_arrays': len(tests),
                      'choices_of_A': examples, 'choices_of_U': outcomes,
                      'conditional_groups': groups}))


if __name__ == '__main__':
    main()
