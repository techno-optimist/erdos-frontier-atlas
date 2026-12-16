// A second check of the eleven-vertex theorem by enumerating edge subsets.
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
#include <unordered_map>
#include <vector>

using namespace std;
using Bits = uint64_t;
constexpr int n = 11;
using Graph = array<unsigned,n>;
Bits bit(int i) { return Bits(1) << i; }
int size_of(unsigned s) { return __builtin_popcount(s); }
int first(unsigned s) { return __builtin_ctz(s); }
void insist(bool ok, const char* msg) {
    if (!ok) throw runtime_error(msg);
}
void join(Graph& g, int i, int j) {
    g[i] |= bit(j);
    g[j] |= bit(i);
}
void cut(Graph& g, int i, int j) {
    g[i] ^= bit(j);
    g[j] ^= bit(i);
}
Graph subtract(const Graph& g, const Graph& h) {
    Graph r;
    for (int i = 0; i < n; ++i) r[i] = g[i] ^ h[i];
    return r;
}
unsigned live(const Graph& g) {
    unsigned u = 0;
    for (auto a : g) u |= a;
    return u;
}
int peak(const Graph& g) {
    int d = 0;
    for (auto a : g) d = max(d,size_of(a));
    return d;
}

// Every depth-first exploration of a plane rooted tree is a sequence
// of k-1 descents and k-1 ascents. Precompute the shape represented by
// every legal such sequence, with no ordering required during lookup.
struct Alphabet {
    map<string,int> by_name[12];
    vector<Graph> examples[12];
    vector<short> decode[12];
    array<int,12> at{};
    string rooted(const Graph& g, int x, int from) {
        vector<string> keys;
        for (unsigned y = g[x] & ~bit(from); y; y &= y-1)
            keys.push_back(rooted(g,first(y),x));
        sort(keys.begin(),keys.end());
        string result = ".";
        for (auto& s : keys) result += s;
        return result + "/";
    }
    string canonical(const Graph& g) {
        unsigned active = live(g);
        while (size_of(active) > 2) {
            unsigned next = active;
            for (unsigned b = active; b; b &= b-1)
                if (size_of(g[first(b)] & active) == 1) next ^= bit(first(b));
            insist(next && next != active,"bad tree");
            active = next;
        }
        int a = first(active);
        active &= active-1;
        if (!active) return rooted(g,a,a);
        int b = first(active);
        string x = rooted(g,a,b), y = rooted(g,b,a);
        return ":" + min(x,y) + max(x,y);
    }
    void plane(int k, Graph& g, int used, int depth, unsigned code) {
        if (!depth && used == k) {
            auto p = by_name[k].emplace(canonical(g),int(examples[k].size()));
            if (p.second) examples[k].push_back(g);
            decode[k][code] = p.first->second;
            return;
        }
        if (used < k) {
            at[depth+1] = used;
            join(g,at[depth],used);
            plane(k,g,used+1,depth+1,2*code+1);
            cut(g,at[depth],used);
        }
        if (depth) {
            int saved = at[depth];
            plane(k,g,used,depth-1,2*code);
            at[depth] = saved;
        }
    }
    Alphabet() {
        for (int k : {5,7,9,11}) {
            decode[k].assign(bit(2*k-2),-1);
            Graph g{};
            plane(k,g,1,0,0);
        }
        insist(examples[5].size()==3 && examples[7].size()==11 &&
               examples[9].size()==47 && examples[11].size()==235,"tree counts");
    }
    unsigned trace(const Graph& g, int x, int from, unsigned value) const {
        for (unsigned y = g[x] & ~bit(from); y; y &= y-1)
            value = 2*trace(g,first(y),x,2*value+1);
        return value;
    }
    int identify(const Graph& tree, int k) const {
        int v = first(live(tree));
        int id = decode[k][trace(tree,v,v,0)];
        insist(id >= 0,"unrecognized tree");
        return id;
    }
} alphabet;

struct Edge { int u,v; };
struct Edges {
    array<Edge,30> e{};
    int count = 0;
    explicit Edges(const Graph& g) {
        for (int x = 0; x < n; ++x)
            for (unsigned v = g[x] & (bit(x)-1); v; v &= v-1) {
                insist(count < 30,"too many edges");
                e[count++] = {x,first(v)};
            }
    }
};

// A forest of k-1 edges on k nonisolated vertices must be a tree.
// Backtrack over increasing edge indices, merging two components each time.
template<class Yield>
struct Forests {
    Edges edges;
    int k;
    Yield yield;
    Graph tree{};
    int parent[n]{};
    int root(int x) const {
        while (parent[x] != x) x = parent[x];
        return x;
    }
    void visit(int start, int left, unsigned used) {
        if (!left) {
            if (size_of(used) == k) yield(tree);
            return;
        }
        for (int i = start; i <= edges.count-left; ++i) {
            auto [u,v] = edges.e[i];
            unsigned active = used | bit(u) | bit(v);
            if (size_of(active) > k) continue;
            int a = root(u), b = root(v);
            if (a == b) continue;
            parent[b] = a;
            join(tree,u,v);
            visit(i+1,left-1,active);
            cut(tree,u,v);
            parent[b] = b;
        }
    }
    void run() {
        for (int x = 0; x < n; ++x) parent[x] = x;
        visit(0,k-1,0);
    }
};
template<class Yield>
void enumerate(const Graph& g, int k, Yield yield) {
    Forests<Yield>{Edges(g),k,yield}.run();
}

// Relabel by degree and neighbor-degree classes. Keeping the complete
// lower adjacency triangle means that cache hits always imply isomorphism.
Bits signature(const Graph& g) {
    int order[n]{};
    Bits code[n]{};
    for (int i = 0; i < n; ++i) {
        code[i] = Bits(size_of(g[i])) << 48;
        for (unsigned b = g[i]; b; b &= b-1)
            code[i] += bit(4*size_of(g[first(b)]));
        int j = i;
        while (j && code[order[j-1]] < code[i]) {
            order[j] = order[j-1];
            --j;
        }
        order[j] = i;
    }
    Bits key = 0;
    for (int i = 0; i < n; ++i) for (int j = 0; j < i; ++j)
        key = 2*key + ((g[order[i]] >> order[j]) & 1);
    return key;
}

constexpr Bits tail_all = (Bits(1)<<33)-1;
using Row = array<Bits,47>;
unordered_map<Bits,Bits> small;
unordered_map<Bits,Row> medium;

bool connected5(const Graph& g) {
    unsigned u = live(g);
    if (size_of(u) != 5) return false;
    unsigned seen = 0, todo = bit(first(u));
    while (todo) {
        int v = first(todo);
        seen |= bit(v);
        todo = (todo | g[v]) & ~seen;
    }
    return seen == u;
}

Bits last_three(const Graph& g) {
    Bits key = signature(g);
    auto [it,inserted] = small.emplace(key,0);
    if (!inserted) return it->second;
    Bits& answer = it->second;
    enumerate(g,7,[&](const Graph& seven) {
        int pos = 3*alphabet.identify(seven,7);
        if (((answer >> pos) & 7) == 7) return;
        Graph remaining = subtract(g,seven);
        Edges choices(remaining);
        for (int i = 0; i < 6; ++i) for (int j = 0; j < i; ++j) {
            auto [a,b] = choices.e[i];
            auto [c,d] = choices.e[j];
            if (a != c && b != c && a != d && b != d) continue;
            Graph five = remaining;
            cut(five,a,b);
            cut(five,c,d);
            if (connected5(five)) answer |= bit(pos+alphabet.identify(five,5));
        }
    });
    return answer;
}

const Row& last_four(const Graph& g) {
    Bits key = signature(g);
    auto [it,inserted] = medium.emplace(key,Row{});
    if (!inserted) return it->second;
    auto& masks = it->second;
    enumerate(g,9,[&](const Graph& nine) {
        int j = alphabet.identify(nine,9);
        if (masks[j] != tail_all) masks[j] |= last_three(subtract(g,nine));
    });
    return masks;
}

// High-yield residuals only, for the initial pass.
bool useful(const Graph& g) {
    unsigned remaining = live(g);
    for (int d : {8,6,4,2}) {
        int best = -1;
        for (unsigned b = remaining; b; b &= b-1) {
            int x = first(b);
            if (size_of(g[x]&remaining) >= d) { best = x; break; }
        }
        if (best < 0 || size_of(g[best]&remaining) != d) return false;
        remaining ^= bit(best);
    }
    return true;
}

using Matrix = array<Row,235>;
Matrix first_pass(const Graph& g) {
    Matrix m{};
    array<bool,235> full{};
    enumerate(g,11,[&](const Graph& tree) {
        Graph h = subtract(g,tree);
        if (!useful(h)) return;
        int i = alphabet.identify(tree,11);
        if (full[i]) return;
        auto& addition = last_four(h);
        full[i] = true;
        for (int j = 0; j < 47; ++j) {
            m[i][j] |= addition[j];
            if (m[i][j] != tail_all) full[i] = false;
        }
    });
    return m;
}

// The second pass has no structural condition on the residual. It
// examines every pair of top edge sets for any still missing word.
void finish(const Graph& g, Matrix& m) {
    array<int,235> need{};
    int pending = 0;
    for (int i = 0; i < 235; ++i) {
        for (Bits b : m[i]) need[i] += b != tail_all;
        pending += need[i] > 0;
    }
    if (!pending) return;
    enumerate(g,11,[&](const Graph& tree) {
        if (!pending) return;
        int i = alphabet.identify(tree,11);
        if (!need[i]) return;
        Graph h = subtract(g,tree);
        int degree = peak(h);
        bool any = false;
        for (int j = 0; j < 47; ++j) {
            if (m[i][j] != tail_all && peak(alphabet.examples[9][j]) <= degree) {
                any = true;
                break;
            }
        }
        if (!any) return;
        enumerate(h,9,[&](const Graph& nine) {
            if (!need[i]) return;
            int j = alphabet.identify(nine,9);
            if (m[i][j] == tail_all) return;
            m[i][j] |= last_three(subtract(h,nine));
            if (m[i][j] == tail_all) {
                --need[i];
                if (!need[i]) --pending;
            }
        });
    });
}

Graph read_line(const string& line) {
    istringstream in(line);
    Graph g{};
    for (auto& row : g) insist(bool(in >> row) && row < bit(n),"invalid mask");
    for (int i = 0; i < n; ++i) {
        insist(!(g[i]&bit(i)),"loop");
        for (int j = 0; j < i; ++j)
            insist(((g[i]>>j)&1) == ((g[j]>>i)&1),"asymmetry");
    }
    int a,b;
    string extra;
    insist(bool(in>>a>>b) && !a && !b && !(in>>extra),"invalid padding");
    insist(Edges(g).count == 30,"edge count");
    return g;
}

using Word = array<int,4>;
using Group = set<Word>;
using Groups = array<Group,11>;

Group failures(const Graph& g) {
    auto m = first_pass(g);
    finish(g,m);
    Group result;
    for (int i = 0; i < 235; ++i) for (int j = 0; j < 47; ++j)
        for (Bits b = tail_all ^ m[i][j]; b; b &= b-1) {
            int l = __builtin_ctzll(b);
            result.insert({i,j,l/3,l%3});
        }
    return result;
}

// Optional direct comparison with the first program's list of families.
Groups declared(const char* path) {
    Groups expected;
    ifstream in(path);
    insist(bool(in),"cannot read groups");
    string line;
    while (getline(in,line)) {
        if (line.rfind("Group ",0)) continue;
        istringstream fields(line.substr(6));
        int i;
        insist(bool(fields >> i) && i >= 1 && i <= 11,"bad group number");
        Word w{};
        string token;
        for (int j = 0; j < 4; ++j) {
            int k = 11-2*j;
            insist(bool(fields >> token) && int(token.size()) == k-1,"bad tree length");
            Graph g{};
            for (int v = 1; v < k; ++v) {
                int parent = token[v-1]-'0';
                insist(parent >= 0 && parent < v,"bad parent");
                join(g,v,parent);
            }
            w[j] = alphabet.identify(g,k);
        }
        insist(!(fields >> token) && expected[i-1].insert(w).second,"bad group row");
    }
    return expected;
}

int star(int k) {
    Graph g{};
    for (int x = 1; x < k; ++x) join(g,x,0);
    return alphabet.identify(g,k);
}

Groups lower(const char* path) {
    Groups groups;
    Group seen;
    ifstream in(path);
    string line;
    int expected[] = {1,3,1,1,1,1,1,1,9,3,2};
    for (int i = 0; i < 11; ++i) {
        insist(bool(getline(in,line)),"missing witness");
        groups[i] = failures(read_line(line));
        insist(int(groups[i].size()) == expected[i],"wrong rejection count");
        for (const auto& word : groups[i])
            insist(seen.insert(word).second,"overlapping groups");
    }
    insist(!getline(in,line) && in.eof(),"extra witness");
    insist(groups[0].count({star(11),star(9),star(7),star(5)}),"first test must be all stars");
    cerr << "Verified 11 disjoint groups covering " << seen.size() << " tests\n";
    return groups;
}

// Enumerate star hosts by assigning each center-center edge to one of
// its endpoints, or omitting it. Fill the other degrees using sorted
// columns, one for each vertex that is not a center.
struct Layouts {
    set<Graph> hosts;
    set<pair<int,Graph>> descriptions;
    int r;
    using Budget = array<int,5>;
    void columns(Graph g, Budget d, int x, int first) {
        for (int i = 1; i <= r; ++i) if (d[i] < 0 || d[i] > n-x) return;
        if (x == n) {
            hosts.insert(g);
            descriptions.emplace(r,g);
            return;
        }
        for (int m = first; m < (1<<r); ++m) {
            Graph h = g;
            Budget f = d;
            for (int j = 1; j <= r; ++j) if (m & bit(j-1)) {
                --f[j];
                join(h,x,j);
            }
            columns(h,f,x+1,m);
        }
    }
    void centers(Graph g, Budget d, int i, int j) {
        if (j == i) { ++i; j = 1; }
        if (i > r) {
            columns(g,d,r+1,0);
            return;
        }
        centers(g,d,i,j+1);
        join(g,i,j);
        for (int v : {i,j}) if (d[v]) {
            --d[v];
            centers(g,d,i,j+1);
            ++d[v];
        }
    }
    Layouts() {
        Graph g{};
        for (int v = 1; v < n; ++v) join(g,0,v);
        for (int z : {2,3,4}) {
            r = max(3,z);
            Budget d{0,8,6,4,0};
            d[z] += 2;
            centers(g,d,2,1);
        }
    }
};

// Direct isomorphism test, assigning equal-degree vertices and checking
// every edge and nonedge to earlier vertices.
bool equivalent(const Graph& a, const Graph& b) {
    int perm[n]{};
    auto assign = [&](auto&& self, int x, unsigned used) -> bool {
        if (x == n) return true;
        for (int y = 0; y < n; ++y) {
            if ((used & bit(y)) || size_of(a[x]) != size_of(b[y])) continue;
            bool ok = true;
            for (int i = 0; i < x; ++i)
                if (((a[x]>>i)&1) != ((b[y]>>perm[i])&1)) ok = false;
            perm[x] = y;
            if (ok && self(self,x+1,used|bit(y))) return true;
        }
        return false;
    };
    return assign(assign,0,0);
}

// If every option in a group starts with an eleven-star, its center
// can be fixed at 0. All fully adjacent vertices are interchangeable.
bool survives(const Graph& g, const Groups& groups) {
    Graph h = g;
    for (int i = 1; i < n; ++i) cut(h,0,i);
    const auto& row = last_four(h);
    int s = star(11);
    for (const auto& choices : groups) {
        bool possible = false;
        for (const auto& w : choices)
            if (w[0] != s || (row[w[1]] & bit(3*w[2]+w[3]))) possible = true;
        if (!possible) return false;
    }
    return true;
}

// If a group is entirely missed, every candidate list rejects the host.
// Test such a group alone before computing all remaining continuations.
// This is useful on graphs that fail many unrelated tests.
bool candidate(const Graph& g, const Groups& groups) {
    auto m = first_pass(g);
    for (const auto& choices : groups) {
        bool present = false;
        for (const auto& w : choices)
            if (m[w[0]][w[1]] & bit(3*w[2]+w[3])) present = true;
        if (present) continue;
        Matrix partial;
        for (Row& r : partial) r.fill(tail_all);
        for (const auto& w : choices) partial[w[0]][w[1]] ^= bit(3*w[2]+w[3]);
        finish(g,partial);
        for (const auto& w : choices)
            if (partial[w[0]][w[1]] & bit(3*w[2]+w[3])) present = true;
        if (!present) return false;
    }
    finish(g,m);
    for (auto& r : m) for (Bits mask : r)
        insist(mask == tail_all,"false positive for a candidate list");
    return true;
}

vector<Graph> upper(const Groups& groups) {
    Layouts layouts;
    int scanned = 0;
    vector<Graph> accepted;
    insist(layouts.descriptions.size() == 1421 && layouts.hosts.size() == 1418,
           "unexpected star host counts");
    cerr << "Star descriptions " << layouts.descriptions.size()
         << ", distinct adjacency arrays " << layouts.hosts.size() << '\n';
    for (const auto& g : layouts.hosts) {
        if (!survives(g,groups)) continue;
        ++scanned;
        if (scanned % 50 == 0) cerr << "Checked " << scanned << " candidates\n";
        if (candidate(g,groups)) {
            for (const Graph& h : accepted) insist(!equivalent(g,h),"duplicate universal graph");
            accepted.push_back(g);
        }
    }
    insist(accepted.size() == 90,"universal host count");
    cerr << "Checked " << scanned << " survivors, " << accepted.size() << " universal hosts\n";
    return accepted;
}

void compare(vector<Graph> left, const char* path) {
    ifstream in(path);
    string line;
    while (getline(in,line)) {
        Graph g = read_line(line);
        auto it = find_if(left.begin(),left.end(),[&](const Graph& h) {
            return equivalent(g,h);
        });
        insist(it != left.end(),"unexpected or duplicate host");
        left.erase(it);
    }
    insist(left.empty() && in.eof(),"host lists differ");
    cerr << "Host lists agree up to isomorphism\n";
}

int main(int argc, char** argv) try {
    insist(2 <= argc && argc <= 4,"usage: forest witnesses.txt [probes.log [accepted.txt]]");
    auto groups = lower(argv[1]);
    if (argc >= 3) insist(groups == declared(argv[2]),"group mismatch");
    auto accepted = upper(groups);
    if (argc == 4) compare(accepted,argv[3]);
    cerr << "PASS 162 minimum lists of 11 tests\n";
    return 0;
} catch (const exception& e) {
    cerr << "Rejected: " << e.what() << '\n';
    return 1;
}
