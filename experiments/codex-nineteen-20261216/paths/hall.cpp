// Independent count for one maximum path. Enumerate low-neighborhood
// multiplicities, then choose a center order and a matching of its gaps.
#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
#include <vector>

using namespace std;
using Mask = unsigned;

struct Census {
    int m, total=0, yes=0;
    vector<int> types;
    array<int,5> left{};
    array<Mask,5> labels{};
    vector<array<int,5>> orders;

    explicit Census(int n):m(n) {
        array<int,5> order{};
        for (int i=0;i<m;++i) { left[i]=i+2; order[i]=i; }
        do {
            if (m==1 || order[0]<order[m-1]) orders.push_back(order);
        } while (next_permutation(order.begin(),order.begin()+m));
        for (int t=(1<<m)-1;t>0;--t) if (t & (t-1)) types.push_back(t);
    }

    bool path(const array<int,5>& a) const {
        // A gap at either end needs one neighbor of its endpoint.
        // Every other gap needs a common neighbor of consecutive centers.
        array<Mask,6> gaps{};
        gaps[0]=labels[a[0]];
        for (int i=1;i<m;++i) gaps[i]=labels[a[i-1]] & labels[a[i]];
        gaps[m]=labels[a[m-1]];
        for (int i=0;i<=m;++i) if (!gaps[i]) return false;
        array<Mask,64> unions{};
        for (unsigned set=1;set<(2u<<m);++set) {
            int i=__builtin_ctz(set);
            unions[set]=unions[set & (set-1)] | gaps[i];
            if (__builtin_popcount(unions[set])<__builtin_popcount(set)) return false;
        }
        return true;
    }

    void visit(int index, int used) {
        if (index==int(types.size())) {
            // The number of labels attached only to i is now forced.
            const auto before=labels;
            for (int i=0;i<m;++i) {
                labels[i] |= ((1u<<left[i])-1)<<used;
                used+=left[i];
                if (__builtin_popcount(labels[i])!=i+2) throw logic_error("size");
            }
            ++total;
            for (auto& a:orders) if (path(a)) { ++yes; break; }
            labels=before;
            return;
        }
        int t=types[index];
        int maximum=m+1;
        for (int i=0;i<m;++i) if (t>>i&1) maximum=min(maximum,left[i]);
        auto before=labels;
        for (int k=0;k<=maximum;++k) {
            if (k) for (int i=0;i<m;++i) if (t>>i&1) {
                --left[i];
                labels[i] |= 1u<<(used+k-1);
            }
            visit(index+1, used+k);
        }
        for (int i=0;i<m;++i) if (t>>i&1) left[i]+=maximum;
        labels=before;
    }
};

int main() {
    const int sizes[]={0,1,3,29,1017,148986}, counts[]={0,1,2,20,790,130599};
    for (int m=1;m<=5;++m) {
        Census c(m);
        c.visit(0,0);
        cout<<m<<" centers, "<<c.yes<<" of "<<c.total<<" admit a maximum path\n";
        if (c.total!=sizes[m] || c.yes!=counts[m]) return 1;
    }
}
