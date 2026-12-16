// Extend the 7,481 open pairs in the move-I replay.
// The checkpoint must be recomputed with tally.cpp before this program.
#include "pack.hpp"
#include "merge14.hpp"
#include "suffix.hpp"
using namespace move1;

void addConditional(Union& stage,const string& path){
    Stream source(path,"rb");
    Record r;
    while(source.read(r))stage.add(r);
    source.close();stage.report();
}

int main(int argc,char**argv)try{
    need(argc==6||argc==7,"checked gaps, cert, packing, data, output, [broom allowance]");
    ProfileCheck filter;
    if(argc==7){
        filter.missing=stoi(argv[6]);
        need(filter.missing>=1&&filter.missing<=3,"broom allowance");
    }
    string path=string(argv[4])+"/";
    Engine e(argv[1],argv[3],true);
    need(e.gaps.left==7481&&e.gaps.nrows==1595&&e.gaps.ncols==2209,"prior gaps");
    filter.restrictToBrooms(e);
    e.apply(path+"pins.gz");
    Full lib(e,listed(path+"menu.txt",10000,10000));
    lib.acquire(e,argv[2],argv[3],true);
    Union stage(e,lib);
    for(string file:{"b1.gz","b2.gz","changes.gz"})addConditional(stage,path+file);
    auto lower=small(argv[2],argv[3]);Shelf<6> options(lower);
    Cross transfers{stage,options,filter};transfers.read(path+"transfers.gz");
    Pack pack{stage,options,filter};pack.read(path+"third.gz");
    if(filter.missing<0)merge14(stage);
    auto list=tenHosts(argv[2],argv[3]);Shelf<5> shortList(list);
    ByTwelve last{stage,shortList,filter};last.read(path+"suffix.gz");
    string output=argv[5];
    gzFile detailed=nullptr;
    if(output!="-"){
        detailed=gzopen((output+".triples.gz").c_str(),"wb9");
        need(detailed,"triple output");
    }
    long long missing=0,empty=0;
    e.gaps.each([&](int i,int j){
        auto& b=stage.get(i,j);
        need(!b.all(),"uncounted completion");
        missing+=3159-b.count();
        empty+=b.none();
        if(detailed)for(int t=0;t<3159;t++)if(!b[t])
            need(gzprintf(detailed,"%d %d %d\n",i,j,t)>0,"triple record");
    });
    cerr<<"missing pairs "<<e.gaps.left<<" empty "<<empty<<" missing triples "<<missing<<endl;
    if(detailed){
        need(gzclose(detailed)==Z_OK,"triple close");
        e.gaps.save(output);
    }
}catch(const exception&ex){cerr<<"Rejected "<<ex.what()<<endl;return 1;}
