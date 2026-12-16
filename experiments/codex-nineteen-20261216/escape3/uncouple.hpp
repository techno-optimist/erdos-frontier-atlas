#pragma once
#include "direct.hpp"
#include "profile.hpp"

namespace move1 {
// A direct split fixes two middle graphs, one for each order of removal.
// Keep its 49-edge remainder. The two injections recorded by the search
// can be replaced by any pair with the same middle graph.
struct Cross {
    Union& stage;
    const Shelf<6>& lower;
    ProfileCheck filter;
    Vec seen=Vec(rows),first;
    Cells pairs;
    int round=0,readCount=0,used=0;
    long long firstWon=0,secondWon=0,offers=0;
    long long improved=0;
    void extend(const Graph& color,const Graph& rest,int k){
        auto& e=stage.e;
        auto middle=e.away(color);
        ++round;first.clear();
        auto outer=[&](int label,const Arr& image){
            if(seen[label]==round||!(k==18?e.gaps.a[label]:e.gaps.b[label]))return;
            if(stage.checked)need(e.db.id[k].at(shape(paired::subtract(e.h,middle,image),k))==label,"direct first");
            first.push_back(label);seen[label]=round;++firstWon;
        };
        Embeddings(e.h,middle,k,e.db,outer).run();
        if(first.empty())return;
        ++round;
        auto inner=[&](int label,const Arr& image){
            if(seen[label]==round||!(k==18?e.gaps.b[label]:e.gaps.a[label]))return;
            seen[label]=round;
            size_t n=pairs.size();
            for(int z:first){
                int i=k==18?z:label,j=k==16?z:label;
                if(e.gaps.has(i,j))pairs.emplace_back(i,j);
            }
            if(n<pairs.size()){
                ++secondWon;
                if(stage.checked)need(e.db.id[34-k].at(shape(paired::subtract(middle,rest,image),34-k))==label,"direct second");
            }
        };
        Embeddings(middle,rest,34-k,e.db,inner).run();
    }
    int credit(const Cut& split,bool ordinary=true){
        auto& e=stage.e;
        auto& gaps=e.gaps;
        pairs.clear();
        if(!filter.accepts(split.h))return 0;
        Arr order;auto rest=split.h.sorted(order);
        if(ordinary){
            int i=e.db.id[18].at(shape(split.a,18)),j=e.db.id[16].at(shape(split.b,16));
            if(gaps.has(i,j))pairs.emplace_back(i,j);
        }
        extend(split.a,rest,18);extend(split.b,rest,16);
        if(pairs.empty())return 0;
        ++used;
        Stand work{rest,e.db,lower,stage.checked};work.run();offers+=work.offers;
        int total=0;
        for(auto [i,j]:pairs)if(gaps.has(i,j)){
            auto& b=stage.get(i,j);int before=b.count();
            b|=work.have;int gain=b.count()-before;
            improved+=gain>0;total+=gain;
            if(b.all()){need(gaps.remove(i,j),"direct union");++stage.complete;}
        }
        stage.mass+=total;return total;
    }
    void read(const string& path,bool ordinary=true){
        Cuts in(stage.e.h,path,"rb");Cut u;
        while(in.read(u)){
            credit(u,ordinary);
            if(++readCount%500==0)report();
        }
        in.close();report();
    }
    void report()const{
        cerr<<"cross "<<readCount<<" active "<<used<<" a "<<firstWon<<" b "<<secondWon<<" offers "<<offers<<" improved "<<improved<<" ";stage.report();
    }
};
}
