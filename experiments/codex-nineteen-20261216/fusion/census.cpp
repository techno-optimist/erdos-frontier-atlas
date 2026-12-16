// Group trees by the data needed for the one-donor test.
// C++17. Pipe standard output to counts.py.
#include "../../../certificates/erdos-743-parity/trees.hpp"

int main() try {
    Catalogue db(19);
    for (int j=2;j<=18;++j) {
        // Bit d-1 means that degree d occurs at least once.
        map<Mask,int> freq;
        for (const auto& t:db.tree[j]) {
            Mask degrees=0;
            for (int x=0;x<j;++x) degrees|=bit(t.degree(x)-1);
            ++freq[degrees];
        }
        for (auto [m,count]:freq) cout<<"D "<<j<<" "<<m<<" "<<count<<'\n';
    }
    for (int n=3;n<=19;++n) {
        map<vector<Mask>,int> freq;
        int stars=0;
        for (const auto& t:db.tree[n]) {
            vector<Mask> requests(n-2);
            bool star=false;
            for (int x=0;x<n;++x) {
                int d=n-1-t.degree(x);
                if (!d) { star=true; break; }
                int k=0;
                for (Mask m=t.a[x];m;) k+=t.degree(take(m))>1;
                // d+k counts every old vertex incident to an old edge.
                need(k>0 && d+k<=n-1,"branch count");
                for (int j=d+k;j<n;++j) requests[j-2]|=bit(d-1);
            }
            if (star) ++stars;
            else ++freq[requests];
        }
        need(stars==1,"lost star");
        for (const auto& [requests,count]:freq) {
            cout<<"R "<<n<<" "<<count;
            for (Mask m:requests) cout<<" "<<m;
            cout<<'\n';
        }
    }
    need(bool(cout.flush()),"write failure");
} catch (const exception& e) {
    cerr<<"REJECT "<<e.what()<<'\n';
    return 1;
}
