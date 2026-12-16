#pragma once
#include "uncouple.hpp"

namespace move1 {
struct Pack {
    Union& stage;
    const Shelf<6>& options;
    ProfileCheck filter;
    int lines=0,wide=0;
    long long calls=0;

    // Empty selects the full order-twelve list. Otherwise try only
    // the indicated candidates. Check the actual injections.
    Bits support(const Graph& g,const Vec& ids,const Bits& known){
        const Catalogue& db=stage.e.db;
        Bits result=known;
        if(ids.empty()){
            Stand all{g,db,options,stage.checked};
            all.run();result|=all.have;calls+=all.offers;
        }else{
            for(int index:ids){
                const Graph& w=options.children.at(index);
                auto accept=[&](int z,const Arr& image){
                    ++calls;
                    if(result[z])return;
                    if(stage.checked){
                        Graph h=paired::subtract(g,w,image);
                        need(db.id[14].at(shape(h,14))==z,"invalid third tree");
                    }
                    result.set(z);
                };
                Embeddings(g,w,14,db,accept).run();
            }
        }
        return result;
    }
    void update(int i,int j,const Bits& after){
        auto& current=stage.get(i,j);
        stage.mass+=after.count()-current.count();
        current=after;
        if(current.all()){
            need(stage.e.gaps.remove(i,j),"closed already");
            ++stage.complete;
        }
    }
    void report()const{
        cerr<<"third "<<lines<<" wide "<<wide<<" visits "<<calls<<" ";stage.report();
    }
    void read(const string& path){
        auto& e=stage.e;
        Cuts source(e.h,path,"rb");
        Cut u;
        while(source.read(u)){
            int i=e.db.id[18].at(shape(u.a,18));
            int j=e.db.id[16].at(shape(u.b,16));
            int size=gzgetc(source.file);
            need(size>=0&&size<=16,"hint count");
            Vec ids;
            for(int z=0;z<size;z++){
                int a=gzgetc(source.file),b=gzgetc(source.file);
                need(a>=0&&b>=0&&a+256*b<int(options.children.size()),"hint");
                ids.push_back(a+256*b);
            }
            ++lines;wide+=ids.empty();
            if(e.gaps.has(i,j)&&filter.accepts(u.h)){
                Arr order;Graph g=u.h.sorted(order);
                auto after=support(g,ids,stage.get(i,j));
                update(i,j,after);
            }
            if(lines%2000==0)report();
        }
        source.close();report();
    }
};
}
