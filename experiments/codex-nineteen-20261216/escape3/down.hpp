#pragma once
#include "shelf.hpp"
namespace move1 {
template<class Accept>struct Down {
    const Graph& host;
    const Catalogue& db;
    const Shelf<7>& menu;
    int k;
    Accept& accept;
    bool check;
    Graph h;
    Arr image{};
    Mask earlier[20]{},allowed[7]{},targets[128]{},neighbors[128]{};
    Signature<7> sig;
    long long offers=0;
    void offer(const Shelf<7>::Node& node,int depth){
        ++offers;
        auto key=shape(h,k);
        if(!key)return;
        int t=db.id[k].at(key);
        if(!accept(t,node.id))return;
        if(check){
            Arr actual{};
            for(int j=0;j<depth;j++)actual[node.order[j]]=image[j];
            need(db.id[k].at(shape(paired::subtract(host,menu.children[node.id],actual),k))==t,"wrong second move");
        }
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
        if(j==7){
            h=host;targets[0]=free;neighbors[0]=0;
            for(int i=0;i<7;i++){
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
            fill(allowed,allowed+7,0);
            for(int i=0;i<host.n;i++)for(int j=0;j<7;j++)
                if(host.degree(i)>=sig.deg[j])allowed[j]|=bit(i);
            start(0,e.second,below(host.n),host.n-k);
        }

    }
};

}
