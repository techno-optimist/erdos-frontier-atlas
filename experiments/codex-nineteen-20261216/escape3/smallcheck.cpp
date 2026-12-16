#include "spread16.hpp"
#include "starparts.hpp"

// Check whether the remainder is a copy of a given universal 12-destination.
struct Same {
    const Graph& a;
    const Graph& b;
    Arr image{};
    bool search(int depth,Mask available){
        if(depth==a.n)return true;
        for(Mask choices=available;choices;){
            int x=take(choices);
            if(a.degree(depth)!=b.degree(x))continue;
            bool ok=true;
            for(int i=0;i<depth;i++)
                if(bool(a.a[depth]&bit(i))!=bool(b.a[x]&bit(image[i])))ok=false;
            if(!ok)continue;
            image[depth]=x;
            if(search(depth+1,available^bit(x)))return true;
        }
        return false;
    }
    bool run(){return a.n==b.n&&search(0,below(b.n));}
};

void extra(Smaller& test,const vector<Graph>& low,const string& path){
    gzFile in=gzopen(path.c_str(),"rb");need(in,"split list");
    Spread16 refine(test,low);
    unsigned char data[15];int bytes=0,count=0;
    while((bytes=gzread(in,data,15))){
        need(bytes==15&&data[12]<243,"split record");++count;
        int mode=data[12]/81;data[12]%=81;
        for(int i=0;i<12;i++)need(data[i]<243,"split digits");
        Graph a,b,g;
        int pos=0;
        for(int x=0;x<17;x++)for(Mask m=test.h.a[x]&below(x);m;){
            int y=take(m);auto& v=data[pos++/5];
            (v%3==1?a:v%3==2?b:g).add(x,y);v/=3;
        }
        need(pos==64&&a.edges()==15&&b.edges()==13&&g.edges()==36,"split sizes");
        int i=test.db.id[16].at(shape(a,16)),j=test.db.id[14].at(shape(b,14));
        int destination=data[13]+256*data[14];Arr order;
        Graph child=g.sorted(order);
        need(Same{low.at(destination),child}.run(),"unmatched 12-block");
        refine.apply(i,j,a,b,destination,mode);
    }
    need(gzclose(in)==Z_OK,"split list close");
    cerr<<"splits "<<count<<" ";test.report("after splits");
}
int main(int argc,char**argv)try{
    need(argc==5,"certificate directory, packing directory, earlier star list, working directory");
    Catalogue db(16);
    Bank bank(string(argv[1])+"/",string(argv[2])+"/",argv[3]);
    auto low=small(argv[1],argv[2]);
    Smaller test{db};test.apply(bank,low);
    string folder=string(argv[4])+"/";
    extra(test,low,folder+"splits16.gz");
    auto ten=tenHosts(argv[1],argv[2]);Shelf<5> menu(ten);
    map<int,Small> requests;
    starparts(16,db,folder+"stars16.txt",[&](int i,const Graph& rest){
        Depth12 work{rest,db,menu,true};work.run();
        requests[i]|=work.have;
    });
    for(auto& [i,bs]:requests)if(bs.all())test.have[i].set(0);
    test.report("after 14-star");
    for(auto& b:test.have)need(b.all(),"incomplete order 16");
    cout<<"PASS changed order 16"<<endl;
}catch(const exception&ex){cerr<<"Rejected "<<ex.what()<<endl;return 1;}
