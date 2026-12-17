#pragma once
#include "small16.hpp"

// Two placements of the same middle graph can be used independently.
struct Spread16 {
    Smaller& query;
    const vector<Graph>& low;
    Shelf<6> menu;
    long long first=0,second=0;
    Spread16(Smaller& test,const vector<Graph>& children):query(test),low(children),menu(low){}
    Graph remove(const Graph& tree){
        auto h=query.h;
        for(int i=0;i<17;i++){
            need(!(tree.a[i]&~h.a[i]),"outside changed host");
            h.a[i]^=tree.a[i];
        }
        Arr order;
        return h.sorted(order);
    }
    void apply(int i,int j,const Graph& a,const Graph& b,int dest,int mode){
        query.have[i].set(j);
        if(mode==0)return;
        auto& db=query.db;
        Graph middle=remove(a);
        auto ids=query.reaches(middle);
        if(!ids.empty()){
            Bits bs;
            if(mode==2){
                Stand search{middle,db,menu,true};search.run();bs=search.have;
            }else{
                auto offer=[&](int id,const Arr& image){
                    if(bs[id])return;
                    auto tree=paired::subtract(middle,low.at(dest),image);
                    need(db.id[14].at(shape(tree,14))==id,"second 14-tree");
                    bs.set(id);
                };
                Embeddings(middle,low.at(dest),14,db,offer).run();
            }
            for(int label:ids)query.have[label]|=bs;
            first+=ids.size();
        }
        middle=remove(b);
        Bits bs;
        auto offer=[&](int id,const Arr& image){
            if(bs[id])return;
            auto tree=paired::subtract(query.h,middle,image);
            need(db.id[14].at(shape(tree,14))==id,"first 14-tree");
            bs.set(id);
        };
        Embeddings(query.h,middle,14,db,offer).run();
        auto collect=[&](int id,const Arr& image){
            if((bs&~query.have[id]).none())return;
            auto tree=paired::subtract(middle,low.at(dest),image);
            need(db.id[16].at(shape(tree,16))==id,"second 16-tree");
            query.have[id]|=bs;++second;
        };
        Embeddings(middle,low.at(dest),16,db,collect).run();
    }
};
