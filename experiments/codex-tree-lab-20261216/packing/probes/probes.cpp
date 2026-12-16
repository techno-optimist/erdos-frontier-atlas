// Which fixed families suffice for testing odd universality on 11 vertices?
// Build with c++ -std=c++17 -O3 probes.cpp -o probes
#include "support.hpp"
#include <set>

namespace odd {
using Suite = array<Family,11>;
using Quad = array<int,4>;
using Words = array<string,4>;
using Choices = array<std::set<Quad>,11>;

// Entries are parent words in descending orders 11, 9, 7, 5.
// Every family also has the unique three-vertex path.
Suite make_tests(const Catalogue& trees) {
    const string a = "0000000000", b = "00000000", c = "000000", d = "0000";
    const array<Words,11> words{{
        {a,b,c,d},
        {"0000012345","00001234","000123",d},
        {a,b,"010202",d},
        {a,"01020002",c,d},
        {a,b,"001234","0010"},
        {a,b,"001234","0012"},
        {a,"00121002",c,d},
        {a,"01230404",c,"0010"},
        {a,"00001234","010202",d},
        {a,"00001234",c,"0010"},
        {a,"01203430",c,d}
    }};
    Suite result{};
    for (int i = 0; i < 11; ++i) for (int j = 0; j < 4; ++j) {
        int k = 11-2*j;
        int index = -1;
        for (int r = 0; r < int(trees[k].size()); ++r)
            if (trees[k][r].name() == words[i][j]) {
                need(index < 0,"repeated tree shape");
                index = r;
            }
        need(index >= 0,"probe tree not found");
        result[i][k] = index;
    }
    need(std::set<Family>(result.begin(),result.end()).size() == 11,"duplicate tests");
    return result;
}

// Replace each edge of a tree by a two-edge path.
int subdivide(const Tree& t, const Catalogue& trees) {
    Graph g;
    int k = 2*t.k-1;
    for (int i = 1; i < t.k; ++i) {
        int x = t.k+i-1;
        g.add(i,x);
        g.add(t.parent[i],x);
    }
    auto target = tree_key(g,k);
    for (int j = 0; j < int(trees[k].size()); ++j) {
        Graph h;
        for (int i = 1; i < k; ++i) h.add(i,trees[k][j].parent[i]);
        if (tree_key(h,k) == target) return j;
    }
    throw std::runtime_error("missing subdivision");
}

Choices predicted(const Suite& sample, const Catalogue& trees) {
    Choices choices;
    auto insert = [&](int group, const Family& f) {
        choices[group-1].insert({f[11],f[9],f[7],f[5]});
    };
    for (int i : {1,3,4,5,6,7,8}) insert(i,sample[i-1]);
    for (int i = 0; i < 3; ++i) {
        Family test = sample[1];
        test[5] = i;
        insert(2,test);
    }
    for (int k : {11,9}) {
        for (const Tree& t : trees[(k+1)/2]) {
            Family test = sample[2];
            test[k] = subdivide(t,trees);
            insert(9,test);
        }
    }
    for (int k : {11,9,7}) {
        Family test = sample[0];
        test[k] = sample[1][k];
        test[5] = sample[9][5];
        insert(10,test);
    }
    insert(11,sample[10]);
    Family alternate = sample[10];
    alternate[9] = sample[7][9];
    insert(11,alternate);
    return choices;
}

// List all ways to pass test 1. Number the first four centers in order.
// The last center can be 2, 3 or a new vertex 4. Only noncenters are
// permuted during this reduction. Distinct descriptions could be isomorphic.
Bank star_layouts() {
    Bank result;
    Graph initial;
    for (int v = 1; v < 11; ++v) initial.add(0,v);
    int total = 0;
    for (int last : {2,3,4}) {
        int centers[] = {1,2,3,last};
        int count = 1 + std::max(3,last);
        auto add = [&](auto&& self, const Graph& g, int i) -> void {
            if (i == 4) {
                string code(1,char(count));
                for (int x = 1; x < count; ++x)
                    code += char(g.nb[x] & (bit(count)-1));
                string outside;
                for (int x = count; x < 11; ++x) outside += char(g.nb[x]);
                std::sort(outside.begin(),outside.end());
                result.emplace(code+outside,g);
                ++total;
                return;
            }
            int x = centers[i], available = (bit(11)-1) & ~bit(x) & ~g.nb[x];
            for (int m = available; m; m = (m-1) & available) {
                if (size_of(m) != 8-2*i) continue;
                Graph h = g;
                for (int v = m; v; v &= v-1) h.add(x,low(v));
                self(self,h,i+1);
            }
        };
        add(add,initial,0);
    }
    need(total == 386701 && result.size() == 1421,"layout count changed");
    std::cerr << "Star placements " << total << ", descriptions " << result.size() << '\n';
    return result;
}

using Row = array<Mask,47>;
constexpr Mask families = 235*47*33;

struct Audit {
    const Catalogue& trees;
    Tail tail;
    std::unordered_map<Mask,Row> tables;

    explicit Audit(const Catalogue& catalogue) : trees(catalogue), tail(catalogue) {}

    // Cache successful continuations of a nine-level host. A row entry
    // holds one bit for each possible (T7,T5) pair. T3 is implicit.
    const Row& continuations(const Graph& g, Mask k) {
        auto it = tables.find(k);
        if (it != tables.end()) return it->second;
        Row support{};
        for (int j = 0; j < 47; ++j) {
            Mask missing = tails;
            place(g,trees[9][j],[&](const Graph& r) {
                missing &= ~tail.query(r,missing);
                return missing == 0;
            });
            support[j] = tails & ~missing;
        }
        return tables.emplace(k,support).first->second;
    }

    // First reuse only residuals that admit the canonical peeling key.
    // All unresolved cases get an unrestricted search of both placements.
    Row failures(const Graph& g, int i) {
        Row pending;
        pending.fill(tails);
        Mask left = shapes9;
        place(g,trees[11][i],[&](const Graph& h) {
            Mask k = key9(h);
            if (!k) return false;
            const auto& support = continuations(h,k);
            for (Mask m = left; m; m &= m-1) {
                int j = bit_index(m);
                pending[j] &= ~support[j];
                if (!pending[j]) left &= ~(Mask(1) << j);
            }
            return !left;
        });
        for (Mask m = left; m; m &= m-1) {
            int j = bit_index(m);
            tail.pair(g,i,j,pending[j]);
        }
        return pending;
    }
    std::set<Quad> rejected(const Graph& g) {
        std::set<Quad> result;
        for (int i = 0; i < 235; ++i) {
            auto row = failures(g,i);
            for (int j = 0; j < 47; ++j)
                for (Mask m = row[j]; m; m &= m-1) {
                    int t = bit_index(m);
                    result.insert({i,j,t/3,t%3});
                }
        }
        return result;
    }
};

void sufficient(Audit& audit, const Choices& choices, bool print) {
    auto candidates = star_layouts();
    std::set<string> accepted;
    for (const auto& e : candidates) {
        const Graph& g = e.second;
        bool good = true;
        // Some candidate suite accepts exactly when the host passes at
        // least one test from every group. Try singleton groups first.
        for (int i : {0,2,3,4,5,6,7,10,9,8,1}) {
            bool group = false;
            for (const Quad& q : choices[i]) {
                Family test{};
                for (int j = 0; j < 4; ++j) test[11-2*j] = q[j];
                if (pack(g,11,test,audit.trees)) { group = true; break; }
            }
            if (!group) { good = false; break; }
        }
        if (!good) continue;
        need(audit.rejected(g).empty(),"false positive in the test suite");
        string id = key(g,11);
        need(!id.empty() && accepted.insert(id).second,"unexpected duplicate or bad host");
        if (print) std::cout << g << '\n';
    }
    need(accepted.size() == 90,"unexpected number of universal hosts");
    std::cerr << "Universal hosts " << accepted.size() << ", families per host "
              << families << '\n';
}

Choices necessary(Audit& audit, const Suite& tests, const string& path) {
    Choices choices;
    auto expected = predicted(tests,audit.trees);
    int count = 1;
    std::ifstream in(path);
    need(in.good(),"cannot read witnesses");
    std::set<Quad> used;
    string line;
    std::cerr << "Witness failure counts";
    for (int r = 0; r < 11; ++r) {
        need(bool(std::getline(in,line)),"short witness file");
        Graph g = parse(line);
        need(!g.nb[11] && !g.nb[12],"more than eleven vertices");
        for (int j = 0; j < 11; ++j)
            need(pack(g,11,tests[j],audit.trees) == (j!=r),"wrong witness/test incidence");
        choices[r] = audit.rejected(g);
        const auto& bad = choices[r];
        need(bad == expected[r],"unexpected failure set");
        count *= int(bad.size());
        const auto& f = tests[r];
        need(bad.count({f[11],f[9],f[7],f[5]}),"missing assigned failure");
        for (const auto& t : bad)
            need(used.insert(t).second,"a single family distinguishes two witnesses");
        std::cerr << ' ' << bad.size();
    }
    need(!std::getline(in,line) && in.eof(),"bad end of witness file");
    need(count == 162,"unexpected number of suites");
    std::cerr << "\nDisjoint failure sets verified, " << count << " candidate suites\n";
    for (int i = 0; i < 11; ++i) {
        for (const auto& q : choices[i]) {
            std::cerr << "Group " << i+1;
            for (int j = 0; j < 4; ++j)
                std::cerr << ' ' << audit.trees[11-2*j][q[j]].name();
            std::cerr << '\n';
        }
    }
    return choices;
}
} // namespace odd

int main(int argc, char** argv) try {
    using namespace odd;
    need(argc <= 3 && (argc < 3 || string(argv[2]) == "--hosts"),
         "usage: probes [witnesses.txt [--hosts]]");
    auto trees = catalogue();
    auto tests = make_tests(trees);
    Audit audit(trees);
    auto choices = necessary(audit,tests,argc >= 2 ? argv[1] : "witnesses.txt");
    sufficient(audit,choices,argc == 3);
    std::cerr << "Minimum number of fixed probes is 11, attained by 162 suites\n";
    return 0;
} catch (const std::exception& e) {
    std::cerr << "Error: " << e.what() << '\n';
    return 1;
}
