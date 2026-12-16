// Positive witnesses for H_19 when T_17 is a star. See leaves19.md.
// The checker assigns all tree numbers independently.
#define PARITY_LIBRARY
#include "replay.cpp"
#include <bitset>

namespace {
using Row = bitset<7741>; // trees on fifteen vertices
using Third = bitset<1301>;
using Images = vector<string>;

string word(const Arr& a, int n) {
    string w;
    for (int i=0; i<n; ++i) w+=labels[a[i]];
    return w;
}

Graph subtract(Graph a, const Graph& b, const Arr& where) {
    for (int i=0; i<b.n; ++i) for (Mask s=b.a[i]&below(i); s; ) {
        int u=where[i], v=where[take(s)];
        need(a.a[u]&bit(v),"missing edge");
        a.erase(u,v);
    }
    return a;
}

// The supplemental file gives a tree by a parent at each host label.
// Keep isolated labels for subtracting the second tree.
Graph removeWord(Graph& a, const string& w, int n) {
    Graph b;
    need(w.size()==17,"wrong length");
    int roots=0;
    for (int i=0; i<17; ++i) if (w[i]!='-') {
        int j=int(string(labels).find(w[i]));
        need(j>=0 && j<17 && w[j]!='-',"bad parent");
        if (i==j) { ++roots; continue; }
        need(a.a[i]&bit(j),"parent edge unavailable");
        b.add(i,j);
        a.erase(i,j);
    }
    need(roots==1 && b.edges()==n-1 && shape(b,n),"bad tree");
    return b;
}

struct Page {
    const Catalogue trees{19};
    Proof lower{15};
    const Graph host=half(17);
    // Index the two-leaf requests by the smaller tree rooted at the
    // prescribed parent. Each entry lists the larger orders it can serve.
    unordered_map<Code,vector<int>> atRoot;
    vector<Row> done;
    map<pair<int,int>,Third> offered;
    int emitted=0;
    long long firstCount=0,secondCount=0;

    Page() {
        need(trees.tree[19].size()==317955 && trees.tree[15].size()==Row().size() &&
             trees.tree[13].size()==Third().size(),"catalogue sizes");
        for (const Graph& t:trees.tree[19]) {
            vector<int> leaves;
            bool path=false;
            for (int i=0; i<19; ++i) if (t.degree(i)==1) {
                if (t.degree(first(t.a[i]))==2) path=true;
                leaves.push_back(i);
            }
            if (path) continue;
            int id=int(done.size());
            done.emplace_back();
            for (int a:leaves) for (int b:leaves) if (a!=b) {
                Graph g=t;
                int y=first(t.a[a]);
                g.erase(a,y);
                g.erase(b,first(t.a[b]));
                auto& dest=atRoot[rooted(g,y,0)];
                if (dest.empty() || dest.back()!=id) dest.push_back(id);
            }
        }
    }

    struct Left {
        string placement;
        vector<int>* rows;
    };
    struct Product {
        Row cols;
        Images witnesses=Images(Row().size());
        vector<Left> left;
        void add(int j, const string& w) {
            if (!cols[j]) {
                cols.set(j);
                witnesses[j]=w;
            }
        }
    };

    // Each emitted A can use every emitted B of this product. Trim
    // witnesses for cells already proved. This step only saves work.
    void emit(const Graph& g, Product& block, char mode, int slot) {
        Row used;
        bool start=true;
        for (const auto& a:block.left) {
            bool useful=false;
            auto& rows=*a.rows;
            int keep=0;
            for (int i:rows) {
                Row gain=block.cols & ~done[i];
                if (gain.any()) {
                    used|=gain;
                    done[i]|=gain;
                    useful=true;
                }
                if (!done[i].all()) rows[keep++]=i;
            }
            rows.resize(keep);
            if (!useful) continue;
            if (start) {
                cout<<mode;
                if (mode=='R') cout<<" "<<slot;
                if (mode!='H') for (int j=0; j<g.n; ++j) cout<<" "<<g.a[j];
                cout<<"\n";
                start=false;
                ++emitted;
            }
            cout<<"A "<<a.placement<<"\n";
            ++firstCount;
        }
        if (mode!='H') for (int j=0; j<int(used.size()); ++j) if (used[j]) {
            need(!block.witnesses[j].empty(),"missing right witness");
            cout<<"B "<<block.witnesses[j]<<"\n";
            ++secondCount;
        }
    }

    void forward(const Graph& g, const vector<int>& kids, const Arr* fixed=nullptr) {
        Product block;
        set<Code> seen;
        auto firstTree=[&](int, const Arr& image) {
            Code code=rooted(subtract(host,g,image),0,0);
            auto it=atRoot.find(code);
            if (it!=atRoot.end() && !it->second.empty() && seen.insert(code).second)
                block.left.push_back({word(image,g.n),&it->second});
        };
        if (fixed) firstTree(-1,*fixed);
        else Embeddings(host,g,17,trees,firstTree).run();
        if (block.left.empty()) return;
        if (kids.empty()) {
            need(g.a==half(15).a,"invalid shortcut");
            block.cols.set();
        }
        for (int z:kids) {
            const auto& child=lower.levels[13].at(z);
            need(child.full,"incomplete child");
            auto save=[&](int t, const Arr& image) {
                if (!block.cols[t]) block.add(t,to_string(child.serial)+" "+word(image,child.graph.n));
            };
            Embeddings(g,child.graph,15,trees,save).run();
        }
        emit(g,block,kids.empty()?'H':'F',0);
    }

    void reverse(const Graph& g, const vector<int>& kids) {
        need(g.n==17 && g.edges()==58,"wrong reverse size");
        vector<Product> block(17);
        // Record the preimage of host zero. Interchanging twins in the
        // middle graph gives another explicit witness with a different slot.
        auto leaveSmall=[&](int t, const Arr& image) {
            int u=int(find(image.begin(),image.begin()+17,0)-image.begin());
            need(u<17,"zero omitted");
            for (int d=0; d<17; ++d) if (!((g.a[u]^g.a[d])&~(bit(u)|bit(d)))) {
                if (block[d].cols[t]) continue;
                Arr w=image;
                swap(w[u],w[d]);
                block[d].add(t,word(w,17));
            }
        };
        Embeddings(host,g,15,trees,leaveSmall).run();
        vector<int> slots;
        for (int d=0; d<17; ++d) if (block[d].cols.any()) slots.push_back(d);
        set<pair<Code,int>> seen;
        for (int z:kids) {
            const auto& child=lower.levels[13].at(z);
            need(child.full,"incomplete child");
            auto leaveLarge=[&](int, const Arr& image) {
                Graph red=subtract(g,child.graph,image);
                for (int d:slots) {
                    Code code=rooted(red,d,0);
                    auto it=atRoot.find(code);
                    if (it==atRoot.end() || it->second.empty() || !seen.emplace(code,d).second) continue;
                    block[d].left.push_back({to_string(child.serial)+" "+word(image,child.graph.n),&it->second});
                }
            };
            Embeddings(g,child.graph,17,trees,leaveLarge).run();
        }
        for (int d:slots) emit(g,block[d],'R',d);
    }

    // On a D line the thirteen-tree can choose the partition.
    void direct(const string& redWord, const string& blueWord, const vector<int>& kids) {
        Graph g=host;
        Graph red=removeWord(g,redWord,17);
        Graph blue=removeWord(g,blueWord,15);
        int b=trees.id[15].at(shape(blue,15));
        cout<<"D "<<redWord<<" "<<blueWord<<"\n";
        Third cols;
        Arr back;
        Graph sorted=g.sorted(back);
        for (int z:kids) {
            const auto& child=lower.levels[11].at(z);
            need(child.full,"incomplete direct child");
            auto take=[&](int j, const Arr& image) {
                if (cols[j]) return;
                Arr w{};
                for (int i=0; i<child.graph.n; ++i) w[i]=back[image[i]];
                cout<<"L "<<child.serial<<" "<<word(w,child.graph.n)<<"\n";
                cols.set(j);
            };
            Embeddings(sorted,child.graph,13,trees,take).run();
        }
        for (int a:atRoot.at(rooted(red,0,0))) {
            auto& cell=offered[{a,b}];
            cell|=cols;
            if (cell.all()) done[a].set(b);
        }
    }

    void report(const string& label) const {
        long long pending=0;
        for (auto& r:done) pending+=r.size()-r.count();
        cerr<<label<<" pending "<<pending<<", products "<<emitted
            <<", A "<<firstCount<<", B "<<secondCount<<"\n";
    }

    void run(const string& path) {
        ifstream data("hosts15.txt"), routes("rectangles.txt"), extra(path);
        need(data && routes && extra,"missing file");
        lower.load(data,{"extra17.txt"});
        lower.generate();
        lower.check();
        lower.write(cout);
        cout<<"LEAVES19\n";
        string line;
        while (getline(routes,line)) {
            if (line.empty() || line[0]=='#') continue;
            if (line=="H") { forward(half(15),{}); continue; }
            istringstream row(line);
            Graph g;
            string token;
            while (row>>token && token!=":") {
                need(g.n<17,"too many vertices");
                g.a[g.n++]=number(token);
            }
            vector<int> kids;
            while (row>>token) kids.push_back(number(token));
            need(!kids.empty(),"missing children");
            if (g.edges()==56) forward(g,kids);
            else reverse(g,kids);
        }
        report("Base");
        bool firstDirect=true;
        while (getline(extra,line)) {
            istringstream row(line);
            string a,b,token;
            row>>a;
            bool both=a=="D";
            if (both) row>>a>>b;
            vector<int> kids;
            while (row>>token) kids.push_back(number(token));
            need(!kids.empty(),"missing children");
            if (both) {
                if (firstDirect) report("With fixed placements");
                firstDirect=false;
                direct(a,b,kids);
            } else {
                Graph g=host;
                removeWord(g,a,17);
                Arr back;
                auto sorted=g.sorted(back);
                forward(sorted,kids,&back);
            }
        }
        report("With direct splits");
        for (auto& row:done) need(row.all(),"uncovered request");
        cout<<"END\n";
    }
};
} // namespace

int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    need(argc==2,"usage from the parity certificate directory: leaves19 SUPPLEMENT");
    Page page;
    page.run(argv[1]);
    return 0;
} catch (const exception& e) {
    cerr<<"Rejected: "<<e.what()<<"\n";
    return 1;
}
