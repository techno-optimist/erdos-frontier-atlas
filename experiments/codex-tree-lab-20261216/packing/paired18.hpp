// Positive witnesses for H18, independent of how the placements were found.
// Requires the appropriate H16 and order-fourteen checks before use.
#pragma once
#include "trees.hpp"
#include "events18.hpp"

namespace paired {
using IDs=vector<int>;
using Words=vector<uint64_t>;

Graph subtract(const Graph& host, const Graph& piece, const Arr& image) {
    Graph h=host;
    Mask used=0;
    for (int i=0;i<piece.n;++i) {
        int v=image[i];
        need(0<=v && v<h.n && !(used&bit(v)), "bad injection");
        used|=bit(v);
        for (Mask b=piece.a[i]&below(i);b;) {
            int u=image[take(b)];
            need(h.a[v]&bit(u), "absent edge");
            h.erase(v,u);
        }
    }
    return h;
}

// The matrix has one bit for each PAIR. It starts with T18 on the rows.
// The transposition is for speed only. Label counts fit in int, the
// number of pairs needs wider arithmetic.
class Matrix {
    int order, height, width, words;
    Words data;
    IDs remaining;
    uint64_t open;
public:
    Matrix(int h, int w):order(18),height(h),width(w),words((w+63)/64),
        data(h*words),remaining(h,w),open(uint64_t(h)*w) {}

    uint64_t missing() const { return open; }
    bool active(int r) const { return remaining.at(r)>0; }

    void orient(int k) {
        if (order==k) return;
        need(k==34-order,"wrong orientation");
        int stride=(height+63)/64;
        Words transposed(width*stride);
        IDs count(width,height);
        for (int i=0;i<height;++i) for (int j=0;j<words;++j) {
            for (uint64_t w=data[i*words+j];w;w&=w-1) {
                int y=64*j+__builtin_ctzll(w);
                transposed.at(y*stride+i/64)|=uint64_t(1)<<(i%64);
                --count[y];
            }
        }
        data.swap(transposed);
        remaining.swap(count);
        swap(width,height);
        words=stride;
        order=k;
        need(accumulate(remaining.begin(),remaining.end(),uint64_t(0))==open,
             "transposition count");
    }

    void requests(const IDs& rows, Words& out) const {
        out.assign(words,0);
        for (int i:rows) for (int j=0;j<words;++j)
            out[j]|=~data[i*words+j];
        if (width%64) out.back()&=(uint64_t(1)<<(width%64))-1;
    }

    void cover(const IDs& rows, const Words& cols) {
        need(int(cols.size())==words,"wrong width");
        for (int i:rows) {
            int add=0;
            for (int j=0;j<words;++j) {
                auto& w=data[i*words+j];
                add+=__builtin_popcountll(cols[j]&~w);
                w|=cols[j];
            }
            need(remaining.at(i)>=add,"duplicate coverage");
            remaining[i]-=add;
            open-=add;
        }
    }

    // Report missing cells in the original orientation, without assuming
    // any row or column was handled by a separate theorem.
    template<class F> void gaps(F visit) const {
        uint64_t n=0;
        for (int i=0;i<height;++i) if (remaining[i]) {
            for (int j=0;j<words;++j) for (uint64_t w=~data[i*words+j];w;w&=w-1) {
                int y=64*j+__builtin_ctzll(w);
                if (y>=width) continue;
                visit(order==18?i:y,order==18?y:i);
                ++n;
            }
        }
        need(n==open,"gap count");
    }
};

// A rectangle has a single middle graph. Each first image places that
// graph in the root. Each second image places a certified child in the
// same middle graph. Combining injections covers the Cartesian product.
class Reviewer {
    const Catalogue& db;
    const vector<Graph>& lower;
    const Graph root=half(18);
    Events proof;
    Matrix grid;
    Graph middle;
    int k=0;
    IDs rows;
    Words pending,columns;
    bool after=false;
    uint64_t nr=0,first=0,second=0;

    int identify(const Graph& h, int size) const {
        // Edge counts are fixed by the checked host and child sizes.
        Code c=shape(h,size);
        if (!c) throw runtime_error("remainder is not a tree");
        return db.id[size].at(c);
    }
public:
    Reviewer(const Catalogue& trees, const vector<Graph>& bank, Events trace={}):
        db(trees),lower(bank),proof(trace),grid(trees.tree[18].size(),trees.tree[16].size()) {
        need(db.tree[18].size()==123867 && db.tree[16].size()==19320,
             "incomplete tree inventory");
        for (const auto& g:lower) need(g.edges()==49,"wrong child size");
    }

    void start(const Graph& g, int size) {
        need(!k && (size==16 || size==18), "bad first order");
        need(g.n>=34-size && g.n<=18 && g.edges()==82-size,
             "bad middle graph");
        proof.marker(size==18?'X':'Y');
        proof.graph(g);
        middle=g;
        k=size;
        after=false;
        grid.orient(k);
        rows.clear();
    }

    void place_first(const Arr& image) {
        need(k && !after,"first move out of order");
        int i=identify(subtract(root,middle,image),k);
        if (grid.active(i)) rows.push_back(i);
        proof.image('I',middle,image);
        ++first;
    }

    bool prepare() {
        need(k && !after,"second phase out of order");
        after=true;
        grid.requests(rows,pending);
        columns.assign(pending.size(),0);
        return !rows.empty();
    }

    bool needed(int i) const {
        return (pending.at(i/64) & ~columns[i/64])>>(i%64)&1;
    }

    void place_second(int id, const Arr& image) {
        need(k && after,"second move out of order");
        int i=identify(subtract(middle,lower.at(id),image),34-k);
        columns.at(i/64)|=uint64_t(1)<<(i%64);
        proof.image('J',lower.at(id),image,id);
        ++second;
    }

    void shortcut() {
        need(k==18 && after && middle.n==16 && middle.a==half(16).a,
             "unverified shortcut");
        proof.marker('H');
        columns=pending;
    }

    void finish() {
        need(k && after,"missing phase");
        proof.marker('E');
        grid.cover(rows,columns);
        ++nr;
        k=0;
    }

    const Matrix& result() const {
        need(!k,"open rectangle");
        return grid;
    }

    void report(ostream& out) const {
        out<<"rectangles "<<nr<<", first "<<first<<", second "<<second
           <<", missing "<<result().missing()<<"\n";
    }
};
}
