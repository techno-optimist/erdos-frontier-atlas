// P1060 / S:gap:1060:14634be7. Standard C++17 plus 128-bit arithmetic.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <numeric>
#if defined(__APPLE__) || defined(__linux__)
#include <sys/resource.h>
#endif
#include <string>
#include <vector>
using u64 = unsigned long long;
static_assert(sizeof(u64)==8);
using u128 = __uint128_t;
using u32 = std::uint32_t;
using std::vector;
using std::string;
constexpr u128 N = u128(7089671638182ULL) * 1000000000ULL + 2688000ULL;
constexpr u128 N7 = u128(106345074572ULL)*1000000000ULL+730040320ULL;
constexpr u64 K = 84200187874ULL;   // floor sqrt(N)
constexpr int R = 410366;           // floor sqrt(2K)
static_assert(u128(K)*K<=N && u128(K+1)*(K+1)>N, "bad K");
static_assert(u64(R)*R<=2*K && u64(R+1)*(R+1)>2*K,"bad R");
constexpr int MAXP=90000, MAXA=140000, MAXD=20, MAXF=12;
void require(bool ok,const char* s){if(!ok){std::fprintf(stderr,"FAIL: %s\n",s); std::exit(1);}}
string dec(u128 n){
    string t;
    do{ t+=char('0'+n%10); n/=10; }while(n);
    std::reverse(t.begin(),t.end()); return t;
}

struct Factor {int id; int count;};
struct Atom {
    u64 power, sigma, top;
    int exponent, nf;
    Factor f[MAXF];
    u128 value() const {return u128(power)*sigma;}
};
struct Row {int first, end;};
vector<u64> primes;
int small_count, id_of[R+1], atom_count;
Atom atom[MAXA];
Row row[MAXP];

template<class F> void factor(u64 n,F emit){
    for (int i=0;i<small_count;i++){
        const u64 p=primes[i];
        if(p*p>n)break;
        if(n%p)continue;
        int c=0;
        do{n/=p; ++c;}while(n%p==0);
        emit(p,c);
    }
    if(n>1)emit(n,1);
}
template<class F> void power_rows(u64 p,F emit){
    u64 b=1,s=1;
    for(int e=1;b<=K/p;++e){
        b*=p;
        s+=b;
        if(u128(b)*s>N)break;
        emit(e,b,s);
    }
}
void init(){
    static bool composite[R+1];
    std::fill(id_of,id_of+R+1,-1);
    for(int p=2;p<=R;++p)if(!composite[p]){
        for(int m=p+p;m<=R;m+=p)composite[m]=true;
        id_of[p]=int(primes.size()); primes.push_back(p);
    }
    small_count=int(primes.size());
    vector<u64> extra;
    for(int i=0;i<small_count;i++){
        power_rows(primes[i],[&](int e,u64,u64 s){
            if(e<2)return;
            factor(s,[&](u64 r,int){if(r>R)extra.push_back(r);});
        });
    }
    std::sort(extra.begin(),extra.end());
    extra.erase(std::unique(extra.begin(),extra.end()),extra.end());
    primes.insert(primes.end(),extra.begin(),extra.end());
    require(primes.size()<=MAXP,"prime array bound");
    for(int i=0;i<int(primes.size());++i){
        row[i].first=atom_count;
        power_rows(primes[i],[&](int e,u64 b,u64 s){
            require(atom_count<MAXA,"atom array bound");
            Atom& a=atom[atom_count];
            a.exponent=e; a.power=b; a.sigma=s; a.nf=0;
            bool valid=true;
            factor(s,[&](u64 r,int c){
                a.top=r;
                int id=(r<=R)?id_of[r]:int(std::lower_bound(primes.begin(),primes.end(),r)-primes.begin());
                if(id<0 || id==int(primes.size()) || primes[id]!=r){valid=false; return;}
                require(a.nf<MAXF,"factor array bound");
                a.f[a.nf++]={id,c};
            });
            if(valid)++atom_count;
            else require(i>=small_count,"lost base atom");
        });
        row[i].end=atom_count;
    }
}
using Callback = void(*)(u128,u64);

struct Scan {
    u128 limit=N;
    u64 anchors=0, visits=0, branch_checks=0;
    u64 at_exp[42]={};
    int skip=-1, top_index=-1;
    u64 max_prime=0;
    int powers[MAXP]={}, active[MAXD]={}, nactive=0;
    Callback cb=nullptr;

    void insert(int id){
        require(nactive<MAXD,"active prime bound");
        active[nactive++]=id;
    }
    int push(int id,const Atom& a){
        int old=nactive;
        if(!powers[id])insert(id);
        powers[id]+=a.exponent;
        for(int i=0;i<a.nf;i++){
            const auto &f=a.f[i];
            if(!powers[f.id])insert(f.id);
            powers[f.id]+=f.count;
        }
        require(nactive<MAXD,"active prime bound");
        return old;
    }
    void pop(int old,int id,const Atom& a){
        nactive=old;
        powers[id]-=a.exponent;
        for(int i=0;i<a.nf;i++)powers[a.f[i].id]-=a.f[i].count;
    }
    // Descend only through strictly decreasing base primes, with one positive
    // exponent per chosen prime. Stop also at every intermediate product.
    void walk(int end,u128 n,u64 k){
        ++visits;
        if(cb)cb(n,k);
        for(int i=0;i<end;i++){
            if(i==skip)continue;
            for(int a=row[i].first;a<row[i].end;++a){
                const auto &x=atom[a];
                ++branch_checks;
                const u128 v=x.value();
                // Multiplication might exceed 128 bits for large n,v.
                if(v>limit/n){
                    if(a==row[i].first)return;
                    break;
                }
                if(x.top>max_prime)continue;
                const int old=cb?push(i,x):0;
                walk(i,n*v,k*x.power);
                if(cb)pop(old,i,x);
            }
        }
    }
    void run(){
        for(int i=0;i<small_count;i++){
            for(int a=row[i].first+1;a<row[i].end;++a){
                const Atom& x=atom[a];
                if(x.value()>limit || x.top<=primes[i] || x.top<=3)continue;
                ++anchors;
                skip=i; max_prime=x.top;
                top_index=int(std::upper_bound(primes.begin(),primes.begin()+small_count,max_prime)-primes.begin());
                auto before=visits;
                int old=cb?push(i,x):0;
                walk(top_index,x.value(),x.power);
                if(cb)pop(old,i,x);
                at_exp[x.exponent]+=visits-before;
            }
        }
    }
} scan;

struct Match {
    int id, first, end;
    u32 reach;
};
struct Seen {
    u128 n;
    vector<u64> ks;
    u64 visits;
};
struct Invert {
    static constexpr int MAX_OPTION=80; // total exponents <= floor(log_2 N)
    u32 bit[MAXP]={};
    int choices[MAX_OPTION];
    Match rows[MAXD+1];
    int residual[MAXP]={}, dim=0;
    u64 filtered=0, inversions=0, calls=0;
    u64 histogram[64]={};
    vector<Seen> large;
    vector<u64> solutions;
    vector<std::pair<u64,u64>> small_pairs, small_visits;
    bool diagnostic=false;
    bool prepare(){
        dim=scan.nactive;
        for(int i=0;i<dim;i++)bit[scan.active[i]]=u32(1)<<i;
        u32 supplied=0;
        int used=0;
        for(int i=0;i<dim;i++){
            const int id=scan.active[i];
            const int cap=scan.powers[id];
            const int first=used;
            u32 mask=0;
            for(int j=row[id].first;j<row[id].end && atom[j].exponent<=cap;j++){
                const auto &x=atom[j];
                u32 marked=0;
                bool fits=true;
                for(int f=0;f<x.nf;f++){
                    const auto [q,c]=x.f[f];
                    if(scan.powers[q]<c){fits=false; break;}
                    marked|=bit[q];
                }
                if(fits){
                    mask|=marked;
                    require(used<MAX_OPTION,"excess options");
                    choices[used++]=j;
                }
            }
            supplied|=mask;
            rows[i]={id,first,used, mask | (used>first ? bit[id]:0)};
        }
        if(supplied+1 != (u32(1)<<dim))return false;
        std::sort(rows,rows+dim,[](const Match& a,const Match& b){return a.id>b.id;});
        rows[dim].reach=0;
        for(int i=dim-1;i>=0;i--){
            rows[i].reach|=rows[i+1].reach;
            residual[rows[i].id]=scan.powers[rows[i].id];
        }
        return true;
    }
    void search(int i,u32 needed,u64 k){
        ++calls;
        if(!needed){solutions.push_back(k);return;}
        // Every positive residual coordinate must occur in a later option.
        if(needed & ~rows[i].reach)return;
        const auto [id,first,end,reach]=rows[i];
        (void)reach;
        if(!(needed & ~rows[i+1].reach))search(i+1,needed,k);
        for(int j=first;j<end;j++){
            const Atom& x=atom[choices[j]];
            if(residual[id]<x.exponent)break;
            bool ok=true;
            for(int f=0;f<x.nf;f++){
                const auto [q,c]=x.f[f];
                if(residual[q]<c){ok=false; break;}
            }
            if(!ok)continue;
            u32 remaining=needed;
            residual[id]-=x.exponent;
            if(!residual[id])remaining^=bit[id];
            for(int f=0;f<x.nf;f++){
                const auto [q,c]=x.f[f];
                residual[q]-=c;
                if(!residual[q])remaining^=bit[q];
            }
            search(i+1,remaining,k*x.power);
            for(int f=0;f<x.nf;f++){
                const auto [q,c]=x.f[f];
                residual[q]+=c;
            }
            residual[id]+=x.exponent;
        }
    }
    void visit(u128 n,u64 witness){
        if(n<=1)return;
        if(diagnostic)small_visits.emplace_back(u64(n),witness);
        if(!prepare()){++filtered;return;}
        ++inversions;
        solutions.clear();
        search(0,(u32(1)<<dim)-1,1);
        require(std::find(solutions.begin(),solutions.end(),witness)!=solutions.end(),"lost preimage");
        require(solutions.size()<64,"histogram bound");
        histogram[solutions.size()]++;
        if(diagnostic){
            for(u64 k:solutions)small_pairs.emplace_back(u64(n),k);
        }
        if(solutions.size()>=6){
            std::sort(solutions.begin(),solutions.end());
            for(auto &v:large)if(v.n==n){
                require(v.ks==solutions,"duplicate target mismatch");
                ++v.visits; return;
            }
            large.push_back({n,solutions,1});

        }
    }
} inv;
void inspect(u128 n,u64 k){inv.visit(n,k);}
void enumerate(){
    scan.cb=inspect;
    // Targets all of whose primes are at most 3.
    scan.max_prime=3;
    scan.skip=-1;
    scan.walk(2,1,1);
    require(scan.visits==4,"{2,3} enumeration");
    scan.visits=0;
    scan.run();
    require(inv.filtered+inv.inversions==scan.visits+3,"visit accounting");
    require(scan.nactive==0,"support stack");
    require(std::all_of(scan.powers,scan.powers+MAXP,[](int k){return !k;}),"support restoration");
}

// Direct comparison through 10^12. No production factor lists or atom options
// are used for the expected visits, the expected filter or the fibers.
using Pair=std::pair<u64,u64>;
vector<u64> trial(u64 n){
    vector<u64> out;
    for (u64 d=2;d*d<=n;d++)if(n%d==0){
        out.push_back(d); do{n/=d;}while(n%d==0);
    }
    if(n>1)out.push_back(n);
    return out;
}
bool direct_filter(u64 n,const vector<u64>& support){
    for(u64 r:support){
        bool found=false;
        for(u64 q:support)if(q!=r){
            for(u64 b=q; n%b==0; b*=q){
                u64 s=u64((u128(b)*q-1)/(q-1));
                if(s%r==0 && (n/b)%s==0){found=true;break;}
                if(b>n/q)break;
            }
            if(found)break;
        }
        if(!found)return false;
    }
    return true;
}
void compare_direct(){
    constexpr int L=1000000;
    scan.limit=u64(L)*L;
    inv.diagnostic=true;
    enumerate();
    auto &visits=inv.small_visits;
    auto &pairs=inv.small_pairs;
    std::sort(visits.begin(),visits.end());
    std::sort(pairs.begin(),pairs.end());
    vector<u32> sigma(L+1);
    vector<Pair> direct;
    direct.reserve(L);
    for(int d=1;d<=L;d++)for(int k=d;k<=L;k+=d)sigma[k]+=d;
    for(int k=2;k<=L;k++){
        const u64 n=u64(k)*sigma[k];
        if(n<=scan.limit)direct.emplace_back(n,k);
    }
    std::sort(direct.begin(),direct.end());
    std::size_t i=0,vi=0,pi=0,groups=0,covered=0;
    while(i<direct.size()){
        const u64 n=direct[i].first;
        const u64 seed=direct[i].second;
        std::size_t end=i;
        u64 g=seed;
        while(end<direct.size() && direct[end].first==n){
            g=std::gcd(g,direct[end].second); ++end;
        }
        ++groups;
        vector<u64> ps=trial(seed);
        for(u64 p:trial(n/seed))if(std::find(ps.begin(),ps.end(),p)==ps.end())ps.push_back(p);
        const u64 r=*std::max_element(ps.begin(),ps.end());
        std::size_t num=0;
        for(std::size_t j=i;j<end;++j){
            const u64 k=direct[j].second;
            int ways=0;
            if(r<=3)ways=1;
            else if(sigma[k]%r==0){
                for(u64 q:trial(k)){
                    u64 b=q;
                    while(k%(b*q)==0)b*=q;
                    if(sigma[b]%r==0)++ways;
                }
            }
            for(int a=0;a<ways;a++){
                require(vi<visits.size() && visits[vi++]==direct[j],"anchor differential");
                ++num;
            }
        }
        const bool keep=num && direct_filter(n,ps);
        // If each prime of n occurs in sigma(k) for some true preimage,
        // then n/gcd(all preimages) contains every prime of n.
        if(std::all_of(ps.begin(),ps.end(),[&](u64 p){return (n/g)%p==0;})){
            ++covered;
            require(keep,"missed fully supplied target");
        }
        if(keep){
            for(std::size_t j=i;j<end;++j)for(std::size_t a=0;a<num;a++){
                require(pi<pairs.size() && pairs[pi++]==direct[j],"fiber differential");
            }
        }
        i=end;
    }
    require(vi==visits.size() && pi==pairs.size(),"differential trailing entries");
    require(direct.size()==810303 && groups==785890 && covered==448 && vi==18687 && pi==3631,"direct sieve counts");
    std::printf("\"direct\":{\"limit\":1000000000000,\"preimages\":%zu,\"targets\":%zu,\"fully_supplied\":%zu,\"visits\":%zu,\"inverse_pairs\":%zu},\n",
                direct.size(),groups,covered,vi,pi);
}
// Independent divisor enumeration at both exceptional targets.
const vector<u64> W6={42330624000,42658728000,43690794000,48371950500,53261158400,56433942250};
const vector<u64> W7={5079674880,5119047360,5242895280,5660209152,5704081344,5804634060,5842083312};
vector<u64> divisors_test(u128 n){
    vector<std::pair<u64,int>> fs;
    u128 m=n;
    for(u64 q:{2,3,5,7,13,31,127,8191}){
        require(trial(q)==vector<u64>{q},"witness primality");
        int a=0;
        while(m%q==0){m/=q; ++a;}
        fs.emplace_back(q,a);
    }
    require(m==1,"witness factorization");
    vector<u64> result;
    auto rec=[&](auto&& self,int i,u64 k,u128 sigma)->void{
        if(i==int(fs.size())){
            if(u128(k)*sigma==n)result.push_back(k);
            return;
        }
        const auto [q,a]=fs[i];
        u128 b=1;
        for(int j=0;j<=a && b*k<=K;j++){
            self(self,i+1,u64(k*b),sigma*((b*q-1)/(q-1)));
            b*=q;
        }
    };
    rec(rec,0,1,1);
    std::sort(result.begin(),result.end());
    return result;
}
void show_list(const vector<u64>& list){
    std::printf("[");
    for(std::size_t i=0;i<list.size();++i)std::printf("%s%llu",i?",":"",list[i]);
    std::printf("]");
}
void audit_targets(bool bad=false){
    require(dec(N)=="7089671638182002688000" && dec(N7)=="106345074572730040320","constants");
    auto six=divisors_test(N), seven=divisors_test(N7);
    vector<u64> mutated=W6;
    ++mutated.back();
    require(six==(bad?mutated:W6) && seven==W7,"independent divisor tests");
    require(six!=mutated && seven.size()!=6,"planted control accepted");
    require(N < N7*11*12 && N7%(2*3*5*7)==0,"no lift from N7");
    std::printf("\"witness_6\":{\"n\":\"%s\",\"inputs\":",dec(N).c_str());show_list(six);
    std::printf("},\n\"witness_7\":{\"n\":\"%s\",\"inputs\":",dec(N7).c_str());show_list(seven);
    std::printf("},\n\"mutated_witness_rejected\":true,\n");
}
void full(){
    scan.limit=N;
    scan.anchors=scan.visits=scan.branch_checks=0;
    std::fill(scan.at_exp,scan.at_exp+42,0);
    inv.diagnostic=false;
    inv.filtered=inv.inversions=inv.calls=0;
    inv.large.clear();
    std::fill(inv.histogram,inv.histogram+64,0);
    enumerate();
    require(scan.anchors==19839 && scan.visits==114371161,"scan totals");
    require(inv.filtered==113898401 && inv.inversions==472763 && inv.calls==119261116,"inversion totals");
    require(inv.large.size()==2,"unexpected number of exceptional targets");
    for(const Seen& v:inv.large){
        require((v.n==N && v.ks==W6 && v.visits==1) ||
                (v.n==N7 && v.ks==W7 && v.visits==2),"unexpected exceptional target");
    }
    u64 expected[64]={0,397507,58284,14854,1799,316,1,2};
    require(std::equal(expected,expected+64,inv.histogram),"visit histogram");
    std::printf("\"full\":{\"anchors\":%llu,\"anchored_visits\":%llu,\"small_visits\":3,\n",scan.anchors,scan.visits);
    std::printf("\"filtered\":%llu,\"inverted\":%llu,\"recursive_calls\":%llu,\n",inv.filtered,inv.inversions,inv.calls);
    std::printf("\"visits_by_f_1_to_7\":[");
    for(int i=1;i<=7;i++)std::printf("%s%llu",i>1?",":"",inv.histogram[i]);
    std::printf("],\"distinct_targets_f_ge_6\":2},\n");
}
int main(int argc,char** argv){
    if(argc==2 && string(argv[1])=="--planted-failure"){audit_targets(true);return 0;}
    const bool quick=argc==2 && string(argv[1])=="--quick";
    require(argc==1 || quick || (argc==2 && string(argv[1])=="--full"),"expected --quick or --full");
    init();
    std::printf("{\"node\":\"P1060\",\"surface\":\"S:gap:1060:14634be7\",\"mode\":\"%s\",\n",quick?"quick":"full");
    std::printf("\"primes\":%zu,\"small\":%d,\"atoms\":%d,\n",primes.size(),small_count,atom_count);
    compare_direct();
    audit_targets();
    if(!quick)full();
    std::printf("\"status\":\"PASS\"}\n");
#if defined(__APPLE__) || defined(__linux__)
    struct rusage stats{};
    if(!getrusage(RUSAGE_SELF,&stats))std::fprintf(stderr,"peak_rss=%ld (bytes on Darwin, KiB on Linux)\n",stats.ru_maxrss);
#endif
}
