// Standalone reader for the H18 proof stream. Uses the two validated
// banks, H16 and the separate 16-star proof. See complete.md.
#include "centroids.hpp"
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
using namespace std;
using namespace centroid;

namespace {
int byte_in() {
    int c=cin.get();
    check(c!=EOF,"truncated proof stream");
    return c;
}

void valid(const Graph& g,int n,int edges) {
    int sum=0;
    for (int i=0;i<18;++i) {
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
    check(h.n>=1 && h.n<=18,"invalid order");
    for (int i=0;i<h.n;++i)
        for (int j=0;j<24;j+=8) h.g[i]|=byte_in()<<j;
    valid(h.g,h.n,edges);
    return h;
}

vector<Host> bank(string file,int edges,int count) {
    vector<Host> result;
    ifstream in(file);
    string line;
    while (getline(in,line)) {
        Host h;
        istringstream row(line);
        int x;
        while (row>>x) {
            check(h.n<18,"too many labels");
            h.g[h.n++]=x;
        }
        check(row.eof(),"bad bank");
        valid(h.g,h.n,edges);
        result.push_back(h);
    }
    check(in.eof() && int(result.size())==count,"bank size");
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
    unsigned char label[18];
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

// Direct placements must match a bank member up to isolated labels.
// Use the high degrees as vertex names. Each remaining vertex is
// uniquely specified up to twins by the list of those names it meets.
vector<int> fingerprint(const Graph& g) {
    // The degree-seven clique vertex may have a true twin. The two
    // choices for this name are then interchangeable.
    int high=0;
    bool seven=false;
    array<int,18> degree{};
    for (int i=0;i<18;++i) {
        degree[i]=__builtin_popcount(unsigned(g[i]));
        if (degree[i]>7 || (degree[i]==7 && !seven)) high|=1<<i;
        if (degree[i]==7) seven=true;
    }
    check(__builtin_popcount(unsigned(high))==7,"not seven high vertices");
    int names=0;
    vector<int> bag;
    for (int i=0;i<18;++i) if (high&(1<<i)) {
        check(degree[i]<=13 && (g[i]&high)==(high^(1<<i)),"bad clique");
        names|=1<<degree[i];
    } else if (g[i]) {
        check(!(g[i]&~high),"low edge");
        int bits=0;
        for (int j=0;j<18;++j) if (g[i]&(1<<j)) bits|=1<<degree[j];
        bag.push_back(bits);
    }
    check(__builtin_popcount(unsigned(names))==7,"repeated high degree");
    sort(bag.begin(),bag.end());
    return bag;
}

// One fixed orientation for the whole proof. A 16-first instruction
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
    void cell(int i,int j) {
        check(i>=0 && i<rows && j>=0 && j<cols,"cell range");
        bits[i*stride+(j>>6)]|=uint64_t(1)<<(j&63);
    }
    uint64_t finish(int star) const {
        uint64_t missing=0;
        for (int i=0;i<rows;++i) for (int j=0;j<stride;++j) {
            uint64_t want=~uint64_t(0);
            if (j==stride-1 && cols%64) want>>=64-cols%64;
            uint64_t left=want&~bits[i*stride+j];
            if (left) {
                check(j==star/64 && left==(uint64_t(1)<<(star%64)),"uncovered nonstar");
                ++missing;
            }
        }
        return missing;
    }
};

struct Reader {
    Inventory trees;
    Host root=half_graph(18), shortcut=half_graph(16);
    const vector<Host>& upper;
    const vector<Host>& lower;
    set<vector<int>> destinations;
    Grid grid{trees.total(18),trees.total(16)};
    map<pair<int,int>,vector<bool>> options;
    uint64_t first=0,second=0,third=0,rectangles=0,direct=0;

    Reader(const vector<Host>& a,const vector<Host>& b):upper(a),lower(b) {
        check(grid.rows==123867 && grid.cols==19320 && trees.total(14)==3159,
              "centroid inventory mismatch");
        for (const auto& g:a) destinations.insert(fingerprint(g.g));
        check(destinations.size()==a.size(),"repeated destination");
    }

    void rectangle(int k) {
        Host mid=read_host(82-k);
        vector<int> rows,cols;
        int tag=byte_in();
        while (tag=='I') {
            int id=trees.identify(subtract(root,mid),k);
            (k==18?rows:cols).push_back(id);
            tag=byte_in();
            ++first;
        }
        if (tag=='H') {
            check(k==18 && mid.n==16 && mid.g==shortcut.g,"invalid H16 shortcut");
            for (int j=0;j<grid.cols;++j) cols.push_back(j);
            tag=byte_in();
        } else while (tag=='J') {
            int id=trees.identify(subtract(mid,select(upper)),34-k);
            (k==18?cols:rows).push_back(id);
            tag=byte_in();
            ++second;
        }
        check(tag=='E',"rectangle terminator");
        grid.cover(rows,cols);
        ++rectangles;
    }

    void split(bool conditional) {
        Graph r=read_host(17).g;
        Graph b=read_host(15).g;
        int i=trees.identify(r,18),j=trees.identify(b,16);
        Host rem=root;
        for (int v=0;v<18;++v) {
            check(!(r[v]&b[v]) && !((r[v]|b[v])&~root.g[v]),"overlap or nonedge");
            rem.g[v]^=r[v]|b[v];
        }
        if (!conditional) {
            check(destinations.count(fingerprint(rem.g)),"unknown destination");
            grid.cell(i,j);
            ++direct;
            return;
        }
        auto& seen=options[{i,j}];
        seen.resize(trees.total(14));
        int tag=byte_in();
        while (tag=='T') {
            int id=trees.identify(subtract(rem,select(lower)),14);
            seen.at(id)=true;
            ++third;
            tag=byte_in();
        }
        check(tag=='E',"split terminator");
    }

    void run() {
        while (true) {
            int c=byte_in();
            if (c=='#') break;
            if (c=='X' || c=='Y') rectangle(c=='X'?18:16);
            else if (c=='D' || c=='C') split(c=='C');
            else throw runtime_error("unrecognized event");
        }
        for (const auto& entry:options) {
            const auto& seen=entry.second;
            check(find(seen.begin(),seen.end(),false)==seen.end(),"missing third shape");
            grid.cell(entry.first.first,entry.first.second);
        }
        Graph star{};
        star[0]=(1<<16)-2;
        for (int i=1;i<16;++i) star[i]=1;
        uint64_t stars=grid.finish(trees.identify(star,16));
        // Compare the producer's two counts only after independently
        // ruling out all missing requests except the star column.
        string result;
        check(bool(getline(cin,result)) && result=="0 "+to_string(stars)
              && cin.get()==EOF && cin.eof(),"trailer mismatch");
        cerr<<"Independent replay: "<<rectangles<<" rectangles, "<<first<<" first, "
            <<second<<" second, "<<direct<<" direct, "<<third<<" third for "
            <<options.size()<<" pairs\n";
        cout<<0<<" "<<stars<<"\n";
    }
};
}

#ifndef SECOND_CONTROLS
int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    check(argc==3,"expected the two validated banks");
    auto a=bank(argv[1],49,920), b=bank(argv[2],36,4432);
    Reader(a,b).run();
    return 0;
} catch (const exception& e) {
    cerr<<"Second reader rejected: "<<e.what()<<"\n";
    return 1;
}
#endif
