// Arbitrarily rooted path lists at even orders 2 through 20.
// See even.md. Compile with c++ -std=c++17 -O3 even.cpp -o even
// ./even        checks all orders, one thread.  ./even 18 checks one order.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace {
using Word = std::uint64_t;
using Mask = std::uint32_t;
using Bits = std::vector<Word>;
using Side = std::vector<int>;

void check(bool ok) {
    if (!ok) throw std::logic_error("even-order check failed");
}
int card(Mask x) { return __builtin_popcount(x); }
int low(Mask x) { return __builtin_ctz(x); }
int low(Word x) { return __builtin_ctzll(x); }
Word ones(const Bits& x) {
    Word count = 0;
    for (Word v : x) count += __builtin_popcountll(v);
    return count;
}

// The Hamilton path starting at i is i+offset[t] modulo n.
// Starting at i+m traverses the same row in reverse.
int n, m;
Mask rowMask, labelMask, conflict[20];
int offset[20], position[10][20];
int radix(int l) { return (l/2+1)*((n-1-l)/2+1); }
int profiles(const Side& side) {
    int size = 1;
    for (int l : side) size *= radix(l);
    return size;
}

// Direct solver. A request uses a row split into lengths l and n-1-l.
// In pair zero, only the spanning path consumes a root label.
struct Choice {
    int x, y;
    Mask both;
};
struct Request {
    int count = 0;
    Choice options[4]{};
};
Request query[10][30];

void init(int order) {
    check(order >= 2 && order <= 20 && order % 2 == 0);
    n = order;
    m = n/2;
    rowMask = (1u << m)-1;
    labelMask = (1u << n)-1;
    for (int t=0; t<n; ++t) {
        offset[t] = t%2 ? n-(t+1)/2 : t/2;
        conflict[t] = (1u << (t%m)) | (1u << (m+t%m));
        for (int i=0; i<m; ++i) position[i][(i+offset[t])%n] = t;
    }
    for (int l=0; l<m; ++l) {
        int r = n-1-l;
        check(radix(l) <= 30);
        for (int a=0; 2*a<=l; ++a) for (int b=0; 2*b<=r; ++b) {
            Request& q = query[l][a*(r/2+1)+b];
            q.count = 0;
            for (int s : {a,l-a}) for (int t : {b,r-b}) {
                // Offsets measured inward from the two outer endpoints.
                int y = offset[n-1-t], x = l ? offset[s] : y;
                if (l && x == y) continue;
                Mask roots = (1u << x) | (1u << y);
                bool duplicate = false;
                for (int k=0; k<q.count; ++k)
                    if (q.options[k].both == roots) duplicate = true;
                if (!duplicate) q.options[q.count++] = {x,y,roots};
            }
            check(q.count >= 1 && q.count <= 4);
        }
    }
}

bool pack(const Request* const* next, Mask rows, Mask labels) {
    if (!rows) return true;
    const auto& q = **next;
    Word twice = labels | (Word(labels) << n);
    for (int j=0; j<q.count; ++j) {
        auto [x,y,both] = q.options[j];
        Mask starts = rows & (twice >> x) & (twice >> y);
        for (; starts; starts &= starts-1) {
            int i = low(starts);
            Word shifted = Word(both) << i;
            Mask used = labelMask & (shifted | (shifted >> n));
            if (pack(next+1, rows ^ conflict[i], labels ^ used)) return true;
        }
    }
    return false;
}

void solveOne(const Side& a, const Side& b, int ix, int iy) {
    // Try low-multiplicity choices first. Leave pair zero for last.
    const Request* order[10]{};
    int count = 0;
    auto decode = [&](const Side& side, int id) {
        for (int l : side) {
            int d = radix(l);
            auto q = &query[l][id % d];
            id /= d;
            if (!l) {
                order[m-1] = q;
                continue;
            }
            int j = count++;
            while (j && order[j-1]->count > q->count) {
                order[j] = order[j-1];
                --j;
            }
            order[j] = q;
        }
        check(id == 0);
    };
    decode(a,ix);
    decode(b,iy);
    check(count == m-1 && order[m-1] && pack(order,labelMask,labelMask));
}

// Inverse of the direct request table. Given two root labels u,v on
// row i, return the possible digits for pair l, for both directions.
// For pair zero either label may be used by the singleton.
Word digits(int l, int i, int u, int v) {
    int s = position[i][u], t = position[i][v];
    if (s > t) std::swap(s,t);
    if (l == 0) return (Word(1) << std::min(s,n-1-s)) |
                       (Word(1) << std::min(t,n-1-t));
    auto direction = [&](int x, int y) -> Word {
        if (x > l || y < l) return 0;
        int a = std::min(x,l-x), b = std::min(y-l,n-1-y);
        return Word(1) << (a*((n-1-l)/2+1)+b);
    };
    return direction(s,t) | direction(n-1-t,n-1-s);
}

void compareLocal() {
    // Both ways of computing the digits must agree on every possible
    // row and every pair of root labels, including unused singleton labels.
    for (int i=0; i<m; ++i) for (int l=0; l<m; ++l) {
        Word expected[20][20]{};
        for (int d=0; d<radix(l); ++d) {
            const Request& q = query[l][d];
            for (int s : {i,i+m}) for (int j=0; j<q.count; ++j) {
                int x = (s+q.options[j].x)%n, y = (s+q.options[j].y)%n;
                for (int z=0; z<n; ++z)
                    if (z != x && (!l || z == y))
                        expected[std::min(x,z)][std::max(x,z)] |= Word(1) << d;
            }
        }
        for (int x=0; x<n; ++x) for (int y=x+1; y<n; ++y)
            check(expected[x][y] == digits(l,i,x,y));
    }
}

// A side is an ordered list of k length pairs. Given k rows and 2k
// root labels, find all side profiles realizable using exactly those
// rows and exactly those labels. Prefixes are the low-order digits.
struct SideDP {
    struct Removal { int row, x, y, smaller; };
    struct State { std::vector<Removal> removals; };
    Side side;
    int k;
    std::vector<int> lengths;
    std::vector<std::vector<State>> layer;
    std::vector<Bits> buffer;

    explicit SideDP(Side cuts) : side(cuts), k(int(side.size())),
        lengths(k+1,1), layer(k+1), buffer(k+1) {
        check(k >= 1 && k <= 5);
        // Local row and label numbers refer to the sorted input sets.
        std::vector<std::vector<int>> index(1u<<k,std::vector<int>(1u<<(2*k),-1));
        for (int d=0; d<=k; ++d) {
            if (d) lengths[d] = lengths[d-1]*radix(side[d-1]);
            for (Mask r=0; r<(1u<<k); ++r) if (card(r)==d)
                for (Mask v=0; v<(1u<<(2*k)); ++v) if (card(v)==2*d) {
                    index[r][v] = int(layer[d].size());
                    layer[d].emplace_back();
                    auto& moves = layer[d].back().removals;
                    moves.reserve(d*d*(2*d-1));
                    for (Mask row=r; row; row &= row-1)
                        for (Mask u=v; u; u &= u-1)
                            for (Mask w=u&(u-1); w; w &= w-1) {
                                int prev = index[r^(row&-row)][v^(u&-u)^(w&-w)];
                                check(prev >= 0);
                                moves.push_back({low(row),low(u),low(w),prev});
                            }
                }
            buffer[d].resize(layer[d].size()*((lengths[d]+63)/64));
        }
        buffer[0][0] = 1;
    }

    const Bits& support(Mask rows, Mask labels) {
        check(card(rows)==k && card(labels)==2*k);
        int row[5], label[10], count = 0;
        for (; rows; rows &= rows-1) row[count++] = low(rows);
        count = 0;
        for (; labels; labels &= labels-1) label[count++] = low(labels);
        Word opt[5][10][10];
        for (int d=1; d<=k; ++d) {
            for (int i=0; i<k; ++i)
                for (int x=0; x<2*k; ++x) for (int y=x+1; y<2*k; ++y)
                    opt[i][x][y] = digits(side[d-1],row[i],label[x],label[y]);
            int p = lengths[d-1], wp = (p+63)/64, ws = (lengths[d]+63)/64;
            std::fill(buffer[d].begin(),buffer[d].end(),Word(0));
            Word* dst = buffer[d].data();
            for (const auto& state : layer[d]) {
                for (auto [i,x,y,prev] : state.removals) {
                    const Word* src = buffer[d-1].data() + prev*wp;
                    for (Word z=opt[i][x][y]; z; z &= z-1) {
                        // Append digit low(z), translating the smaller
                        // bit set by low(z)*p bit positions.
                        int start = low(z)*p, off = start/64, shift = start%64;
                        for (int h=0; h<wp; ++h) dst[off+h] |= src[h] << shift;
                        if (shift)
                            for (int h=0; h<wp && off+h+1<ws; ++h)
                                dst[off+h+1] |= src[h] >> (64-shift);
                    }
                }
                dst += ws;
            }
            if (lengths[d]%64)
                for (std::size_t i=ws-1; i<buffer[d].size(); i+=ws)
                    check(!(buffer[d][i] >> (lengths[d]%64)));
        }
        return buffer[k];
    }
};

// The schedule finds rectangles quickly. Only actual supports prove
// a pair, so any schedule works if followed by exhaustive completion.
struct Schedule {
    Mask seed = 5271;
    Mask sample(int count, int total) {
        int t[20];
        std::iota(t,t+total,0);
        Mask result = 0;
        for (int i=0; i<count; ++i) {
            seed ^= seed << 13;
            seed ^= seed >> 17;
            seed ^= seed << 5;
            std::swap(t[i],t[i+seed%(total-i)]);
            result |= 1u << t[i];
        }
        return result;
    }
};

struct Signature {
    Word first = 0, second = 0;
    int id = 0;
};
struct Pool {
    std::vector<Signature> main;
    std::vector<Word> swapped;
    explicit Pool(int count) : main(count), swapped(count) {
        for (int i=0; i<count; ++i) main[i].id = i;
    }
    void append(const Bits& bits, int j, bool primary) {
        Word flag = Word(1) << (63-j%64);
        for (int t=0; t<int(bits.size()); ++t)
            for (Word z=bits[t]; z; z &= z-1) {
                int id = t*64+low(z);
                if (!primary) swapped[id] |= flag;
                else if (j<64) main[id].first |= flag;
                else main[id].second |= flag;
            }
    }
};

struct Trial {
    Word area;
    Mask rows, labels;
};

struct Rectangles {
    Side left, right;
    Pool X, Y;
    Schedule schedule;
    int base = 1;
    Word covered1 = 0, covered2 = 0, covered3 = 0, explicitCount = 0;

    Rectangles(Side a, Side b) : left(a),right(b),X(profiles(a)),Y(profiles(b)) {}

    void generate(Side a, Side b, int trials, bool primary) {
        SideDP A(a), B(b);
        std::vector<Trial> choices;
        int k = int(a.size());
        for (int i=0; i<trials; ++i) {
            Mask r = schedule.sample(k,m), s = schedule.sample(2*k,n);
            Word area = ones(A.support(r,s))*ones(B.support(rowMask^r,labelMask^s));
            choices.push_back({area,r,s});
        }
        std::sort(choices.begin(),choices.end(),[](Trial x, Trial y){
            if (x.area != y.area) return x.area > y.area;
            return x.rows == y.rows ? x.labels < y.labels : x.rows < y.rows;
        });
        for (int j=0; j<(primary?128:64); ++j) {
            auto [area,r,s] = choices[j];
            X.append(A.support(r,s),j,primary);
            Y.append(B.support(rowMask^r,labelMask^s),j,primary);
        }
    }

    void cross(const Signature* x, int nx, Signature* y, int ny) {
        if (!nx || !ny) return;
        Word diff = x[0].first ^ x[nx-1].first;
        if (nx<=8 || ny<=16 || !diff) {
            for (int i=0; i<nx; ++i) {
                auto [f,s,id] = x[i];
                int prefix = id%base, rest = id-prefix;
                for (int j=0; j<ny; ++j) {
                    if (f & y[j].first) { ++covered1; continue; }
                    if (s & y[j].second) { ++covered2; continue; }
                    int other = y[j].id;
                    int tail = other%base;
                    if (X.swapped[rest+tail] & Y.swapped[other-tail+prefix]) {
                        ++covered3;
                        continue;
                    }
                    solveOne(left,right,id,other);
                    ++explicitCount;
                }
            }
            return;
        }
        // The left array is sorted. At its highest varying bit it
        // splits into a zero block and a one block. On the right we
        // partition in place, without omitting or duplicating elements.
        Word bit = Word(1) << (63-__builtin_clzll(diff));
        auto zero = [bit](const Signature& z){ return !(z.first & bit); };
        int p = int(std::partition_point(x,x+nx,zero)-x);
        int q = int(std::partition(y,y+ny,zero)-y);
        covered1 += Word(nx-p)*(ny-q);
        cross(x+p,nx-p,y,q);
        cross(x,p,y,ny);
    }

    void prove(int swaps, Word total) {
        int trials = m==10 ? 1536 : 512;
        generate(left,right,trials,true);
        Side a=left, b=right;
        for (int j=0; j<swaps; ++j) {
            check(radix(a[j]) == radix(b[j]));
            base *= radix(a[j]);
            std::swap(a[j],b[j]);
        }
        generate(a,b,trials/2,false);
        std::sort(X.main.begin(),X.main.end(),[](const Signature& x,const Signature& y){
            return x.first < y.first;
        });
        cross(X.main.data(),int(X.main.size()),Y.main.data(),int(Y.main.size()));
        check(covered1+covered2+covered3+explicitCount == total);
        std::cout << " rectangles " << covered1 << " + " << covered2 << " + "
                  << covered3 << " direct " << explicitCount;
    }
};

void prove(int order) {
    init(order);
    compareLocal();
    Word total = 1;
    for (int i=1; i<=m; ++i) total *= i*i;
    std::cout << "n " << n << " profiles " << total << std::flush;
    if (m <= 6) {
        Side all(m);
        std::iota(all.begin(),all.end(),0);
        check(Word(profiles(all)) == total);
        for (int i=0; i<int(total); ++i) solveOne(all,{},i,0);
        std::cout << " direct " << total;
    } else {
        Side a,b;
        if (m==7) { a={3,5,6}; b={2,0,1,4}; }
        if (m==8) { a={1,3,4,6}; b={0,2,5,7}; }
        if (m==9) { a={2,6,7,8}; b={3,0,1,4,5}; }
        if (m==10) { a={1,2,5,6,9}; b={0,3,4,7,8}; }
        Side all=a;
        all.insert(all.end(),b.begin(),b.end());
        std::sort(all.begin(),all.end());
        check(int(all.size())==m && Word(profiles(a))*profiles(b)==total);
        for (int j=0; j<m; ++j) check(all[j]==j);
        Rectangles(a,b).prove(m%2 ? 1 : 2,total);
    }
    std::cout << " passed\n";
}
} // namespace

int main(int argc, char** argv) {
    try {
        if (argc==1) for (int n=2; n<=20; n+=2) prove(n);
        else if (argc==2) prove(std::stoi(argv[1]));
        else throw std::invalid_argument("usage: even [even order from 2 to 20]");
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
