// Full lookahead on 11, 12 and 13 vertices. See WIDE.md.
#include <ctime>
#include "support.hpp"

namespace odd {
using Coverage = array<Mask,47>;
struct Adaptive {
    Tail tail;
    const Catalogue& trees;
    const Index& lower;
    std::unordered_map<Mask,Coverage> memo;
    explicit Adaptive(const Catalogue& c,const Index& p) : tail(c), trees(c), lower(p) {}

    const Coverage& table(const Graph& g, Mask k) {
        auto it = memo.find(k);
        if (it != memo.end()) return it->second;
        Coverage support{};
        for (int j = 0; j < 47; ++j) {
            Mask m = tails;
            place(g,trees[9][j],[&](const Graph& r) {
                m &= ~tail.query(r,m);
                return !m;
            });
            support[j] = tails & ~m;
        }
        return memo.emplace(k,support).first->second;
    }

    bool cover(const Graph& g, int i, Family& fail) {
        Coverage pending;
        pending.fill(tails);
        Mask remain = shapes9;
        // A peeling residual tends to support a large fraction of all
        // remaining choices. Use these first. The fallback imposes no
        // peeling restriction and may choose both moves from scratch.
        bool covered = place(g,trees[11][i],[&](const Graph& h) {
            Mask k = key9(h);
            if (!k) return false;
            if (lower.count(k)) return true;
            auto& support = table(h,k);
            for (Mask left = remain; left; left &= left-1) {
                int j = bit_index(left);
                pending[j] &= ~support[j];
                if (!pending[j]) remain &= ~(Mask(1) << j);
            }
            return !remain;
        });
        if (covered) return true;
        for (Mask left = remain; left; left &= left-1) {
            int j = bit_index(left);
            if (!tail.pair(g,i,j,pending[j])) {
                int t = bit_index(pending[j]);
                fail[11] = i; fail[9] = j; fail[7] = t/3; fail[5] = t%3;
                return false;
            }
        }
        return true;
    }
    bool check(const Graph& g, Family& fail) {
        // Early orders are a speed heuristic. Every remaining order is
        // tried before any positive result, regardless of this choice.
        array<bool,235> tried{};
        for (int i : {37,181,182,230,30,16,19,11}) {
            tried[i] = true;
            if (!cover(g,i,fail)) return false;
        }
        for (int i = 0; i < 235; ++i) {
            if (tried[i]) continue;
            if (!cover(g,i,fail)) return false;
        }
        return true;
    }
};
} // namespace odd

int main(int argc, char** argv) try {
    using namespace odd;
    need(argc == 1 || (argc == 2 && (string(argv[1]) == "11" ||
         string(argv[1]) == "12" || string(argv[1]) == "13")),
         "usage: wide [11|12|13]");
    int limit = argc == 1 ? 13 : std::stoi(argv[1]);
    auto trees = catalogue();
    auto prior = lower(trees);
    auto ids = packed(prior);
    auto candidates = extend(prior,11,N);
    need(candidates.size() == 27882,"wrong candidate count");
    Adaptive solver(trees,ids);
    int total = 0;
    for (int width = 11; width <= limit; ++width) {
        int seen = 0, accepted = 0;
        for (const auto& e : candidates) {
            const Graph& g = e.second;
            if (g.active() != width) continue;
            ++seen;
            Family fail{};
            if (solver.check(g,fail)) {
                ++accepted;
                std::cout << g << '\n';
            } else {
                // Check the chosen negative witness directly, with no caches.
                need(!pack(g,11,fail,trees),"inconsistent rejected family");
                std::ostringstream out;
                out << "- " << g << " |";
                for (int k : {11,9,7,5}) out << ' ' << trees[k][fail[k]].name();
                std::cerr << out.str() << '\n';
            }
            if (seen % 200 == 0) {
                std::cerr << "# width " << width << " accepted " << accepted
                          << " of " << seen << ", cached " << solver.memo.size()
                          << " and " << solver.tail.memo.size() << ", seconds "
                          << double(std::clock())/CLOCKS_PER_SEC << '\n';
            }
        }
        need(seen == (width == 11 ? 131 : width == 12 ? 3417 : 24334),
             "wrong width count");
        if (width == 11) need(accepted == 90,"eleven-vertex count");
        total += accepted;
        std::cerr << "# width " << width << " final " << accepted << " of " << seen
                  << ", cumulative " << total << ", seconds "
                  << double(std::clock())/CLOCKS_PER_SEC << '\n';
    }
    need(std::cout.good() && std::cerr.good(),"write failed");
    return 0;
} catch (const std::exception& e) {
    std::cerr << "Error: " << e.what() << '\n';
    return 1;
}
