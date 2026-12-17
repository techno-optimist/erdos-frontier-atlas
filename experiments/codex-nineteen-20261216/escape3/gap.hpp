#pragma once
#include "trees.hpp"
#include <zlib.h>
#include <random>
#include <sys/resource.h>
#include <unordered_set>

namespace move1 {
constexpr int rows=123867,cols=19320;
using Vec=vector<int>;
using Cells=vector<pair<int,int>>;
using U=uint64_t;
using Words=vector<U>;
U one(int i){return U(1)<<(i%64);}
int low(U m){return __builtin_ctzll(m);}
double seconds(){return double(clock())/CLOCKS_PER_SEC;}
long long memory(){struct rusage r;getrusage(RUSAGE_SELF,&r);return r.ru_maxrss;}
Graph root(){
    Graph h=half(18);h.erase(1,16);h.add(1,18);return h;
}
vector<Graph> lower14(const string& path){
    vector<Graph> list{half(14)};
    ifstream in(path+"/destinations.txt");string line;
    while(getline(in,line))if(line.substr(0,5)=="14 U "){
        Graph g;istringstream row(line.substr(5));Mask value;
        while(row>>value)g.a.at(g.n++)=value;
        need(g.edges()==49&&g.n<=16,"14 destination");
        list.push_back(g);
    }
    need(in.eof()&&list.size()==920,"order 14");
    return list;
}

struct Gaps {
    int width=(cols+63)/64;
    Vec a=Vec(rows),b=Vec(cols),idx=Vec(rows,-1);
    Words data;
    int left=0,nrows=0,ncols=0;
    explicit Gaps(const string& filename,bool star=true) {
        gzFile src=gzopen(filename.c_str(),"rb");
        need(bool(src),"missing gap file");
        auto read=[&](){
            int x=0;
            for(int z=0;z<=21;z+=7){
                int t=gzgetc(src);
                need(t>=0,"truncated list");
                x|=(t&127)<<z;
                if(t<128)return x;
            }
            throw runtime_error("bad list");
        };
        data.reserve(23500*width);
        for(int i=0;i<rows;i++){
            int len=read(),j=-1;
            for(int k=0;k<len;k++){
                j+=read()+1;
                need(j>=0&&j<cols,"col id");
                if(star&&!j)continue;
                if(!a[i]++){
                    idx[i]=int(data.size());
                    data.resize(data.size()+width);
                    ++nrows;
                }
                if(!b[j]++)++ncols;
                data[idx[i]+j/64]|=one(j);
                ++left;
            }
        }
        need(gzgetc(src)==-1&&gzclose(src)==Z_OK,"trailing data");
    }
    bool has(int i,int j)const{
        return a[i]&&bool(data[idx[i]+j/64]&one(j));
    }
    bool remove(int i,int j){
        if(!has(i,j))return false;
        data[idx[i]+j/64]^=one(j);
        --left;
        if(!--a[i])--nrows;
        if(!--b[j])--ncols;
        return true;
    }
    template<class F>void each(F visit)const{
        for(int i=0;i<rows;i++)if(a[i]){
            for(int w=0;w<width;w++)for(U x=data[idx[i]+w];x;x&=x-1)visit(i,64*w+low(x));
        }
    }
    Cells pairs()const{
        Cells list;
        list.reserve(left);
        each([&](int i,int j){list.emplace_back(i,j);});
        need(int(list.size())==left,"bad count");
        return list;
    }
    void report()const{
        cerr<<left<<" open R="<<nrows<<" B="<<ncols<<" ";
        cerr<<"t="<<seconds()<<" RSS="<<memory()<<endl;
    }
    void save(const string& file)const{
        gzFile out=gzopen(file.c_str(),"wb9");
        need(bool(out),"opening list");
        auto write=[&](int v){while(v>127){gzputc(out,(v&127)|128);v>>=7;}gzputc(out,v);};
        for(int i=0;i<rows;i++){
            write(a[i]);
            if(!a[i])continue;
            int prev=-1;
            for(int w=0;w<width;w++)for(U x=data[idx[i]+w];x;x&=x-1){
                int j=64*w+low(x);
                write(j-prev-1);prev=j;
            }
        }
        need(gzclose(out)==Z_OK,"output");
    }
};

void inspect(const Catalogue& db,const Gaps& gaps){
    auto show=[&](const Vec& list,int n){
        Vec order(list.size());
        iota(order.begin(),order.end(),0);
        sort(order.begin(),order.end(),[&](int i,int j){return list[i]>list[j];});
        for(int i=0;i<25&&list[order[i]];i++){
            const auto& t=db.tree[n][order[i]];
            cout<<n<<" #"<<order[i]<<" "<<list[order[i]]<<" gaps";
            for(int j=0;j<n;j++)if(t.degree(j)>1){
                cout<<" "<<j<<"("<<t.degree(j)<<")";
                for(Mask m=t.a[j];m;){int v=take(m);if(v>j&&t.degree(v)>1)cout<<','<<v;}
            }
            cout<<"\n";
        }
        for(int z:{1,10,100,500,1000,2500,5000}){
            int count=0,sum=0;
            for(int i:list)if(i>=z){++count;sum+=i;}
            cout<<" >= "<<z<<" "<<count<<" labels, "<<sum<<" cells\n";
        }
    };
    show(gaps.a,18);show(gaps.b,16);
}
}
