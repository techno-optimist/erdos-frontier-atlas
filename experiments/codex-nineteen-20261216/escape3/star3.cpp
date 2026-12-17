// Order 16 is a star. Requires E1(16) and H16 for the reduction.
#include "splits.hpp"
#include "starparts.hpp"
using namespace move1;
struct Star3 {
    const Catalogue& db;
    const Graph h=half(16);
    vector<Bits> have=vector<Bits>(123867);
    unordered_map<Code,Vec> cache;

    void path(){
        for(auto& s:db.tree[16])for(int i=0;i<16;i++){
            Graph t=s;
            t.add(i,16);t.add(16,17);
            have[db.id[18].at(shape(t,18))].set();
        }
    }
    // A rooted tree at zero, with vertex 14 distinguished.
    Code marked(const Graph& s,int x,Mask parent){
        Code code=x==14?3:2;
        array<Code,16> kids;int n=0;
        for(Mask m=s.a[x]&~parent;m;)kids[n++]=marked(s,take(m),bit(x));
        sort(kids.begin(),kids.begin()+n);
        for(int j=0;j<n;j++)code=(code<<(64-__builtin_clzll(kids[j])))|kids[j];
        return code<<1;
    }

    const Vec& leaves(const Graph& s){
        if(cache.size()>350000)cache.clear();
        auto [it,fresh]=cache.emplace(marked(s,0,0),Vec{});
        auto& ids=it->second;
        if(!fresh)return ids;
        Mask tips=move1::leaves(s),pending=0;
        for(int i=1;i<16;i++)
            if(s.degree(i)==2&&(s.a[i]&tips))pending|=bit(i);
        for(int v=0;v<16;v++)if(v!=14&&!(pending&~bit(v))){
            if(v&&(tips&(bit(0)|bit(v))))continue;
            Graph t=s;
            t.add(0,16);t.add(v,17);
            int label=db.id[18].at(shape(t,18));
            if(!have[label].all())ids.push_back(label);
        }
        return ids;
    }

    Vec reaches(const Graph& g){
        set<int> v;
        auto first=[&](int i,const Arr& image){
            auto f=paired::subtract(h,g,image);
            need(db.id[16].at(shape(f,16))==i,"order 16 residual");
            for(int x:leaves(f))if(!have[x].all())v.insert(x);
        };
        Embeddings(h,g,16,db,first).run();
        return Vec(v.begin(),v.end());
    }

    void report(const string& step){
        long long n=0,count=0;
        for(auto& b:have)if(!b.all()){++n;count+=3159-b.count();}
        cerr<<step<<" open "<<n<<" gaps "<<count<<" t "<<seconds()<<" rss "<<memory()<<endl;
    }

    void apply(const Bank& bank,const vector<Graph>& reduced){
        need(db.tree[18].size()==123867&&db.tree[16].size()==19320&&db.tree[14].size()==3159,"catalogue");
        path();report("P");
        for(auto& g:bank.universal)for(int i:reaches(g))have[i].set();
        report("universal");
        if(all_of(have.begin(),have.end(),[](const auto& b){return b.all();}))return;
        for(auto& r:bank.partial){
            auto ids=reaches(r.graph);
            if(ids.empty())continue;
            auto bs=supported(db,r,bank.lower);
            for(int i:ids)have[i]|=bs;
        }
        report("partial");
        Shelf<6> options(reduced);
        if(all_of(have.begin(),have.end(),[](const auto& b){return b.all();}))return;
        for(auto& r:bank.partial){
            auto ids=reaches(r.graph);
            if(ids.empty())continue;
            Stand v{r.graph,db,options,true};v.run();
            for(int i:ids)have[i]|=v.have;
        }
        report("wide");
    }
};
int main(int argc,char**argv)try{
    need(argc==5,"certificate directory, packing directory, earlier star list, working directory");
    Catalogue db(18);
    Bank bank(string(argv[1])+"/",string(argv[2])+"/",argv[3]);
    auto low=small(argv[1],argv[2]);
    Star3 star{db};star.apply(bank,low);
    Shelf<6> menu(low);
    starparts(18,db,string(argv[4])+"/stars18.txt",[&](int i,const Graph& rest){
        Stand work{rest,db,menu,true};work.run();
        star.have[i]|=work.have;
    });
    star.report("after 16-star partitions");
    for(auto& b:star.have)need(b.all(),"incomplete 16-star column");
    cout<<"PASS move III 16-star column"<<endl;
}catch(const exception& ex){cerr<<ex.what()<<endl;return 1;}
