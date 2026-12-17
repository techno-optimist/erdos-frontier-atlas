#pragma once
#include "e3host.hpp"
using namespace move1;

struct Add {
    Engine& e;
    Vec first;
    Vec seen=Vec(rows);
    int round=0,k=0,sel=0;
    long long offers=0,hits=0;
    Graph mid;
    bool init(const Record& r){
        mid=r.g;first.clear();++round;k=r.first;
        need(mid.n>=34-k&&mid.n<=19&&mid.edges()==82-k,"middle size");
        auto visit=[&](int id,const Arr& image){
            if((k==18?e.gaps.a[id]:e.gaps.b[id])&&seen[id]!=round){
                need(e.db.id[k].at(shape(paired::subtract(e.h,mid,image),k))==id,"first");
                seen[id]=round;first.push_back(id);
            }
        };
        Embeddings(e.h,mid,k,e.db,visit).run();
        ++round;return !first.empty();
    }
    bool needed(int id){
        ++offers;
        if(seen[id]==round)return false;
        seen[id]=round;
        if(!(k==18?e.gaps.b[id]:e.gaps.a[id]))return false;
        sel=id;
        return true;
    }
    void place_second(int id,const Arr& image){
        bool taken=false;
        if(k==18){for(int i:first)taken|=e.gaps.remove(i,sel);}
        else {for(int j:first)taken|=e.gaps.remove(sel,j);}
        if(taken){
            need(e.db.id[34-k].at(shape(paired::subtract(mid,e.bank.at(id),image),34-k))==sel,"second");
            ++hits;
        }
    }
};
#include "broad.inc"
