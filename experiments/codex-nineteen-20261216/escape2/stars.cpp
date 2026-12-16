// E1: prescribed 16-star and arbitrary remaining even requests.
// Requires H16, the 920 order-14 and the 4,432 order-12 destinations.
// See README.md for the lower certificate and the two extension rules.
#define PARITY_LIBRARY
#include "replay.cpp"
#include "paired18.hpp"
#include <bitset>


namespace {
using Bits = bitset<3159>;
struct Route {
    Graph graph;
    vector<int> children;
};

// A list of adjacency masks and (after :) suggested lower graph indices.
// The lower graph itself still has to be embedded in the current graph.
Route read_route(const string& line, int size) {
    Route row;
    Graph g;
    string token;
    istringstream in(line);
    while (in >> token && token != ":") {
        need(g.n < 16, "long graph");
        g.a[g.n++] = number(token);
    }
    need(token == ":" && g.n >= size && g.edges() == size*size/4, "bad graph");
    Arr order;
    row.graph = g.sorted(order);
    while (in >> token) row.children.push_back(number(token));
    return row;
}

struct Bank {
    vector<Graph> universal{half(14)};
    vector<Graph> lower;
    vector<Route> partial;
    size_t initial;

    Bank(const string& cert, const string& packing, const string& supplement) {
        string line;
        ifstream src(packing + "destinations.txt");
        while (getline(src, line)) if (line.substr(0, 5) == "14 U ")
            universal.push_back(read_route(line.substr(5), 14).graph);
        need(src.eof() && universal.size() == 920, "order-14 inventory");

        // Keep the original indices, ignoring all non-universal candidates.
        ifstream base(cert + "hosts15.txt");
        while (getline(base, line)) if (line.substr(0, 3) == "12 ")
            lower.emplace_back();
        need(base.eof() && lower.size() == 93, "base index offset");
        ifstream extra(cert + "extra16.txt");
        while (getline(extra, line)) {
            if (line.substr(0, 5) == "12 U ")
                lower.push_back(read_route(line.substr(5), 12).graph);
            else if (line.substr(0, 5) == "12 P ") lower.emplace_back();
            else if (line.substr(0, 5) == "14 P ")
                partial.push_back(read_route(line.substr(5), 14));
        }
        need(extra.eof() && lower.size() == 4527 &&
             count_if(lower.begin(), lower.end(), [](const Graph& g) { return g.n; }) == 4432,
             "order-12 inventory");
        ifstream leaves(packing + "leaves18.txt");
        while (getline(leaves, line)) partial.push_back(read_route(line, 14));
        need(leaves.eof() && partial.size() == 3054, "order-14 partial graphs");
        initial = partial.size();
        ifstream added(supplement);
        while (getline(added, line)) partial.push_back(read_route(line, 14));
        need(added.eof(), "missing supplement");
    }
};

struct ProofStar {
    const Catalogue db{18};
    const Graph root = half(16);
    vector<char> done = vector<char>(123867);
    vector<Bits> reach = vector<Bits>(123867);
    unordered_map<Code, vector<int>> extensions;

    ProofStar() {
        need(db.tree[18].size() == 123867 && db.tree[16].size() == 19320 &&
             db.tree[14].size() == 3159, "tree inventory");
    }

    int path(const Graph& s, int v) const {
        Graph t = s;
        t.add(v, 16);
        t.add(16, 17);
        return db.id[18].at(shape(t, 18));
    }

    // This step works after any packing of the shortened tree in H16.
    void automatic() {
        for (const Graph& s : db.tree[16]) {
            map<Code, int> leaves;
            for (int v = 0; v < 16; ++v)
                if (s.degree(v) == 1) ++leaves[rooted(s, v, 0)];
            for (int v = 0; v < 16; ++v)
                if (s.degree(v) > 1 || leaves.at(rooted(s, v, 0)) > 1)
                    done[path(s, v)] = 1;
        }
    }

    // The label 15 is a forced leaf at 0, so its rooted type determines
    // the two distinguished positions and hence all possible extensions.
    const vector<int>& outputs(const Graph& s) {
        need(s.a[15] == 1, "wrong marked leaf");
        auto match = extensions.emplace(rooted(s, 15, 0), vector<int>{});
        auto& ids = match.first->second;
        if (match.second) {
            for (int v = 0; v < 15; ++v) {
                ids.push_back(path(s, v));
                Graph t = s;
                t.add(0, 16);
                t.add(v, 17);
                ids.push_back(db.id[18].at(shape(t, 18)));
            }
            sort(ids.begin(), ids.end());
            ids.erase(unique(ids.begin(), ids.end()), ids.end());
        }
        return ids;
    }

    // The generator may skip placements. Recheck each actual injection
    // and the edge difference before allowing it to earn any coverage.
    template<class F>
    void moves(const Graph& host, const Graph& child, int k, F accept) const {
        auto check = [&](int i, const Arr& image) {
            Graph s = paired::subtract(host, child, image);
            need(db.id[k].at(shape(s, k)) == i, "wrong remaining tree");
            accept(i, s);
        };
        Embeddings(host, child, k, db, check).run();
    }

    void all_suffixes(const Graph& g) {
        moves(root, g, 16, [&](int, const Graph& s) {
            for (int t : outputs(s)) done[t] = 1;
        });
    }

    // Each upper tree can use a different placement for each 14-tree.
    void consider(const Route& route, const vector<Graph>& lower) {
        set<int> wanted;
        moves(root, route.graph, 16, [&](int, const Graph& s) {
            for (int t : outputs(s)) if (!done[t]) wanted.insert(t);
        });
        if (wanted.empty()) return;
        Bits obtained;
        for (int j : route.children) if (lower.at(j).n) {
            moves(route.graph, lower.at(j), 14, [&](int i, const Graph&) {
                obtained.set(i);
            });
        }
        for (int t : wanted) {
            reach[t] |= obtained;
            done[t] = reach[t].all();
        }
    }

    // The remaining requests can also depend on the tree of order 12.
    // For each proposed 36-edge graph compute the set of shapes leading
    // to a known 25-edge destination, then merge sets within one fixed
    // (18,14) pair. The star of order 16 is fixed throughout.
    void conditional(const Bank& bank, const string& cert,
                     const string& packing, bool wide) {
        using Small = bitset<551>;
        need(db.tree[12].size() == 551, "order-12 catalogue");
        vector<Graph> partial, ten, added;
        vector<string> files = {cert + "hosts15.txt", cert + "extra16.txt"};
        if (wide) files.push_back(packing + "destinations.txt");
        for (const auto& file : files) {
            ifstream in(file);
            string line;
            while (getline(in, line)) {
                auto tag = line.substr(0, 5);
                if (tag != "12 P " && tag != "10 U " && tag != "12 U ") continue;
                line = line.substr(5);
                if (file == files[0]) line += " :";
                if (tag == "12 P ") partial.push_back(read_route(line, 12).graph);
                if (tag == "10 U ") ten.push_back(read_route(line, 10).graph);
                if (tag == "12 U " && file == packing + "destinations.txt")
                    added.push_back(read_route(line, 12).graph);
            }
            need(in.eof(), "missing lower bank");
        }
        need(partial.size() == (wide ? 618 : 95) &&
             ten.size() == (wide ? 4358 : 3941) &&
             added.size() == (wide ? 3479 : 0), "lower inventory");
        vector<Small> smaller(partial.size());
        for (size_t j = 0; j < partial.size(); ++j) {
            for (const auto& destination : ten) {
                moves(partial[j], destination, 12, [&](int s, const Graph&) {
                    smaller[j].set(s);
                });
                if (smaller[j].all()) break;
            }
        }
        for (const auto& g : added) {
            partial.push_back(g);
            smaller.push_back(Small().set());
        }

        map<pair<int,int>, Small> possible;
        auto try_graph = [&](const Graph& g, int only) {
            set<int> wanted;
            moves(root, g, 16, [&](int, const Graph& s) {
                for (int i : outputs(s)) if (!done[i]) wanted.insert(i);
            });
            if (wanted.empty()) return;
            int begin = only < 0 ? 0 : only;
            int end = only < 0 ? int(partial.size()) : only + 1;
            for (int j = begin; j < end; ++j) {
                moves(g, partial[j], 14, [&](int t, const Graph&) {
                    for (int i : wanted) if (!reach[i][t]) {
                        auto& labels = possible[{i,t}];
                        labels |= smaller[j];
                        if (labels.all()) {
                            reach[i].set(t);
                            done[i] = reach[i].all();
                        }
                    }
                });
            }
        };
        for (const auto& row : bank.partial) try_graph(row.graph, -1);
        report("with unions over order 12");

        // More candidate graphs. Insert a new star center and add 13
        // edges, omitting at most two existing labels. New leaves are
        // interchangeable. Verify all actual placements just as above.
        for (int j = 0; j < int(partial.size()); ++j) {
            const auto& g = partial[j];
            if (g.n > 15) continue;
            Graph base;
            for (int i = 0; i < g.n; ++i) for (Mask m = g.a[i] & below(i); m;)
                base.add(i + 1, take(m) + 1);
            for (int a = 0; a <= g.n; ++a) for (int b = 0; b <= g.n; ++b) {
                // Omitted old labels a,b with zero meaning absent.
                if ((a && a <= b) || (!a && b)) continue;
                if (g.n - (a != 0) - (b != 0) > 13) continue;
                Graph h = base;
                int degree = 0;
                for (int v = 1; v <= 15 && degree < 13; ++v) if (v != a && v != b) {
                    h.add(0, v);
                    ++degree;
                }
                Arr order;
                try_graph(h.sorted(order), j);
            }
        }
        report("with additional star extensions");
        for (const auto& entry : possible) {
            auto [i, t] = entry.first;
            if (reach[i][t]) continue;
            cout << "pair " << i << " " << t << " accepts "
                 << entry.second.count() << " order-12 shapes, missing";
            for (int s = 0; s < 551; ++s) if (!entry.second[s]) cout << ' ' << s;
            cout << '\n';
        }
    }

    void report(const string& stage) const {
        cout << stage << ": " << count(done.begin(), done.end(), 1)
             << " of " << done.size() << " shapes\n";
    }
};
}

int main(int argc, char** argv) try {
    bool wide = argc == 5 && string(argv[4]) == "--wide";
    need(argc == 4 || wide, "usage: stars CERT_DIRECTORY PACKING_DIRECTORY SUPPLEMENT [--wide]");
    Bank bank(string(argv[1]) + "/", string(argv[2]) + "/", argv[3]);
    ProofStar proof;
    proof.automatic();
    proof.report("arbitrary H16 placement");
    for (const Graph& g : bank.universal) proof.all_suffixes(g);
    proof.report("with order-14 destinations");
    for (size_t i = 0; i < bank.partial.size(); ++i) {
        if (i == bank.initial) proof.report("with old partial graphs");
        proof.consider(bank.partial[i], bank.lower);
    }
    proof.report("with supplement");
    proof.conditional(bank, string(argv[1]) + "/", string(argv[2]) + "/", wide);
    int gaps = 0;
    for (int i = 0; i < int(proof.done.size()); ++i) if (!proof.done[i]) {
        gaps += 3159 - int(proof.reach[i].count());
        cout << i << " missing";
        for (int j = 0; j < 3159; ++j) if (!proof.reach[i][j]) cout << ' ' << j;
        cout << '\n';
    }
    need(count(proof.done.begin(), proof.done.end(), 0) == 4, "unexpected row count");
    need(gaps == (wide ? 14 : 16), "unexpected gap count");
    cout << "PASS 123863 complete rows, " << gaps << " pairs still open\n";
    return 0;
} catch (const exception& e) {
    cerr << "Rejected: " << e.what() << "\n";
    return 1;
}
