// Supply and check two-tree witnesses in a single process.
// See paired18.hpp for the acceptance test.
#define PARITY_LIBRARY
#include "replay.cpp"
#include "paired18.hpp"

namespace paired {

// All order-fourteen children have a seven-vertex clique of degrees
// 13,...,7. Sort each independent side by degree and then neighborhood.
// Common prefixes of these lists share a search.
struct Trie {
    struct Edge { Mask mask; int next; };
    struct Node {
        vector<Edge> edges;
        int id=-1;
        Arr perm{};
    };
    vector<Node> nodes{1};

    void add(const Graph& g, int id) {
        need(g.n>=14 && g.n<=16 && g.edges()==49,"invalid child");
        for (int i=0;i<7;++i)
            need((g.a[i]&127)==(127^bit(i)) && g.degree(i)==13-i,
                 "invalid clique");
        Arr p{};
        iota(p.begin(),p.end(),0);
        sort(p.begin()+7,p.begin()+g.n,[&](int i,int j){
            if (g.degree(i)!=g.degree(j)) return g.degree(i)>g.degree(j);
            return g.a[i]>g.a[j];
        });
        int cur=0;
        for (int i=7;i<g.n;++i) {
            Mask m=g.a[p[i]];
            need(m && m<128,"invalid independent side");
            int next=-1;
            for (auto e:nodes[cur].edges) if (e.mask==m) next=e.next;
            if (next<0) {
                next=int(nodes.size());
                nodes[cur].edges.push_back({m,next});
                nodes.emplace_back();
            }
            cur=next;
        }
        need(nodes[cur].id<0,"repeated child");
        nodes[cur].id=id;
        nodes[cur].perm=p;
    }
};

// We only need one verified placement per second shape per rectangle.
// This generator can discard candidates but cannot mark a pair covered.
class FindSecond {
    const Graph& host;
    int k;
    const Catalogue& db;
    const Trie& trie;
    Reviewer& check;
    Graph h;
    Arr image{};
    Mask earlier[18]{},allowed[7]{},targets[128]{},neighbors[128]{};

    void offer(const Trie::Node& node, int depth) {
        auto code=shape(h,k);
        if (!code || !check.needed(db.id[k].at(code))) return;
        Arr actual{};
        for (int j=0;j<depth;++j) actual[node.perm[j]]=image[j];
        check.place_second(node.id,actual);
    }

    void rest(int depth, int index, Mask free, int slack, Mask last, int low) {
        const auto& node=trie.nodes[index];
        if (node.id>=0) offer(node,depth);
        for (const auto& e:node.edges) {
            Mask m=e.mask, choices=targets[m]&free;
            if (m==last) choices&=~below(low);
            while (choices) {
                int x=take(choices);
                if (earlier[x]&free) continue;
                int cost=host.degree(x)==pop(m);
                if (cost>slack) continue;
                image[depth]=x;
                Mask cut=neighbors[m];
                h.a[x]^=cut;
                for (Mask b=cut;b;) h.a[take(b)]^=bit(x);
                rest(depth+1,e.next,free^bit(x),slack-cost,m,x+1);
                for (Mask b=cut;b;) h.a[take(b)]^=bit(x);
                h.a[x]^=cut;
            }
        }
    }

    void clique(int j, Mask free, Mask candidates, int slack) {
        if (j==7) {
            h=host;
            targets[0]=free;
            neighbors[0]=0;
            for (int i=0;i<7;++i) {
                int v=image[i];
                h.a[v]&=free;
                for (Mask m=0;m<bit(i);++m) {
                    targets[m+bit(i)]=targets[m]&host.a[v];
                    neighbors[m+bit(i)]=neighbors[m]|bit(v);
                }
            }
            rest(7,0,free,slack,0,0);
            return;
        }
        Mask choices=candidates&allowed[j];
        while (choices) {
            int x=take(choices);
            if (earlier[x]&free) continue;
            int cost=host.degree(x)==13-j;
            if (cost>slack) continue;
            image[j]=x;
            clique(j+1,free^bit(x),candidates&host.a[x],slack-cost);
        }
    }
public:
    FindSecond(const Graph& middle, int size, const Catalogue& trees,
               const Trie& options, Reviewer& reviewer)
        :host(middle),k(size),db(trees),trie(options),check(reviewer) {}
    void run() {
        for (int i=0;i<host.n;++i) {
            for (int j=0;j<i;++j)
                if (!((host.a[i]^host.a[j])&~(bit(i)|bit(j)))) earlier[i]|=bit(j);
            for (int j=0;j<7;++j) if (host.degree(i)>=13-j) allowed[j]|=bit(i);
        }
        clique(0,below(host.n),below(host.n),host.n-k);
    }
};

// A line describes a middle graph by toggling edges of a fixed base.
// The checker uses the resulting graph only, regardless of the encoding.
Graph middle_graph(int k,const string& code) {
    Graph g=half(16);
    if (k==16) { g.add(0,16); g.add(0,17); }
    if (code=="-") return g;
    need(!code.empty() && code.size()%2==0,"odd edge word");
    for (size_t p=0;p<code.size();p+=2) {
        int i=code[p]-'a',j=code[p+1]-'a';
        need(0<=i && i<j && j<18,"edge label");
        if (g.a[i]&bit(j)) g.erase(i,j);
        else g.add(i,j);
    }
    while (g.n && !g.a[g.n-1]) --g.n;
    need(g.live()==below(g.n),"internal isolate");
    return g;
}

struct Generator {
    Catalogue trees{18};
    Graph root=half(18);
    vector<Graph> lower;
    Trie complete;
    vector<int> seen[19];
    int round=0;
    explicit Generator(istream& bank) {
        string line;
        while (getline(bank,line)) {
            Graph g;
            istringstream row(line);
            string token;
            while (row>>token) {
                need(g.n<16,"long graph");
                g.a[g.n++]=number(token);
            }
            complete.add(g,int(lower.size()));
            lower.push_back(g);
        }
        need(lower.size()==920 && lower[0].a==half(14).a,"lower inventory");
        for (int k:{16,18}) seen[k].resize(trees.tree[k].size());
    }

    void process(int k, const string& line, Reviewer& checker) {
        istringstream row(line);
        string tag,code,token;
        need(bool(row>>tag>>code>>token),"short row");
        need(tag==(k==18?"X":"Y"),"invalid row tag");
        auto g=middle_graph(k,code);
        checker.start(g,k);
        ++round;
        auto first_hit=[&](int i,const Arr& image) {
            if (seen[k][i]==round) return;
            seen[k][i]=round;
            checker.place_first(image);
        };
        Embeddings(root,g,k,trees,first_hit).run();
        bool active=checker.prepare();
        if (token=="H") {
            checker.shortcut();
        } else if (token=="*") {
            if (active) FindSecond(g,34-k,trees,complete,checker).run();
        } else {
            Trie group;
            do {
                int id=number(token);
                group.add(lower.at(id),id);
            } while (row>>token);
            if (active) FindSecond(g,34-k,trees,group,checker).run();
        }
        need(!(row>>token),"trailing token");
        checker.finish();
    }
};

} // namespace paired

#ifndef PAIRED_LIBRARY
int main(int argc, char** argv) try {
    ios::sync_with_stdio(false);
    need(argc>=3,"supply checked bank and one or more rectangle files");
    ifstream bank(argv[1]);
    paired::Generator gen(bank);
    paired::Reviewer checker(gen.trees,gen.lower);
    for (int j=2;j<argc;++j) {
        ifstream in(argv[j]);
        need(bool(in),"cannot open route");
        string line;
        int lineno=0;
        while (getline(in,line)) {
            ++lineno;
            if (line.empty() || line[0]=='#') continue;
            need(line[0]=='X'||line[0]=='Y',"invalid kind");
            int k=line[0]=='X'?18:16;
            try {
                gen.process(k,line,checker);
            } catch (const exception& e) {
                throw runtime_error(to_string(lineno)+": "+e.what());
            }
            if (gen.round%5000==0) checker.report(cerr);
        }
        need(in.eof(),"read error");
        checker.report(cerr);
    }
    // Counts and gaps are observations. The caller checks the required bound.
    const auto& grid=checker.result();
    paired::IDs rows(123867),cols(19320);
    grid.gaps([&](int i,int j) { ++rows[i]; ++cols[j]; });
    // The single-leaf shortening of the four-branch tree in the mean lab.
    cerr<<"Column 8961 has "<<cols.at(8961)<<" gaps, "
        <<count_if(cols.begin(),cols.end(),[&](int n){return n>cols.at(8961);})
        <<" columns have more\n";
    cout<<grid.missing()<<" "<<count(rows.begin(),rows.end(),0)<<" "
        <<count(cols.begin(),cols.end(),0)<<"\n";
    return 0;
} catch (const exception& e) {
    cerr<<"Rejected: "<<e.what()<<"\n";
    return 1;
}
#endif
