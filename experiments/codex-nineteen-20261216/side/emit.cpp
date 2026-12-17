// Produce positive witnesses with the parity certificate's existing expander.
// The independent reader sees graphs and injections, never discovery scores.
#include <set>
#define PARITY_LIBRARY
#include "../../../certificates/erdos-743-parity/replay.cpp"
#include "../../../certificates/erdos-743-parity/upper.hpp"

Arr invert(const string& word) {
    need(word.size()==18,"wrong length");
    Arr where{};
    Mask used=0;
    for (int i=0;i<18;++i) {
        int j=word[i]-'A';
        need(0<=j && j<18 && !(used&bit(j)),"not a permutation");
        used|=bit(j);
        where[j]=i;
    }
    return where;
}

int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    need(argc==6,"need hosts, extra hosts, rectangles, rows and placements");
    ifstream hosts(argv[1]),add(argv[2]),routes(argv[3]),rows(argv[4]),extra(argv[5]);
    need(hosts && add && routes && rows && extra,"missing input");
    Proof p(15);
    p.load(hosts,{argv[2]});
    p.generate();
    p.check();
    p.write(cout);
    cout<<"PAIRS\n";
    Catalogue db(17);
    Rectangles cover(17,db,p.levels[13]);
    cover.root.erase(0,14);
    cover.root.add(0,17);
    set<int> active;
    int r;
    while (rows>>r) {
        const auto& t=db.tree[17].at(r);
        need(active.insert(r).second,"repeated row");
        cout<<"T "<<r;
        for (int v=0;v<17;++v) cout<<' '<<t.a[v];
        cout<<'\n';
    }
    need(rows.eof() && !active.empty(),"bad request list");
    // The complement of the selected rows is out of scope.
    auto& g=cover.fwd;
    for (int i=0;i<g.r;++i) if (!active.count(i)) {
        fill_n(g.covered.begin()+g.w*i,g.w,~Word(0));
        g.left[i]=0;
        g.open-=g.c;
    }
    cover.expand(routes,cout);
    need(routes.eof(),"incomplete route list");
    if (cover.backwards) g.transpose(cover.rev);
    cerr<<"products "<<cover.emitted<<" first "<<cover.first
        <<" second "<<cover.second<<" open "<<g.open<<endl;

    string line;
    while (getline(extra,line)) {
        istringstream f(line);
        int b,h;
        string hw,rw,bw,tail;
        need(bool(f>>r>>b>>h>>hw>>rw>>bw) && !(f>>tail),"bad placement");
        need(active.count(r) && b>=0 && b<g.c,"wrong pair");
        auto& cell=g.covered[r*g.w+b/64];
        Word flag=Word(1)<<(b%64);
        need(!(cell&flag),"redundant placement");
        const auto& lower=p.levels[13].at(h);
        need(lower.full && lower.graph.n<=18,"lower host");
        const Arr hm=invert(hw),rm=invert(rw),bm=invert(bw);
        Graph red,blue;
        auto upload=[](const Graph& t,const Arr& image,Graph& placed) {
            for (int i=0;i<t.n;++i) for (Mask m=t.a[i]&below(i);m;)
                placed.add(image[i],image[take(m)]);
        };
        upload(db.tree[17].at(r),rm,red);
        upload(db.tree[15].at(b),bm,blue);
        Graph end;
        upload(lower.graph,hm,end);
        for (int v=0;v<18;++v) {
            need(!(red.a[v]&blue.a[v]) && !(end.a[v]&(red.a[v]|blue.a[v])) &&
                 (red.a[v]|blue.a[v]|end.a[v])==cover.root.a[v],"wrong partition");
        }
        cout<<"D "<<lower.serial<<' ';
        for (int v=0;v<lower.graph.n;++v) cout<<labels[hm[v]];
        for (int v=0;v<18;++v) cout<<' '<<red.a[v];
        cout<<'\n';
        cell|=flag;
        --g.open;
    }
    need(extra.eof() && !g.open && cout.flush(),"unfinished");
} catch(const exception& e) {
    cerr<<e.what()<<'\n';
    return 1;
}
