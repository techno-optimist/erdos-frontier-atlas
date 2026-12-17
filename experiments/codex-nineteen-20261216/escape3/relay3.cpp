#include "covered16.hpp"
#include "rect3.hpp"

void replay(Engine& e,const string& path){
    Add check{e};Trie trie;
    for(int i=0;i<int(e.bank.size());i++)trie.add(e.bank[i],i);
    int n=0;
    Stream source(path,"rb");
    Record r;
    while(source.read(r)){
        if(check.init(r))FindSecond(r.g,34-r.first,e.db,trie,check).run();
        if(++n%5000==0){cerr<<"new broad "<<n<<" ";e.gaps.report();}
    }
    source.close();
    cerr<<"broad records "<<n<<" hits "<<check.hits<<" ";e.gaps.report();
}

int main(int argc,char**argv)try{
    need(argc>=5,"prior, packing directory, proof directory, output, [Bpath or Npath]");
    Engine e(argv[1],argv[2],true);
    string folder=string(argv[3])+"/";
    e.gaps.report();
    if(string(argv[3])!="-"){
        covered16(e);
        e.apply(folder+"r1.gz");
        e.apply(folder+"pins.gz");
    }
    for(int i=5;i<argc;i++){
        string p=argv[i];need(p.size()>1&&(p[0]=='B'||p[0]=='N'),"replay type");
        if(p[0]=='B')replay(e,p.substr(1));
        else e.apply(p.substr(1));
    }
    if(getenv("INSPECT"))inspect(e.db,e.gaps);
    if(string(argv[4])!="-")e.gaps.save(argv[4]);
}catch(const exception&ex){cerr<<"Rejected "<<ex.what()<<endl;return 1;}
