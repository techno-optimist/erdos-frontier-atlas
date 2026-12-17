#include "e3host.hpp"
#include "pool3.hpp"
#include "pack.hpp"
using namespace move1;

int main(int argc,char**argv)try{
    need(argc>=7,"prior, certificate directory, packing directory, proof directory, output, lists");
    Engine e(argv[1],argv[3],true);
    string dir=string(argv[4])+"/";
    bool conditional=false;
    for(int i=6;i<argc;i++)conditional|=argv[i][0]=='C';
    Full lib(e,conditional?listed(dir+"menu.txt",10000,10000):vector<Graph>{});
    if(conditional){
        need(lib.g.size()==1332,"conditional inventory");
        lib.acquire(e,argv[2],argv[3],true);
    }
    auto low=small(argv[2],argv[3]);Shelf<6> choices(low);
    Union stage(e,lib);
    read3(stage,argv[1]);summarize3(stage);
    for(int k=6;k<argc;k++){
        string name=argv[k];
        need(name.size()>1,"missing list");
        if(name[0]=='C'){
            Stream source(name.substr(1),"rb");
            Record r;
            while(source.read(r))stage.add(r);
            source.close();
        }else if(name[0]=='P'){
            Pack reader{stage,choices};reader.read(name.substr(1));
        }else throw runtime_error("unknown list");
        summarize3(stage);
    }
    if(string(argv[5])!="-")write3(stage,argv[5]);
}catch(const exception&ex){cerr<<"Rejected "<<ex.what()<<endl;return 1;}
