// Find copies of many 56-edge graphs in a common middle graph. The
// first seven vertices form a clique of degrees 14,13,...,8. Every
// other vertex is specified by its set of neighbors in that clique.
#pragma once
#include "grid.hpp"

namespace products {
struct Witness {
    int id;           // local tree number, never transmitted to the second reader
    int destination;
    array<unsigned char,19> image{};
    Witness(int i,int z,const Arr& p,int n):id(i),destination(z) {
        for (int j=0;j<n;++j) image[j]=p[j];
    }
};
using List=vector<Witness>;

struct Bank {
    struct Edge { int next; Mask mask; };
    struct Node { vector<Edge> extensions; int id=-1; };
    vector<Node> trie{1};
    vector<Graph> pieces;
    vector<Arr> position;
    explicit Bank(const string& file) {
        ifstream in(file);
        string line;
        while (getline(in,line)) {
            Graph g;
            istringstream row(line);
            string token;
            while (row>>token) {
                need(g.n<19,"oversize destination");
                g.a[g.n++]=number(token);
            }
            need(g.n>=15 && g.edges()==56 && g.live()==below(g.n),"invalid destination");
            for (int i=0;i<7;++i)
                need((g.a[i]&127)==(127^bit(i)) && g.degree(i)==14-i,"wrong clique");
            Arr p{};
            iota(p.begin(),p.end(),0);
            stable_sort(p.begin()+7,p.begin()+g.n,[&](int i,int j) {
                if (g.degree(i)!=g.degree(j)) return g.degree(i)>g.degree(j);
                return g.a[i]>g.a[j];
            });
            int at=0;
            for (int j=7;j<g.n;++j) {
                Mask u=g.a[p[j]];
                need(u && u<128,"independent side");
                int next=-1;
                for (auto e:trie[at].extensions) if (e.mask==u) next=e.next;
                if (next<0) {
                    next=int(trie.size());
                    trie[at].extensions.push_back({next,u});
                    trie.emplace_back();
                }
                at=next;
            }
            need(trie[at].id<0 && pieces.size()<65536,"repeated or excessive bank");
            trie[at].id=int(pieces.size());
            pieces.push_back(g);
            position.push_back(p);
        }
        need(in.eof() && !in.bad() && !pieces.empty(),"bank read failure");
    }
};

class Inside {
    const Catalogue& db;
    const Bank& bank;
    const Graph& host;
    int k;
    Words wanted;
    List& out;
    Graph h;
    Arr p{};
    Mask available[7]{}, earlier[19]{}, slots[128]{}, images[128]{};

    void offer(int id) {
        Code c=shape(h,k);
        if (!c) return;
        int i=db.id[k].at(c);
        if (!has(wanted,i)) return;
        wanted[i/64]^=Word(1)<<(i%64);
        Arr actual{};
        int n=bank.pieces[id].n;
        for (int j=0;j<n;++j) actual[bank.position[id][j]]=p[j];
        out.emplace_back(i,id,actual,n);
    }
    void place(int depth,int at,Mask free,int slack,Mask prev,int lower) {
        const auto& node=bank.trie[at];
        if (node.id>=0) offer(node.id);
        for (auto e:node.extensions) {
            Mask mask=e.mask;
            Mask choices=slots[mask]&free;
            if (mask==prev) choices&=~below(lower);
            while (choices) {
                int v=take(choices);
                if (earlier[v]&free) continue;
                int cost=host.degree(v)==pop(mask);
                if (cost>slack) continue;
                Mask change=images[mask];
                p[depth]=v;
                h.a[v]^=change;
                for (Mask m=change;m;) h.a[take(m)]^=bit(v);
                place(depth+1,e.next,free^bit(v),slack-cost,mask,v+1);
                for (Mask m=change;m;) h.a[take(m)]^=bit(v);
                h.a[v]^=change;
            }
        }
    }
    void clique(int j,Mask free,Mask common,int slack) {
        if (j==7) {
            h=host;
            slots[0]=free;
            for (int i=0;i<7;++i) {
                int v=p[i];
                h.a[v]&=free;
                for (Mask t=0;t<bit(i);++t) {
                    slots[t+bit(i)]=slots[t]&host.a[v];
                    images[t+bit(i)]=images[t]|bit(v);
                }
            }
            place(7,0,free,slack,0,0);
            return;
        }
        for (Mask m=common&available[j];m;) {
            int v=take(m);
            if (earlier[v]&free) continue;
            int cost=host.degree(v)==14-j;
            if (cost>slack) continue;
            p[j]=v;
            clique(j+1,free^bit(v),common&host.a[v],slack-cost);
        }
    }
public:
    Inside(const Catalogue& cat,const Bank& b,const Graph& g,int order,Words want,List& dst):
        db(cat),bank(b),host(g),k(order),wanted(std::move(want)),out(dst) {}
    void run() {
        for (int i=0;i<host.n;++i) {
            for (int j=0;j<i;++j)
                if (!((host.a[i]^host.a[j])&~(bit(i)|bit(j)))) earlier[i]|=bit(j);
            for (int j=0;j<7;++j) if (host.degree(i)>=14-j) available[j]|=bit(i);
        }
        if (host.n>=k) clique(0,below(host.n),below(host.n),host.n-k);
    }
};
}
