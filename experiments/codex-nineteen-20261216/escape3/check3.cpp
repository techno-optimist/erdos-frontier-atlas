#include "carry3.hpp"
#include "merge14.hpp"
#include "pool3.hpp"
using namespace move1;

void middle(Union& stage,const string& name){
    Stream source(name,"rb");
    Record r;
    while(source.read(r))stage.add(r);
    source.close();
    stage.report();
}

int main(int argc,char**argv)try{
    need(argc==6,"prior, certificate directory, packing directory, proof directory, output");
    Engine e(argv[1],argv[3],true);
    string dir=string(argv[4])+"/";
    Full lib(e,listed(dir+"menu.txt",10000,10000));
    need(lib.g.size()==1332,"conditional inventory");
    lib.acquire(e,argv[2],argv[3],true);
    auto low=small(argv[2],argv[3]);Shelf<6> choices(low);
    e.gaps.report();
    Union stage(e,lib);
    merge14(stage);
    for(string name:{"b1.gz","b2.gz","changes.gz"})middle(stage,dir+name);
    Carry imported(stage,choices);
    imported.read(dir+"transfers.gz",false);
    imported.read(dir+"third.gz",true);
    imported.read(dir+"late.gz",true);
    summarize3(stage);
    if(string(argv[5])!="-")write3(stage,argv[5]);
}catch(const exception&ex){cerr<<"Rejected "<<ex.what()<<endl;return 1;}
