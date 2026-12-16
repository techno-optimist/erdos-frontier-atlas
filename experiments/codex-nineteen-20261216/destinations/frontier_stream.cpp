// Stream the odd extension without retaining all order-13 and order-15 moves.
// Requires the order-15 proof and extra17.txt from erdos-743-parity.
#define PARITY_LIBRARY
#include "replay.cpp"

namespace destinations {
using Words = vector<uint64_t>;

struct Block {
    Graph graph;
    int serial;
    bool full;
    Words ready;
};

// One tree shape at the current level. Each child contributes shapes at
// the next level for which it already handles *all* lower requests.
struct Choice {
    bool full = false;
    Words missing;
    vector<Edge> moves;
    void offer(const Block& child, const Arr& image, const Words& all) {
        if (full || (!child.full && child.ready.empty())) return;
        if (child.full) {
            moves.clear();
            full = true;
        } else {
            if (missing.empty()) missing = all;
            bool useful = false, complete = true;
            for (size_t w = 0; w < missing.size(); ++w) {
                uint64_t accept = child.ready.at(w);
                if (missing[w] & accept) useful = true;
                missing[w] &= ~accept;
                if (missing[w]) complete = false;
            }
            if (!useful) return;
            full = complete;
        }
        string map;
        for (int j = 0; j < child.graph.n; ++j) map.push_back(labels[image[j]]);
        moves.push_back({child.serial, map});
    }
};

struct Stream {
    Proof base{15};
    vector<Block> levels[16];
    int serial = 0;
    long long count = 0;
    bool emit = true;

    void start(int k, const Graph& graph) {
        if (emit) {
            cout << "G " << k;
            for (int j = 0; j < graph.n; ++j) cout << " " << graph.a[j];
            cout << "\n";
        }
    }
    void move(int child, const string& image) {
        if (emit) cout << child << " " << (image.empty() ? "-" : image) << "\n";
        ++count;
    }
    void original(int k, const State& state) {
        start(k, state.graph);
        for (const auto& row : state.moves) for (const auto& arc : row)
            move(levels[k-2].at(arc.child).serial, arc.injection);
        levels[k].push_back({state.graph, serial++, state.full, {}});
    }
    void extend(int k, const string& line) {
        istringstream in(line);
        string level, kind, field;
        Graph graph;
        need(bool(in >> level >> kind) && number(level) == k &&
             (kind == "U" || kind == "P" || (k == 15 && kind == "S")), "invalid extension line");
        while (in >> field && field != ":") {
            need(graph.n < limit, "too many vertices");
            graph.a[graph.n++] = number(field);
        }
        need(field == ":" && graph.live() == below(graph.n) &&
             graph.n >= k && graph.edges() == k*k/4, "invalid extension host");
        Arr perm;
        graph = graph.sorted(perm);
        vector<Choice> row(base.db.tree[k].size());
        int n = int(base.db.tree[k-2].size());
        Words all((n+63)/64, ~uint64_t(0));
        if (n % 64) all.back() = (uint64_t(1) << (n%64)) - 1;
        int options = 0;
        while (in >> field) {
            const Block& child = levels[k-2].at(number(field));
            auto visit = [&](int t, const Arr& image) {
                row[t].offer(child, image, all);
            };
            Embeddings(graph, child.graph, k, base.db, visit).run();
            ++options;
        }
        need(options > 0 && in.eof(), "missing extension children");
        start(k, graph);
        Words ready((row.size()+63)/64);
        bool full = true;
        for (size_t t = 0; t < row.size(); ++t) {
            if (!row[t].full) {
                full = false;
                // S rows may cooperate across multiple order-15 hosts.
                // Keep useful fragments even for an incomplete first shape.
                if (kind != "S") continue;
            }
            if (row[t].full) ready[t/64] |= uint64_t(1) << (t%64);
            for (const auto& e : row[t].moves) move(e.child, e.injection);
        }
        need(full || kind != "U",
             "incomplete extension at order " + to_string(k) +
             ", graph " + to_string(levels[k].size()));
        levels[k].push_back({graph, serial++, full, std::move(ready)});
    }
    void run(istream& data, const string& first, istream& extra) {
        base.load(data, {first});
        base.generate();
        base.check();
        string line;
        int active = -1;
        while (getline(extra, line)) {
            if (line.empty() || line[0] == '#') continue;
            string first;
            istringstream(line) >> first;
            int k = number(first);
            need((k == 11 || k == 13 || k == 15) && k >= active, "wrong extension order");
            while (active < k) {
                ++active;
                for (const auto& s : base.levels[active]) original(active, s);
            }
            if (k == 15 && extra.peek() == EOF) {
                // The ordinary replay requires H15 at both ends of the list.
                // The last row is a redundant copy of the original root.
                string expected = "15 U";
                Graph h = half(15);
                for (int i=0;i<15;++i) expected += " " + to_string(h.a[i]);
                expected += " :";
                for (int i=0;i<base.base[13];++i) expected += " " + to_string(i);
                need(line == expected, "unrecognized final root");
                original(15, base.levels[15].front());
            } else extend(k, line);
        }
        need(extra.eof() && active == 15 && levels[15].size() >= 2 &&
             levels[15].back().graph.a == half(15).a, "missing final root");
        cerr << "Destinations " << levels[15].size() - 1 << ", blocks " << serial
             << ", injections " << count << "\n";
    }
};
}

int main(int argc, char** argv) try {
    ios::sync_with_stdio(false);
    need(argc==4 || (argc==5 && string(argv[4])=="--check"),
         "usage: bank-stream hosts15.txt extra17.txt extension.txt [--check]");
    ifstream input(argv[1]), file;
    if (string(argv[3]) != "-") file.open(argv[3]);
    cin.tie(nullptr);
    istream& extra = string(argv[3]) == "-" ? cin : file;
    need(bool(input) && bool(extra), "cannot read bank inputs");
    destinations::Stream proof;
    proof.emit = argc==4;
    proof.run(input, argv[2], extra);
    return 0;
} catch (const exception& e) {
    cerr << "Rejected: " << e.what() << "\n";
    return 1;
}
