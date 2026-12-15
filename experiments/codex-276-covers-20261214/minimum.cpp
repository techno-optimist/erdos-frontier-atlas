// Fibonacci rank covers. Compile with clang++ or g++ -std=c++17 -O3.
// Each rank has a separate label, even for equal ranks.
// --patterns emits rows of interleaved rank and ordinary-residue pairs.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <set>
#include <string>
#include <vector>

namespace {
using std::vector;
using u64 = std::uint64_t;
using u128 = unsigned __int128;
using Mask = int;
constexpr int K = 17, N = 1 << (K - 1), B = 120;
constexpr int bit(int i) { return 1 << i; }
int first(Mask m) { return __builtin_ctz(static_cast<unsigned>(m)); }
void check(bool ok) {
    if (!ok) { std::fputs("internal check failed\n", stderr); std::exit(1); }
}
bool patterns = false;

int cost[N+1], capacity[N+1], used[N+1];
vector<int> primes, pool, required[N+1];
vector<int> ranks;
int nodes[K+1], dense[K+1], hall[K+1], fractional[K+1], covers[K+1];
int assignment_count;
int search_id;
int cache[K][1 << K]; // +search_id for possible, -search_id for impossible

int digit_cost(int n) {
    int c = 0;
    for (int p = 2; p*p <= n; ++p)
        while (n % p == 0) { n /= p; c += p-1; }
    return c + n-1;
}
int rank_mod(u64 p) { // used only for p<2^62 of rank <=B
    u64 a = 0, b = 1;
    for (int n = 1; n <= B; ++n) {
        u64 t = (a+b) % p; a = b; b = t;
        if (a == 0) return n;
    }
    return -1;
}

void initialize() {
    for (int n = 1; n <= N; ++n) cost[n] = digit_cost(n);
    for (int n = 2; n <= K; ++n) {
        bool prime = true;
        for (int d = 2; d*d <= n; ++d) if (n%d == 0) prime = false;
        if (prime) primes.push_back(n);
    }
    // Exact capacities for ranks <=B with cost <K. Every proper divisor
    // has smaller cost, hence earlier factors remove all imprimitive primes.
    u128 a = 0, b = 1;
    vector<u64> seen;
    for (int n = 1; n <= B; ++n) {
        u128 t = a+b; a = b; b = t;
        if (cost[n] >= K) continue;
        u128 v = a;
        for (u64 p : seen) while (v%p == 0) v /= p;
        check(v < (u128(1)<<62));
        u64 x = static_cast<u64>(v);
        auto record = [n,&seen](u64 p) {
            check(rank_mod(p) == n);
            seen.push_back(p); ++capacity[n];
        };
        for (u64 p = 2; p*p <= x; ++p) {
            if (x%p != 0) continue;
            record(p);
            do x /= p; while (x%p == 0);
        }
        if (x > 1) record(x);
    }
    for (int n = 2; n <= N; ++n) {
        if (n > B) capacity[n] = K; // unlimited up to the target
        if (!capacity[n] || cost[n] >= K) continue;
        int need = 0;
        for (int d = 2; d <= B && d < n; ++d) {
            if (n%d != 0 || !capacity[d]) continue;
            required[n].push_back(d);
            need += capacity[d];
        }
        if (need < K) pool.push_back(n);
    }
}

bool enough_digits(int L) {
    for (int i = 1; i*i <= L; ++i) {
        if (L%i != 0) continue;
        for (int D : {i, L/i}) {
            if (D == L) continue;
            int count = 0;
            for (int r : ranks) if (D%r != 0) ++count;
            if (count <= cost[L/D]) return false;
        }
    }
    return true;
}

// Necessary volume bound on a product of suffix-digit blocks.
// Overlapping classes on one block can only make this test weaker.
bool volume(int L, const vector<int>& rem, Mask mask) {
    int size[K], free[K], blocks = 0;
    Mask pure = 0;
    int volume = 1;
    for (int p : primes) {
        if (L%p != 0) continue;
        int P = 1;
        do { P *= p; L /= p; } while (L%p == 0);
        int f = P;
        for (Mask m = mask; m; m &= m-1) {
            int i = first(m);
            if (P%rem[i] == 0) { f -= P/rem[i]; pure |= bit(i); }
        }
        if (f <= 0) return true;
        size[blocks] = P; free[blocks] = f; ++blocks;
        volume *= f;
    }
    check(L == 1);
    int paid = 0;
    for (Mask m = mask & ~pure; m; m &= m-1) {
        int r = rem[first(m)], pay = 1;
        for (int j = 0; j < blocks; ++j)
            pay *= std::min(free[j], size[j]/std::gcd(size[j],r));
        paid += pay;
    }
    return paid >= volume;
}

struct Digits {
    int num, period;
    vector<int> bases;
    int pick[K][K]{};
    std::set<vector<int>> solutions;

    explicit Digits(int L) : num(static_cast<int>(ranks.size())), period(L) {
        ++search_id;
        for (auto it = primes.rbegin(); it != primes.rend(); ++it)
            while (L%*it == 0) { bases.push_back(*it); L /= *it; }
        check(L == 1 && bases.size() < K);
    }
    void witness() {
        vector<int> a;
        for (int i = 0; i < num; ++i) {
            int r = ranks[i], x = 0;
            for (; x < r; ++x) {
                int u = r, power = 1;
                bool ok = true;
                for (int j = 0; j < static_cast<int>(bases.size()); ++j) {
                    int p = bases[j];
                    if (j == 0 || p != bases[j-1]) power = 1;
                    if (u%p != 0) continue;
                    if (x/power%p != pick[j][i]) { ok = false; break; }
                    power *= p; u /= p;
                }
                if (ok) break;
            }
            check(x < r);
            a.push_back(x);
        }
        Mask private_rows = 0;
        for (int t = 0; t < period; ++t) {
            Mask hits = 0;
            for (int i = 0; i < num; ++i) if (t%ranks[i] == a[i]) hits |= bit(i);
            check(hits != 0);
            if ((hits & (hits-1)) == 0) private_rows |= hits;
        }
        check(private_rows == bit(num)-1 && solutions.insert(a).second);
        if (patterns) {
            for (int i = 0; i < num; ++i) std::printf(" %d %d",ranks[i],a[i]);
            std::puts("");
        }
    }

    void recurse(int j, int L, const vector<int>& rem, const vector<Mask>& masks) {
        if (j == static_cast<int>(bases.size())) {
            check(L == 1 && masks.empty());
            witness();
            return;
        }
        int p = bases[j], M = L/p;
        Mask restricted = 0, full = 0;
        vector<int> next = rem, items;
        for (int i = 0; i < num; ++i) {
            if (rem[i]%p == 0) {
                restricted |= bit(i); items.push_back(i); next[i] /= p;
            }
            if (next[i] == 1) full |= bit(i);
        }
        // One level j always has the same M and next within this rank table.
        auto possible = [&](Mask n) {
            int& v = cache[j][n];
            if (v != search_id && v != -search_id)
                v = volume(M,next,n) ? search_id : -search_id;
            return v == search_id;
        };

        // Assign all p values, canonically in order of first use.
        int count = static_cast<int>(items.size());
        vector<Mask> bins(p,0);
        auto assign = [&](auto&& self, int offset, int colors) -> void {
            if (colors + count - offset < p) return;
            if (offset < count) {
                int i = items[offset];
                for (int b = 0; b < std::min(p,colors+1); ++b) {
                    pick[j][i] = b; bins[b] |= bit(i);
                    self(self, offset+1, std::max(colors,b+1));
                    bins[b] &= ~bit(i);
                }
                return;
            }
            vector<Mask> children;
            Mask live = full;
            for (Mask m : masks) for (Mask b : bins) {
                Mask n = m & (~restricted | b);
                if (n & full) continue;
                if (!possible(n)) return;
                live |= n;
                if (std::find(children.begin(),children.end(),n) == children.end())
                    children.push_back(n);
            }
            if (live == bit(num)-1) recurse(j+1,M,next,children);
        };
        assign(assign,0,0);
    }
    int run() {
        recurse(0,period,ranks,{bit(num)-1});
        return static_cast<int>(solutions.size());
    }
};

void explore(int start, int L, int mass) {
    int k = static_cast<int>(ranks.size());
    ++nodes[k];
    if (mass >= L) {
        ++dense[k];
        if (enough_digits(L)) {
            ++hall[k];
            if (volume(L,ranks,bit(k)-1)) {
                ++fractional[k];
                int n = Digits(L).run();
                if (n) {
                    ++covers[k]; assignment_count += n;
                    if (!patterns) {
                        std::printf("period=%d canonical=%d ranks",L,n);
                        for (int r : ranks) std::printf(" %d",r);
                        std::puts("");
                    }
                }
            }
        }
    }
    if (k == K) return;
    for (int i = start; i < static_cast<int>(pool.size()); ++i) {
        int r = pool[i];
        if (1LL*(L-mass)*r > (K-k)*L) break;
        if (used[r] >= capacity[r]) continue;
        bool ok = true;
        for (int d : required[r]) if (used[d] < capacity[d]) { ok = false; break; }
        if (!ok) continue;
        long long T = 1LL*(L/std::gcd(L,r))*r;
        if (T > N || cost[T] >= K) continue;
        int M = static_cast<int>(T);
        ++used[r]; ranks.push_back(r);
        explore(i,M,mass*(M/L)+M/r);
        ranks.pop_back(); --used[r];
    }
}

// Vsemirnov's table. Check primality, exact ranks and one full period.
void upper() {
    const u64 x = 106276436867ULL, y = 35256392432ULL;
    check(std::gcd(x,y) == 1);
    const int table[K][2] = {
        {3,4},{7,8},{47,16},{23,24},{1103,48},
        {2,3},{17,9},{19,18},{107,36},{181,90},{541,90},
        {5,5},{11,10},{61,15},{31,30},{41,20},{2521,60}
    };
    std::set<int> labels;
    int L = 1;
    for (auto [p,r] : table) {
        check(p >= 2 && labels.insert(p).second && rank_mod(p) == r);
        check(static_cast<u64>(p) < std::min(x,y));
        for (int d = 2; d*d <= p; ++d) check(p%d != 0);
        L = std::lcm(L,r);
    }
    check(L == 720);
    vector<int> hits(L,0);
    for (int i = 0; i < K; ++i) {
        int p = table[i][0];
        u64 a = x%p, b = y%p;
        for (int t = 0; t < L; ++t) {
            if (a == 0) hits[t] |= bit(i);
            u64 c = (a+b)%p; a = b; b = c;
        }
    }
    int private_rows = 0;
    for (int m : hits) {
        check(m != 0);
        if ((m & (m-1)) == 0) private_rows |= m;
    }
    check(private_rows == bit(K)-1);
}
} // namespace

int main(int argc, char **argv) {
    patterns = argc == 2 && std::string(argv[1]) == "--patterns";
    check(argc == 1 || patterns);
    upper();
    initialize();
    explore(0,1,0);
    if (!patterns) std::puts("size nodes dense digit volume feasible");
    for (int k = 0; k <= K; ++k) {
        if (!patterns)
            std::printf("%d %d %d %d %d %d\n",k,nodes[k],dense[k],hall[k],fractional[k],covers[k]);
        check(covers[k] == (k == K ? 6 : 0));
    }
    check(assignment_count == 66);
    if (!patterns) std::printf("canonical=%d upper=verified\n",assignment_count);
}
