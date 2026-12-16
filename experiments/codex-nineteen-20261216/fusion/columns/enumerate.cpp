// Direct enumeration of H_(n-2) images in H_n, followed by all ways
// to leave two edges unused. No interval test prunes a placement.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>
using namespace std;

namespace {
constexpr int cap=24;
using Mask=unsigned;
using Shape=pair<int,vector<int>>;
int size_of(Mask x) { return __builtin_popcount(x); }
Mask bit(int i) { return Mask(1)<<i; }
int take(Mask& x) {
    int i=__builtin_ctz(x);
    x&=x-1;
    return i;
}

struct Test {
    int n;
    Mask host[cap]{},g[cap]{};
    int image[cap]{};
    struct Edge {int u,v;};
    Edge edges[cap]{};
    uint64_t copies=0;
    set<Shape> seen,expected;
    explicit Test(int order):n(order) {
        if (n<9 || n>cap) throw runtime_error("order");
        for (int i=0;i<n;++i) host[i]=(bit(n-i)-1)&~bit(i);
    }
    void toggle(Edge e) {
        g[e.u]^=bit(e.v);
        g[e.v]^=bit(e.u);
    }

    // All active labels outside the core have degree one. Check that
    // the core is a star and count all leaves, excluding detached edges.
    void inspect(Mask core) {
        Mask choices=core;
        while (choices) {
            int u=take(choices);
            Mask hubs=core^bit(u);
            if ((g[u]&hubs)!=hubs) continue;
            int d=size_of(g[u]),total=d;
            vector<int> loads;
            for (Mask a=hubs;a;) {
                int v=take(a);
                if (g[v]&hubs) return;
                loads.push_back(size_of(g[v])-1);
                total+=loads.back();
            }
            if (total==n-3) {
                sort(loads.begin(),loads.end());
                seen.emplace(d,loads);
            }
            return;
        }
    }
    // Update the two vertex sets after removing just one edge.
    void cut(Edge e,Mask& live,Mask& core) {
        toggle(e);
        for (int v:{e.u,e.v}) {
            if (!g[v]) live&=~bit(v);
            if (!(g[v]&(g[v]-1))) core&=~bit(v);
        }
    }
    void check_copy() {
        ++copies;
        copy(host,host+n,g);
        for (int i=0;i<n-2;++i)
            for (int j=0;j<i && i+j<n-2;++j) toggle({image[i],image[j]});
        int m=0;
        Mask alive=0,inner=0;
        for (int v=0;v<n;++v) {
            if (g[v]) alive|=bit(v);
            if (size_of(g[v])>=2) inner|=bit(v);
            for (Mask a=g[v]&(bit(v)-1);a;) {
                if (m>=n-1) throw runtime_error("not a subgraph");
                edges[m++]={v,take(a)};
            }
        }
        if (m!=n-1) throw runtime_error("edge count");
        for (int i=0;i<m-1;++i) {
            Mask live=alive,core=inner;
            cut(edges[i],live,core);
            if (size_of(live)>=n-2 && size_of(core)>=3) {
                for (int j=i+1;j<m;++j) {
                    Mask a=live,b=core;
                    cut(edges[j],a,b);
                    if (size_of(a)==n-2 && size_of(b)>=3) inspect(b);
                    toggle(edges[j]);
                }
            }
            toggle(edges[i]);
        }
    }
    // Descending degree in the smaller graph. The neighbours already
    // placed form an initial segment. The middle two vertices are twins.
    void place(int i,Mask free) {
        if (i==n-2) {
            check_copy();
            return;
        }
        Mask choices=free;
        for (int j=0;j<i && i+j<n-2;++j) {
            // All slots from i up to n-3-j must neighbour image[j].
            if (size_of(free & host[image[j]])<n-2-i-j) return;
            choices&=host[image[j]];
        }
        int degree=(n-2)-i-(2*i<n-2);
        while (choices) {
            int v=take(choices);
            if (size_of(host[v])<degree) continue;
            if (i==(n-1)/2 && v<image[i-1]) continue;
            image[i]=v;
            place(i+1,free^bit(v));
        }
    }
    void predict(int d,vector<int>& loads,int left) {
        if (!left) {
            if (loads.size()>=2) {
                bool short_sum=n-3-d-loads.back()<=d+1;
                bool exception=loads.size()==2 && (d<=3 || loads.back()-loads.front()<=2);
                if (short_sum || exception) expected.emplace(d,loads);
            }
            return;
        }
        if (int(loads.size())==d) return;
        for (int j=loads.empty()?1:loads.back();j<=left;++j) {
            loads.push_back(j);
            predict(d,loads,left-j);
            loads.pop_back();
        }
    }
    void run() {
        place(0,bit(n)-1);
        vector<int> loads;
        for (int d=2;d<=n-5;++d) predict(d,loads,n-3-d);
        int exceptions=0;
        set<Shape> three;
        for (const auto& [d,b]:seen) {
            if (b.size()>=3) three.emplace(d,b);
            else if (b.front()>d+1) {
                cout<<"two "<<n<<" "<<d<<" "<<b[0]<<" "<<b[1]<<"\n";
                ++exceptions;
            }
        }
        if (seen!=expected) throw runtime_error("attainable shapes disagree");
        cout<<"PASS n "<<n<<" images "<<copies<<" with three or more hubs "
            <<three.size()<<" with two hubs "<<seen.size()-three.size()<<" two-hub exceptions "<<exceptions<<endl;
    }
};
}
int main(int argc,char** argv) try {
    if (argc>2) throw runtime_error("usage: enumerate [maximum order]");
    int end=argc==2?stoi(argv[1]):19;
    if (end<9 || end>cap) throw runtime_error("order");
    for (int n=9;n<=end;++n) Test(n).run();
} catch (const exception& e) {
    cerr<<"REJECT "<<e.what()<<'\n';
    return 1;
}
