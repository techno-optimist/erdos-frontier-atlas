#pragma once
#include "partial.hpp"

namespace move1 {
vector<Graph> small(const string& c,const string& p) {
    vector<Graph> v;
    for(auto path:{c+"/extra16.txt",p+"/destinations.txt"}){
        string line;
        ifstream src(path);
        while(getline(src,line))if(line.substr(0,5)=="12 U ")v.push_back(read_route(line.substr(5),12).graph);
        need(src.eof(),"U12");
    }
    need(v.size()==7911,"count U12");return v;
}
template<int q>
struct Signature {
    array<int,q> deg{};
    array<Mask,q> adj{};
    Signature()=default;
    Signature(const Graph& g){
        for(int i=0;i<q;i++)deg[i]=g.degree(i),adj[i]=g.a[i]&below(q);
    }
    bool operator<(const Signature& other)const{
        return pair{deg,adj}<pair{other.deg,other.adj};
    }
    bool ok(const Graph&g)const{
        for(int i=q;i<g.n;i++)if(g.a[i]>=bit(q))return false;
        return true;
    }
    unsigned rank()const{
        unsigned x=0;for(int i=0;i<q;i++)for(int j=0;j<i;j++)x=2*x+!(adj[i]&bit(j));
        return x;
    }
};
template<int q>
struct Shelf {
    using Key=Signature<q>;
    struct Edge {Mask mask;int next;};
    struct Node {vector<Edge> edges;int id=-1;Arr order{};};
    vector<Node> nodes;
    map<Key,int> top;
    vector<pair<Key,int>> starts;
    const vector<Graph>& children;
    Shelf(const vector<Graph>& c):children(c){
        for(int i=0;i<int(c.size());i++)add(c[i],i);
        for(auto t:top)starts.push_back(t);
        reverse(starts.begin(),starts.end());
    }
    void add(const Graph&g,int id){
        Key sig(g);need(sig.ok(g),"invalid cover");
        int cur=0;
        if(auto p=top.find(sig);p!=top.end())cur=p->second;
        else {cur=nodes.size();top.emplace(sig,cur);nodes.emplace_back();}
        Arr z{};iota(z.begin(),z.end(),0);
        sort(z.begin()+q,z.begin()+g.n,[&](int i,int j){return pair{g.degree(i),g.a[i]}>pair{g.degree(j),g.a[j]};});
        for(int i=q;i<g.n;i++){
            Mask u=g.a[z[i]];int v=-1;
            for(auto e:nodes[cur].edges)if(e.mask==u)v=e.next;
            if(v<0){
                v=nodes.size();nodes[cur].edges.push_back({u,v});nodes.emplace_back();
            }
            cur=v;
        }
        nodes[cur].id=id;nodes[cur].order=z;
    }
};
struct Stand {
    const Graph& host;
    const Catalogue& db;
    const Shelf<6>& menu;
    bool check;
    Graph h;
    Arr image{};
    Mask earlier[20]{},allowed[6]{},targets[64]{},neighbors[64]{};
    Signature<6> sig;
    Bits have;
    Vec ids;
    long long offers=0;
    void offer(const Shelf<6>::Node& node,int depth){
        ++offers;
        auto key=shape(h,14);
        if(!key)return;
        int t=db.id[14].at(key);
        if(have[t])return;
        if(check){
            Arr actual{};
            for(int j=0;j<depth;j++)actual[node.order[j]]=image[j];
            need(db.id[14].at(shape(paired::subtract(host,menu.children[node.id],actual),14))==t,"wrong lower move");
        }
        ids.push_back(node.id);have[t]=true;
    }
    void rest(int depth,int cur,Mask free,int slack,Mask last,int low){
        const auto& node=menu.nodes[cur];
        if(!slack&&node.id>=0)offer(node,depth);
        for(const auto& e:node.edges){
            Mask m=e.mask,choices=targets[m]&free;
            if(m==last)choices&=~below(low);
            while(choices){
                int x=take(choices);
                if(earlier[x]&free)continue;
                int cost=host.degree(x)==pop(m);if(cost>slack)continue;
                image[depth]=x;
                Mask cut=neighbors[m];
                h.a[x]^=cut;
                for(Mask b=cut;b;)h.a[take(b)]^=bit(x);
                rest(depth+1,e.next,free^bit(x),slack-cost,m,x+1);
                for(Mask b=cut;b;)h.a[take(b)]^=bit(x);
                h.a[x]^=cut;
            }
        }
    }
    void start(int j,int base,Mask free,int slack){
        if(j==6){
            h=host;targets[0]=free;neighbors[0]=0;
            for(int i=0;i<6;i++){
                int v=image[i];
                for(Mask r=sig.adj[i];r;)h.a[v]^=bit(image[take(r)]);
                for(Mask m=0;m<bit(i);++m){
                    targets[m+bit(i)]=targets[m]&host.a[v];
                    neighbors[m+bit(i)]=neighbors[m]|bit(v);
                }
            }
            rest(j,base,free,slack,0,0);return;
        }
        Mask choices=free&allowed[j];
        for(Mask r=sig.adj[j]&below(j);r;)choices&=host.a[image[take(r)]];
        while(choices){
            int x=take(choices);
            if(earlier[x]&free)continue;
            int cost=host.degree(x)==sig.deg[j];if(cost>slack)continue;
            image[j]=x;start(j+1,base,free^bit(x),slack-cost);
        }
    }
    void run(){
        for(int i=0;i<host.n;i++)for(int j=0;j<i;j++)
            if(!((host.a[i]^host.a[j])&~(bit(i)|bit(j))))earlier[i]|=bit(j);
        for(auto& e:menu.starts){
            sig=e.first;
            fill(allowed,allowed+6,0);
            for(int i=0;i<host.n;i++)for(int j=0;j<6;j++)
                if(host.degree(i)>=sig.deg[j])allowed[j]|=bit(i);
            start(0,e.second,below(host.n),host.n-14);
        }
        sort(ids.begin(),ids.end());ids.erase(unique(ids.begin(),ids.end()),ids.end());
    }
};
Graph extend(const Graph& h,Mask omit){
    Graph g;
    int extra=13;
    for(int i=0;i<h.n;i++){
        if(!(omit&bit(i))){g.add(0,i+1);--extra;}
        for(Mask m=h.a[i]&below(i);m;)g.add(i+1,take(m)+1);
    }
    need(extra>=0,"missing omission");
    for(int j=0;j<extra;j++)g.add(0,h.n+1+j);
    return g;
}
vector<Graph> generate(const vector<Graph>& v,int type){
    vector<Graph> out;
    for(const Graph& g:v){
        bool non=Signature<6>(g).rank();
        if((type==0&&!non)||(type==1&&non))continue;
        auto include=[&](Mask omit){
            if(!non&&!(omit&63))return;
            Graph h=extend(g,omit);
            if(h.n<=16)out.push_back(h);
        };
        if(g.n<=13&&non)include(0);
        if(g.n<=14&&(g.n>13||!non||type>=2))for(int i=0;i<g.n;i++)include(bit(i));
        if(g.n==15||(type>=2&&g.n==14))
            for(int i=0;i<g.n;i++)for(int j=0;j<i;j++)include(bit(i)|bit(j));
    }
    return out;
}
}
