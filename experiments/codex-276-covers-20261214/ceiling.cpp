// Least possible largest prime in an all-index cover.
// c++ -std=c++17 -O3 ceiling.cpp -o ceiling
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <numeric>
#include <set>
#include <utility>
#include <vector>

namespace {
using std::vector;
using std::pair;
using std::map;
using std::set;
const int D = 720;
using List = vector<int>;
void check(bool b) {
    if (!b) { std::fputs("check failed\n",stderr); std::exit(1); }
}

constexpr int table[][3] = {
    {2, 3, 0},
    {3, 4, 0},
    {5, 5, 0},
    {7, 8, 2},
    {11, 10, 1},
    {13, 7, 0},
    {17, 9, 1},
    {19, 18, 13},
    {23, 24, 11},
    {29, 14, 8},
    {31, 30, 29},
    {41, 20, 13},
    {47, 16, 6},
    {53, 27, 16},
    {61, 15, 2},
    {83, 84, 46},
    {107, 36, 22},
    {109, 27, 25},
    {167, 168, 110},
    {181, 90, 43},
    {211, 42, 32},
    {223, 224, 94},
    {241, 120, 23},
    {271, 270, 7},
    {281, 28, 2},
    {379, 378, 250},
    {421, 21, 20},
    {449, 224, 206},
    {503, 504, 286},
    {541, 90, 79},
};

vector<pair<int,int>> powers(int n) {
    vector<pair<int,int>> out;
    for (int p = 2; p <= n; ++p) {
        int q = 1;
        while (n%p == 0) { n /= p; q *= p; out.emplace_back(p,q); }
    }
    return out;
}
map<int,int> labels() {
    map<int,int> row;
    for (int p = 2; p <= 541; ++p) {
        bool prime = true;
        for (int i = 2; i*i <= p; ++i) if (p%i == 0) prime = false;
        if (!prime) continue;
        int a = 0, b = 1, j = 0;
        do { int c = (a+b)%p; a = b; b = c; ++j; } while (a);
        row[p] = j;
    }
    // Delete labels if too few current ranks use a specific digit.
    for (;;) {
        map<int,int> frequency;
        for (auto [p,r] : row) for (auto [t,q] : powers(r)) ++frequency[q];
        set<int> drop;
        for (auto [p,r] : row) for (auto [t,q] : powers(r))
            if (frequency[q] < t) drop.insert(p);
        if (drop.empty()) return row;
        for (int p : drop) row.erase(p);
    }
}

void check_table(const map<int,int>& row) {
    using Wide = unsigned __int128;
    auto decimal = [](const char* s) {
        Wide value = 0;
        for (; *s; ++s) {
            check('0' <= *s && *s <= '9');
            value = 10*value + (*s-'0');
        }
        return value;
    };
    const Wide x0 = decimal("1193166046649584217920479120");
    const Wide x1 = decimal("2391922803066968782638651833");
    Wide u = x0, v = x1;
    while (v) { Wide t = u%v; u = v; v = t; }
    check(u == 1 && x0 > 541 && x1 > 541);
    map<int,int> expected = {{71,70},{127,128},{383,384}};
    int period = 1, count = 0;
    for (auto [p,r,a] : table) {
        ++count;
        check(expected.emplace(p,r).second && 0 <= a && a < r);
        period = std::lcm(period,r);
        int x = static_cast<int>(x0%p), y = static_cast<int>(x1%p);
        for (int i = 0; i < a; ++i) { int t = (x+y)%p; x = y; y = t; }
        check(x == 0);
    }
    check(count == 30 && period == 30240 && row == expected);
    set<int> essential;
    for (int x = 0; x < period; ++x) {
        int hits = 0, last = 0;
        for (auto [p,r,a] : table) if (x%r == a) { ++hits; last = p; }
        check(hits > 0);
        if (hits == 1) essential.insert(last);
    }
    check(essential.size() == 30);
}

// Ordinary classes modulo divisors of D, plus classes modulo 7*g
// which must independently cover every uncovered point on all seven slices.
struct Search {
    List ordinary, special, chosen;
    vector<vector<pair<int,int>>> digits;
    std::uint64_t nodes = 0, leaves = 0;
    std::set<List> solutions;

    explicit Search(const map<int,int>& row, int omit) {
        // Positive omit denotes one ordinary rank, negative omit denotes -g.
        for (auto [p,r] : row) {
            if (r == 128 || r == 384 || r == 27 || p == 223) continue;
            int v = std::gcd(r,7*D);
            if (v%7 == 0) special.push_back(v/7);
            else ordinary.push_back(v);
        }
        check(ordinary.size() == 17 && special.size() == 11);
        if (omit != 0) {
            List& rows = omit > 0 ? ordinary : special;
            auto at = std::find(rows.begin(),rows.end(),std::abs(omit));
            check(at != rows.end());
            rows.erase(at);
        }
        std::sort(ordinary.begin(),ordinary.end());
        std::sort(special.begin(),special.end());
        for (int r : ordinary) digits.push_back(powers(r));
        chosen.resize(ordinary.size());
    }

    // Child digits in each base-p prefix are named by first occurrence.
    bool canonical(int j, int a) const {
        for (auto [p,q] : digits[j]) {
            int d = q/p, v = a/d%p;
            int need = (1<<v)-1;
            for (int i = 0; i < j && need; ++i)
                if (ordinary[i]%q == 0 && chosen[i]%d == a%d)
                    need &= ~(1<<(chosen[i]/d%p));
            if (need) return false;
        }
        return true;
    }
    static int capacity(int r, const List& u) {
        int count[D]{}, best = 0;
        for (int x : u) best = std::max(best,++count[x%r]);
        return best;
    }
    int special_capacity(const List& u) const {
        List counts;
        for (int g : special) counts.push_back(capacity(g,u));
        std::sort(counts.begin(),counts.end());
        int total = 0, answer = static_cast<int>(u.size());
        int n = static_cast<int>(counts.size());
        for (int i = 0; i < n; ++i) {
            total += counts[i];
            int deleted = n-i-1;
            if (deleted < 7) answer = std::min(answer,total/(7-deleted));
        }
        return answer;
    }
    // No remaining label can cover a whole slice on its own.
    bool slices(const List& u, const List& v, int mask, int later) const {
        if (v.empty()) return later == 0 || slices(u,u,mask,later-1);
        if (__builtin_popcount(static_cast<unsigned>(mask)) < 2*later+1) return false;
        for (int m = mask; m; m &= m-1) {
            int i = __builtin_ctz(static_cast<unsigned>(m)), g = special[i];
            int a = v.front()%g;
            List rest;
            for (int x : v) if (x%g != a) rest.push_back(x);
            if (slices(u,rest,mask^(1<<i),later)) return true;
        }
        return false;
    }
    bool finish(const List& u) const {
        int need = 7, mask = 0;
        for (int i = 0; i < static_cast<int>(special.size()); ++i) {
            int g = special[i];
            if (capacity(g,u) == static_cast<int>(u.size())) --need;
            else mask |= 1<<i;
        }
        if (need <= 0) return true;
        return slices(u,u,mask,need-1);
    }
    void visit(int j, const List& u) {
        ++nodes;
        check(!u.empty());
        int first = 0, total = special_capacity(u);
        for (int i = j; i < static_cast<int>(ordinary.size()); ++i) {
            int c = capacity(ordinary[i],u);
            if (i == j) first = c;
            total += c;
        }
        if (total < static_cast<int>(u.size())) return;
        if (j == static_cast<int>(ordinary.size())) {
            ++leaves;
            if (finish(u)) solutions.insert(chosen);
            return;
        }

        int r = ordinary[j];
        List v;
        v.reserve(u.size());
        for (int a = 0; a < r; ++a) {
            if (!canonical(j,a)) continue;
            v.clear();
            for (int x : u) if (x%r != a) v.push_back(x);
            if (v.size() == u.size() || static_cast<int>(v.size()) > total-first) continue;
            chosen[j] = a;
            visit(j+1,v);
        }
    }
    bool possible() {
        List u(D);
        std::iota(u.begin(),u.end(),0);
        visit(0,u);
        return !solutions.empty();
    }
};
} // namespace

int main() {
    auto row = labels();
    check_table(row);
    Search full(row,0);
    check(full.ordinary == List{3,4,5,8,9,10,15,16,18,20,24,30,36,90,90,90,120});
    check(full.special == List{1,2,3,4,6,10,12,16,18,24,72});
    List omit = full.ordinary;
    for (int g : full.special) if (g != 10) omit.push_back(-g);
    std::sort(omit.begin(),omit.end());
    omit.erase(std::unique(omit.begin(),omit.end()),omit.end());
    check(omit.size() == 25);
    std::uint64_t total = 0, leaves = 0;
    for (int r : omit) {
        Search s(row,r);
        check(!s.possible());
        std::printf("omit %4d nodes %8llu terminal %5llu\n",r,
                    (unsigned long long)s.nodes,(unsigned long long)s.leaves);
        total += s.nodes; leaves += s.leaves;
    }
    std::printf("total %llu terminal %llu\n",(unsigned long long)total,
                (unsigned long long)leaves);
    check(full.possible());
    std::set<List> expected;
    for (int x : {22,34}) {
        List h = {0,0,0,2,1,1,2,6,13,13,11,29,x,7,43,79,23};
        do expected.insert(h); while (std::next_permutation(h.begin()+13,h.begin()+16));
    }
    check(full.solutions == expected && expected.size() == 12);
    std::printf("full nodes %llu terminal %llu configurations %zu\n",
                (unsigned long long)full.nodes,(unsigned long long)full.leaves,
                full.solutions.size());
    std::puts("upper, necessary labels and ordinary assignments verified");
}
