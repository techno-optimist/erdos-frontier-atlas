// Verify finite consecutive failures using conditional laws with pointwise error.
// Build with clang++ or g++ using -O3 -std=c++17.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Rank = std::uint64_t;
using Word = __uint128_t;

// Activity equals num/den. The transform variant carries more bits.
#ifdef USE_NTT
constexpr unsigned bits = 108;
constexpr Word num = 149603;
constexpr Word den = 1886;
constexpr int max_height = 25;
#else
constexpr unsigned bits = 92;
constexpr Word num = 7932290571ULL;
constexpr Word den = 100000000;
constexpr int max_height = 22;
#endif
constexpr Word unit = Word(1) << bits;
static_assert(bits % 2 == 0 && bits <= 108);
static_assert(num + den < (Word(1)<<(127-bits)));
static_assert(2*num + den < (Word(1)<<(128-bits)));

void need(bool ok, const char* reason) {
    if (!ok) throw std::runtime_error(reason);
}

// Floor(a*b/unit) with two limbs per factor. All callers
// supply nonnegative factors below twice the unit.
Word mul(Word a, Word b) {
    constexpr unsigned h = bits/2;
    constexpr Word mask = (Word(1) << h)-1;
    Word x = a >> h, y = b >> h, u = a & mask, v = b & mask;
    return x*y + ((x*v+y*u+((u*v) >> h)) >> h);
}

struct Interval {
    Word lo, hi;
};

// Floor and ceiling of 2^bits times den*unit/(den*unit + num*z).
// The repeated remainders avoid a numerator wider than 128 bits.
Interval vacancy(Word z) {
    need(z <= unit, "probability argument");
    Word rem = den*unit;
    Word div = rem + num*z;
    if (!z) return {unit, unit};
    Word value = 0;
    for (unsigned j = 0; j < bits; ++j) {
        rem *= 2;
        value *= 2;
        if (rem >= div) {
            rem -= div;
            ++value;
        }
    }
    return {value, value + (rem > 0)};
}

Interval parent(Interval x, unsigned d) {
    Word lo = unit, hi = unit;
    for (unsigned i = 0; i < d; ++i) {
        lo = mul(lo, x.lo);
        hi = std::min(unit, mul(hi, x.hi)+1);
    }
    Interval result{vacancy(hi).lo, vacancy(lo).hi};
    need(result.lo <= result.hi && result.hi <= unit, "vacancy interval");
    return result;
}

struct Law {
    Rank start = 0;
    std::vector<Word> mass{unit};
    Word error = 0;

    Rank end() const { return start + mass.size(); }

    Word at(Rank j) const {
        return j < start || j >= end() ? 0 : mass[j-start];
    }

    void trim() {
        Word total = 0;
        for (Word x : mass) total += x;
        need(total > 0 && total <= unit && error < unit, "law bound");
        while (!mass.back()) mass.pop_back();
        auto it = std::find_if(mass.begin(), mass.end(), [](Word x) { return x != 0; });
        start += Rank(it-mass.begin());
        mass.erase(mass.begin(), it);
    }
};

// Round each product down. At a given output rank there can be at
// most min(x.size, y.size) products, counting symmetric copies fully.
Law direct(const Law& x, const Law& y) {
    Word e = x.error + y.error + std::min(x.mass.size(), y.mass.size());
    Law out{x.start+y.start, std::vector<Word>(x.mass.size()+y.mass.size()-1), e};
    if (&x == &y) {
        for (std::size_t i = 0; i < x.mass.size(); ++i) {
            out.mass[2*i] += mul(x.mass[i], x.mass[i]);
            for (std::size_t j = 0; j < i; ++j)
                out.mass[i+j] += 2*mul(x.mass[i], x.mass[j]);
        }
    } else {
        for (std::size_t i = 0; i < x.mass.size(); ++i)
            for (std::size_t j = 0; j < y.mass.size(); ++j)
                out.mass[i+j] += mul(x.mass[i], y.mass[j]);
    }
    out.trim();
    return out;
}

#ifdef USE_NTT
#include "modular.hpp"
#endif

Law convolve(const Law& x, const Law& y) {
#ifdef USE_NTT
    return modular::convolution(x, y);
#else
    return direct(x, y);
#endif
}

Law copies(const Law& x, unsigned d) {
    if (d == 1) return x;
    Law sq = convolve(x, x);
    if (d == 2) return sq;
    need(d == 3, "arity");
    return convolve(sq, x);
}

Law mix(Interval p, const Law& a, const Law& b) {
    Word m = (p.lo + p.hi)/2;
    Word radius = p.hi - m;
    Word error = std::max(a.error, b.error) + radius + 2;
    Rank l = std::min(a.start, b.start);
    Rank r = std::max(a.end(), b.end());
    Law c{l, {}, error};
    c.mass.reserve(r-l);
    for (Rank j = l; j < r; ++j) {
        c.mass.push_back(mul(m,a.at(j))+mul(unit-m,b.at(j)));
    }
    c.trim();
    return c;
}

struct Tree {
    Law ordinary, given_vacant;
    Interval vacant{unit, unit};
    Rank order = 0, alpha = 0, alpha_vacant = 0;

    Tree join(unsigned d) const {
        Tree next;
        next.order = 1 + d*order;
        next.alpha_vacant = d*alpha;
        next.alpha = std::max(next.alpha_vacant, 1+d*alpha_vacant);
        next.vacant = parent(vacant, d);
        next.given_vacant = copies(ordinary, d);
        Law occupied = copies(given_vacant, d);
        ++occupied.start;
        next.ordinary = mix(next.vacant, next.given_vacant, occupied);
        return next;
    }
};

// Returns +1 for a strict break, -1 for strict log-concavity,
// and 0 when the intervals do not decide the sign.
int classify(const Law& p, Rank k) {
    need(k > 0, "positive rank");
    Word a = p.at(k-1), b = p.at(k), c = p.at(k+1), e = p.error;
    if (a > e && c > e && mul(a-e,c-e) > mul(b+e,b+e)) return 1;
    if (b > e && mul(a+e,c+e) < mul(b-e,b-e)) return -1;
    return 0;
}

// Small independent checks. For the single edge the exact count law is
// proportional to (den, 2*num) and the vacancy probability is (den+num)/z.
void smoke() {
#ifdef USE_NTT
    modular::verify();
    // All products in these tests are multiples of the scaling unit.
    // The two integer convolution implementations should agree exactly.
    Law a{7, {unit/2, unit/4, unit/8, unit/16}, 0};
    Law b{1, {unit/8, unit/2, unit/16}, 0};
    need(direct(a,b).mass == convolve(a,b).mass, "mixed convolution");
    need(direct(a,a).mass == convolve(a,a).mass, "self convolution");
#endif
    need(mul(unit,unit) == unit, "scaling");
    need(mul(unit-1,unit-1) == unit-2, "lower rounding");
    need(mul(unit+1,unit+1) == unit+2, "upper rounding");
    need(mul(unit+1,unit-1) == unit-1, "mixed rounding");
    Tree edge = Tree{}.join(1).join(1);
    Word z = den + 2*num;
    auto contains = [&](Rank k, Word numerator) {
        Word middle = edge.ordinary.at(k)*z;
        Word target = unit*numerator;
        Word error = edge.ordinary.error*z;
        return (middle > target ? middle-target : target-middle) <= error;
    };
    need(contains(0,den) && contains(1,2*num), "edge probabilities");
    need(edge.vacant.lo*z <= unit*(den+num)
         && unit*(den+num) <= edge.vacant.hi*z, "edge vacancy");
}

struct Run { Rank first, last; };
constexpr Run expected[] = {
    {53583,53599}, {107153,107197}, {214327,214409},
    {428640,428787}, {857349,857596}, {1714677,1715089},
    {3429541,3430210}, {6859047,6860131}, {13718578,13720317},
    {27437092,27439871}, {54875420,54879841},
    {109750715,109757733}, {219504545,219515656}, {439008832,439026399}
};

void report(unsigned h, const Tree& t) {
    const Law& p = t.ordinary;
    need(t.order == (Rank(27)<<h)-2 && t.alpha == (Rank(14)<<h)-1, "tree size");
    auto [l,r] = expected[h-12];
    need(1 < l && l <= r && r+1 < t.alpha, "claimed ranks");
    for (Rank k = l; k <= r; ++k)
        need(classify(p,k) == 1, "strict break not verified");
    // Both possible one-rank extensions of this block must be rejected.
    need(classify(p,l-1) == -1 && classify(p,r+1) == -1, "strict exteriors");
    need(p.error < (Word(1)<<64), "output width");
    std::cout << "{\"h\":" << h << ",\"vertices\":" << t.order
              << ",\"alpha\":" << t.alpha << ",\"first\":" << l
              << ",\"last\":" << r << ",\"length\":" << r-l+1
              << ",\"bits\":" << bits << ",\"pointwise_error_units\":" << Rank(p.error)
              << ",\"strict_exteriors\":true}" << std::endl;
}

int main(int argc, char** argv) {
    need(argc <= 2, "usage: conditional [max_height]");
    std::size_t used = 0;
    int height = argc == 2 ? std::stoi(argv[1], &used) : 16;
    need(argc < 2 || std::string(argv[1]).size() == used, "integer required");
    need(12 <= height && height <= max_height, "height outside supported range");
    smoke();
    Tree tree;
    for (int j = 0; j < 8; ++j) tree = tree.join(1);
    for (int h = 0; h <= height; ++h) {
        if (h >= 12) report(h, tree.join(3));
        if (h < height) tree = tree.join(2);
    }
}
