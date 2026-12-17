#pragma once
#include "e3host.hpp"
namespace move1 {
void covered16(Engine& e){
    Graph g=half(16);g.erase(1,14);g.add(1,16);
    int before=e.gaps.left;
    auto grant=[&](int i,const Arr& image){
        if(!e.gaps.a.at(i))return;
        need(e.db.id[18].at(shape(paired::subtract(e.h,g,image),18))==i,"order 16 destination");
        for(int j=0;j<cols;j++)e.gaps.remove(i,j);
    };
    Embeddings(e.h,g,18,e.db,grant).run();
    cerr<<"order-16 destination gain "<<before-e.gaps.left<<" ";e.gaps.report();
}
}
