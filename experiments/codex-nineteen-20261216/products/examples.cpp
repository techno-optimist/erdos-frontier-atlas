// Export eight actual images per side of the last three products of
// small.txt. This needs the small graph operations, not the pair grid.
#define PARITY_LIBRARY
#include "../../../certificates/erdos-743-parity/replay.cpp"
#include "images.hpp"
#include <cmath>

namespace {
struct Example {
    int tree,dest;
    string word;
    array<int,5> features{};
};

Example example(const Graph& g,int tree,int dest,const Arr& p,int size) {
    Example e{tree,dest,""};
    for (int i=0;i<size;++i) e.word+=labels[p[i]];
    int diam=0,leaves=0,hub=0,second=0,two=0;
    for (int i=0;i<g.n;++i) {
        int d=g.degree(i);
        leaves+=d==1;
        two+=d==2;
        if (d>hub) { second=hub; hub=d; }
        else second=max(second,d);
        Mask layer=bit(i),seen=layer;
        int depth=-1;
        while (layer) {
            ++depth;
            Mask next=0;
            while (layer) next|=g.a[take(layer)];
            layer=next&~seen;
            seen|=layer;
        }
        diam=max(diam,depth);
    }
    e.features={diam,leaves,hub,second,two};
    return e;
}

// Keep visually different shapes, breaking ties by catalogue and bank order.
vector<Example> select(map<int,Example>& choices) {
    vector<Example> out;
    while (out.size()<8) {
        int score=-1,which=-1;
        for (const auto& [i,x]:choices) {
            int value=out.empty()?x.features[0]:10000;
            for (const auto& y:out) {
                int dist=0;
                for (int j=0;j<5;++j) dist+=abs(x.features[j]-y.features[j]);
                value=min(value,dist+(x.dest!=y.dest));
            }
            if (value>score) { score=value; which=i; }
        }
        need(which>=0,"insufficient examples");
        out.push_back(choices.at(which));
        choices.erase(which);
    }
    return out;
}

vector<Example> gather(const Graph& top,const vector<Graph>& bank,int order,const Catalogue& db) {
    map<int,Example> choices;
    for (int z=0;z<int(bank.size());++z) {
        const Graph& g=bank[z];
        auto hit=[&](int i,const Arr& image) {
            if (!choices.count(i))
                choices[i]=example(db.tree[order][i],i,z,image,g.n);
        };
        Embeddings(top,g,order,db,hit).run();
    }
    return select(choices);
}

void row(const string& seed,const products::Bank& bank,const Catalogue& db,set<int>& used) {
    Graph base=half(19),h=base;
    need(seed.size()==19,"seed length");
    int k=0;
    for (int i=0;i<19;++i) if (seed[i]!='-') {
        int j=int(string(labels).find(seed[i]));
        need(j>=0 && j<19,"label");
        ++k;
        if (i!=j) {
            need(h.a[i]&bit(j),"missing edge");
            h.erase(i,j);
        }
    }
    Arr p;
    Graph mid=h.sorted(p);
    need((k==17 || k==19) && mid.edges()==91-k,"seed");
    auto outer=gather(base,{mid},k,db);
    auto inner=gather(mid,bank.pieces,36-k,db);
    cout<<"{\"seed\":\""<<seed<<"\",\"outer\":[";
    for (int i=0;i<8;++i) cout<<(i?",\"":"\"")<<outer[i].word<<"\"";
    cout<<"],\"inner\":[";
    for (int i=0;i<8;++i) {
        int z=inner[i].dest;
        used.insert(z);
        cout<<(i?",[":"[")<<z<<",\""<<inner[i].word<<"\"]";
    }
    cout<<"]}";
}
}

int main(int argc,char**argv) try {
    need(argc==3,"usage: examples small.txt ../destinations/bank120.txt");
    ifstream in(argv[1]);
    string seed;
    need(bool(in>>seed),"first seed");
    Catalogue db(19);
    products::Bank bank(argv[2]);
    set<int> used;
    cout<<"const EXAMPLES={\"cases\":[";
    for (int i=0;i<3;++i) {
        need(bool(in>>seed),"missing seed");
        if (i) cout<<",";
        row(seed,bank,db,used);
    }
    cout<<"],\"bank\":{";
    bool sep=false;
    for (int z:used) {
        if (sep) cout<<",";
        sep=true;
        cout<<"\""<<z<<"\":[";
        const auto& g=bank.pieces[z];
        for (int i=0;i<g.n;++i) cout<<(i?",":"")<<g.a[i];
        cout<<"]";
    }
    cout<<"}};\n";
} catch (const exception& e) {
    cerr<<"REJECT "<<e.what()<<'\n';
    return 1;
}
