// Generate the small-side witnesses for shift19.md from the 920 checked
// order-14 graphs. The Python reader checks all placements and coverage.
#define PAIRED_LIBRARY
#include "crossing.cpp"
#include <bitset>

namespace {
using Row=bitset<19320>;

int digit(char c) {
    auto at=string(labels).find(c);
    need(at<18,"bad digit");
    return int(at);
}

Graph residual(const string& mode,const string& word,Graph& first) {
    Graph g=half(18);
    if (mode!="X") {
        need(mode.size()==2,"bad host");
        g.erase(0,17);
        g.add(digit(mode[1]),17);
        if (mode[0]!='a') {
            g.erase(0,1);
            g.add(digit(mode[0]),17);
        }
    }
    need(word.size()==18 && word[0]=='0',"bad tree word");
    for (int i=1;i<18;i++) {
        int j=digit(word[i]);
        need(g.a[i]&bit(j),"missing edge");
        g.erase(i,j);
        first.add(i,j);
    }
    return g;
}

// Insert the seven-vertex clique, then the remaining independent vertices
// in the order of the shared trie. Equal columns and twin vertices only
// need one ordering when searching for witnesses.
struct Search {
    const paired::Trie& trie;
    const Catalogue& trees;
    Row& seen;
    Graph g;
    Arr back{},at{};
    Mask earlier[18]{},neighbors[128]{},options[128]{},eligible[7]{};
    int hits=0;

    void offer(const paired::Trie::Node& node,int depth) {
        Code c=shape(g,16);
        if (!c) return;
        int j=trees.id[16].at(c);
        if (seen[j]) return;
        seen.set(j);
        string image(depth,'-');
        for (int i=0;i<depth;i++) image[node.perm[i]]=labels[back[at[i]]];
        cout<<"S "<<node.id<<" "<<image<<"\n";
        ++hits;
    }

    void side(int depth,int index,Mask free,int slack,Mask previous,int least) {
        auto& node=trie.nodes[index];
        if (node.id>=0) offer(node,depth);
        for (auto e:node.edges) {
            Mask possible=free&options[e.mask];
            if (e.mask==previous) possible&=~below(least);
            while (possible) {
                int v=take(possible);
                if (earlier[v]&free) continue;
                Mask adj=neighbors[e.mask];
                int cost=adj==g.a[v];
                if (cost>slack) continue;
                at[depth]=v;
                for (Mask m=adj;m;) g.erase(v,take(m));
                side(depth+1,e.next,free^bit(v),slack-cost,e.mask,v+1);
                for (Mask m=adj;m;) g.add(v,take(m));
            }
        }
    }

    void clique(int depth,Mask free,Mask common,int slack) {
        if (depth<7) {
            Mask choices=common&eligible[depth];
            while (choices) {
                int v=take(choices);
                if (earlier[v]&free) continue;
                int cost=g.degree(v)==13-depth;
                if (cost>slack) continue;
                at[depth]=v;
                clique(depth+1,free^bit(v),common&g.a[v],slack-cost);
            }
            return;
        }
        Graph saved=g;
        options[0]=free;
        for (int i=0;i<7;i++) {
            int v=at[i];
            for (Mask m=0;m<bit(i);m++) {
                options[m+bit(i)]=options[m]&g.a[v];
                neighbors[m+bit(i)]=neighbors[m]|bit(v);
            }
            g.a[v]&=free;
        }
        side(7,0,free,slack,0,0);
        g=saved;
    }

    Search(const paired::Generator& gen,const Graph& host,Row& row)
        :trie(gen.complete),trees(gen.trees),seen(row) {
        g=host.sorted(back);
        need(g.n>=16 && g.edges()==64,"bad residual host");
        for (int i=0;i<g.n;i++) {
            for (int j=0;j<i;j++)
                if (!((g.a[i]^g.a[j])&~(bit(i)|bit(j)))) earlier[i]|=bit(j);
            for (int j=0;j<7;j++) if (g.degree(i)>=13-j) eligible[j]|=bit(i);
        }
        clique(0,below(g.n),below(g.n),g.n-16);
    }
};
} // namespace

int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    need(argc==3,"usage: shift19 BANK14 shift19.txt");
    ifstream bank(argv[1]),file(argv[2]);
    need(bank && file,"unreadable input");
    paired::Generator gen(bank);
    map<Code,Row> rows;
    int moves=0;
    string line;
    while (getline(file,line)) {
        cout<<line<<"\n";
        if (line.rfind("H ",0)==0) continue;
        istringstream input(line);
        string mode,word,extra;
        need(bool(input>>mode>>word) && !(input>>extra),"bad placement");
        Graph first;
        auto g=residual(mode,word,first);
        Code key=shape(first,18);
        need(key,"bad eighteen-tree");
        Row& row=rows[key];
        row.set(0); // the sixteen-star has a separate proof
        Search search(gen,g,row);
        moves+=search.hits;
    }
    need(file.eof(),"read error");
    for (const auto& p:rows) need(p.second.all(),"incomplete column coverage");
    cout<<"END\n"<<flush;
    need(bool(cout),"write error");
    cerr<<rows.size()<<" large shapes with explicit continuations, "<<moves<<" injections\n";
    return 0;
} catch (const exception& error) {
    cerr<<"Rejected: "<<error.what()<<"\n";
    return 1;
}
