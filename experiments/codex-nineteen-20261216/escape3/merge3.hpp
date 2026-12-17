#pragma once
#include "e3host.hpp"
namespace move1 {
Mask ask3(const Graph& a,int size){
    int n=a.n;
    Mask out=0,tip=leaves(a);
    for(int i=0;i<n;i++){
        int d=n-1-a.degree(i);
        if(d>0&&d<size&&pop(a.a[i]&tip)>=n-1-size)out|=bit(d);
    }
    return out;
}
void reduce3(Engine& e){
    auto& g=e.gaps;
    const auto& db=e.db;
    need(db.tree[18][0].degree(0)==17&&db.tree[16][0].degree(0)==15,"star indices");
    Vec needA(rows),hasB(cols);
    for(int i=0;i<rows;i++)needA[i]=ask3(db.tree[18][i],16);
    for(int j=0;j<cols;j++)hasB[j]=supply(db.tree[16][j]).ordinary;
    int starA=0,starB=0,merged=0;
    g.each([&](int i,int j){
        if(!i)starA+=g.remove(i,j);
        else if(!j)starB+=g.remove(i,j);
        else if(needA[i]&hasB[j])merged+=g.remove(i,j);
    });
    cerr<<"stars "<<starA<<" "<<starB<<" merger "<<merged<<" ";g.report();
}
}
