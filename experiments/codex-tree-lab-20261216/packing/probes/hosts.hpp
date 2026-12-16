// Odd-order tree packing in a simple host with at most 13 active vertices.
// C++17. No graph library, external catalogue or random numbers.
#pragma once
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>

namespace odd {
using std::array;
using std::map;
using std::string;
using std::vector;
using Mask = std::uint64_t;
constexpr int N = 13;
constexpr int ALL = (1 << N) - 1;
inline int size_of(int bits) { return __builtin_popcount(unsigned(bits)); }
inline int low(int bits) { return __builtin_ctz(unsigned(bits)); } // Nonzero arguments only
inline int bit(int x) { return 1 << x; }
inline void need(bool ok, const string& detail) {
    if (!ok) throw std::runtime_error(detail);
}

struct Graph {
    array<int, N> nb{};
    int degree(int u) const { return size_of(nb[u]); }
    void add(int u, int v) { nb[u] |= bit(v); nb[v] |= bit(u); }
    void erase(int u, int v) { nb[u] &= ~bit(v); nb[v] &= ~bit(u); }
    int active() const {
        int count = 0;
        for (int m : nb) count += (m != 0);
        return count;
    }
    int edges() const {
        int count = 0;
        for (int m : nb) count += size_of(m);
        return count / 2;
    }
    bool valid() const {
        for (int x = 0; x < N; ++x) {
            if ((nb[x] & ~ALL) || (nb[x] & bit(x))) return false;
            for (int y = 0; y < N; ++y)
                if (((nb[x] >> y) ^ (nb[y] >> x)) & 1) return false;
        }
        return true;
    }
};

inline std::ostream& operator<<(std::ostream& out, const Graph& g) {
    for (int i = 0; i < N; ++i) out << (i ? " " : "") << g.nb[i];
    return out;
}
inline Graph parse(const string& row) {
    std::istringstream s(row);
    Graph g;
    for (int& m : g.nb) need(bool(s >> m), "expected 13 adjacency masks");
    string extra;
    need(!(s >> extra) && g.valid() && g.edges() == 30, "invalid 30-edge host");
    return g;
}

// Unrooted isomorphism by taking the least balanced-parenthesis encoding
// among all roots. A rooted encoding is the sorted multiset of child encodings.
inline string rooted(const Graph& g, int x, int previous) {
    vector<string> children;
    for (int m = g.nb[x] & ~bit(previous); m; m &= m-1)
        children.push_back(rooted(g, low(m), x));
    std::sort(children.begin(), children.end());
    string name = "(";
    for (const string& child : children) name += child;
    return name + ")";
}
inline string tree_key(const Graph& g, int k) {
    string result = "~";
    for (int x = 0; x < k; ++x) result = std::min(result, rooted(g, x, N));
    return result;
}

// A high-degree-first connected ordering of the tree. Every vertex except
// the first has exactly one older neighbor. Children with isomorphic rooted branches are interchangeable.
struct Tree {
    int k;
    array<int, N> parent{}, deg{}, sibling{};
    Tree(const Graph& g, int order) : k(order) {
        int used = 0;
        array<int, N> id{}, vertex{};
        array<string, N> branch{};
        sibling.fill(-1);
        for (int i = 0; i < k; ++i) {
            int u = -1;
            for (int v = 0; v < k; ++v)
                if (!(used & bit(v)) && (!i || (used & g.nb[v])) &&
                    (u < 0 || g.degree(v) > g.degree(u))) u = v;
            need(u >= 0, "disconnected tree");
            id[u] = i;
            vertex[i] = u;
            parent[i] = i ? id[low(used & g.nb[u])] : -1;
            deg[i] = g.degree(u);
            used |= bit(u);
            if (i) {
                branch[i] = rooted(g,u,vertex[parent[i]]);
                for (int j = 1; j < i; ++j)
                    if (parent[j] == parent[i] && branch[j] == branch[i]) sibling[i] = j;
            }
        }
    }
    string name() const {
        string answer;
        for (int i = 1; i < k; ++i) answer += char('0' + parent[i]);
        return answer;
    }
    int leaves() const { return std::count(deg.begin(), deg.begin()+k, 1); }
};

using Catalogue = array<vector<Tree>, 12>;
inline Catalogue catalogue() {
    Catalogue trees;
    vector<Graph> before(1);
    constexpr int counts[] = {0,1,1,1,2,3,6,11,23,47,106,235};
    for (int k = 2; k <= 11; ++k) {
        map<string, Graph> layer;
        for (Graph g : before) for (int x = 0; x < k-1; ++x) {
            Graph h = g;
            h.add(x, k-1);
            layer.emplace(tree_key(h, k), h);
        }
        need(int(layer.size()) == counts[k], "tree count mismatch");
        before.clear();
        for (const auto& entry : layer) {
            before.push_back(entry.second);
            trees[k].emplace_back(entry.second, k);
        }
        std::stable_sort(trees[k].begin(), trees[k].end(), [](const Tree& a, const Tree& b) {
            if (a.deg[0] != b.deg[0]) return a.deg[0] > b.deg[0];
            return a.leaves() < b.leaves();
        });
    }
    return trees;
}

// Enumerate injective embeddings of t. Stop when the callback accepts the
// remaining graph. Positions of interchangeable sibling roots must increase.
template<class F> struct Search {
    Graph g;
    const Tree& t;
    F accept;
    array<int, N> pos{}, eligible{};

    bool visit(int i, int used) {
        int options = eligible[t.deg[i]] & ~used;
        if (i) options &= g.nb[pos[t.parent[i]]];
        if (t.sibling[i] >= 0) options &= ~(bit(pos[t.sibling[i]] + 1) - 1);
        for (; options; options &= options-1) {
            int u = low(options);
            pos[i] = u;
            if (i) g.erase(u, pos[t.parent[i]]);
            bool done = i+1 == t.k ? accept(g) : visit(i+1, used | bit(u));
            if (done) return true;
            if (i) g.add(u, pos[t.parent[i]]);
        }
        return false;
    }
    bool run() {
        for (int i = 0; i < N; ++i) eligible[g.degree(i)] |= bit(i);
        for (int d = N-2; d >= 1; --d) eligible[d] |= eligible[d+1];
        return visit(0, 0);
    }
};
template<class F>
bool place(const Graph& g, const Tree& t, F f) {
    Search<F> search{g,t,f};
    return search.run();
}

using Family = array<int, 12>;
inline bool pack(const Graph& g, int k, const Family& shapes, const Catalogue& trees) {
    if (k == 3) {
        // The two surviving edges must meet.
        for (int m : g.nb) if (m & (m-1)) return true;
        return false;
    }
    return place(g, trees[k][shapes[k]], [&](const Graph& h) {
        return pack(h, k-2, shapes, trees);
    });
}
inline bool all_tuples(const Graph& g, int k, const Catalogue& trees) {
    Family shapes{};
    auto visit = [&](auto&& self, int i) -> bool {
        if (i < 5) return pack(g, k, shapes, trees);
        for (int j = 0; j < int(trees[i].size()); ++j) {
            shapes[i] = j;
            if (!self(self, i-2)) return false;
        }
        return true;
    };
    return visit(visit, k);
}

// A universal host has one and only one possible maximum-star center.
// Delete it and repeat. A key gives each center's neighbors among earlier
// centers, followed by sorted incidence columns for all remaining vertices.
inline string key(const Graph& g, int k) {
    string result;
    int used = 0;
    array<int, N> color{};
    for (int j = k; j >= 3; j -= 2) {
        int top = -1;
        for (int x = 0; x < N; ++x) if (!(used & bit(x))) {
            int d = size_of(g.nb[x] & ~used);
            if (d >= j-1) {
                if (d > j-1 || top >= 0) return {};
                top = x;
            }
        }
        if (top < 0) return {};
        result += char(color[top]);
        used |= bit(top);
        for (int m = g.nb[top] & ~used; m; m &= m-1)
            color[low(m)] |= bit((k-j)/2);
    }
    string outside;
    for (int x = 0; x < N; ++x) if (!(used & bit(x))) outside += char(color[x]);
    std::sort(outside.begin(), outside.end());
    return result + outside;
}

using Bank = map<string, Graph>;
inline Bank extend(const Bank& previous, int k, int vertices) {
    Bank current;
    for (const auto& entry : previous) {
        Graph h;
        for (int x = 0; x < vertices-1; ++x) h.nb[x+1] = entry.second.nb[x] << 1;
        // Add a new center at 0 with k-1 distinct neighbors.
        for (int m = bit(k-1)-1; m < bit(vertices-1); ) {
            Graph b = h;
            for (int v = m; v; v &= v-1) b.add(0, low(v)+1);
            string id = key(b,k);
            need(!id.empty(), "star extension did not peel");
            current.emplace(id,b);
            // Next larger integer with the same number of one bits.
            int one = m & -m, next = m + one;
            m = next | (((m ^ next) >> 2) / one);
        }
    }
    return current;
}

inline Bank lower(const Catalogue& trees) {
    Bank good = {{"", Graph{}}};
    constexpr int expected[] = {0,0,0,1,0,3,0,22,0,572};
    for (int k = 3; k <= 9; k += 2) {
        Bank candidates = extend(good, k, N - (11-k)/2);
        good.clear();
        for (const auto& e : candidates)
            if (all_tuples(e.second,k,trees)) good.insert(e);
        need(int(good.size()) == expected[k], "lower census mismatch");
        std::cerr << "order " << k << " accepted " << good.size()
                  << " of " << candidates.size() << " candidates\n";
    }
    return good;
}

// Compact key at order 9. The first six bits record adjacency among the
// four forced centers. Nine nibbles record the sorted remaining columns.
inline Mask key9(const Graph& g) {
    int chosen = 0;
    array<int,4> rows{};
    unsigned edges = 0;
    for (int i = 0; i < 4; ++i) {
        int a = -1;
        for (int x = 0; x < N; ++x) if (!(chosen & bit(x))) {
            int d = size_of(g.nb[x] & ~chosen);
            if (d >= 8-2*i) {
                if (d > 8-2*i || a >= 0) return 0;
                a = x;
            }
        }
        if (a < 0) return 0;
        for (int j = 0; j < i; ++j) edges = 2*edges + ((rows[j] >> a) & 1);
        chosen |= bit(a);
        rows[i] = g.nb[a];
    }
    array<int,9> outside{};
    int n = 0;
    for (int m = ALL & ~chosen; m; m &= m-1) {
        int x = low(m), v = 0;
        for (int row : rows) v = 2*v + ((row >> x) & 1);
        int j = n++;
        while (j && outside[j-1] > v) { outside[j] = outside[j-1]; --j; }
        outside[j] = v;
    }
    Mask result = edges;
    for (int col : outside) result = 16*result + col;
    return result;
}
using Index = std::unordered_set<Mask>;
inline Index packed(const Bank& bank) {
    Index ids;
    for (const auto& e : bank) {
        Mask k = key9(e.second);
        need(k && ids.insert(k).second, "packed signature collision");
    }
    return ids;
}
inline bool strict(const Graph& g, const Catalogue& trees, const Index& ids) {
    for (int i = 234; i >= 0; --i)
        if (!place(g, trees[11][i], [&](const Graph& h) {
            Mask code = key9(h);
            return code && ids.count(code) != 0;
        })) return false;
    return true;
}
} // namespace odd
