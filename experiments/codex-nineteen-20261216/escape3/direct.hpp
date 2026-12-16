#pragma once
#include "splits.hpp"
namespace move1 {
// A direct record specifies A, B, and the 49 remaining edges of E1.
struct Cut {
    Graph a,b,h;
};
struct Cuts {
    const Graph& root;
    gzFile file;
    unsigned char bytes[17]{};
    Cuts(const Graph& g,const string& path,const char* mode):root(g),file(gzopen(path.c_str(),mode)){
        need(bool(file),"direct file");
    }
    void write(const Cut& u){
        fill(bytes,bytes+17,0);
        int pos=0,place=1;
        for(int i=0;i<19;i++)for(Mask m=root.a[i]&below(i);m;){
            int j=take(m);
            int value=bool(u.a.a[i]&bit(j))+2*bool(u.b.a[i]&bit(j));
            need(value<3,"repeated edge");
            bytes[pos/5]+=place*value;
            place=++pos%5?place*3:1;
        }
        need(pos==81,"host size");
        bytes[16]+=192;
        need(gzwrite(file,bytes,17)==17,"direct write");
    }
    bool read(Cut& u){
        int n=gzread(file,bytes,17);
        if(!n)return false;
        need(n==17&&bytes[16]>=192&&bytes[16]<=194,"direct format");
        bytes[16]-=192;
        for(int i=0;i<16;i++)need(bytes[i]<243,"trit group");
        int pos=0;
        u=Cut{};
        for(int i=0;i<19;i++)for(Mask m=root.a[i]&below(i);m;){
            int j=take(m);
            auto& b=bytes[pos++/5];int value=b%3;b/=3;
            (value==1?u.a:value==2?u.b:u.h).add(i,j);
        }
        need(pos==81&&u.a.edges()==17&&u.b.edges()==15&&u.h.edges()==49,"direct sizes");
        return true;
    }
    long long size()const{return gzoffset(file);}
    void close(){need(gzclose(file)==Z_OK,"direct close");}
};
struct Direct {
    Union& stage;
    const Shelf<6>& options;
    long long offers=0,records=0;
    bool credit(int i,int j,const Graph& residual,int required=-1){
        if(!stage.e.gaps.has(i,j))return false;
        auto& b=stage.get(i,j);
        Arr order; Graph live=residual.sorted(order);
        Stand work{live,stage.e.db,options,stage.checked};
        work.run();offers+=work.offers;
        if(required>=0)need(work.have[required],"missing targeted lower copy");
        int before=b.count();b|=work.have;
        int add=b.count()-before;
        stage.mass+=add;
        if(b.all()){need(stage.e.gaps.remove(i,j),"direct completion");++stage.complete;}
        return add>0;
    }
    void read(const string& path){
        Cuts input(stage.e.h,path,"rb");Cut u;
        while(input.read(u)){
            int i=stage.e.db.id[18].at(shape(u.a,18)),j=stage.e.db.id[16].at(shape(u.b,16));
            credit(i,j,u.h);++records;
        }
        input.close();
        cerr<<"direct "<<records<<" offers "<<offers<<" ";stage.report();
    }
};
}
