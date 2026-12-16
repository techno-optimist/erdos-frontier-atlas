// Build with c++ -std=c++17 -O3 strict.cpp -o strict
#include "hosts.hpp"

using namespace odd;

static void controls(const Catalogue& trees) {
    // Two fork centers at distance 2, a 5-star, and a path of order 3.
    Graph g;
    for (int edge : {1,2,3,5,6,7,23,25,26,27,46,47}) g.add(edge/10,edge%10);
    need(g.valid() && g.edges() == 12 && !key(g,7).empty(), "control lost its star peeling");
    Family shapes{};
    shapes[7] = 9;
    need(trees[7][9].name() == "010202" && trees[5][0].name() == "0000",
         "control shape ordering");
    need(!pack(g,7,shapes,trees), "nonuniversal host accepted");

    Graph h;
    for (int a = 0; a < 7; ++a) for (int b = a+1; b < 7; ++b)
        if (a+b >= 6) h.add(a,b);
    need(h.edges() == 12 && all_tuples(h,7,trees), "positive control failed");
    h.erase(4,6);
    h.add(2,3);
    need(h.edges() == 12 && key(h,7).empty(), "corrupted host passed star peeling");
}

int main(int argc, char** argv) try {
    auto trees = catalogue();
    controls(trees);
    if (argc == 2 && string(argv[1]) == "--controls") {
        std::cout << "Controls passed\n";
        return 0;
    }
    auto bank = lower(trees);
    auto ids = packed(bank);
    if (argc == 1) {
        auto candidates = extend(bank,11,N);
        need(candidates.size() == 27882, "level 11 candidate count");
        int good = 0;
        for (const auto& e : candidates) {
            if (!strict(e.second, trees, ids)) continue;
            ++good;
            std::cout << e.second << '\n';
        }
        std::cerr << "order 11 strict " << good << " of " << candidates.size() << '\n';
    } else {
        need(argc == 3 && string(argv[1]) == "--verify", "usage: strict [--controls | --verify FILE]");
        std::ifstream input(argv[2]);
        need(input.good(), "cannot open host list");
        std::unordered_set<string> seen;
        string row;
        while (std::getline(input,row)) {
            Graph g = parse(row);
            string id = key(g,11);
            need(!id.empty() && seen.insert(id).second, "duplicate or malformed host");
            need(strict(g,trees,ids), "host did not pass the strict condition");
        }
        need(input.eof() && !seen.empty(), "empty or truncated input");
        std::cerr << "Verified " << seen.size() << " strict hosts\n";
    }
    return 0;
} catch (const std::exception& e) {
    std::cerr << "Error: " << e.what() << '\n';
    return 1;
}
