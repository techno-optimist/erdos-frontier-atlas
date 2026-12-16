// Illustrate the split obstruction in brooms.md. No search over packings.
#include "trees.hpp"
int main() try {
    Catalogue db(18);
    need(db.tree[18].size()==123867&&db.tree[16].size()==19320,"catalogue");
    int total=0;
    vector<int> expected{10128,3792,1423,534};
    for (int d=7;d<=10;++d) {
        Graph broom;
        for (int i=1;i<18;++i) broom.add(i,i<=d?0:i-1);
        int id=db.id[18].at(shape(broom,18));
        need(id==expected[d-7],"index");
        int count=0;
        for (auto& b:db.tree[16]) {
            int high=0;
            for (int i=0;i<16;++i) high=max(high,b.degree(i));
            count+=high<(18-d-2)/2;
        }
        cout<<"degree "<<d<<" with arm "<<18-d<<" has index "<<id
            <<" and excludes "<<count<<" companion trees\n";
        need(count==(d<=8?2410:1),"count");
        total+=count;
    }
    need(total==4822,"total");
    cout<<total<<" excluded pairs\n";
} catch (const exception& ex) { cerr<<ex.what()<<"\n"; return 1; }
