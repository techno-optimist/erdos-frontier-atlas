#pragma once
#include "splits.hpp"
namespace move1 {

// One reproducible row per surviving pair. The pair list itself uses
// the existing gap format, and establishes the order of these rows.
void write3(Union& stage,const string& path){
    auto& gaps=stage.e.gaps;
    gaps.save(path);
    gzFile out=gzopen((path+".bits.gz").c_str(),"wb9");
    need(out,"opening support sets");
    gaps.each([&](int i,int j){
        unsigned char data[400]{};
        data[0]=i&255;data[1]=(i>>8)&255;data[2]=i>>16;
        data[3]=j&255;data[4]=j>>8;
        auto& b=stage.get(i,j);
        need(!b.all(),"unexpected complete pair");
        for(int t=0;t<3159;t++)if(b[t])data[5+t/8]|=1<<(t%8);
        need(gzwrite(out,data,400)==400,"writing support sets");
    });
    need(gzclose(out)==Z_OK,"closing support sets");
}

void read3(Union& stage,const string& path){
    gzFile in=gzopen((path+".bits.gz").c_str(),"rb");
    need(in,"opening support sets");
    stage.e.gaps.each([&](int i,int j){
        unsigned char data[400];
        need(gzread(in,data,400)==400,"reading support sets");
        need(i==data[0]+256*data[1]+65536*data[2]&&j==data[3]+256*data[4],"wrong pair order");
        need(data[399]<128,"unused bit");
        auto& b=stage.get(i,j);need(b.none(),"repeated pair");
        for(int t=0;t<3159;t++)if(data[5+t/8]&(1<<(t%8)))b.set(t);
        need(!b.all(),"complete pair in residual list");
        stage.mass+=b.count();
    });
    need(gzgetc(in)==-1&&gzclose(in)==Z_OK,"trailing support data");
}

void summarize3(Union& stage){
    auto& gaps=stage.e.gaps;
    long long triples=0;
    int empty=0,tiny=0;
    gaps.each([&](int i,int j){
        auto& shapes=stage.get(i,j);
        triples+=3159-shapes.count();
        empty+=shapes.none();
        tiny+=shapes.count()>=3149;
    });
    cerr<<"unresolved pairs "<<gaps.left<<" triples "<<triples<<" empty "<<empty<<" short by at most ten "<<tiny<<endl;
    stage.report();
}
}
