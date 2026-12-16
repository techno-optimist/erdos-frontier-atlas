// Witness producer for H_18 with its second request fixed to the star.
#define PARITY_LIBRARY
#include "replay.cpp"
#include <unordered_set>

// Use extra level-14 blocks in addition to all of the old ones. None
// needs to meet every request on its own. The checker reads actual maps.
void extend(Proof& proof,istream& in) {
    string line;
    while (getline(in,line)) {
        istringstream row(line);
        Graph g;
        string token;
        while (row>>token && token!=":") {
            need(g.n<16,"too many labels");
            g.a[g.n++]=number(token);
        }
        need(token==":" && g.n>=14 && g.edges()==49,"bad extra block");
        auto& state=proof.levels[14].emplace_back(g,false,proof.db.tree[14].size());
        while (row>>token) {
            int z=number(token);
            const auto& child=proof.levels[12].at(z);
            auto add=[&](int t,const Arr& pos) {
                if (!state.moves[t].empty()) return;
                string map;
                for (int j=0;j<child.graph.n;++j) map+=labels[pos[j]];
                state.moves[t].push_back({z,map});
            };
            Embeddings(g,child.graph,14,proof.db,add).run();
        }
    }
    int id=0;
    for (int k=0;k<=16;++k) for (auto& state:proof.levels[k]) state.serial=id++;
}

// P attaches a pendant two-edge path to an arbitrary tree of order 16.
void paths(const Catalogue& db,vector<int>& seen,ostream& out) {
    for (const Graph& base:db.tree[16]) {
        string word;
        for (int j=1;j<16;++j) word+=labels[first(base.a[j])];
        for (int v=0;v<16;++v) {
            Graph t=base;
            t.add(v,16);
            t.add(16,17);
            int i=db.id[18].at(shape(t,18));
            if (seen[i]==-1) out<<"P "<<word<<labels[v]<<"\n";
            seen[i]=-2;
        }
    }
}

// L specifies a copy of the 14-block in H_16, leaving a tree. Attach a
// leaf to vertex zero and another to v. Keep one witness per shape and
// destination except when a pendant path has already proved that shape.
void leaves(Proof& proof,const Catalogue& db,vector<int>& seen,ostream& out) {
    const Graph root=half(16);
    for (const auto& state:proof.levels[14]) {
        const Graph& g=state.graph;
        auto visit=[&](int,const Arr& pos) {
            Graph tree=root;
            for (int j=0;j<g.n;++j) for (Mask m=g.a[j]&below(j);m;)
                tree.erase(pos[j],pos[take(m)]);
            tree.add(0,16);
            for (int v=0;v<16;++v) {
                if (tree.degree(v)==1) continue;
                Graph t=tree;
                t.add(v,17);
                bool path=false;
                for (int j=0;j<16;++j)
                    if (t.degree(j)==1 && t.degree(first(t.a[j]))==2) path=true;
                if (path) continue;
                int i=db.id[18].at(shape(t,18));
                if (seen[i]==-2 || seen[i]==state.serial) continue;
                seen[i]=state.serial;
                out<<"L "<<state.serial<<" ";
                for (int j=0;j<g.n;++j) out<<labels[pos[j]];
                out<<" "<<v<<"\n";
            }
        };
        Embeddings(root,g,16,proof.db,visit).run();
    }
}

int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    need(argc==4,"usage: leaves18 HOSTS EXTRA16 LEAVES18");
    ifstream source(argv[1]),extra(argv[3]);
    need(source && extra,"missing file");
    Proof p(16);
    p.load(source,{argv[2]});
    p.generate();
    p.check();
    extend(p,extra);
    p.write(cout);
    cout<<"LEAVES\n";
    Catalogue db(18);
    vector<int> seen(db.tree[18].size(),-1);
    paths(db,seen,cout);
    leaves(p,db,seen,cout);
    return 0;
} catch (const exception& e) {
    cerr<<"Rejected: "<<e.what()<<"\n";
    return 1;
}
