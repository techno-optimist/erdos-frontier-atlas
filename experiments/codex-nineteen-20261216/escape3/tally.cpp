#include "splits.hpp"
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

void broad(Engine& e,const string& path){
    Add check{e};Trie trie;
    for(int i=0;i<int(e.bank.size());i++)trie.add(e.bank[i],i);
    int n=0;
    array<int,8> ends{620,1787,5403,10404,17006,22340,28452,36443};
    Stream source(path,"rb");
    Record r;
    while(source.read(r)){
        if(check.init(r))FindSecond(r.g,34-r.first,e.db,trie,check).run();
        ++n;
        if(n%2000==0||find(ends.begin(),ends.end(),n)!=ends.end()){
            cerr<<"wide "<<n<<" hits "<<check.hits<<" ";e.gaps.report();
        }
    }
    source.close();
    need(n==ends.back(),"wide record count");
}

void summary(Union& stage){
    auto& g=stage.e.gaps;
    Vec freq(3159);
    int empty=0,small=0;
    long long missing=0;
    g.each([&](int i,int j){
        auto& b=stage.get(i,j);
        if(!b.any()){++empty;return;}
        missing+=3159-b.count();
        small+=b.count()>=3149;
        for(int x=0;x<3159;x++)freq[x]+=!b[x];
    });
    cerr<<"open pairs "<<g.left<<" with no conditional progress "<<empty
        <<" short by at most ten "<<small<<" total misses in partial pairs "<<missing<<endl;
    Vec ids(3159);iota(ids.begin(),ids.end(),0);
    sort(ids.begin(),ids.end(),[&](int i,int j){return freq[i]>freq[j];});
    for(int i=0;i<12;i++)cerr<<" "<<ids[i]<<":"<<freq[ids[i]];
    cerr<<endl;
}
int main(int argc,char**argv)try{
    need(argc==6,"baseline, cert, packing, data directory, output gaps");
    string path=string(argv[4])+"/";
    Engine e(argv[1],argv[3],true);
    cerr<<"after the star proof ";e.gaps.report();
    need(e.gaps.left==993668-684,"baseline");
    int joined=reduce(e.db,e.gaps);
    cerr<<"merged "<<joined<<" ";e.gaps.report();
    need(joined==4389,"mergers");
    broad(e,path+"wide.gz");
    need(e.gaps.left<100000,"wide pass too short");
    Full lib(e,listed(path+"menu.txt",10000,10000));
    lib.acquire(e,argv[2],argv[3],true);
    cerr<<"conditional profiles "<<lib.g.size()-920<<" t="<<seconds()<<endl;
    Union stage(e,lib);
    for(string name:{"b1.gz","b2.gz"}){
        Stream src(path+name,"rb");Record r;
        while(src.read(r))stage.add(r);
        src.close();stage.report();
    }
    e.apply(path+"r1.gz");
    summary(stage);
    if(string(argv[5])!="-")e.gaps.save(argv[5]);
}catch(const exception&ex){cerr<<"Rejected "<<ex.what()<<endl;return 1;}
