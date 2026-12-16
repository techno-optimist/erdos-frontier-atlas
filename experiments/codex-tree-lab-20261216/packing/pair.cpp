// Enumerate pairs of trees that can be removed while leaving two half-complete hosts.
// C++17, no external libraries. Run e.g. c++ -O3 -std=c++17 pair.cpp -o pair; ./pair 15
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;

namespace {
using Word = uint64_t;
constexpr int N = 15;
using Graph = array<int, N>; // adjacency masks
int n, all;
int bit(int i) { return 1 << i; }
int low(int bits) { return __builtin_ctz(unsigned(bits)); }
int sizeOf(int mask) { return __builtin_popcount(unsigned(mask)); }
void require(bool ok, string msg) { if (!ok) throw runtime_error(msg); }

void link(Graph &g, int i, int j) {
    g[i] |= bit(j);
    g[j] |= bit(i);
}
Graph half(int k) {
    Graph g{};
    for (int i = 0; i < k; ++i) for (int j = 0; j < i; ++j)
        if (i + j < k) link(g, i, j);
    return g;
}
int edgeCount(const Graph &g) {
    int twice = 0;
    for (int i = 0; i < n; ++i) {
        if (g[i] & (bit(i) | ~all)) throw runtime_error("loop or outside edge");
        for (int j = 0; j < i; ++j)
            if (((g[i] >> j) ^ (g[j] >> i)) & 1) throw runtime_error("asymmetry");
        twice += sizeOf(g[i]);
    }
    return twice / 2;
}

// Collision-free AHU strings, used at catalogue construction only.
string code(const Graph &g, int root, int from) {
    vector<string> children;
    for (int b = g[root] & ~from; b; b &= b-1)
        children.push_back(code(g, low(b), bit(root)));
    sort(children.begin(), children.end());
    string s = "(";
    for (auto &ch : children) s += ch;
    return s + ")";
}
string canonical(const Graph &g, int mask) {
    string best = "x";
    for (; mask; mask &= mask-1) best = min(best, code(g, low(mask), 0));
    return best;
}
using Trees = vector<Graph>;
Trees nextTrees(const Trees &prev, int k) {
    set<string> seen;
    Trees v;
    for (auto &old : prev) for (int j = 0; j < k-1; ++j) {
        Graph g = old;
        link(g, k-1, j);
        if (seen.insert(canonical(g, bit(k)-1)).second) v.push_back(g);
    }
    return v;
}

// Rooted hashes speed up repeated tree recognition. Every possible root of
// every tree is inserted. A collision between two unequal unrooted shapes aborts.
Word rooted(const Graph &g, int root, int from) {
    Word x = 1;
    for (int b = g[root] & ~from; b; b &= b-1)
        x += rooted(g, low(b), bit(root));
    x ^= x >> 31;
    x *= 0x9E3779B97F4A7C15ULL;
    x ^= x >> 25;
    x *= 0xD1B54A32D192ED03ULL;
    return x ^ (x >> 28);
}
struct Lookup {
    struct Entry { Word key = 0; int id = -1; };
    static constexpr unsigned mask = (1u << 18) - 1;
    vector<Entry> tab = vector<Entry>(mask+1);
    void init(const Trees &v, int k) {
        require(v.size()*k < mask, "capacity");
        for (int j = 0; j < int(v.size()); ++j) for (int r = 0; r < k; ++r) {
            Word key = rooted(v[j], r, 0);
            unsigned i = key & mask;
            while (tab[i].id != -1 && tab[i].key != key) i = (i+1) & mask;
            if (tab[i].id != -1 && tab[i].id != j) throw runtime_error("shape collision");
            tab[i] = {key, j};
        }
    }
    int id(Word key) const {
        unsigned i = key & mask;
        while (tab[i].id != -1) {
            if (tab[i].key == key) return tab[i].id;
            i = (i+1) & mask;
        }
        throw runtime_error("unknown tree");
    }
};
Lookup redIndex, blueIndex;
Trees larger, smaller;
int columns;

struct Forest {
    Graph g{};
    int parent[N];
    Forest() { for (int i = 0; i < N; ++i) parent[i] = i; }
    int rep(int v) const { while (parent[v] != v) v = parent[v]; return v; }
};
Forest red, blue;
struct Edge { int u, v, last; };
Edge edges[2*N];
Graph first, second, pos;
vector<Word> coverage;
Word found = 0, splits = 0, hosts = 0;
int askR = -1, askB = -1;
string output;
int checkpoint = 0;
bool wantExample() { return askR >= 0; }
struct Stop {};
void printEdges(const Graph &g) {
    cout << "[";
    bool comma = false;
    for (int i = 0; i < n; ++i) for (int j = 0; j < i; ++j)
        if (g[i] & bit(j)) {
            if (comma) cout << ",";
            cout << "[" << j << "," << i << "]";
            comma = true;
        }
    cout << "]";
}
void example(int missing) {
    require(canonical(red.g, all) == canonical(larger[askR], all), "wrong red");
    require(canonical(blue.g, all ^ missing) == canonical(smaller[askB], bit(n-1)-1), "wrong blue");
    cout << "{\"n\":" << n << ",\"pair\":[" << askR << "," << askB << "],\"red\":";
    printEdges(red.g);
    cout << ",\"blue\":";
    printEdges(blue.g);
    cout << ",\"first\":";
    printEdges(first);
    cout << ",\"second_map\":[";
    for (int j = 0; j < n-3; ++j) cout << (j ? "," : "") << pos[j];
    cout << "]}\n";
    throw Stop{};
}
void emit(int missing) {
    ++splits;
    int i = redIndex.id(rooted(red.g, 0, 0));
    int j = blueIndex.id(rooted(blue.g, missing == 1, 0));
    unsigned k = i * columns + j;
    Word mask = Word(1) << (k & 63);
    Word &w = coverage[k >> 6];
    if (!(w & mask)) {
        w |= mask;
        ++found;
        if (i == askR && j == askB) example(missing);
    }
}

// Assign each residual edge to one of two initially empty forests. A union
// inside one component would close a cycle. Undo by restoring one parent.
void split(int i, int missing, int nr) {
    if (i == 2*n-3) {
        if (missing && nr == n-1) emit(missing);
        return;
    }
    Edge e = edges[i];
    int u = e.u, v = e.v, x = bit(u), y = bit(v);
    if (nr < n-1) {
        int a = red.rep(u), b = red.rep(v);
        if (a != b) {
            int skip = missing;
            if ((e.last & 1) && !blue.g[u]) skip |= x;
            if ((e.last & 2) && !blue.g[v]) skip |= y;
            if (!(skip & (skip-1))) {
                red.parent[a] = b;
                red.g[u] ^= y;
                red.g[v] ^= x;
                split(i+1, skip, nr+1);
                red.g[u] ^= y;
                red.g[v] ^= x;
                red.parent[a] = a;
            }
        }
    }
    if (i-nr < n-2 && (!(e.last & 1) || red.g[u]) && (!(e.last & 2) || red.g[v])) {
        int a = blue.rep(u), b = blue.rep(v);
        if (a != b) {
            blue.parent[a] = b;
            blue.g[u] ^= y;
            blue.g[v] ^= x;
            split(i+1, missing, nr);
            blue.g[u] ^= y;
            blue.g[v] ^= x;
            blue.parent[a] = a;
        }
    }
}
void writeBits() {
    if (output.empty()) return;
    ofstream f(output, ios::binary);
    size_t bytes = (larger.size()*columns+7)/8;
    for (size_t j = 0; j < bytes; ++j)
        f.put(char((coverage[j/8] >> (8*(j%8))) & 255));
    f.close();
    require(bool(f), "cannot write coverage");
}
void tryHost() {
    Graph g = first, deg{}, order{};
    for (int i = 0; i < n; ++i) g[i] ^= all ^ bit(i);
    for (int i = 0; i < n-3; ++i) for (int j = 0; j < n-3; ++j)
        if (second[i] & bit(j)) g[pos[i]] ^= bit(pos[j]);
    if (edgeCount(g) != 2*n-3) throw runtime_error("residual size");
    for (int i = 0; i < n; ++i) deg[i] = sizeOf(g[i]);
    // Place low residual degrees first. Prefer to finish touched vertices.
    int remaining = all;
    for (int k = 0; k < n; ++k) {
        int best = 1000, at = -1;
        for (int b = remaining; b; b &= b-1) {
            int i = low(b);
            int score = 3 * sizeOf(g[i] & remaining) - deg[i];
            if (score < best) { at = i; best = score; }
        }
        order[k] = at;
        remaining ^= bit(at);
    }
    int used = 0;
    for (int i = 0; i < n; ++i) for (int j = i+1; j < n; ++j) {
        int u = order[i], v = order[j];
        if (g[u] & bit(v)) {
            int last = (--deg[u] == 0) + 2*(--deg[v] == 0);
            edges[used++] = {u, v, last};
        }
    }
    split(0, 0, 0);
    ++hosts;
    if (checkpoint && hosts % checkpoint == 0) {
        cerr << hosts << " alignments, " << found << " distinct pairs\n";
        writeBits();
    }
}
Graph avail, degree, target;
void alignHosts(int i, int used, bool weak) {
    if (i == n-3) { tryHost(); return; }
    int cand = all ^ used;
    for (int j = 0; j < i; ++j)
        if (second[i] & bit(j)) cand &= avail[pos[j]];
    for (; cand; cand &= cand-1) {
        int v = low(cand);
        int d = degree[v] - target[i];
        if (d < 1 || (weak && d == 1)) continue;
        // Equal-degree neighbors in either threshold order are twins.
        if (i && target[i-1] == target[i] && pos[i-1] > v) continue;
        if (v && degree[v] == degree[v-1] && !(used & bit(v-1))) continue;
        pos[i] = v;
        alignHosts(i+1, used | bit(v), weak || d == 1);
    }
}

void run() {
    all = bit(n)-1;
    Trees t(1);
    for (int i = 2; i < n; ++i) t = nextTrees(t, i);
    smaller = std::move(t);
    larger = nextTrees(smaller, n);
    columns = int(smaller.size());
    redIndex.init(larger, n);
    blueIndex.init(smaller, n-1);
    coverage.resize((larger.size()*columns+63)/64);
    first = half(n-2);
    second = half(n-3);
    require(edgeCount(first) == (n-2)*(n-2)/4 && edgeCount(second) == (n-3)*(n-3)/4,
            "threshold edge count");
    for (int i = 0; i < n; ++i) {
        avail[i] = first[i] ^ all ^ bit(i);
        degree[i] = sizeOf(avail[i]);
        target[i] = sizeOf(second[i]);
    }
    alignHosts(0, 0, false);
    if (wantExample()) {
        cout << "{\"found\":false}\n";
        return;
    }
    writeBits();
    Word digest = 14695981039346656037ULL;
    for (size_t j = 0; j < (larger.size()*columns+7)/8; ++j) {
        digest ^= (coverage[j/8] >> (8*(j%8))) & 255;
        digest *= 1099511628211ULL;
    }
    cout << "{\"n\":" << n << ",\"larger\":" << larger.size()
         << ",\"smaller\":" << smaller.size() << ",\"alignments\":" << hosts
         << ",\"splits\":" << splits << ",\"covered\":" << found
         << ",\"missing\":" << larger.size()*columns-found
         << ",\"fnv1a64\":\"" << hex << digest << "\"}\n";
}
} // namespace

int main(int argc, char **argv) {
    try {
        require(argc > 1, "usage: pair n [--bits file] [--checkpoint interval] [--example i j]");
        n = stoi(argv[1]);
        require(n >= 6 && n <= N, "require 6 <= n <= 15");
        for (int i = 2; i < argc; ++i) {
            string arg = argv[i];
            if (arg == "--bits" && i+1 < argc) output = argv[++i];
            else if (arg == "--checkpoint" && i+1 < argc) checkpoint = stoi(argv[++i]);
            else if (arg == "--example" && i+2 < argc) {
                askR = stoi(argv[++i]);
                askB = stoi(argv[++i]);
                require(askR >= 0 && askB >= 0, "nonnegative shape ids required");
            } else throw runtime_error("unknown or incomplete argument");
        }
        run();
    } catch (const Stop &) {
        return 0;
    } catch (const exception &e) {
        cerr << e.what() << "\n";
        return 1;
    }
}
