// Continue the positive checks from the 157 remaining pairs.
// Run supplement.cpp first and retain both files.
#include "pack.hpp"
using namespace move1;
void restoreTriples(Union& stage,const string& path){
    gzFile src=gzopen(path.c_str(),"rb");
    need(src,"triple list");
    for(auto& b:stage.pool)b.set();
    char line[128];int n=0;
    while(gzgets(src,line,sizeof line)){
        int i,j,t;string extra;
        istringstream input(line);
        need(bool(input>>i>>j>>t)&&!(input>>extra),"triple record");
        need(i>=0&&i<rows&&j>=0&&j<cols&&t>=0&&t<3159,"triple indices");
        auto& b=stage.get(i,j);need(b[t],"duplicate triple");
        b.reset(t);++n;
    }
    need(gzeof(src)&&gzclose(src)==Z_OK&&n==4493,"prior triples");
    for(auto& b:stage.pool){
        need(!b.all(),"empty residual row");
        stage.mass+=b.count();
    }
}
int main(int argc,char**argv)try{
    need(argc==5,"previous output, cert, packing, data");
    string prior=argv[1],path=string(argv[4])+"/";
    Engine e(prior,argv[3],true);
    need(e.gaps.left==157&&e.gaps.nrows==124&&e.gaps.ncols==33,"previous pairs");
    Full lib(e,{});
    Union stage(e,lib);restoreTriples(stage,prior+".triples.gz");
    auto twelve=small(argv[2],argv[3]);Shelf<6> blocks(twelve);
    Pack direct{stage,blocks};direct.read(path+"late.gz");
    need(e.gaps.left==0&&stage.complete==157&&stage.mass==157LL*3159,"unfinished pairs");
    for(const auto& set:stage.pool)need(set.all(),"unfinished triples");
    cout<<"PASS all 157 remaining pairs, all 4493 remaining triples"<<endl;
}catch(const exception&ex){cerr<<"Rejected "<<ex.what()<<endl;return 1;}
