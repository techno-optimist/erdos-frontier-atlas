#pragma once
#include "e3host.hpp"
#include "pack.hpp"
namespace move1 {
// Read an earlier direct split merely as instructions for a middle
// graph and a final graph. Everything at the new root is re-embedded.
struct Carry {
    Union& stage;
    Pack pack;
    Vec first,seen=Vec(rows);
    Cells pairs;
    int epoch=0,active=0,records=0;
    long long credits=0;
    Carry(Union& s,const Shelf<6>& menu):stage(s),pack{s,menu}{}
    void placements(const Graph& second,const Graph& lower,int k){
        auto& e=stage.e;
        Graph together=lower;
        for(int x=0;x<19;x++)for(Mask m=second.a[x]&below(x);m;)together.add(x,take(m));
        need(together.edges()==82-k,"imported middle size");
        Arr order;
        Graph middle=together.sorted(order),dest=lower.sorted(order);
        ++epoch;first.clear();
        auto outer=[&](int i,const Arr& image){
            if(seen[i]==epoch||!(k==18?e.gaps.a[i]:e.gaps.b[i]))return;
            need(e.db.id[k].at(shape(paired::subtract(e.h,middle,image),k))==i,"imported first");
            seen[i]=epoch;first.push_back(i);
        };
        Embeddings(e.h,middle,k,e.db,outer).run();
        if(first.empty())return;
        ++epoch;
        auto inner=[&](int i,const Arr& image){
            if(seen[i]==epoch||!(k==18?e.gaps.b[i]:e.gaps.a[i]))return;
            seen[i]=epoch;
            size_t before=pairs.size();
            for(int j:first){
                int a=k==18?j:i,b=k==18?i:j;
                if(e.gaps.has(a,b))pairs.emplace_back(a,b);
            }
            if(before<pairs.size())
                need(e.db.id[34-k].at(shape(paired::subtract(middle,dest,image),34-k))==i,"imported second");
        };
        Embeddings(middle,dest,34-k,e.db,inner).run();
    }
    void process(const Cut& c,const Vec& ids){
        pairs.clear();
        placements(c.b,c.h,18);placements(c.a,c.h,16);
        if(pairs.empty())return;
        ++active;
        Arr order;
        auto bs=pack.support(c.h.sorted(order),ids,Bits{});
        for(auto [i,j]:pairs)if(stage.e.gaps.has(i,j)){
            auto previous=stage.get(i,j);
            auto joined=bs|previous;
            if(joined==previous)continue;
            ++credits;
            pack.update(i,j,joined);
        }
    }
    void report(){
        cerr<<"imported "<<records<<" active "<<active<<" credited "<<credits<<" visits "<<pack.calls<<" ";
        stage.report();
    }
    void read(const string& name,bool hinted){
        Graph original=earlierRoot();
        Cuts input(original,name,"rb");Cut u;
        while(input.read(u)){
            Vec ids;
            if(hinted){
                int n=gzgetc(input.file);need(0<=n&&n<=16,"imported hints");
                while(n--){
                    int lo=gzgetc(input.file),hi=gzgetc(input.file);
                    need(lo>=0&&hi>=0&&lo+256*hi<int(pack.options.children.size()),"imported hint");
                    ids.push_back(lo+256*hi);
                }
            }
            process(u,ids);
            if(++records%4000==0)report();
        }
        input.close();report();
    }
};
}
