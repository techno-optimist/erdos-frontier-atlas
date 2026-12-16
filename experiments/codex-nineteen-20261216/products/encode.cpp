// Convert optional search output to a portable 19-character seed.
// No search file or encoder is needed to check the published proof.
#define PARITY_LIBRARY
#include <cstdio>
#include "../../../certificates/erdos-743-parity/replay.cpp"

namespace {
string describe(const Graph& t) {
    string s(19,'-');
    Mask seen=bit(first(t.live())), pending=seen;
    s[first(seen)]=labels[first(seen)];
    while (pending) {
        int i=take(pending);
        for (Mask m=t.a[i]&~seen; m;) {
            int j=take(m);
            s[j]=labels[i];
            pending|=bit(j);
            seen|=bit(j);
        }
    }
    need(seen==t.live(),"disconnected");
    return s;
}

// Match the middle graph once. The omitted edges form the seed tree.
struct Found { string word; };
string encode(const Graph& g, int k, const Catalogue& db) {
    Graph root=half(19);
    need((k==19 || k==17) && g.edges()==91-k,"bad trial");
    auto accept=[&](int, const Arr& p) {
        Graph t=root;
        for (int i=0;i<g.n;++i)
            for (Mask m=g.a[i]&below(i);m;) t.erase(p[i],p[take(m)]);
        need(t.edges()==k-1 && shape(t,k),"bad remainder");
        throw Found{describe(t)};
    };
    try { Embeddings(root,g,k,db,accept).run(); }
    catch (const Found& f) { return f.word; }
    throw runtime_error("no first placement");
}
}

int main() try {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    Catalogue db(19);
    // Trial format: order byte, then bits (i,j) for i=1..18, j=0..i-1.
    // Pack the first bit into the least significant position of the byte.
    for (int k;(k=cin.get())!=EOF;) {
        char a[22];
        need(bool(cin.read(a,22)) && !(a[21]&248),"truncated or overlong trial");
        Graph g;
        int pos=0;
        for (int i=1;i<19;++i) for (int j=0;j<i;++j,++pos)
            if (a[pos/8]&bit(pos%8)) g.add(i,j);
        Arr p;
        cout<<encode(g.sorted(p),k,db)<<'\n';
    }
    need(cin.eof() && !cin.bad() && bool(cout.flush()),"I/O failure");
} catch (const exception& e) {
    cerr<<e.what()<<'\n';
    return 1;
}
