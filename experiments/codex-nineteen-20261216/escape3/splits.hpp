#pragma once
#include "down.hpp"
namespace move1 {
struct Full {
    vector<Graph> g;
    vector<Bits> got;
    Shelf<7> shelf;
    Full(const Engine&e,const vector<Graph>& extra):g(e.bank),shelf(g){
        g.insert(g.end(),extra.begin(),extra.end());
        got.resize(g.size());
        for(int i=0;i<920;i++)got[i].set();
        for(int i=920;i<int(g.size());i++)shelf.add(g[i],i);
        shelf.starts.clear();for(auto& t:shelf.top)shelf.starts.push_back(t);
        reverse(shelf.starts.begin(),shelf.starts.end());
    }
    void acquire(const Engine&e,const string& c,const string& p,bool checked){
        auto low=small(c,p);Shelf<6> options(low);
        for(int i=920;i<int(g.size());i++){
            auto&w=g[i];
            Stand work{w,e.db,options,checked};
            work.run();got[i]=work.have;
        }
    }
};
struct Union {
    Engine& e;const Full& lib;
    vector<Bits> pool;
    using Access=bitset<2048>;
    vector<Access> menu;
    unordered_map<U,int> lookup;
    Vec first,passed=Vec(rows),used;
    Graph x;int turn=0,k=0,complete=0;
    long long offers=0,visits=0,mass=0;
    bool checked=true;
    Union(Engine& engine,const Full& l):e(engine),lib(l),used(l.g.size()){
        need(e.gaps.left<200000,"sparse stage");
        pool.resize(e.gaps.left);menu.resize(e.gaps.left);
        int n=0;
        e.gaps.each([&](int i,int j){lookup[U(i)*cols+j]=n++;});
    }
    Bits& get(int i,int j){return pool.at(lookup.at(U(i)*cols+j));}
    bool gain(int i,int j,int dest){
        if(!e.gaps.has(i,j))return false;
        int at=lookup.at(U(i)*cols+j);
        if(dest>=920)menu[at].set(dest-920);
        auto& b=pool[at];
        size_t old=b.count();b|=lib.got[dest];
        int won=b.count()-old;
        if(!won)return false;
        mass+=won;
        if(b.all()){
            need(e.gaps.remove(i,j),"completion");
            ++complete;
        }
        return true;
    }
    bool add(const Record&r){
        ++turn;
        first.clear();k=r.first;x=r.g;
        need((k==16||k==18)&&x.n>=34-k&&x.n<=19&&x.edges()==82-k,"middle graph");
        auto collect=[&](int label,const Arr& pos){
            if(passed[label]==turn||!(k==18?e.gaps.a[label]:e.gaps.b[label]))return;
            passed[label]=turn;
            if(checked)need(e.db.id[k].at(shape(paired::subtract(e.h,x,pos),k))==label,"first difference");
            first.push_back(label);
        };
        Embeddings(e.h,x,k,e.db,collect).run();
        if(first.empty())return false;
        long long old=mass;
        auto accept=[&](int label,int dest){
            if(!(k==18?e.gaps.b[label]:e.gaps.a[label]))return false;
            ++visits;bool hit=false;
            if(k==18)for(int i:first)hit|=gain(i,label,dest);
            else for(int j:first)hit|=gain(label,j,dest);
            if(hit)++used[dest];
            return hit;
        };
        Down<decltype(accept)> down{x,e.db,lib.shelf,34-k,accept,checked};
        down.run();offers+=down.offers;
        return mass>old;
    }
    void report(){
        cerr<<turn<<" offers "<<offers<<" visits "<<visits<<" eq "<<mass/3159<<" full "<<complete<<" ";
        e.gaps.report();
    }
};
vector<Graph> listed(const string& path,int maxPer,int maxMiss){
    vector<Graph> extra;map<int,int> count;
    ifstream src(path);string line;
    while(getline(src,line)){
        istringstream in(line);int group,rank,left;
        need(bool(in>>group>>rank>>left),"list header");
        if(left>maxMiss||count[group]>=maxPer)continue;
        ++count[group];
        Graph g;Mask a;while(in>>a)g.a.at(g.n++)=a;
        need(g.n>=14&&g.n<=16&&g.edges()==49,"candidate host");
        extra.push_back(g);
    }
    need(src.eof(),"file");return extra;
}
}
