// Reuse the H18 instructions with the first placement in E3.
#include <zlib.h>
#include <sys/resource.h>
#include "trees.hpp"
#include "paired18.hpp"

Graph moved(int n) {
    Graph g=half(n);
    if(n==18){g.erase(15,1);g.add(18,1);}
    return g;
}
constexpr int R=123867,C=19320;
constexpr int W=(C+63)/64,Q=(R+63)/64;
uint64_t last64(int n){return n%64?(uint64_t(1)<<(n%64))-1:~uint64_t(0);}

namespace paired {
struct Compact {
    const Catalogue& db;
    const vector<Graph>& bank;
    const Graph root=moved(18);
    Words data,active,pending,hit;
    IDs remaining;
    uint64_t open=uint64_t(R)*C,first=0,second=0;
    int rows=R;
    int k=0;
    Graph g;
    IDs init,used;
    Compact(const Catalogue& cat,const vector<Graph>& lower):
        db(cat),bank(lower),data(R*W),active(Q,~uint64_t(0)),remaining(R,C){
        need(db.tree[18].size()==R&&db.tree[16].size()==C&&root.edges()==81,"inventory");
        active.back()=last64(R);
    }
    void start(const Graph& h,int size){
        need(!k&&(size==16||size==18)&&h.n>=34-size&&h.n<=18&&h.edges()==82-size,"middle");
        k=size;g=h;init.clear();
    }
    void place_first(const Arr& image){
        ++first;
        int i=db.id[k].at(shape(subtract(root,g,image),k));
        if(k==16||remaining[i])init.push_back(i);
    }
    bool prepare(){
        if(k==18){
            pending.assign(W,0);
            for(int row:init)for(int j=0;j<W;j++)pending[j]|=~data[row*W+j];
            pending.back()&=last64(C);
        } else pending=active;
        hit.assign(pending.size(),0);
        return !init.empty();
    }
    bool needed(int id)const{return ((pending[id/64]&~hit[id/64])>>(id%64))&1;}
    void place_second(int j,const Arr& image){
        ++second;
        int i=db.id[34-k].at(shape(subtract(g,bank.at(j),image),34-k));
        hit[i/64]|=uint64_t(1)<<(i%64);
    }
    void shortcut(){
        need(k==18&&g.n==16&&g.a==half(16).a,"shortcut");
        hit=pending;
    }
    void cover(int i,const Words& cols){
        auto* row=data.data()+i*W;
        int add=0;
        if(used.size()<=W/2){
            for(int j:used){add+=__builtin_popcountll(cols[j]&~row[j]);row[j]|=cols[j];}
        } else {
            for(int j=0;j<W;j++){add+=__builtin_popcountll(cols[j]&~row[j]);row[j]|=cols[j];}
        }
        if(!add)return;
        open-=add;
        remaining[i]-=add;
        if(!remaining[i]){active[i/64]&=~(uint64_t(1)<<(i%64));--rows;}
    }
    void finish(){
        used.clear();
        if(k==18){
            for(int j=0;j<W;j++)if(hit[j])used.push_back(j);
            if(used.size())for(int i:init)cover(i,hit);
        } else {
            Words bits(W);
            for(int i:init)bits[i/64]|=uint64_t(1)<<(i%64);
            for(int j=0;j<W;j++)if(bits[j])used.push_back(j);
            for(int j=0;j<Q;j++)for(auto b=hit[j];b;b&=b-1)cover(64*j+__builtin_ctzll(b),bits);
        }
        k=0;
    }
    void report(int count){
        struct rusage r;getrusage(RUSAGE_SELF,&r);
        cerr<<count<<" "<<open<<" missing "<<rows<<" incomplete rows, first "<<first<<" second "<<second
            <<" t="<<double(clock())/CLOCKS_PER_SEC<<" rss="<<r.ru_maxrss<<endl;
    }
    void emit(const string& filename){

        gzFile out=gzopen(filename.c_str(),"wb9");
        need(bool(out),"open result");
        auto write=[&](unsigned x){
            while(x>=128){
                need(gzputc(out,(x&127)|128)>=0,"write result");
                x>>=7;
            }
            need(gzputc(out,x)>=0,"write result");
        };
        unsigned long long total=0;
        vector<int> cols(C);
        for(int i=0;i<R;i++){
            write(remaining[i]);
            if(!remaining[i])continue;
            int prev=-1;
            for(int j=0;j<W;j++){
                auto b=~data[i*W+j];
                if(j==W-1)b&=last64(C);
                for(;b;b&=b-1){
                    int y=j*64+__builtin_ctzll(b);
                    ++cols[y];
                    write(y-prev-1);prev=y;++total;
                }
            }
        }
        need(gzclose(out)==Z_OK&&total==open,"cell count");
        cerr<<"star "<<cols[0]<<" complete columns "<<count(cols.begin(),cols.end(),0)<<endl;
    }
};
}
#define half moved
#define Reviewer Compact
#define PAIRED_LIBRARY
#include "crossing.cpp"
#undef half
#undef Reviewer

int main(int argc,char**argv)try{
    need(argc==3,"packing directory and output");
    string folder=string(argv[1])+"/";
    stringstream bank;
    Graph h=half(14);
    for(int i=0;i<h.n;i++)bank<<h.a[i]<<' ';
    bank<<'\n';
    string line;
    ifstream src(folder+"destinations.txt");
    while(getline(src,line))if(line.substr(0,5)=="14 U ")bank<<line.substr(5,line.find(':')-5)<<'\n';
    paired::Generator gen(bank);
    paired::Compact grid(gen.trees,gen.lower);grid.report(0);
    int n=0;
    for(string file:{"crossing","continued","deeper","harder"}){
        ifstream in(folder+file+".txt");
        while(getline(in,line)){
            if(line.empty()||(line[0]!='X'&&line[0]!='Y'))continue;
            gen.process(line[0]=='X'?18:16,line,grid);
            if(++n%5000==0||n==5)grid.report(n);
        }
        need(in.eof(),"file read");
        grid.report(n);
    }
    need(n==155457,"count");
    grid.emit(argv[2]);
}catch(const exception& e){cerr<<"Rejected "<<e.what()<<endl;return 1;}
