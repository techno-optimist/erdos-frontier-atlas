// Compare every shape with the generator, then attack the reader.
#define SECOND_CONTROLS
#include "second18.cpp"
// Confine the generator's graph types to their own namespace.
#include <numeric>
#include <unordered_map>
namespace source {
#include "trees.hpp"
}

template<class F> void reject(F f) {
    try { f(); } catch (const runtime_error&) { return; }
    throw runtime_error("negative control failed");
}

int main() try {
    Inventory db;
    source::Catalogue original(18);
    int total=0;
    for (int k:{14,16,18}) {
        vector<bool> seen(db.total(k));
        for (const auto& a:original.tree[k]) {
            Graph g{},reverse{};
            for (int i=0;i<k;++i) {
                g[i]=a.a[i];
                for (int j=0;j<k;++j) if (g[i]&(1<<j))
                    reverse[17-i]|=1<<(17-j);
            }
            int id=db.identify(g,k);
            check(db.identify(reverse,k)==id && !seen.at(id),"numbering collision");
            seen[id]=true;
            ++total;
        }
        check(find(seen.begin(),seen.end(),false)==seen.end(),"unused number");
    }
    Graph g{};
    // Two components, one containing a cycle. Still 17 edges on 18 vertices.
    for (int i=1;i<18;++i) {
        int j=(i==2?4:i-1);
        g[i]|=1<<j;
        g[j]|=1<<i;
    }
    reject([&]{ db.identify(g,18); });
    auto root=half_graph(18),mid=half_graph(16);
    string image;
    for (int i=0;i<16;++i) image+=char(i+1);
    auto attempt=[&](const string& s) {
        istringstream in(s);
        auto old=cin.rdbuf(in.rdbuf());
        try {
            db.identify(subtract(root,mid),18);
        } catch (...) { cin.rdbuf(old); throw; }
        cin.rdbuf(old);
    };
    attempt(image);
    reject([&]{ attempt(image.substr(1)); });
    reject([&]{ attempt(string(16,0)); });
    reject([&]{ attempt(string(1,17)+image.substr(1)); });
    for (int k:{63,64,65,127,128,129}) {
        Grid grid(3,k);
        vector<int> columns;
        for (int i=0;i<k-1;++i) columns.push_back(i);
        grid.cover({0,1},columns);
        reject([&]{ grid.finish(k-1); });
        grid.cover({2},columns);
        check(grid.finish(k-1)==3,"padding or starvation");
        reject([&]{ grid.finish(k-2); });
        grid.cell(1,k-1);
        check(grid.finish(k-1)==2,"cell write");
    }
    cout<<"PASS second reader controls and "<<total<<" distinct centroid ranks\n";
    return 0;
} catch (const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
