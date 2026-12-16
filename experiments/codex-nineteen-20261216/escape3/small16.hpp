#pragma once
// Accumulate the sets of 14-trees for the changed order-16 host.
#include "splits.hpp"
using namespace move1;

Graph split16(){
    Graph h=half(16);
    h.erase(1,14);h.add(1,16);
    return h;
}

struct Smaller {
    const Catalogue& db;
    Graph h=split16();
    vector<Bits> have=vector<Bits>(19320);
    Vec seen=Vec(19320);
    int round=0;

    Vec reaches(const Graph& g){
        ++round;Vec reached;
        auto first=[&](int i,const Arr& image){
            if(seen[i]==round||have[i].all())return;
            need(db.id[16].at(shape(paired::subtract(h,g,image),16))==i,"order 16 tree");
            seen[i]=round;reached.push_back(i);
        };
        Embeddings(h,g,16,db,first).run();
        return reached;
    }

    void report(const string& step)const{
        int count=0,untouched=0,gaps=0,stars=0;
        for(auto& set:have)if(!set.all()){
            ++count;untouched+=set.none();gaps+=3159-set.count();stars+=!set[0];
        }
        cerr<<step<<" rows "<<count<<" untouched "<<untouched<<" pairs "<<gaps<<" stars "<<stars<<" t "<<seconds()<<" rss "<<memory()<<endl;
    }

    void apply(const Bank& bank,const vector<Graph>& reduced){
        need(db.tree[16].size()==19320&&db.tree[14].size()==3159,"catalogue");
        for(auto& g:bank.universal)for(int label:reaches(g))have[label].set();
        report("U14");
        for(auto& r:bank.partial){
            auto keys=reaches(r.graph);
            if(keys.empty())continue;
            auto bs=supported(db,r,bank.lower);
            for(int i:keys)have[i]|=bs;
        }
        report("P14");
        Shelf<6> menu(reduced);
        int active=0;
        for(auto& r:bank.partial){
            auto keys=reaches(r.graph);
            if(keys.empty())continue;
            Stand search{r.graph,db,menu,true};search.run();
            for(int i:keys)have[i]|=search.have;
            if(++active%200==0)report("extra");
        }
        report("wide");
    }

};
