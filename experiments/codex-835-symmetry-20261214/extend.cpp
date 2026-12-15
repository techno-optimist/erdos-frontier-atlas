// Exact cover with four columns per row. Only a completed search can print NO.
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
using Mask = std::uint16_t;
struct Slot { int column; Mask bit; };
using Row = std::array<Slot,4>;
constexpr int maxcols = 560;
using State = std::array<Mask,maxcols>;
std::vector<Row> rows;
int index_at[maxcols][16], n;
std::uint64_t nodes;
int depth;

void need(bool ok) {
    if (!ok) throw std::runtime_error("invalid exact-cover input or state");
}

bool solve(const State& live, int count) {
    ++nodes;
    if (count > depth) depth = count;
    if (4*count == n) return true;
    int selected = -1, best = 17;
    for (int c = 0; c < n; ++c) {
        if (!live[c]) continue; // already covered
        int weight = __builtin_popcount(live[c]);
        if (weight < best) {
            best = weight;
            selected = c;
            if (weight == 1) break;
        }
    }
    need(selected >= 0);
    for (unsigned z = live[selected]; z; z &= z-1) {
        const auto& choice = rows[index_at[selected][__builtin_ctz(z)]];
        State child = live;
        for (auto point : choice) child[point.column] = 0;
        bool ok = true;
        for (auto point : choice) {
            // Remove every other row intersecting this point from each
            // of its still-uncovered columns. Repeated deletions are safe.
            for (unsigned a = live[point.column] & ~unsigned(point.bit); a; a &= a-1) {
                for (auto e : rows[index_at[point.column][__builtin_ctz(a)]]) {
                    Mask& mask = child[e.column];
                    if (mask) {
                        mask &= ~e.bit;
                        if (!mask) { ok = false; break; }
                    }
                }
                if (!ok) break;
            }
            if (!ok) break;
        }
        if (ok && solve(child,count+1)) return true;
    }
    return false;
}
} // namespace

int main() {
    int m;
    need(bool(std::cin >> n >> m) && n > 0 && n <= maxcols && n%4 == 0 &&
         m > 0 && m <= 16*n/4);
    State live{};
    rows.resize(m);
    for (int i = 0; i < m; ++i) {
        int last = -1;
        for (auto& point : rows[i]) {
            int col;
            need(bool(std::cin >> col) && col > last && col < n);
            last = col;
            int j = __builtin_popcount(live[col]);
            need(j < 16);
            index_at[col][j] = i;
            point = {col, Mask(1U << j)};
            live[col] |= point.bit;
        }
    }
    std::cin >> std::ws;
    need(std::cin.eof());
    for (int c = 0; c < n; ++c) need(live[c] != 0);
    const bool exists = solve(live,0);
    std::cout << (exists ? "YES " : "NO ") << nodes << " " << depth << "\n";
}
