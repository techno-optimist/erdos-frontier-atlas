#pragma once
#include "direct.hpp"
#include "profile.hpp"
#include "twelve.hpp"
namespace move1 {
// Add seven bytes selecting the 13 edges of T14 among the 49 in h.
// The final seven bits carry a marker.
struct Suffix : Cuts {
    using Cuts::Cuts;
    void write(const Cut& u,const Graph& t){
        Cuts::write(u);
        unsigned char bytes[7]{};
        int pos=0;
        for(int x=0;x<19;x++)for(Mask m=u.h.a[x]&below(x);m;){
            int y=take(m);
            if(t.a[x]&bit(y))bytes[pos/8]|=1<<(pos%8);
            ++pos;
        }
        need(pos==49,"suffix size");bytes[6]+=168;
        need(gzwrite(file,bytes,7)==7,"suffix write");
    }
    bool read(Cut& u,Graph& t){
        if(!Cuts::read(u))return false;
        unsigned char bytes[7]{};
        need(gzread(file,bytes,7)==7&&(bytes[6]&254)==168,"suffix format");
        int pos=0;
        t=Graph{};
        for(int x=0;x<19;x++)for(Mask m=u.h.a[x]&below(x);m;){
            int y=take(m);
            if(bytes[pos/8]&(1<<(pos%8)))t.add(x,y);
            ++pos;
        }
        need(pos==49&&t.edges()==13,"suffix edges");
        return true;
    }
};

struct ByTwelve {
    Union& stage;
    const Shelf<5>& options;
    ProfileCheck filter;
    using Key=array<int,3>;
    map<Key,Small> tables;
    int lines=0,won=0;
    long long offers=0;
    map<array<Mask,20>,Small> cache;
    Small supports(const Graph& g){
        Arr order;
        Graph v=g.sorted(order);
        if(auto it=cache.find(v.a);it!=cache.end())return it->second;
        Depth12 s{v,stage.e.db,options,stage.checked};s.run();offers+=s.offers;
        if(cache.size()<100000)cache.emplace(v.a,s.have);
        return s.have;
    }
    bool credit(int i,int j,int t,const Graph& residual){
        auto& e=stage.e;
        if(!e.gaps.has(i,j)||stage.get(i,j)[t])return false;
        auto& set=tables[{i,j,t}];
        auto current=set.count();
        if(!current&&filter.missing<0){
            auto asked=demand(e.db.tree[18][i],12);
            for(int r=0;r<551;r++)if(asked.accepts(supply(e.db.tree[12][r])))set.set(r);
        }
        set|=supports(residual);
        if(current==set.count())return false;
        if(set.all()){
            ++won;
            auto& have=stage.get(i,j);
            have.set(t);++stage.mass;
            if(have.all()){
                need(e.gaps.remove(i,j),"suffix completion");
                ++stage.complete;
            }
        }
        return true;
    }
    void read(const string& path){
        auto& e=stage.e;
        Suffix file(e.h,path,"rb");
        Cut u;Graph tree;
        while(file.read(u,tree)){
            int i=e.db.id[18].at(shape(u.a,18)),j=e.db.id[16].at(shape(u.b,16)),t=e.db.id[14].at(shape(tree,14));
            ++lines;
            if(!e.gaps.has(i,j)||!filter.accepts(u.h))continue;
            for(int x=0;x<19;x++)u.h.a[x]^=tree.a[x];
            need(u.h.edges()==36,"suffix remainder");
            credit(i,j,t,u.h);
        }
        file.close();
        cerr<<"suffix "<<lines<<" triples "<<won<<" offers "<<offers<<" ";stage.report();
    }
};
}
