// Verify the single universal child used in the order-thirteen example.
#include "support.hpp"

int main() try {
    using namespace odd;
    Graph g = parse("4090 3829 506 245 111 31 31 15 5 3 3 3 0");
    auto trees = catalogue();
    Tail tail(trees);
    for (const auto& big : trees[11]) {
        array<Mask,47> need_suffix;
        need_suffix.fill(tails);
        bool complete = place(g,big,[&](const Graph& rem) {
            bool all = true;
            for (int j = 0; j < 47; ++j) {
                Mask& needed = need_suffix[j];
                if (!needed) continue;
                place(rem,trees[9][j],[&](const Graph& h) {
                    needed &= ~tail.query(h,needed);
                    return needed == 0;
                });
                if (needed) all = false;
            }
            return all;
        });
        need(complete,"uncovered suffix");
    }
    std::cout << "PASS 364485 families on the twelve-vertex child\n";
    return 0;
} catch (const std::exception& e) {
    std::cerr << "Error: " << e.what() << '\n';
    return 1;
}
