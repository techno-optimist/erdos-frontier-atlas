// Sufficient star reductions for the changed host E(n).
#pragma once
#include "trees.hpp"

namespace move1 {
struct Matches {
    Mask ordinary = 0, fork = 0;
    bool accepts(Matches other) const {
        return (ordinary & other.ordinary) || (fork & other.fork);
    }
};

Mask leaves(const Graph& t) {
    Mask m = 0;
    for (int i = 0; i < t.n; ++i) if (t.degree(i) == 1) m |= bit(i);
    return m;
}

// For each usable center in the largest tree, record the required
// degree at the center of the smaller tree. Its size is m.
Matches demand(const Graph& t, int m) {
    int n = t.n;
    Mask tips = leaves(t);
    Matches out;
    for (int x = 0; x < n; ++x) {
        int b = n - 1 - t.degree(x);
        int count = pop(t.a[x] & tips);
        if (b < 1 || b >= m || count < n - 1 - m) continue;
        if (m < n - 2) {
            out.ordinary |= bit(b);
            continue;
        }
        for (Mask neighbors = t.a[x] & ~tips; neighbors;) {
            int q = take(neighbors);
            if (t.degree(q) >= 3) out.ordinary |= bit(b);
            else if (count >= 2 && (t.a[q] & ~bit(x) & ~tips)) out.fork |= bit(b);
        }
    }
    return out;
}

Matches supply(const Graph& t) {
    Mask tips = leaves(t);
    Matches out;
    for (int y = 0; y < t.n; ++y) {
        Mask d = bit(t.degree(y));
        out.ordinary |= d;
        for (Mask nbr = t.a[y]; nbr;) {
            int z = take(nbr);
            if (t.a[z] & tips & ~bit(y)) out.fork |= d;
        }
    }
    return out;
}
}
