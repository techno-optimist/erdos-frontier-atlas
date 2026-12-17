#pragma once
#include "splits.hpp"

namespace move1 {
struct ProfileCheck {
    int missing=-1;
    ProfileCheck(int k=-1):missing(k){}
    bool accepts(const Graph& g)const{
        if(missing<0)return true;
        Mask eligible=0;
        for(int i=0;i<g.n;i++)if(g.degree(i)>=6-missing)eligible|=bit(i);
        return subset(g,0,eligible,7,0);
    }
    bool subset(const Graph& g,Mask selected,Mask choices,int left,int absent)const{
        if(absent>missing)return false;
        if(!left){
            for(Mask m=below(g.n)&~selected;m;)if(g.a[take(m)]&~selected)return false;
            return true;
        }
        while(pop(choices)>=left){
            int x=take(choices);
            if(subset(g,selected|bit(x),choices,left-1,absent+pop(selected&~g.a[x])))return true;
        }
        return false;
    }
    void restrictToBrooms(Engine& e)const{
        if(missing<0)return;
        for(auto [i,j]:e.gaps.pairs()){
            int high=0;auto& b=e.db.tree[16][j];
            for(int t=0;t<16;t++)high=max(high,b.degree(t));
            if((high<=3&&(i==10128||i==3792))||(high<=2&&(i==534||i==1423)))continue;
            need(e.gaps.remove(i,j),"filter");
        }
        need(e.gaps.left==970,"initial broom gaps");
    }
};
}
