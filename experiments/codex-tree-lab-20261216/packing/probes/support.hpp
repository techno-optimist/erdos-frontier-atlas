// Exact lookahead. A bit in the tail mask is an entire (T7,T5,T3) tuple.
#pragma once
#include "hosts.hpp"

namespace odd {
constexpr Mask tails = (Mask(1) << 33) - 1;
constexpr Mask shapes9 = (Mask(1) << 47) - 1;
inline int bit_index(Mask bits) { return __builtin_ctzll(bits); }

// Sorting by a color only increases cache hits. Equal cache keys include
// all edges of a relabelled graph and hence imply actual isomorphism.
struct Adjacency {
    Mask lo = 0;
    unsigned hi = 0;
    bool operator==(const Adjacency& b) const { return lo == b.lo && hi == b.hi; }
};
struct Hash {
    std::size_t operator()(const Adjacency& x) const {
        return std::size_t(x.lo * 0x9E3779B97F4A7C15ULL + x.hi);
    }
};
inline Adjacency fingerprint(const Graph& g, int used) {
    array<unsigned,N> weight{}, code{};
    array<int,N> order{}, position{};
    for (int m = used; m; m &= m-1) {
        int x = low(m);
        weight[x] = 1U << (2*(g.degree(x)-1));
    }
    int n = 0;
    for (int m = used; m; m &= m-1) {
        int x = low(m);
        unsigned c = unsigned(g.degree(x)) << 27;
        for (int v = g.nb[x]; v; v &= v-1) c += weight[low(v)];
        code[x] = c;
        int j = n++;
        while (j && code[order[j-1]] < c) { order[j] = order[j-1]; --j; }
        order[j] = x;
    }
    for (int i = 0; i < n; ++i) position[order[i]] = bit(i);
    Adjacency word;
    for (int i = n-1; i > 0; --i) {
        int row = 0;
        for (int v = g.nb[order[i]]; v; v &= v-1) row |= position[low(v)];
        word.hi = (word.hi << i) | unsigned(word.lo >> (64-i));
        word.lo = (word.lo << i) | unsigned(row & (bit(i)-1));
    }
    return word;
}

struct Tail {
    const Catalogue& trees;
    std::unordered_map<Adjacency,Mask,Hash> memo;
    array<Mask,N> possible{};

    explicit Tail(const Catalogue& c) : trees(c) {
        for (int a = 0; a < 11; ++a) for (int b = 0; b < 3; ++b) {
            int x = trees[7][a].deg[0], y = trees[5][b].deg[0];
            for (int d = std::max(x,y); d < N && d <= x+y+2; ++d)
                possible[d] |= Mask(1) << (3*a+b);
        }
    }
    Mask query(const Graph& g, Mask requested) {
        int used = 0, maxd = 0;
        for (int i = 0; i < N; ++i) if (g.nb[i]) {
            used |= bit(i);
            maxd = std::max(maxd,g.degree(i));
        }
        if (size_of(used)<7 || !(requested & possible[maxd])) return 0;
        auto sig = fingerprint(g,used);
        auto it = memo.find(sig);
        if (it != memo.end()) return it->second;
        Mask found = 0;
        Family row{};
        for (Mask m = possible[maxd]; m; m &= m-1) {
            int i = bit_index(m);
            row[7] = i/3;
            row[5] = i%3;
            if (pack(g,7,row,trees)) found |= Mask(1) << i;
        }
        if (memo.size() < 600000) memo.emplace(sig,found);
        return found;
    }
    bool pair(const Graph& g, int i, int j, Mask& missing) {
        // Try the star first if the order-nine shape is a star.
        const Tree& a = j ? trees[11][i] : trees[9][j];
        const Tree& b = j ? trees[9][j] : trees[11][i];
        return place(g,a,[&](const Graph& h) {
            return place(h,b,[&](const Graph& r) {
                missing &= ~query(r,missing);
                return missing == 0;
            });
        });
    }
};
} // namespace odd
