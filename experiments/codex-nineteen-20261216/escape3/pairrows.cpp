// Expand catalogue indices for the width-four test. No packing search here.
#include "trees.hpp"

string branch(const Graph& tree, int v, int parent) {
    vector<string> children;
    for (Mask m=tree.a[v]&~bit(parent); m; )
        children.push_back(branch(tree, take(m), v));
    sort(children.begin(), children.end());
    string word="(";
    for (const auto& child : children) word+=child;
    return word+")";
}

string key(const Graph& tree) {
    Mask core=tree.live();
    while (pop(core)>2) {
        Mask leaves=0;
        for (Mask m=core; m; ) {
            int v=take(m);
            if (pop(core&tree.a[v])==1) leaves|=bit(v);
        }
        core^=leaves;
    }
    string word="~";
    while (core) {
        int v=take(core);
        word=min(word, branch(tree,v,v));
    }
    return word;
}

int main() try {
    Catalogue db(19);
    int i,j;
    while (cin>>i) {
        need(bool(cin>>j),"missing second index");
        const auto& large=db.tree[19].at(i);
        const auto& small=db.tree[17].at(j);
        cout<<i<<" "<<j<<" "<<key(large);
        for (int v=0; v<17; ++v) cout<<" "<<small.a[v];
        cout<<"\n";
    }
    need(cin.eof(),"invalid index");
} catch (const exception& e) {
    cerr<<e.what()<<endl;
    return 1;
}
