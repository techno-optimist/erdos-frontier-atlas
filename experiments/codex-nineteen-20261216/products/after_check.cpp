// Independent sparse proof reader. Translate the requested pairs before
// starting this reader. No producer rank or middle-graph ID is trusted.
#define ATLAS_PRODUCT_LIBRARY
#include "independent.cpp"

namespace {
struct CheckTail {
    Inventory trees;
    const vector<Host>& upper;
    Host root=half_graph(19);
    vector<set<int>> todo;
    uint64_t first=0,second=0,products=0;
    CheckTail(const vector<Host>& bank,string which):upper(bank),todo(trees.total(19)) {
        if (which=="changed") {
            root.g[17]=(root.g[17] & ~1) | (1<<2);
            root.g[0]&=~(1<<17);
            root.g[2]|=1<<17;
        } else if (which=="third") {
            root.g[17]=(root.g[17] & ~1) | (1<<3);
            root.g[0]&=~(1<<17);
            root.g[3]|=1<<17;
        } else check(which=="ordinary","host");
    }

    void init() {
        int n;
        check(bool(cin>>n) && n>0 && n<=500000,"count");
        for (int r=0;r<n;++r) {
            int i,j;
            check(bool(cin>>i>>j) && j>=0 && j<trees.total(17) &&
                  todo.at(i).insert(j).second,"invalid pair");
        }
        string header;
        check(cin.get()=='\n' && getline(cin,header) && header=="N19v1","data header");
    }

    void read(int kind) {
        check(kind=='X' || kind=='Y' || kind=='H',"unknown product");
        int k=kind=='Y'?17:19;
        Host mid=kind=='H'?half_graph(17):read_host(91-k);
        vector<int> rows;
        set<int> cols;
        auto take_tree=[&](const Graph& g,int n) {
            int id=trees.identify(g,n);
            if (n==19) rows.push_back(id);
            else cols.insert(id);
        };
        int tag=byte_in();
        while (tag=='A') {
            take_tree(subtract(root,mid),k);
            tag=byte_in();
            ++first;
        }
        if (kind!='H') while (tag=='B') {
            take_tree(subtract(mid,select(upper)),36-k);
            tag=byte_in();
            ++second;
        }
        check(tag=='.' && !rows.empty() && (kind=='H' || !cols.empty()),"incomplete product");
        for (int i:rows) {
            auto& left=todo.at(i);
            if (kind=='H') left.clear();
            else if (cols.size()<left.size()) {
                for (int j:cols) left.erase(j);
            } else {
                for (auto p=left.begin();p!=left.end();) {
                    if (cols.count(*p)) p=left.erase(p);
                    else ++p;
                }
            }
        }
        ++products;
    }
    void run() {
        init();
        for (int tag;(tag=byte_in())!='!';) read(tag);
        check(cin.get()==EOF && cin.eof() && !cin.bad(),"trailing data");
        ostringstream gaps,report;
        int total=0;
        for (int i=0;i<int(todo.size());++i) for (int j:todo[i]) {
            gaps<<i<<' '<<j<<'\n';
            ++total;
        }
        report<<"verified products "<<products<<" outer "<<first<<" inner "<<second
              <<" missing "<<total<<"\nGAPS\n"<<gaps.str();
        cerr<<report.str();
    }
};
}

int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    check(argc==3,"usage: after_check BANK HOST");
    auto hosts=bank(argv[1],56);
    CheckTail(hosts,argv[2]).run();
} catch (const exception& e) {
    cerr<<"REJECT "<<e.what()<<'\n';
    return 1;
}
