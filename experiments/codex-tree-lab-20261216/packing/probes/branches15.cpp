// Direct rank check for the 12 trees produced by cases15.py.
// Each case has 14 parent indices followed by its expected number of orders.
// C++17, with GCC or Clang for popcount and trailing zeros.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using Mask = uint64_t;
constexpr Mask all = (Mask{1} << 48) - 1;
constexpr int full = (1 << 15) - 1;
Mask avoids[7][7];
long long orders = 0;

void require(bool ok, const char *why) {
    if (!ok) throw runtime_error(why);
}

string join(vector<string> parts) {
    sort(parts.begin(), parts.end());
    string result = "(";
    for (auto &s : parts) result += s;
    return result + ")";
}

// Local ranks 0..6 within one branch, 6 nearest the common root.
map<string, int> shapes;
int parent_rank[6];

void build_local(int i) {
    if (i < 6) {
        for (int j=i+1; j<=6; ++j) {
            parent_rank[i] = j;
            build_local(i+1);
        }
        return;
    }
    vector<string> children[7];
    for (int x=0; x<6; ++x)
        children[parent_rank[x]].push_back(join(children[x]));
    auto it = shapes.emplace(join(children[6]), int(shapes.size())).first;
    require(it->second < 48, "too many rooted trees");
    for (int a=0; a<6; ++a)
        for (int b=a+1; b<7; ++b)
            if (parent_rank[a]!=b) avoids[a][b] |= Mask{1} << it->second;
}

// Choose a set of seven inducing one edge. Deleting a single vertex
// from the other eight must leave an independent set.
struct Option { int set, u, v; };
int adj[15], higher[15], twins[15][16];
vector<Option> options;

void prepare() {
    options.clear();
    for (int s=0; s<=full; ++s) if (__builtin_popcount(s)==7) {
        int common=full^s, edges=0;
        Option o{s,0,0};
        for (int v=0; v<15; ++v)
            for (int row=adj[v]&((1<<v)-1); row; row &= row-1) {
                int u=__builtin_ctz(row);
                int pair=(1<<u)|(1<<v);
                if ((pair&s)==0) common &= pair;
                if ((pair&s)==pair) {
                    o.u=u;
                    o.v=v;
                    ++edges;
                }
            }
        if (common && edges==1) options.push_back(o);
    }
}

void solve() {
    ++orders;
    Mask done=0;
    for (const auto &o:options) {
        int a=6-__builtin_popcount(higher[o.u] & o.set);
        int b=6-__builtin_popcount(higher[o.v] & o.set);
        done |= avoids[min(a,b)][max(a,b)];
        if (done==all) return;
    }
    throw runtime_error("uncovered branch");
}

string signature(int x, int parent) {
    vector<string> parts;
    for (int row=adj[x]; row; row &= row-1) {
        int y=__builtin_ctz(row);
        if (y!=parent) parts.push_back(signature(y,x));
    }
    return join(parts);
}

// Assign higher ranks first. The placed vertices are connected, so each
// exposed subtree below them has exactly one point of attachment.
void visit(int placed, int fringe) {
    if (placed==full) {
        solve();
        return;
    }
    for (int todo=fringe; todo; todo &= todo-1) {
        int u=__builtin_ctz(todo);
        int attachment=adj[u]&placed;
        if (placed && !attachment) throw runtime_error("lost parent");
        int parent=placed ? __builtin_ctz(attachment) : 15;
        if (fringe & twins[u][parent]) continue;
        higher[u]=placed;
        visit(placed | (1<<u),
              ((placed ? fringe : 0) & ~(1<<u)) | (adj[u]&~placed));
    }
}

void run_one() {
    fill_n(adj, 15, 0);
    for (int i=1; i<15; ++i) {
        int p;
        require(bool(cin>>p) && 0<=p && p<i, "input");
        adj[p] |= 1<<i;
        adj[i] |= 1<<p;
    }
    long long expected;
    require(bool(cin>>expected) && expected>0, "missing count");
    // Equivalent children with the same assigned parent can be interchanged.
    // At the top choose each rooted isomorphism type just once.
    for (int p=0; p<=15; ++p) {
        map<string,int> earlier;
        for (int u=0; u<15; ++u) if (p==15 || ((adj[p]>>u)&1)) {
            auto &m=earlier[signature(u,p)];
            twins[u][p]=m;
            m |= 1<<u;
        }
    }
    prepare();
    long long old=orders;
    visit(0,full);
    require(orders-old==expected, "order count");
    cout<<expected<<" orders"<<endl;
}

int main() {
    build_local(0);
    require(shapes.size()==48, "rooted shapes");
    for (int i=0; i<12; ++i) run_one();
    cin>>ws;
    require(cin.eof(), "trailing data");
    require(orders==17720962, "total orders");
    cout<<"orders "<<orders<<endl;
}
