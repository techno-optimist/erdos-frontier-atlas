// Verify the first two families of products on H19. Build as C++17.
// Only the exact lower hosts H17 and H15 are used here.
#define PARITY_LIBRARY
#include "../../certificates/erdos-743-parity/replay.cpp"
#include <functional>
#include <utility>

namespace nineteen {
using List = vector<int>;
using Count = uint64_t;

Graph remove_image(const Graph& host, const Graph& inner, const Arr& p) {
    Graph diff = host;
    Mask taken = 0;
    for (int i=0; i<inner.n; ++i) {
        int a = p[i];
        if (a<0 || a>=host.n || (taken&bit(a))) throw runtime_error("bad image");
        taken |= bit(a);
        for (Mask b=inner.a[i]&below(i); b;) {
            int c = p[take(b)];
            if (!(diff.a[a]&bit(c))) throw runtime_error("missing edge");
            diff.erase(a,c);
        }
    }
    return diff;
}

// The search may miss a placement. Verify a positive by doing the
// subtraction afresh for each distinct tree before using it.
List placements(const Graph& host, const Graph& inner, int k, const Catalogue& db) {
    need(host.edges()-inner.edges()==k-1, "edge count");
    List hits;
    vector<unsigned char> seen(db.tree[k].size());
    auto add = [&](int id, const Arr& p) {
        if (seen.at(id)) return;
        Graph t = remove_image(host,inner,p);
        if (shape(t,k)!=shape(db.tree[k].at(id),k))
            throw runtime_error("tree mismatch");
        hits.push_back(id);
        seen[id]=1;
    };
    Embeddings<decltype(add)>(host,inner,k,db,add).run();
    sort(hits.begin(),hits.end());
    return hits;
}

struct Product {
    List rows, cols;
};

vector<Product> generate(const Catalogue& db, int k) {
    Graph start=half(17), top=half(19), bottom=half(15);
    if (k==17) {
        start.add(0,17);
        start.add(0,18);
    }
    need(k==19 || k==17,"order");
    set<array<Mask,limit>> seen;
    vector<Product> output;
    auto offer = [&](Graph raw) {
        Arr order;
        Graph g=raw.sorted(order);
        if (g.n<36-k || (k==19 && g.n>18) || !seen.insert(g.a).second) return;
        List a=placements(top,g,k,db);
        if (a.empty()) return;
        List b;
        if (k==19 && g.a==half(17).a) {
            // The previous certificate establishes the entire odd language.
            b.resize(db.tree[17].size());
            iota(b.begin(),b.end(),0);
        } else {
            b=placements(g,bottom,36-k,db);
        }
        if (b.empty()) return;
        if (k==17) swap(a,b);
        output.push_back({std::move(a),std::move(b)});
    };
    offer(start);
    for (int i=0;i<19;++i) for (int j=0;j<i;++j) if (start.a[i]&bit(j))
        for (int a=0;a<19;++a) for (int b=0;b<a;++b) if (!(start.a[a]&bit(b))) {
            Graph g=start;
            g.erase(i,j);
            g.add(a,b);
            offer(g);
        }
    return output;
}

// Tile the rows. The conceptual 15-billion-entry matrix never needs to
// live in memory as a whole. OR accounts for all product intersections.
struct Totals {
    Count pairs=0;
    int rows=0,cols=0;
};

Totals count_pairs(int nr,int nc,const List& initial,const vector<Product>& products) {
    int w=(nc+63)/64;
    vector<Count> preset(w),mask(w);
    for (int j:initial) preset.at(j/64)|=Count(1)<<(j%64);
    vector<Count> common(w,~Count(0));
    Totals out;
    for (int lo=0;lo<nr;lo+=8192) {
        int stop=min(nr,lo+8192);
        vector<Count> tile((stop-lo)*w);
        for (int i=lo;i<stop;++i) copy(preset.begin(),preset.end(),tile.begin()+(i-lo)*w);
        for (const auto& p:products) {
            auto it=lower_bound(p.rows.begin(),p.rows.end(),lo);
            if (it==p.rows.end() || *it>=stop) continue;
            fill(mask.begin(),mask.end(),0);
            for (int j:p.cols) mask.at(j/64)|=Count(1)<<(j%64);
            while (it!=p.rows.end() && *it<stop) {
                auto row=tile.data()+(*it++-lo)*w;
                for (int j=0;j<w;++j) row[j]|=mask[j];
            }
        }
        for (int i=lo;i<stop;++i) {
            int n=0;
            for (int j=0;j<w;++j) {
                Count x=tile[(i-lo)*w+j];
                n+=__builtin_popcountll(x);
                common[j]&=x;
            }
            out.pairs+=n;
            out.rows+=n==nc;
        }
    }
    for (Count q:common) out.cols+=__builtin_popcountll(q);
    return out;
}

void controls() {
    Arr p{};
    iota(p.begin(),p.end(),0);
    Graph h=half(5), b=half(3);
    need(remove_image(h,b,p).edges()==4,"positive control");
    auto reject=[&]() {
        try { remove_image(h,b,p); }
        catch (const runtime_error&) { return; }
        throw runtime_error("bad injection accepted");
    };
    p[1]=0;
    reject();
    p[1]=1;
    p[0]=4;
    reject();
    vector<Product> tiny{{{0,8192},{1,62,64}},{{0,1},{1,63,64}}};
    auto z=count_pairs(8193,65,{0},tiny);
    need(z.pairs==8193+10 && z.rows==0 && z.cols==1,"overlap across tiles");
}

void run() {
    Catalogue db(19);
    int nr=int(db.tree[19].size()), nc=int(db.tree[17].size());
    need(nr==317955 && nc==48629,"catalogue");
    List initial;
    for (int i=0;i<nc;++i) {
        const auto& t=db.tree[17][i];
        for (int v=0;v<17;++v) if (t.degree(v)>=13) {
            initial.push_back(i);
            break;
        }
    }
    need(initial.size()==12,"order-17 starting shapes");
    auto x=generate(db,19);
    need(!x.empty() && x.front().cols.size()==size_t(nc),"missing first product");
    cout<<"strict rows "<<x.front().rows.size()<<", forward products "<<x.size()<<endl;
    auto y=generate(db,17);
    cout<<"reverse products "<<y.size()<<endl;
    x.insert(x.end(),make_move_iterator(y.begin()),make_move_iterator(y.end()));
    auto z=count_pairs(nr,nc,initial,x);
    cout<<"covered "<<z.pairs<<" of "<<Count(nr)*nc<<", remaining "<<Count(nr)*nc-z.pairs
        <<", full rows "<<z.rows<<", full columns "<<z.cols<<endl;
    need(z.pairs==5440888458ULL && z.rows==38329 && z.cols==12,"coverage changed");
}
}

int main(int argc, char** argv) {
    try {
        nineteen::controls();
        if (argc==1) nineteen::run();
        else need(argc==2 && string(argv[1])=="--controls","usage: first [--controls]");
        cout<<"PASS"<<endl;
    } catch (const exception& e) {
        cerr<<"Rejected: "<<e.what()<<endl;
        return 1;
    }
}
