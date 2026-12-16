// Cross-check the centroid numbering on every enumerated tree and
// a second labeling of it, including the twelve high-degree cases.
#include "../../../certificates/erdos-743-parity/trees.hpp"
#include "rank.hpp"

int main(int argc,char** argv) try {
    bool translate=argc==2 && string(argv[1])=="--translate";
    bool reverse_order=argc==2 && string(argv[1])=="--reverse";
    translate=translate || reverse_order;
    need(argc==1 || translate,"usage: ranks [--translate|--reverse]");
    auto& status=translate?cerr:cout;
    vector<int> number[20];
    Catalogue db(19);
    audit::Inventory inv;
    vector<int> high,expected;
    int p[16];
    inv.high(expected,p);
    for (int k:{17,19}) {
        vector<bool> seen(inv.total(k));
        number[k].resize(inv.total(k));
        int count=0;
        for (auto& t:db.tree[k]) {
            audit::Graph g{},reverse{};
            int degree=0;
            for (int i=0;i<k;++i) {
                degree=max(degree,t.degree(i));
                g[i]=t.a[i];
                for (Mask m=t.a[i];m;) reverse[18-i]|=1<<(18-take(m));
            }
            int a=inv.identify(g,k);
            need(!seen.at(a) && inv.identify(reverse,k)==a,"inconsistent rank");
            seen[a]=true;
            if (reverse_order) number[k][count]=a;
            else number[k][a]=count;
            if (k==17 && degree>=13) high.push_back(a);
            ++count;
        }
        need(count==inv.total(k),"count mismatch");
        status<<"PASS "<<count<<" shapes of order "<<k<<" in both labelings\n";
    }
    sort(high.begin(),high.end());
    sort(expected.begin(),expected.end());
    need(high.size()==12 && expected==high,"high-degree mismatch");
    status<<"PASS twelve high-degree columns\n";
    if (translate) {
        string line;
        while (getline(cin,line)) {
            int i,j;
            string extra;
            istringstream in(line);
            need(bool(in>>i>>j) && !(in>>extra),"expected two ranks");
            cout<<number[19].at(i)<<' '<<number[17].at(j)<<'\n';
        }
        need(cin.eof() && !cin.bad() && cout.flush(),"gap translation failed");
    }
} catch (const exception& e) {
    cerr<<e.what()<<'\n';
    return 1;
}
