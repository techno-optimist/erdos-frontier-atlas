// Enumerate possible record targets of k -> k sigma(k), not all k.
// C++17 and unsigned __int128. All conclusions concern the stated finite bound.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using u64 = uint64_t;
using u128 = unsigned __int128;
constexpr u128 LIMIT = u128(7089671638182ULL)*1000000000+2688000;
constexpr u64 ROOT = 84200187874ULL, TABLE=420000;
static_assert(u128(ROOT)*ROOT<=LIMIT && u128(ROOT+1)*(ROOT+1)>LIMIT);
static_assert(TABLE*TABLE>2*ROOT+1);
static_assert(u128(TABLE)*TABLE*TABLE*TABLE>4*LIMIT);
u128 bound=LIMIT;
string dec(u128 x) {
    string s;
    do { s=char('0'+x%10)+s; x/=10; } while (x);
    return s;
}
void require(bool ok, const char* reason) {
    if (!ok) throw runtime_error(reason);
}
vector<u64> primes;
int ix[TABLE+1];
constexpr int MAX=20; // product of the first 18 primes exceeds LIMIT
struct Factors {
    int size=0;
    u64 p[MAX]{};
    int e[MAX]{};
    void add(u64 q, int d) {
        require(size<MAX && (!size || p[size-1]<q),"unsorted or overflowing factors");
        p[size]=q; e[size++]=d;
    }
    void merge(const Factors& x,const Factors& y) {
        int i=0,j=0; size=0;
        while(i<x.size || j<y.size) {
            if(j==y.size || (i<x.size && x.p[i]<y.p[j])) { add(x.p[i],x.e[i]); ++i; }
            else if(i==x.size || y.p[j]<x.p[i]) { add(y.p[j],y.e[j]); ++j; }
            else { add(x.p[i],x.e[i]+y.e[j]); ++i; ++j; }
        }
    }
    u64 top() const {return p[size-1];}
    u128 product() const {
        u128 a=1;
        for(int i=0;i<size;++i) for(int j=0;j<e[i];++j) a*=p[i];
        return a;
    }
};
Factors factor(u64 n) {
    require(1<=n && n<=2*ROOT+1,"factor argument outside sieve");
    Factors f;
    for(u64 p:primes) {
        if(p*p>n) break;
        if(n%p==0) {
            int e=0;
            do { n/=p; ++e; } while(n%p==0);
            f.add(p,e);
        }
    }
    if(n>1) f.add(n,1);
    return f;
}
struct Option {
    u64 p,power,sigma,largest;
    u128 h,cap;
    int exponent;
    Factors factors;
    Option(u64 prime,int e,u64 pe,u64 sig):p(prime),power(pe),sigma(sig),
        h(u128(pe)*sig),cap(bound/h),exponent(e) {
        auto s=factor(sig);
        largest=s.top();
        Factors base; base.add(p,e);
        factors.merge(base,s);
        require(factors.product()==h,"bad local factorization");
    }
};
vector<vector<Option>> options;
void init() {
    vector<bool> composite(TABLE+1);
    fill(begin(ix),end(ix),-1);
    for(u64 i=2;i<=TABLE;++i) if(!composite[i]) {
        ix[i]=int(primes.size()); primes.push_back(i);
        for(u64 j=i*i;j<=TABLE;j+=i) composite[j]=true;
    }
    options.resize(primes.size());
    for(size_t i=0;i<primes.size();i++) {
        u64 p=primes[i], t=1, s=1;
        int e=0;
        while(t<=ROOT/p) {
            t*=p; s+=t; ++e;
            if(u128(t)*s>bound) break;
            options[i].emplace_back(p,e,t,s);
        }
    }
}
// Encode h(q^d) | n as a sparse list of coordinate debits from the factors of n.
struct Debit {
    u64 power;
    int len,pos[MAX],cost[MAX],base;
    unsigned suppliers;
    bool encode(const Option& o,const Factors& n,int i) {
        const auto& v=o.factors;
        len=0; power=o.power; base=i; suppliers=0;
        int k=0;
        for(int j=0;j<v.size;j++) {
            while(k<n.size && n.p[k]<v.p[j]) ++k;
            if(k==n.size || n.p[k]!=v.p[j] || n.e[k]<v.e[j]) return false;
            pos[len]=k; cost[len++]=v.e[j];
            if(k!=base) suppliers|=1u<<k; // gcd(q^d,sigma(q^d))=1
        }
        return true;
    }
    bool fits(const int* a) const {
        for(int j=0;j<len;++j) if(a[pos[j]]<cost[j]) return false;
        return true;
    }
    void shift(int* a,int sign) const {
        for(int j=0;j<len;++j) a[pos[j]]+=cost[j]*sign;
    }
};
struct Inverse {
    // sum of exponents <= floor(log_2(LIMIT)) = 72.
    Debit squarefree[MAX], powerful[74];
    bool single[MAX];
    int raised;
    int remaining[MAX];
    const Factors* target;
    vector<u64> inputs;
    bool prepare(const Factors& n, const vector<Option>& exceptional, bool filter) {
        raised=0;
        unsigned supplied=0;
        target=&n;
        for(int i=0;i<n.size;i++) {
            u64 p=n.p[i];
            remaining[i]=n.e[i];
            single[i]=false;
            if(p>TABLE) require(p==n.top() && (exceptional.empty()||p==exceptional[0].p),"second large prime");
            const auto& local=p<=TABLE?options[ix[p]]:exceptional;
            for(const auto& o:local) {
                if(o.exponent>n.e[i]) break;
                require(raised<74,"debit overflow");
                auto& d=o.exponent==1?squarefree[i]:powerful[raised];
                if(!d.encode(o,n,i)) continue;
                supplied|=d.suppliers;
                if(o.exponent==1) single[i]=true;
                else ++raised;
            }
        }
        return !filter || supplied==(1u<<n.size)-1;
    }
    void peel(u64 k,unsigned used) {
        const auto& n=*target;
        int a[MAX]; copy_n(remaining,n.size,a);
        // Every prime >=5 in a squarefree target, processed largest first,
        // must come from its own base after the larger bases have been removed.
        for(int i=n.size-1;i>=0 && n.p[i]>=5;--i) if(a[i]) {
            if(a[i]!=1 || !single[i] || (used>>i&1) || !squarefree[i].fits(a)) return;
            squarefree[i].shift(a,-1);
            k*=n.p[i];
        }
        int a2=0,a3=0;
        for(int i=0;i<n.size && n.p[i]<5;++i) {
            if(n.p[i]==2) a2=a[i]; else a3=a[i];
        }
        // 1,2,3,6 give the four distinct targets 1,6,12,72.
        u64 m=0;
        if(a2==0 && a3==0) m=1;
        if(a2==1 && a3==1) m=2;
        if(a2==2 && a3==1) m=3;
        if(a2==3 && a3==2) m=6;
        if(m && gcd(k,m)==1) inputs.push_back(k*m);
    }
    void cores(int start,u64 k,unsigned used) {
        peel(k,used);
        for(int j=start;j<raised;++j) {
            const auto& d=powerful[j];
            unsigned bit=1u<<d.base;
            if((used&bit) || !d.fits(remaining)) continue;
            d.shift(remaining,-1);
            cores(j+1,k*d.power,used|bit);
            d.shift(remaining,1);
        }
    }
    void solve() {inputs.clear(); cores(0,1,0);}
};
u128 direct(u64 k) {
    u64 t=k;
    u128 h=k;
    for(u64 p:primes) {
        if(p*p>t) break;
        if(t%p) continue;
        u64 a=1,s=1;
        do { t/=p; a*=p; s+=a; } while(t%p==0);
        h*=s;
    }
    return t>1 ? h*(t+1) : h;
}
struct Result {
    u64 generated=0, tested=0;
    array<u64,10> hist{};
    array<u128,10> minima{};
    u64 generated_sum=0,tested_sum=0;
    void record(u128 n,const vector<u64>& v) {
        ++tested; tested_sum+=u64(n);
        const size_t f=v.size();
        require(f>=1 && f<hist.size(),"unexpected multiplicity, inspect");
        ++hist[f]; if(!minima[f] || n<minima[f]) minima[f]=n;
    }
    void report() const {
        cout<<"generated "<<generated<<" checksum "<<generated_sum
            <<" supplied "<<tested<<" checksum "<<tested_sum<<"\n";
        for(size_t i=1;i<hist.size();++i) if(hist[i])
            cout<<"f="<<i<<" occurrences="<<hist[i]<<" least="<<dec(minima[i])<<"\n";
    }
};
struct Search {
    Result stats;
    Inverse inv;
    vector<Option> exceptional;
    u64 anchor,top;
    bool count_only=false;
    void inspect(u128 n,const Factors& f,u64 k) {
        ++stats.generated; stats.generated_sum+=u64(n);
        if(count_only) return;
        if(!inv.prepare(f,exceptional,true)) return;
        inv.solve();
        const auto& v=inv.inputs;
        require(find(v.begin(),v.end(),k)!=v.end(),"anchor missing from inverse");
        stats.record(n,v);
        if(v.size()>=6) {
            sort(inv.inputs.begin(),inv.inputs.end());
            require(adjacent_find(v.begin(),v.end())==v.end(),"duplicate preimage");
            cout<<"hit "<<dec(n)<<" k";
            for(auto x:v) { require(direct(x)==n,"incorrect preimage"); cout<<" "<<x; }
            cout<<"\n"<<flush;
        }
    }
    void extend(size_t start,u128 n,const Factors& f,u64 k) {
        inspect(n,f,k);
        for(size_t i=start;i<primes.size() && primes[i]<=top;++i) {
            const auto& opts=options[i];
            if(opts.empty() || opts.front().cap<n) break;
            if(primes[i]==anchor) continue;
            for(const auto& o:opts) {
                if(n>o.cap) break;
                // Keep only the least prime base supplying the maximum in k.
                if(o.largest>top || (o.largest==top && o.p<anchor)) continue;
                Factors nf;
                nf.merge(f,o.factors);
                extend(i+1,n*o.h,nf,k*o.power);
            }
        }
    }
    void run() {
        // Top prime <=3: directly generate all h(2^a 3^b), with unique k.
        // Include n>1, and retain only values with no factors above 3.
        anchor=0; top=3;
        Factors unit;
        for(size_t i=0;i<2;++i) for(const auto& o:options[i]) {
            if(o.largest<=3) extend(i+1,o.h,o.factors,o.power);
        }
        const auto begin=chrono::steady_clock::now();
        size_t taken=0;
        for(const auto& opts:options) for(const auto& o:opts) {
            if(o.exponent<2 || o.largest<=3 || o.largest<=o.p) continue;
            anchor=o.p; top=o.largest;
            exceptional.clear();
            if(top>TABLE && u128(top)*(top+1)<=bound) exceptional.emplace_back(top,1,top,top+1);
            extend(0,o.h,o.factors,o.power);
            ++taken;
            if((taken&(taken-1))==0)
                cerr<<"anchors "<<taken<<" generated "<<stats.generated
                    <<" tested "<<stats.tested<<" elapsed "<<chrono::duration<double>(chrono::steady_clock::now()-begin).count()<<"\n";
        }
        cout<<"anchors "<<taken<<"\n";
        stats.report();
    }
};
int main(int argc,char** argv) try {
    Search s;
    for(int i=1;i<argc;++i) {
        string a=argv[i];
        if(a=="--count") s.count_only=true;
        else if(a=="--limit" && i+1<argc) {
            bound=0;
            for(char c:string(argv[++i])) {
                require('0'<=c && c<='9',"bad limit");
                bound=10*bound+c-'0'; require(bound<=LIMIT,"limit too high");
            }
            require(bound>=12,"limit too low");
        } else throw runtime_error("bad argument");
    }
    init();
    s.run();
    if(bound==LIMIT && !s.count_only) require(s.stats.minima[6]==LIMIT,"unexpected sixfold minimum");
    return 0;
} catch(const exception& e) {cerr<<e.what()<<"\n";return 1;}
