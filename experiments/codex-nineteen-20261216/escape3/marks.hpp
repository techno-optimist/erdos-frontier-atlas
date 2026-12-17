#pragma once
#include "gap.hpp"
#include "join.hpp"
#define PARITY_LIBRARY
#include "replay.cpp"
#include "paired18.hpp"

namespace move1 {
struct Record {
    Graph g;
    int first=0,id=-1;
    int gain=0;
    Vec left,right;
};
struct Stream {
    gzFile f;
    unsigned char buf[23]{};
    Stream(const string& file,const char* type):f(gzopen(file.c_str(),type)){need(f,"stream open");}
    void write(const Record& r) {
        fill(buf,buf+23,0);
        int p=0;
        for(int i=0;i<19;i++)for(int j=0;j<i;j++,++p)
            if(r.g.a[i]&bit(j))buf[p/8]|=1<<(p%8);
        need(r.id>=0&&r.id<920,"child ID");
        buf[21]|=((r.first==18)<<3)|((r.id&15)<<4);
        buf[22]=128+(r.id>>4);
        need(gzwrite(f,buf,23)==23,"write");
    }
    bool read(Record& r) {
        int n=gzread(f,buf,23);
        if(!n)return false;
        need(n==23&&(buf[22]&192)==128,"record format");
        r={};
        int p=0;
        for(int i=0;i<19;i++)for(int j=0;j<i;j++,++p)
            if(buf[p/8]&(1<<(p%8)))r.g.add(i,j);
        r.first=buf[21]&8?18:16;
        r.id=(buf[21]>>4)|((buf[22]&63)<<4);
        return true;
    }
    long long size()const{return gzoffset(f);}
    void close(){need(gzclose(f)==Z_OK,"stream close");}
};

int reduce(const Catalogue& db,Gaps& g) {
    vector<Matches> pa,pb;
    for(auto&t:db.tree[18])pa.push_back(demand(t,16));
    for(auto&t:db.tree[16])pb.push_back(supply(t));
    auto before=g.left;
    g.each([&](int i,int j){if(pa[i].accepts(pb[j]))g.remove(i,j);});
    return before-g.left;
}

struct Engine {
    const Graph h=root();
    const Catalogue db{18};
    vector<Graph> bank;
    Gaps gaps;
    Vec usedA=Vec(rows),usedB=Vec(cols);
    int round=0;
    long long visits[2]{};
    bool checked;
    explicit Engine(const string& src,const string& path,bool verify=false):
        bank(lower14(path)),gaps(src),checked(verify){}
    void measure(Record& r) {
        int k=r.first;
        const Graph& m=r.g;
        const Graph& child=bank.at(r.id);
        need(k==16||k==18,"wrong kind");
        if(checked)need(m.edges()==82-k,"middle edges");
        r.left.clear();r.right.clear();
        ++round;
        auto collect=[&](int d,int i,const Arr& image, const Graph& host, const Graph& piece){
            auto& v=d==18?usedA:usedB;
            auto& num=d==18?gaps.a:gaps.b;
            if(v[i]==round||!num[i])return;
            v[i]=round;
            if(checked)need(db.id[d].at(shape(paired::subtract(host,piece,image),d))==i,"remainder");
            (d==18?r.left:r.right).push_back(i);
        };
        auto a=[&](int i,const Arr& image){++visits[0];collect(k,i,image,h,m);};
        auto b=[&](int i,const Arr& image){++visits[1];collect(34-k,i,image,m,child);};
        Embeddings(h,m,k,db,a).run();
        if(r.left.empty()&&r.right.empty()){r.gain=0;return;}
        Embeddings(m,child,34-k,db,b).run();
        r.gain=0;
        for(int i:r.left)for(int j:r.right)r.gain+=gaps.has(i,j);
    }
    int mark(Record& r) {
        int n=0;
        for(int i:r.left)for(int j:r.right)n+=gaps.remove(i,j);
        return n;
    }
    Graph away(const Graph& color)const{
        Graph g=h;
        for(int i=0;i<19;i++)for(Mask m=color.a[i]&below(i);m;)g.erase(i,take(m));
        Arr p;
        return g.sorted(p);
    }
    Record choose(const Graph& red,const Graph& blue,int id){
        Record a{away(red),18,id},b{away(blue),16,id};
        measure(a);measure(b);
        return a.gain>=b.gain?std::move(a):std::move(b);
    }
    int apply(const string& file) {
        Stream in(file,"rb");Record r;int n=0,old=gaps.left;
        while(in.read(r)){
            measure(r);
            mark(r);
            ++n;
        }
        in.close();
        cerr<<"replayed "<<n<<" gained "<<old-gaps.left<<" ";
        gaps.report();
        return n;
    }
};
}
