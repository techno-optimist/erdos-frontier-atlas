// No tree or product indices are trusted. The size of each filtered
// catalogue is supplied by the separate rooted-tree count in check.py.
#define ATLAS_PRODUCT_LIBRARY
#include "../independent.cpp"

namespace {
struct LeafReader {
    int bound;
    Inventory trees;
    const vector<Host>& upper;
    Grid matrix;
    vector<int> id[20];
    int count[20]{};
    uint64_t first=0,second=0,products=0;

    LeafReader(int limit,const vector<Host>& bank,int rows,int columns):
        bound(limit),upper(bank),matrix(rows,columns) {
        for (int n:{17,19}) id[n].assign(trees.total(n),-1);
    }

    int identify(const Graph& g,int n) {
        int leaves=0;
        for (int mask:g) leaves+=mask && !(mask & (mask-1));
        if (bound) check(leaves<=bound,"outside the leaf bound");
        else for (int mask:g) check(__builtin_popcount(unsigned(mask))<=3,"degree above three");
        int& index=id[n].at(trees.identify(g,n));
        if (index<0) index=count[n]++;
        check(index<(n==19?matrix.rows:matrix.cols),"too many distinct trees");
        return index;
    }

    void run() {
        string header;
        check(bool(getline(cin,header)) && header=="N19v1","header");
        Host root=half_graph(19);
        for (int kind;(kind=byte_in())!='!';) {
            check(kind=='X' || kind=='Y' || kind=='H',"unknown product");
            int k=kind=='Y'?17:19;
            Host mid=kind=='H'?half_graph(17):read_host(91-k);
            vector<int> rows,cols;
            int tag=byte_in();
            while (tag=='A') {
                auto& list=k==19?rows:cols;
                list.push_back(identify(subtract(root,mid),k));
                check(list.size()<=id[k].size(),"outer length");
                tag=byte_in();
                ++first;
            }
            if (kind=='H') {
                // The earlier theorem supplies every column, including
                // any tree that has not yet been assigned an index.
                cols.resize(matrix.cols);
                iota(cols.begin(),cols.end(),0);
            } else while (tag=='B') {
                auto& list=k==19?cols:rows;
                list.push_back(identify(subtract(mid,select(upper)),36-k));
                check(list.size()<=id[36-k].size(),"inner length");
                tag=byte_in();
                ++second;
            }
            check(tag=='.' && !rows.empty() && !cols.empty(),"incomplete product");
            matrix.cover(rows,cols);
            ++products;
        }
        check(products && cin.get()==EOF && cin.eof() && !cin.bad(),"trailing data");
        cerr<<"verified products "<<products<<" outer "<<first<<" inner "<<second<<endl;
        auto size=uint64_t(matrix.rows)*matrix.cols,actual=matrix.count();
        if (bound) {
            check(actual==size,"incomplete family");
            return;
        }
        check(size-actual<=25000,"large gap set");
        vector<int> number[20];
        for (int n:{17,19}) {
            check(count[n]==(n==19?matrix.rows:matrix.cols),"incomplete inventory");
            number[n].resize(count[n]);
            for (int j=0;j<int(id[n].size());++j)
                if (id[n][j]>=0) number[n].at(id[n][j])=j;
        }
        ostringstream gaps,report;
        matrix.gaps(gaps);
        istringstream data(gaps.str());
        report<<"GAPS\n";
        int u,v;
        while (data>>u>>v)
            report<<number[19].at(u)<<' '<<number[17].at(v)<<'\n';
        cerr<<report.str();
    }
};
}

int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    check(argc==5,"usage: verify BANK MAX_LEAVES_OR_subcubic ROWS COLUMNS < STREAM");
    auto upper=bank(argv[1],56);
    bool cubic=string(argv[2])=="subcubic";
    int limit=cubic?0:stoi(argv[2]),r=stoi(argv[3]),c=stoi(argv[4]);
    check((cubic || (2<=limit && limit<=6)) && r>=1 && r<=25000 && c>=1 && c<=7000,"dimensions");
    LeafReader(limit,upper,r,c).run();
} catch (const exception& e) {
    cerr<<"REJECT "<<e.what()<<'\n';
    return 1;
}
