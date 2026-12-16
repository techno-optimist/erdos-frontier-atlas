// Re-evaluate the order-18 rectangle instructions after moving one edge
// to the spare vertex. See README.md for the required lower replay.
#include <cstdint>
#include "trees.hpp"

// Install this root in *both* the generator and the witness reviewer.
// Their other uses of half(), including the H16 shortcut, are unchanged.
static int mode;
static Graph alternative(int n) {
    Graph g = half(n);
    if (n == 18 && mode != 0) {
        int row = mode == 1 ? 16 : 15;
        int column = mode == 1 ? 1 : mode - 2;
        g.erase(row, column);
        g.add(18, column);
        need(g.n == 19 && g.edges() == 81, "wrong alternative host");
    }
    return g;
}
#define half alternative
#define PAIRED_LIBRARY
#include "crossing.cpp"
#undef half

// H14 followed by the 919 additional universal graphs, in file order.
// This test relies on the lower proof, not just their U flags.
static void destinations(const string& folder, ostream& out) {
    Graph h = half(14);
    for (int i = 0; i < h.n; ++i) out << h.a[i] << ' ';
    out << '\n';
    string line;
    ifstream src(folder + "destinations.txt");
    while (getline(src, line)) if (line.substr(0, 5) == "14 U ") {
        auto colon = line.find(':');
        need(colon != string::npos, "invalid destination");
        out << line.substr(5, colon - 5) << '\n';
    }
    need(src.eof(), "cannot read destinations");
}

int main(int argc, char** argv) try {
    ios::sync_with_stdio(false);
    need(argc == 4 || argc == 5, "usage: changed_even MODE PACKING_DIRECTORY LIMIT [--stream]");
    bool stream = argc == 5;
    mode = number(argv[1]);
    need(0 <= mode && mode <= 4, "mode must be 0 through 4");
    need(!stream || (mode == 1 && string(argv[4]) == "--stream"), "only mode 1 supports streaming");
    string folder = string(argv[2]) + "/";
    int stop = number(argv[3]);  // zero means all X/Y instructions
    stringstream bank;
    destinations(folder, bank);
    paired::Generator gen(bank);
    paired::Reviewer checker(gen.trees, gen.lower, paired::Events(stream ? &cout : nullptr));
    int n = 0;
    for (string file : {"crossing", "continued", "deeper", "harder"}) {
        ifstream in(folder + file + ".txt");
        need(bool(in), "missing file");
        string line;
        while ((!stop || n < stop) && getline(in, line)) {
            if (line.empty() || (line[0] != 'X' && line[0] != 'Y')) continue;
            gen.process(line[0] == 'X' ? 18 : 16, line, checker);
            if (++n % 2500 == 0) checker.report(cerr);
        }
        checker.report(cerr);
        if (stop && n == stop) break;
        need(in.eof(), "rectangle read error");
    }
    need(n == (stop ? stop : 155457), "wrong rectangle count");
    vector<int> rows(123867), cols(19320);
    uint64_t gaps = 0;
    checker.result().gaps([&](int i, int j) {
        ++rows.at(i);
        ++cols.at(j);
        ++gaps;
    });
    if (stream) need(bool(cout.put('#').flush()), "witness output failed");
    ostream& report = stream ? cerr : cout;
    report << "mode " << mode << ", rectangles " << n
         << ", covered " << (uint64_t(rows.size()) * cols.size() - gaps)
         << ", missing " << gaps << "\n";
    report << "complete rows " << count(rows.begin(), rows.end(), 0)
         << ", complete columns " << count(cols.begin(), cols.end(), 0) << "\n";
    return 0;
} catch (const exception& e) {
    cerr << "Rejected: " << e.what() << "\n";
    return 1;
}
