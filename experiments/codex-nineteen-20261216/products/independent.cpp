// Standalone proof reader. Adapts the I/O and fixed-orientation grid
// from second18.cpp. The bank, H17 and the twelve high-degree cases
// are separate prerequisites. No search routines are linked here.
#include <cstdio>
#include <numeric>
#include "rank.hpp"
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
using namespace std;
using namespace audit;

namespace {
int byte_in() {
    int c=cin.get();
    check(c!=EOF,"truncated proof stream");
    return c;
}

void valid(const Graph& g,int n,int edges) {
    int sum=0;
    for (int i=0;i<19;++i) {
        check(g[i]>=0 && g[i]<(1<<n) && !(g[i]&(1<<i)),"invalid adjacency");
        for (int j=0;j<i;++j)
            check(((g[i]>>j)^(g[j]>>i))%2==0,"asymmetric graph");
        sum+=__builtin_popcount(unsigned(g[i]));
    }
    check(sum==2*edges,"wrong edge count");
}

struct Host {
    Graph g{};
    int n=0;
};

Host read_host(int edges) {
    Host h;
    h.n=byte_in();
    check(h.n>=1 && h.n<=19,"invalid order");
    for (int i=0;i<h.n;++i)
        for (int j=0;j<24;j+=8) h.g[i]|=byte_in()<<j;
    valid(h.g,h.n,edges);
    return h;
}

vector<Host> bank(string file,int edges) {
    vector<Host> result;
    ifstream in(file);
    string line;
    while (getline(in,line)) {
        Host h;
        istringstream row(line);
        int x;
        while (row>>x) {
            check(h.n<19,"too many labels");
            h.g[h.n++]=x;
        }
        check(row.eof(),"bad bank");
        valid(h.g,h.n,edges);
        result.push_back(h);
    }
    check(in.eof() && !in.bad() && !result.empty() && result.size()<=65536,"bank size");
    return result;
}

const Host& select(const vector<Host>& bank) {
    int i=byte_in();
    i+=byte_in()*256;
    return bank.at(i);
}

Host half_graph(int k) {
    Host h;
    h.n=k;
    for (int i=0;i<k;++i) h.g[i]=((1<<(k-i))-1)&~(1<<i);
    return h;
}

// Check injectivity first. Map the complete adjacency mask of each
// source vertex to the host, check containment and subtract it.
Graph subtract(const Host& h,const Host& child) {
    unsigned char label[19];
    cin.read(reinterpret_cast<char*>(label),child.n);
    check(bool(cin),"incomplete injection");
    int used=0;
    for (int i=0;i<child.n;++i) {
        check(label[i]<h.n && !(used&(1<<label[i])),"bad injection");
        used|=1<<label[i];
    }
    Graph out=h.g;
    for (int i=0;i<child.n;++i) {
        int removed=0;
        for (int bits=child.g[i];bits;bits&=bits-1)
            removed|=1<<label[__builtin_ctz(unsigned(bits))];
        int& available=out[label[i]];
        check((available&removed)==removed,"missing edge");
        available^=removed;
    }
    return out;
}

// One fixed orientation for the whole proof. A 17-first instruction
// supplies columns, then rows. No transposition or early cutoffs.
struct Grid {
    int rows,cols,stride;
    vector<uint64_t> bits;
    Grid(int r,int c):rows(r),cols(c),stride((c+63)/64),bits(r*stride) {}
    void cover(const vector<int>& a,const vector<int>& b) {
        vector<uint64_t> mask(stride);
        for (int j:b) {
            check(j>=0 && j<cols,"column range");
            mask[j>>6]|=uint64_t(1)<<(j&63);
        }
        for (int i:a) {
            check(i>=0 && i<rows,"row range");
            for (int j=0;j<stride;++j) bits[i*stride+j]|=mask[j];
        }
    }
    void gaps(ostream& out) const {
        for (int i=0;i<rows;++i) for (int j=0;j<stride;++j) {
            auto free=~bits[i*stride+j];
            while (free) {
                int col=64*j+__builtin_ctzll(free);
                if (col<cols) out<<i<<' '<<col<<'\n';
                free&=free-1;
            }
        }
    }
    uint64_t count(bool snapshot=false) const {
        uint64_t result=0;
        vector<uint64_t> common(stride,~uint64_t(0));
        int full=0;
        for (int i=0;i<rows;++i) {
            int n=0;
            for (int j=0;j<stride;++j) {
                uint64_t w=bits[i*stride+j];
                n+=__builtin_popcountll(w);
                common[j]&=w;
            }
            result+=n;
            full+=n==cols;
        }
        int complete=0;
        for (auto w:common) complete+=__builtin_popcountll(w);
        if (snapshot) cerr<<"prefix ";
        cerr<<"complete rows "<<full<<" columns "<<complete
            <<" certified pairs "<<result<<endl;
        return result;
    }
};

struct Reader {
    Inventory trees;
    Host root=half_graph(19);
    const vector<Host>& upper;
    Grid grid{trees.total(19),trees.total(17)};
    uint64_t first=0,second=0,products=0;

    explicit Reader(const vector<Host>& a):upper(a) {
        vector<int> high,rows(grid.rows);
        iota(rows.begin(),rows.end(),0);
        int parts[16];
        trees.high(high,parts);
        check(high.size()==12,"expected twelve columns");
        grid.cover(rows,high);
    }

    void read(int kind) {
        check(kind=='X' || kind=='Y' || kind=='H',"unknown product");
        int k=kind=='Y'?17:19;
        Host mid=kind=='H'?half_graph(17):read_host(91-k);
        vector<int> rows,cols;
        int tag=byte_in();
        while (tag=='A') {
            int id=trees.identify(subtract(root,mid),k);
            (k==19?rows:cols).push_back(id);
            check(rows.size()<=size_t(grid.rows) && cols.size()<=size_t(grid.cols),"outer length");
            tag=byte_in();
            ++first;
        }
        if (kind=='H') {
            cols.resize(grid.cols);
            iota(cols.begin(),cols.end(),0);
        } else while (tag=='B') {
            int id=trees.identify(subtract(mid,select(upper)),36-k);
            (k==19?cols:rows).push_back(id);
            check(rows.size()<=size_t(grid.rows) && cols.size()<=size_t(grid.cols),"inner length");
            tag=byte_in();
            ++second;
        }
        check(tag=='.' && !rows.empty() && !cols.empty(),"incomplete product");
        grid.cover(rows,cols);
        ++products;
        if (products%10000==0) stats();
    }
    void stats() const {
        cerr<<"verified products "<<products<<" outer "<<first<<" inner "<<second<<endl;
    }
    void run(uint64_t expected) {
        string header;
        check(bool(getline(cin,header)) && (header=="N19v1" || header=="N19v2"),"header");
        int snapshots=0;
        for (int kind;(kind=byte_in())!='!';) {
            if (kind=='|' && header=="N19v2") {
                check(++snapshots<=2 && products,"bad checkpoint");
                stats();
                grid.count(true);
            } else read(kind);
        }
        if (header=="N19v2") check(snapshots==2,"missing checkpoints");
        check(products && cin.get()==EOF && cin.eof() && !cin.bad(),"trailing data");
        stats();
        auto actual=grid.count();
        check(!expected || actual==expected,"unexpected count");
    }
};
}

#ifndef ATLAS_PRODUCT_LIBRARY
int main(int argc,char **argv) try {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    for (int width:{63,64,65,129}) {
        Grid example(5,width);
        vector<int> cols(width);
        iota(cols.begin(),cols.end(),0);
        example.cover({0,2,4},cols);
        example.cover({1},vector<int>(cols.begin(),cols.end()-1));
        example.cover({3},vector<int>(cols.begin()+1,cols.end()));
        ostringstream report;
        example.gaps(report);
        check(report.str()=="1 "+to_string(width-1)+"\n3 0\n","gap control failed");
    }
    if (argc==2 && string(argv[1])=="--controls") return 0;
    bool gaps=argc==4 && string(argv[3])=="--gaps";
    check(argc==2 || argc==3 || gaps,"usage: independent BANK [EXPECTED_PAIRS [--gaps]]");
    auto upper=bank(argv[1],56);
    uint64_t expected=0;
    if (argc>=3) {
        istringstream in(argv[2]);
        check(bool(in>>expected) && in.eof() && expected,"bad expected count");
    }
    Reader reader(upper);
    reader.run(expected);
    cerr<<(expected?"PASS independent product stream":"End of stream without an expected total")<<endl;
    if (gaps) {
        const auto& grid=reader.grid;
        check(uint64_t(grid.rows)*grid.cols-expected<=500000,"too many gaps for a sparse report");
        ostringstream out;
        out<<"GAPS\n";
        grid.gaps(out);
        cerr<<out.str();
    }
} catch (const exception& e) {
    cerr<<"REJECT "<<e.what()<<'\n';
    return 1;
}
#endif
