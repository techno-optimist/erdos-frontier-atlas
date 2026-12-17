#include "rect3.hpp"
#include "merge3.hpp"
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
        if(n%2000==0||n==50||find(ends.begin(),ends.end(),n)!=ends.end()){
            cerr<<"wide "<<n<<" hits "<<check.hits<<" ";e.gaps.report();
        }
    }
    source.close();
    need(n==ends.back(),"wide record count");
}

int main(int argc,char**argv)try{
    need(argc==5,"previous gaps, packing, broad list, output gaps");
    Engine e(argv[1],argv[2],true);
    e.gaps.report();
    reduce3(e);
    broad(e,argv[3]);
    if(string(argv[4])!="-")e.gaps.save(argv[4]);
}catch(const exception&ex){cerr<<ex.what()<<endl;return 1;}
