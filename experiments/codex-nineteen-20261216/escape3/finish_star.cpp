// Complete the short move-I star proof. See star.md for dependencies.
#define PARITY_LIBRARY
#include "replay.cpp"
#include "paired18.hpp"

using Gap = pair<int,int>;  // order-18 and order-14 shape numbers

// A broom with center 0 and one long arm. All labels outside the arm
// and the center are leaves at 0. Test every edge in the larger half.
Graph after_broom(int n, const vector<int>& arm) {
    Graph h = half(n);
    auto remove = [&](int u, int v) {
        need(h.a[u] & bit(v), "invalid broom edge");
        h.erase(u, v);
    };
    Mask seen = bit(0);
    int u = 0;
    for (int v : arm) {
        need(v > 0 && v < n && !(seen & bit(v)), "invalid arm position");
        remove(u, v);
        seen |= bit(v);
        u = v;
    }
    for (Mask b = below(n) & ~seen; b;) remove(0, take(b));
    return h;
}

// Can every required second shape occur in a partition into a broom,
// that second shape, and H_(n-4)? Check actual injections by subtraction.
// A search that omits candidate injections can only lose coverage.
void two_steps(const Catalogue& db, int n, int lo, int hi) {
    Graph root = half(n), lower = half(n-4);
    vector<int> arm;
    set<int> reached;
    auto extend = [&](auto&& self, int last, Mask used) -> void {
        if (int(arm.size()) >= lo) {
            Arr order;
            Graph g = after_broom(n, arm).sorted(order);
            auto offer = [&](int id, const Arr& image) {
                if (reached.count(id)) return;
                Graph t = paired::subtract(g, lower, image);
                need(t.edges() == n-3 && shape(t, n-2) == shape(db.tree[n-2].at(id), n-2),
                     "incorrect second shape");
                reached.insert(id);
            };
            Embeddings(g, lower, n-2, db, offer).run();
        }
        if (int(arm.size()) == hi) return;
        for (Mask b = root.a[last] & ~used; b;) {
            int v = take(b);
            arm.push_back(v);
            self(self, v, used | bit(v));
            arm.pop_back();
        }
    };
    extend(extend, 0, bit(0));
    for (int i = 0; i < int(db.tree[n-2].size()); ++i) {
        const auto& tree = db.tree[n-2][i];
        bool star = false;
        for (int j = 0; j < n-2; ++j) star |= tree.degree(j) == n-3;
        need(reached.count(i) || (n > 10 && star), "missing second request");
    }
    cout << "PASS H" << n << " arms " << lo << ".." << hi << ", "
         << reached.size() << " of " << db.tree[n-2].size() << " second shapes\n";
}

// Use the original labels and order of the previously checked 12-blocks.
// The proof of their universality is a dependency, separate from this scan.
vector<Graph> destinations(const string& file) {
    ifstream src(file);
    vector<Graph> result;
    string line;
    while (getline(src, line)) if (line.substr(0, 5) == "12 U ") {
        istringstream row(line.substr(5));
        Graph g;
        string token;
        while (row >> token && token != ":") {
            need(g.n < 16, "unexpected lower order");
            g.a[g.n++] = number(token);
        }
        need(token == ":" && g.n >= 12 && g.edges() == 36, "invalid destination");
        result.push_back(g);
    }
    need(src.eof() && result.size() == 4432, "wrong destination inventory");
    return result;
}

// Identify the 18-tree by building it, without relying on a relation
// between catalogue numbers and the center degree.
int broom_id(const Catalogue& db, int d) {
    need(8 <= d && d <= 11, "bad degree");
    Graph t;
    for (int i = 1; i < 18; ++i) t.add(i, i <= 18-d ? i-1 : 0);
    return db.id[18].at(shape(t, 18));
}

Gap placement(const Catalogue& db, const vector<Graph>& bank, const string& text) {
    istringstream row(text);
    int d, t, a, id;
    need(bool(row >> d >> t >> a >> id), "missing header");
    int r = broom_id(db, d);
    need(a >= 16-d && a <= 18-d, "wrong shortening");
    vector<int> arm(a);
    for (int& v : arm) need(bool(row >> v), "short arm");
    const auto& child = bank.at(id);
    Arr image{};
    for (int i = 0; i < child.n; ++i) need(bool(row >> image[i]), "short image");
    string extra;
    need(!(row >> extra), "trailing fields");
    Graph blue = paired::subtract(after_broom(16, arm), child, image);
    need(blue.edges() == 13 && shape(blue, 14) == shape(db.tree[14].at(t), 14),
         "wrong 14-tree");
    return {r,t};
}

int main(int argc, char** argv) try {
    need(argc == 3, "usage: finish_star EXTRA16 TIPS");
    Catalogue db(18);
    need(db.tree[18].size() == 123867 && db.tree[14].size() == 3159, "inventory");
    two_steps(db, 14, 5, 7);
    two_steps(db, 12, 4, 7);
    two_steps(db, 10, 3, 7);
    auto bank = destinations(argv[1]);
    set<Gap> expected = {
        {204,0}, {204,78}, {534,0}, {534,1}, {534,3},
        {1423,11}, {1423,20}, {1423,22}, {1423,25}, {1423,26}, {1423,30}, {1423,3158},
        {3792,11}, {3792,3105}, {3792,3156}, {3792,3158}
    };
    // With two successive stars the centered H14 argument applies.
    need(db.tree[14][0].degree(0) == 13, "star numbering");
    for (int d : {10,11}) need(expected.erase({broom_id(db,d),0}) == 1, "two stars");
    ifstream in(argv[2]);
    string line, sample;
    while (getline(in, line)) {
        if (sample.empty()) sample = line;
        need(expected.erase(placement(db, bank, line)) == 1, "unexpected or repeated pair");
    }
    need(in.eof() && expected.empty(), "missing pair");
    for (const string& damaged : {sample + " 1", string("11 78 5 3992 14 14")}) {
        bool rejected = false;
        try { placement(db, bank, damaged); }
        catch (const exception&) { rejected = true; }
        need(rejected, "accepted malformed row");
    }
    cout << "PASS all 16 remaining pairs from the short star scan\n";
    return 0;
} catch (const exception& e) {
    cerr << "Rejected: " << e.what() << "\n";
    return 1;
}
