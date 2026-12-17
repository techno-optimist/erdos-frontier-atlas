// Changed root only. All other graphs still fit in the previous reader.
// Consume images, never tree indices, from changed_even 1 with --stream.
#define SECOND_CONTROLS
#include "second18.cpp"

namespace {
using Large = array<int,19>;

Large first_host() {
    Large g{};
    for (int i=0;i<19;++i) for (int j=0;j<i;++j) {
        // Start on nineteen labels, adding the new edge instead of the old one.
        if (j==1 && (i==16 || i==18)) {
            if (i==16) continue;
        } else if (i+j>=18) continue;
        g[i]|=1<<j;
        g[j]|=1<<i;
    }
    int count=0;
    for (int m:g) count+=__builtin_popcount(unsigned(m));
    check(count==162 && g[18]==2 && g[16]==1,"unexpected E1");
    return g;
}

Graph compact(const Large& g) {
    // Move label 18 into any free slot. At least one of the 19 must be unused.
    int slot=18;
    while (slot>=0 && g[slot]) --slot;
    check(slot>=0,"no omitted label");
    Graph result{};
    for (int i=0;i<19;++i) {
        if (i==slot) continue;
        int x=i==18 ? slot : i;
        int row=g[i]&((1<<18)-1);
        if (g[i]&(1<<18)) row|=1<<slot;
        result[x]=row;
    }
    return result;
}

Graph first_image(const Large& root,const Host& mid) {
    Large g=root;
    int image[18],seen=0;
    for (int u=0;u<mid.n;++u) {
        int i=byte_in();
        check(i<19 && !(seen&(1<<i)),"invalid first image");
        image[u]=i;
        seen|=1<<i;
        for (int j=0;j<u;++j) if (mid.g[u]&(1<<j)) {
            int v=image[j];
            check(g[i]&(1<<v),"unavailable edge");
            g[i]^=1<<v;
            g[v]^=1<<i;
        }
    }
    return compact(g);
}

vector<Host> upper_bank(const string& path) {
    vector<Host> upper{half_graph(14)};
    ifstream in(path);
    string line;
    while (getline(in,line)) {
        size_t colon=line.find(':');
        if (line.compare(0,5,"14 U ")) continue;
        check(colon!=string::npos,"missing colon");
        istringstream row(line.substr(5,colon-5));
        int x;
        Host h;
        while (row>>x) {
            check(h.n<18,"oversized destination");
            h.g[h.n++]=x;
        }
        check(row.eof(),"malformed destination");
        valid(h.g,h.n,49);
        upper.push_back(h);
    }
    check(in.eof() && upper.size()==920,"destination list");
    return upper;
}

void review(const vector<Host>& upper,int expected) {
    Inventory trees;
    Grid grid(trees.total(18),trees.total(16));
    check(grid.rows==123867 && grid.cols==19320,"wrong inventory");
    Large root=first_host();
    uint64_t outer=0,inner=0;
    int count=0;
    for (int tag;(tag=byte_in())!='#';) {
        check(tag=='X' || tag=='Y',"rectangle tag");
        int k=tag=='X' ? 18 : 16;
        Host mid=read_host(82-k);
        vector<int> rows,cols;
        int c=byte_in();
        while (c=='I') {
            (k==18?rows:cols).push_back(trees.identify(first_image(root,mid),k));
            ++outer;
            c=byte_in();
        }
        if (c=='H') {
            check(k==18 && mid.n==16 && mid.g==half_graph(16).g,"wrong shortcut");
            for (int i=0;i<grid.cols;++i) cols.push_back(i);
            c=byte_in();
        } else while (c=='J') {
            (k==18?cols:rows).push_back(trees.identify(subtract(mid,select(upper)),34-k));
            ++inner;
            c=byte_in();
        }
        check(c=='E',"open rectangle");
        if (!rows.empty() && !cols.empty()) grid.cover(rows,cols);
        ++count;
    }
    check(count==expected && cin.get()==EOF && cin.eof() && !cin.bad(),"length mismatch");
    vector<uint64_t> all(grid.stride,~uint64_t(0));
    uint64_t covered=0;
    int full=0;
    for (int i=0;i<grid.rows;++i) {
        int row=0;
        for (int j=0;j<grid.stride;++j) {
            uint64_t word=grid.bits[i*grid.stride+j];
            row+=__builtin_popcountll(word);
            all[j]&=word;
        }
        full+=row==grid.cols;
        covered+=row;
    }
    int columns=0;
    for (auto word:all) columns+=__builtin_popcountll(word);
    cout<<count<<" rectangles, "<<outer<<" first, "<<inner<<" second\n"
        <<covered<<" pairs, "<<full<<" complete rows, "<<columns<<" complete columns\n";
    if (expected==5) check(covered==9447996,"short count");
    else check(covered==2392116772ULL && full==100509,"full count");
}
}

int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    check(argc==3,"usage: second DESTINATIONS.txt 5|155457");
    string size=argv[2];
    check(size=="5" || size=="155457","expected rectangle total");
    review(upper_bank(argv[1]),stoi(size));
    cout<<"PASS changed root\n";
} catch (const exception& e) {
    cerr<<"REJECT "<<e.what()<<'\n';
    return 1;
}
