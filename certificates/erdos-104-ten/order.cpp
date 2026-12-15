// Exhaustive half-turn sweep for non-cancelling zero sums of six unit vectors.
// Input: n m, then m rows of six signed labels in +/-{1,...,n}.
// Output: one summary. With --orders, print all surviving orders before it.
// An order lists one oriented representative per direction label. Its sign
// is the side of the initial dividing line. Absolute labels follow the sweep.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = uint32_t;

int count(Mask x) { return __builtin_popcount(x); }
int indexOf(Mask singleton) { return __builtin_ctz(singleton); }
Mask lowBit(Mask x) { return x & (-x); }

struct Row {
    Mask labels = 0, duplicated = 0, negated = 0;
    bool triple = false;

    explicit Row(int n) {
        for (int j=0; j<6; ++j) {
            int i = 0;
            if (!(std::cin>>i) || i==0 || i < -n || i > n)
                throw std::runtime_error("bad label");
            Mask f = Mask(1) << (std::abs(i)-1);
            if ((labels & f) && bool(negated & f)!=(i<0))
                throw std::runtime_error("formal opposite pair in row");
            if (duplicated & f) triple = true;
            duplicated |= labels & f;
            labels |= f;
            if (i<0) negated |= f;
        }
    }

    // Number of terms on the positive side, counting repetitions.
    int score(Mask x) const {
        return count((x^negated) & labels) + count((x^negated) & duplicated);
    }
};

struct Sweep {
    const int n;
    const Mask full;
    const std::vector<Row>& rows;
    bool listAll;
    std::vector<uint8_t> valid;
    std::vector<Mask> path;
    uint64_t starts=0, visits=0, leaves=0;

    Sweep(int n, const std::vector<Row>& r, bool all):
        n(n), full((Mask(1)<<n)-1), rows(r), listAll(all), valid(full+1) {}

    bool validStart(Mask x) const {
        for (const auto& r: rows) {
            int y = r.score(x);
            if (y<2 || y>4) return false;
        }
        return true;
    }

    // Return true only when the caller requested early exit at the first leaf.
    bool extend(Mask initial, Mask x, Mask used) {
        ++visits;
        if (used==full) {
            ++leaves;
            if (listAll) {
                std::cout<<"O";
                for (Mask f:path) {
                    int id = indexOf(f)+1;
                    std::cout<<" "<<((initial&f)?id:-id);
                }
                std::cout<<"\n";
            }
            return !listAll;
        }
        Mask avail = full ^ used;
        for (const auto& r: rows) {
            if (!(avail & r.labels)) continue;
            int y = r.score(x);
            // A row follows 2,3,4,3,2,... during the sweep.
            // At 3, the last transition determines which extreme comes next.
            // If no term has yet occurred, either direction is allowed.
            if (y==3) {
                auto it=path.rbegin();
                while (it!=path.rend() && !(*it & r.labels)) ++it;
                if (it==path.rend()) continue;
                y = r.score(x ^ *it);
            }
            // At or after a 4 the next signed term must be positive.
            // At or after a 2 it must be negative.
            Mask positive = x ^ r.negated;
            avail &= (~r.labels) | (y==4 ? positive : ~positive);
            if (!avail) return false;
        }
        while (avail) {
            Mask f = lowBit(avail);
            avail ^= f;
            // Repeated terms cross twice together. A transition 3 -> 1
            // or 3 -> 5 would fail this extra check.
            if (!valid[x^f]) continue;
            path.push_back(f);
            if (extend(initial,x^f,used|f)) return true;
            path.pop_back();
        }
        return false;
    }

    void search() {
        // Enumeration modulo global negation.
        std::vector<Mask> representatives;
        for (Mask x=0; x<=full/2; ++x) {
            if (validStart(x)) {
                valid[x]=valid[full^x]=1;
                representatives.push_back(x);
            }
        }
        // Rotate the initial line so a fixed label crosses first.
        // Choose a label minimizing the number of legal first transitions.
        std::vector<uint64_t> counts(n);
        for (Mask x: representatives) {
            for (int i=0; i<n; ++i) counts[i] += valid[x^(Mask(1)<<i)];
        }
        int i=std::min_element(counts.begin(),counts.end())-counts.begin();
        Mask first=Mask(1)<<i;
        starts=counts[i];
        path.push_back(first);
        for (Mask x: representatives) {
            if (!(x&first)) x ^= full;
            if (valid[x^first] && extend(x,x^first,first)) break;
        }
    }
};

int main(int argc,char** argv) {
    int n=0,m=0;
    if (!(std::cin>>n>>m) || n<1 || n>25 || m<0) return 2;
    std::vector<Row> rows;
    for (int i=0; i<m; ++i) rows.emplace_back(n);
    for (const auto& r: rows) if (r.triple) {
        // No allowable sign string contains three equal consecutive signs.
        std::cout<<"repeat 0 0 0\n";
        return 0;
    }
    bool listAll = argc==2 && std::string(argv[1])=="--orders";
    Sweep sweep(n,rows,listAll);
    sweep.search();
    std::cout<<(sweep.leaves?"open":"excluded")<<" "
             <<sweep.starts<<" "<<sweep.visits<<" "<<sweep.leaves<<"\n";
}
