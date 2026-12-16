#pragma once
#include "join.hpp"
#include "splits.hpp"

namespace move1 {
// Apply the merger at the 14-tree, leaving the 16-tree unrestricted.
void merge14(Union& stage){
    auto& e=stage.e;
    Bits can[14];
    for(int t=0;t<3159;t++){
        auto d=supply(e.db.tree[14][t]).ordinary;
        for(int k=1;k<14;k++)can[k][t]=d&bit(k);
    }
    int closed=0,won=0;
    for(auto [i,j]:e.gaps.pairs()){
        auto d=demand(e.db.tree[18][i],14).ordinary;
        auto& b=stage.get(i,j);
        int before=b.count();
        for(int k=1;k<14;k++)if(d&bit(k))b|=can[k];
        int n=b.count()-before;
        won+=n;stage.mass+=n;
        if(b.all()){
            need(e.gaps.remove(i,j),"merger at 14");
            ++closed;++stage.complete;
        }
    }
    cerr<<"merger at 14 "<<won<<" triples "<<closed<<" pairs ";stage.report();
}
}
