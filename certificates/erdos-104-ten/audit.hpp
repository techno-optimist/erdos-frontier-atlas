// Optional second implementation used to check every decision of the census.
// Build with -DCENSUS_DOUBLE_CHECK. This version directly reduces a matrix
// of equations. It does not use the main filter's forest or substitutions.
#pragma once
#include <algorithm>
#include <array>
#include <cstdint>
#include <map>
#include <numeric>
#include <stdexcept>
#include <vector>

namespace recheck {
using Mask = uint64_t;
using Scalar = int64_t;
using Input = std::vector<std::array<int,3>>;
struct Square { int a,b,c,d; };

struct Tableau {
    static constexpr int size=40, maxrows=45+size, limit=30000;
    static_assert(2LL*limit*limit < INT32_MAX);
    int n,m,d;
    Square given[maxrows];
    int length=0;
    Scalar v[size][size];
    Mask original[size];
    static Mask one(int x) {return Mask(1)<<x;}
    static int take(Mask& mask) {int x=__builtin_ctzll(mask); mask^=one(x); return x;}
    static void normalize(int *a,int m) {
        int g=0;
        for(int i=0;i<m && g!=1;++i) g=std::gcd(g,a[i]);
        if(g>1) for(int i=0;i<m;++i) a[i]/=g;
        for(int i=0;i<m;++i) if(std::abs(a[i])>limit)
            throw std::overflow_error("audit coefficient bound exceeded");
    }
    // Full Gauss-Jordan reduction on the equations, highest columns first.
    // Before any product each integer has absolute value <= limit.
    void solve() {
        int a[maxrows][size];
        for(int i=0;i<length;++i) {
            std::fill(a[i],a[i]+m,0);
            auto [x,y,z,w]=given[i];
            a[i][x]=a[i][y]=1;
            a[i][z]=a[i][w]=-1;
        }
        int owner[size],freecols[size],rank=0;
        d=0;
        for(int p=m-1;p>=0;--p) {
            int q=rank;
            while(q<length && !a[q][p]) ++q;
            if(q==length) {
                owner[p]=-1;
                freecols[d++]=p;
                continue;
            }
            if(q!=rank) std::swap_ranges(a[q],a[q]+m,a[rank]);
            int* pivot=a[rank];
            if(std::abs(pivot[p])!=1) normalize(pivot,m);
            for(int i=0;i<length;++i) if(i!=rank && a[i][p]) {
                int *r=a[i];
                int u=pivot[p], w=r[p], high=0;
                for(int j=0;j<m;++j) {
                    r[j]=u*r[j]-w*pivot[j];
                    high=std::max(high,std::abs(r[j]));
                }
                if(high>limit || std::abs(u)>1) normalize(r,m);
            }
            owner[p]=rank++;
        }
        Scalar scale=1;
        for(int i=0;i<m;++i) if(owner[i]>=0) {
            scale=std::lcm(scale,Scalar(a[owner[i]][i]));
            if(scale>1000000000000LL) throw std::overflow_error("audit denominator bound exceeded");
        }
        // Each coordinate has absolute value <= 3e16. Difference, sum, and
        // four-term tests therefore fit comfortably in int64_t.
        for(int i=0;i<m;++i) {
            if(owner[i]<0) {
                for(int j=0;j<d;++j) v[i][j]=freecols[j]==i ? scale : 0;
            } else {
                const int* r=a[owner[i]];
                Scalar factor=-scale/r[i];
                for(int j=0;j<d;++j) v[i][j]=factor*r[freecols[j]];
            }
        }
    }
    bool new_relation(int i,int j,int a,int b) const {
        for(int k=0;k<d;++k) if(v[i][k]+v[j][k]!=v[a][k]+v[b][k]) return true;
        return false;
    }
    Scalar difference(int i,int j,std::vector<Scalar>& key) const {
        Scalar g=0;
        int first=-1;
        for(int h=0;h<d;++h) {
            key[h]=v[i][h]-v[j][h];
            if(first<0 && key[h]) first=h;
            if(g!=1) g=std::gcd(g,key[h]);
        }
        if(first<0) return 0;
        Scalar divisor=key[first]>0 ? g : -g;
        if(divisor!=1) for(auto& x:key) x/=divisor;
        return g;
    }
    bool accept(int points,const Input& s) {
        n=points; m=n+int(s.size());
        if(n>10 || m>size) throw std::runtime_error("audit size");
        std::fill(original,original+m,0);
        for(int j=n;j<m;++j) for(int p:s[j-n]) {
            original[p]|=one(j); original[j]|=one(p);
        }
        for(int i=0;i<n;++i) for(int j=0;j<i;++j) {
            Mask both=original[i]&original[j];
            int k=__builtin_popcountll(both);
            if(k>2) throw std::runtime_error("audit pair capacity");
            if(k==2) {
                int a=take(both),b=take(both);
                given[length++]={i,j,a,b};
            }
        }
        for(;;) {
            solve();
            for(int i=0;i<m;++i) for(int j=(i<n ? 0 : n);j<i;++j)
                if(std::equal(v[i],v[i]+d,v[j])) return false;
            std::map<std::vector<Scalar>,Scalar> directions;
            std::vector<Scalar> key(d);
            for(int i=n;i<m;++i) for(int j:s[i-n]) {
                Scalar g=difference(i,j,key);
                if(!g || directions.emplace(key,g).first->second!=g) return false;
            }
            Mask unit[size]{}, apart[size]{};
            bool extra=false;
            for(int i=0;i<m;++i) for(int j=0;j<i;++j) {
                Scalar g=difference(i,j,key);
                if(!g) continue;
                auto hit=directions.find(key);
                if((i<n)==(j<n) || hit!=directions.end()) {
                    apart[i]|=one(j); apart[j]|=one(i);
                }
                if(hit!=directions.end() && hit->second==g) {
                    unit[i]|=one(j); unit[j]|=one(i);
                    if(!(original[i]&one(j))) extra=true;
                }
            }
            if(!extra) return true;
            bool retry=false;
            for(int i=0;i<m && !retry;++i) for(int j=0;j<i && !retry;++j) if(apart[i]&one(j)) {
                Mask common=unit[i]&unit[j];
                while(common && !retry) {
                    int a=take(common);
                    Mask bs=common&apart[a];
                    while(bs) {
                        int b=take(bs);
                        if(new_relation(i,j,a,b)) {
                            if(length>=maxrows) throw std::runtime_error("audit rank");
                            given[length++]={i,j,a,b};
                            retry=true;
                            break;
                        }
                    }
                }
            }
            if(!retry) return true;
        }
    }
};
inline bool accept(int n,const Input& s) {
    Tableau state;
    return state.accept(n,s);
}
} // namespace recheck
