// Independent census for OEIS A003829. Mathematical rules and target counts:
// https://github.com/fransys-code/unit-circles-nine-points/blob/main/PROOF.md §§1, 2, 4.
// This file implements the incidence and rhombus tests only. No geometric sufficiency claim.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>
#ifdef CENSUS_DOUBLE_CHECK
#include "audit.hpp"
#endif

namespace census {

using std::array;
using std::vector;
using u64 = uint64_t;
using Code = __uint128_t; // 120 bits for the triples of [10].
constexpr int N=10,T=30,M=N+T;
using Triple=array<int,3>;
using Set=vector<Triple>;
inline u64 bit(int i) {return u64(1)<<i;}
inline int pop(u64 &s) {int i=__builtin_ctzll(s); s &= s-1; return i;}
inline int count(u64 s) {return __builtin_popcountll(s);}
int index_of(int i,int j,int k) {
    if(i>j) std::swap(i,j);
    if(j>k) std::swap(j,k);
    if(i>j) std::swap(i,j);
    return k*(k-1)*(k-2)/6 + j*(j-1)/2 + i;
}
Set decode(Code code) {
    Set out;
    for(int k=2;k<N;++k) for(int j=1;j<k;++j) for(int i=0;i<j;++i) {
        if(code&1) out.push_back({i,j,k});
        code >>= 1;
    }
    return out;
}
void print(const Set& s) {
    putchar('[');
    bool first=true;
    for(auto [i,j,k]: s) {
        if(!first) putchar(',');
        first=false;
        printf("[%d,%d,%d]",i,j,k);
    }
    puts("]");
}

// Deterministic canonical form via individualization and color refinement.
// Each point is colored by its old color and sorted multiset of neighbor-color
// PAIRS in its link. Individualize each member of the first smallest ambiguous
// color and take the least complete code in this equivariant search tree.
using Colors=array<int,N>;
struct Signature {
    int color, degree;
    array<int,N-1> links;
    bool operator<(const Signature& b) const {
        if(color!=b.color) return color<b.color;
        if(degree!=b.degree) return degree<b.degree;
        return std::lexicographical_compare(links.begin(),links.begin()+degree,
                                            b.links.begin(),b.links.begin()+degree);
    }
};
Code canonical(int n, const Set& s, Colors colors={}, int groups=1) {
    while(groups<n) {
        Signature sig[N];
        int order[N];
        for(int i=0;i<n;++i) {sig[i].color=colors[i]; sig[i].degree=0; order[i]=i;}
        for(auto p:s) for(int a=0;a<3;++a) {
            int i=p[a], j=colors[p[(a+1)%3]], k=colors[p[(a+2)%3]];
            if(j>k) std::swap(j,k);
            sig[i].links[sig[i].degree++]=N*k+j;
        }
        for(int i=0;i<n;++i) std::sort(sig[i].links.begin(),sig[i].links.begin()+sig[i].degree);
        std::sort(order,order+n,[&](int a,int b){return sig[a]<sig[b];});
        int num=1;
        colors[order[0]]=0;
        for(int j=1;j<n;++j) {
            num += sig[order[j-1]] < sig[order[j]];
            colors[order[j]]=num-1;
        }
        if(num==groups) break;
        groups=num;
    }
    if(groups==n) {
        Code code=0;
        for(auto [i,j,k]:s) code |= Code(1)<<index_of(colors[i],colors[j],colors[k]);
        return code;
    }
    int size[N]{}, pick=-1;
    for(int i=0;i<n;++i) ++size[colors[i]];
    for(int c=0;c<groups;++c)
        if(size[c]>1 && (pick<0 || size[c]<size[pick])) pick=c;
    Code best=~Code(0);
    for(int i=0;i<n;++i) if(colors[i]==pick) {
        Colors branch=colors;
        branch[i]=groups;
        best=std::min(best,canonical(n,s,branch,groups+1));
    }
    return best;
}

struct Square {int a,b,c,d;}; // a+b = c+d
struct Arc {int to,p,q;};

// Each row is a symbol expressed in a common basis over the rationals. A
// homogeneous rescaling of the entire matrix never affects any rule. All
// coefficients are exact integers; guard before a product can overflow.
struct Filter {
    int n,m,d;
    int row[M][M];
    static constexpr int LIMIT=8191;
    static_assert(8LL*LIMIT*LIMIT < INT32_MAX);
    u64 original[M];
    struct Edge {int i,j,g,next;};
    Edge edges[3*T];
    static constexpr int Buckets=256;
    int head[Buckets];

    // Eliminate one coordinate from all symbol rows when a+b=c+d is new.
    bool impose(Square cyc) {
        auto [a,b,c,e]=cyc;
        int r[M], p=-1;
        for(int h=0;h<d;++h) {
            r[h]=row[a][h]+row[b][h]-row[c][h]-row[e][h];
            if(r[h] && (p<0 || abs(r[h])<abs(r[p]))) p=h;
        }
        if(p<0) return false;
        int pivot=abs(r[p]), sign=r[p]<0 ? -1 : 1;
        --d;
        r[p]=r[d];
        int high=0;
        for(int i=0;i<m;++i) {
            int* v=row[i];
            int f=v[p]*sign;
            v[p]=v[d];
            if(f==0 && pivot==1) continue;
            for(int h=0;h<d;++h) {
                v[h]=v[h]*pivot-f*r[h];
                high=std::max(high,abs(v[h]));
            }
        }
        if(high>LIMIT) {
            int g=0;
            for(int i=0;i<m;++i) for(int h=0;h<d;++h) g=std::gcd(g,row[i][h]);
            if(high/g>LIMIT) throw std::overflow_error("increase coefficient width and rerun");
            for(int i=0;i<m;++i) for(int h=0;h<d;++h) row[i][h]/=g;
        }
        return true;
    }

    // Solve initial squares by traversing the graph on circle centers.
    // Each tree edge fixes its child relative to the root and the points.
    // Every non-tree edge supplies one remaining equation.
    void initialize(int k, const Set& s) {
        n=k; m=n+(int)s.size(); d=n;
        int seen[N][N]{}, length[M]{};
        Arc adj[M][3];
        for(int a=0;a<m;++a) {
            std::fill(row[a],row[a]+m,0);
            original[a]=0;
        }
        for(int i=0;i<n;++i) row[i][i]=1;
        for(int i=n;i<m;++i) {
            auto t=s[i-n];
            for(int u=0;u<3;++u) {
                int x=t[u], y=t[(u+1)%3];
                original[i] |= bit(x);
                original[x] |= bit(i);
                if(x>y) std::swap(x,y);
                int j=seen[x][y];
                if(j) {
                    adj[i][length[i]++]={j,x,y};
                    adj[j][length[j]++]={i,x,y};
                } else seen[x][y]=i;
            }
        }
        int queue[T], parent[M]{};
        Square extra[45];
        int nextra=0;
        for(int root=n;root<m;++root) if(!parent[root]) {
            row[root][d++]=1;
            parent[root]=root;
            int end=1; queue[0]=root;
            for(int j=0;j<end;++j) {
                int a=queue[j];
                for(int u=0;u<length[a];++u) {
                    auto [b,x,y]=adj[a][u];
                    if(!parent[b]) {
                        parent[b]=a;
                        queue[end++]=b;
                        for(int h=0;h<d;++h) row[b][h]=-row[a][h];
                        ++row[b][x]; ++row[b][y];
                    } else if(a<b && parent[a]!=b && parent[b]!=a) {
                        extra[nextra++]={a,b,x,y};
                    }
                }
            }
        }
        for(int i=0;i<nextra;++i) impose(extra[i]);
    }

    // Primitive integer direction of (i-j), up to sign. The returned signed
    // multiplier retains scale. The hash only locates a bucket. Comparison
    // always uses all coordinates, so collisions cannot affect the result.
    int direction(int i,int j,int& key) const {
        int g=0,sign=1;
        for(int h=0;h<d && g!=1;++h) {
            int x=row[i][h]-row[j][h];
            if(!g && x) sign=x<0 ? -1 : 1;
            g=std::gcd(g,x);
        }
        if(!g) return 0;
        g *= sign;
        uint32_t hash=0;
        for(int h=0;h<d;++h) hash=hash*16777619u+uint32_t((row[i][h]-row[j][h])/g);
        key=(hash^(hash>>16))&(Buckets-1);
        return g;
    }
    int match(int i,int j,int key,int g) const {
        for(int a=head[key];a!=-1;a=edges[a].next) {
            auto [x,y,f,next]=edges[a];
            int h=0;
            while(h<d && (row[i][h]-row[j][h])*f == (row[x][h]-row[y][h])*g) ++h;
            if(h==d) return abs(f);
        }
        return 0;
    }
    bool pass(int k,const Set& s) {
        initialize(k,s);
        for(;;) {
            for(int i=0;i<m;++i) for(int j=(i<n ? 0 : n);j<i;++j) {
                if(std::memcmp(row[i],row[j],d*sizeof(int))==0) return false;
            }
            int entries=0;
            std::fill(head,head+Buckets,-1);
            for(int i=n;i<m;++i) for(int j:s[i-n]) {
                int key, g=direction(i,j,key);
                if(!g) return false;
                int f=match(i,j,key,g);
                if(f && f!=abs(g)) return false;
                if(!f) {
                    edges[entries]={i,j,g,head[key]};
                    head[key]=entries++;
                }
            }
            // An inferred edge is equal up to sign to some original edge,
            // even after further quotienting. Rebuild all of them each round.
            u64 graph[M], distinct[M];
            std::copy(original,original+m,graph);
            std::copy(original,original+m,distinct);
            bool changed=false;
            for(int i=1;i<m;++i) {
                u64 others=(bit(i)-1)&~original[i];
                while(others) {
                    int j=pop(others);
                    int key, g=direction(i,j,key);
                    if(!g) continue; // point-center coincidence allowed
                    int f=match(i,j,key,g);
                    if((i<n)==(j<n) || f) {
                        distinct[i]|=bit(j); distinct[j]|=bit(i);
                    }
                    if(f==abs(g)) {
                        graph[i]|=bit(j); graph[j]|=bit(i);
                        changed=true;
                    }
                }
            }
            if(!changed) return true;
            bool imposed=false;
            for(int i=0;i<m && !imposed;++i) {
                u64 js=distinct[i]&(bit(i)-1);
                while(js && !imposed) {
                    int j=pop(js);
                    u64 common=graph[i]&graph[j];
                    while(common && !imposed) {
                        int a=pop(common);
                        u64 bs=common&distinct[a];
                        while(bs && !imposed) imposed=impose({i,j,a,pop(bs)});
                    }
                }
            }
            if(!imposed) return true;
        }
    }
};

struct Level {
    int n,minimum;
    bool audit;
    bool ties=false;
    Filter filter;
    Set cur;
    std::set<Code> passed[T+1], seen[T+1];
    u64 raw[T+1]{}, positive[T+1]{};
    int deg[N],old[N],target;
    u64 avail[N];
    Level(int n_,int minimum_,bool audit_) : n(n_),minimum(minimum_),audit(audit_) {}

    // Optional equivariant tie-break. Select a minimum-degree point with
    // least (score, distinct neighbors). The score sums (ab)^2+a+b over
    // incident triples whose other vertices have final degrees a and b.
    // Keep *all* ties. This leaves at least one deletion for every class.
    bool selected() const {
        int degree[N]{}, score[N]{}, neighbors[N]{};
        for(auto p:cur) for(int i:p) ++degree[i];
        int low=degree[n-1];
        for(auto p:cur) for(int u=0;u<3;++u) if(degree[p[u]]==low) {
            int j=p[(u+1)%3], k=p[(u+2)%3];
            int a=degree[j], b=degree[k];
            score[p[u]] += (a*b)*(a*b)+a+b;
            neighbors[p[u]] |= (1<<j)|(1<<k);
        }
        for(int i=0;i<n-1;++i) if(degree[i]==low) {
            if(score[i]<score[n-1]) return false;
            if(score[i]==score[n-1] && count(neighbors[i])<count(neighbors[n-1])) return false;
        }
        return true;
    }
    void candidate() {
        int t=(int)cur.size();
        ++raw[t];
        if(ties && n>=9 && !selected()) return;
        Code code=0;
        if(audit) {
            code=canonical(n,cur);
            if(!seen[t].insert(code).second) return;
        }
        const bool accepted=filter.pass(n,cur);
#ifdef CENSUS_DOUBLE_CHECK
        if(accepted!=recheck::accept(n,cur))
            throw std::runtime_error("independent filters disagree");
#endif
        if(!accepted) return;
        ++positive[t];
        if(!audit) code=canonical(n,cur);
        passed[t].insert(code);
    }
    void seed() {
        for(int mask=0;mask<(1<<10);++mask) if(count(mask)>=minimum) {
            cur=decode(mask);
            int mult[N][N]{};
            bool valid=true;
            for(auto t:cur) for(int j=0;j<3;++j) for(int i=0;i<j;++i)
                if(++mult[t[i]][t[j]]>2) valid=false;
            if(valid) candidate();
        }
    }
    // Form the link of new point (n-1), processing old points in order. Pick
    // precisely the neighbors with higher indices now, so every link occurs
    // once. deg[] counts link edges chosen so far, old[] counts old triples.
    void links(int v,int remaining,u64 room) {
        if(!remaining) {
            for(int i=v;i<n-1;++i) if(deg[i]+old[i]<target) return;
            candidate();
            return;
        }
        if(v>=n-2) return;
        int required=0, capacity=0;
        for(int i=v;i<n-1;++i) {
            required += std::max(0,target-old[i]-deg[i]);
            capacity += 2-deg[i];
        }
        if(required>2*remaining || capacity<2*remaining) return;
        int need=target-old[v]-deg[v];
        if(need<=0) links(v+1,remaining,room);
        if(deg[v]==2) return;
        u64 js=avail[v]&room;
        while(js) {
            int j=pop(js);
            cur.push_back({v,j,n-1});
            u64 room1=room;
            if(++deg[j]==2) room1 &= ~bit(j);
            if(need<=1) links(v+1,remaining-1,room1);
            if(deg[v]==0 && remaining>=2) {
                u64 ks=js;
                while(ks) {
                    int k=pop(ks);
                    cur.push_back({v,k,n-1});
                    u64 room2=room1;
                    if(++deg[k]==2) room2 &= ~bit(k);
                    links(v+1,remaining-2,room2);
                    --deg[k];
                    cur.pop_back();
                }
            }
            --deg[j];
            cur.pop_back();
        }
    }
    void extend(Code source) {
        cur=decode(source);
        int t=(int)cur.size(),mult[N][N]{};
        std::fill(old,old+N,0); std::fill(deg,deg+N,0);
        for(auto p:cur) for(int j=0;j<3;++j) {
            ++old[p[j]];
            for(int i=0;i<j;++i) ++mult[p[i]][p[j]];
        }
        int limit=std::min(n-1,3*t/(n-3));
        for(int i=0;i<n-1;++i) {
            limit=std::min(limit,old[i]+2);
            avail[i]=0;
            for(int j=i+1;j<n-1;++j) if(mult[i][j]<2) avail[i]|=bit(j);
        }
        for(target=std::max(0,minimum-t);target<=limit;++target)
            links(0,target,bit(n-1)-1);
    }

    // Alternate verification route: choose an ordinary subset of admissible
    // pairs. Check the minimum-degree rule only after the subset is complete.
    // This deliberately uses none of links()'s vertex bounds or bit masks.
    Set pairs;
    void subset(int first,int left) {
        if(!left) {
            for(int i=0;i<n-1;++i) if(old[i]+deg[i]<target) return;
            candidate();
            return;
        }
        for(int q=first;q+left<=(int)pairs.size();++q) {
            auto [a,b,c]=pairs[q];
            if(deg[a]==2 || deg[b]==2) continue;
            ++deg[a]; ++deg[b];
            cur.push_back({a,b,c});
            subset(q+1,left-1);
            cur.pop_back();
            --deg[a]; --deg[b];
        }
    }
    void by_subsets(Code source) {
        // Reverse both old labels and triple order to exercise other pivots.
        cur=decode(source);
        std::reverse(cur.begin(),cur.end());
        std::fill(old,old+N,0); std::fill(deg,deg+N,0);
        for(auto &p:cur) {
            auto [a,b,c]=p;
            p={n-2-c,n-2-b,n-2-a};
            for(int x:p) ++old[x];
        }
        pairs.clear();
        for(int b=1;b<n-1;++b) for(int a=0;a<b;++a) {
            int uses=0;
            for(auto [i,j,k]:cur) uses+=(i==a || j==a) && (j==b || k==b);
            if(uses<2) pairs.push_back({a,b,n-1});
        }
        for(target=0;target<n;++target) {
            int size=(int)cur.size()+target;
            if(size>=minimum && n*target<=3*size) subset(0,target);
        }
    }
};

double elapsed() {
    using namespace std::chrono;
    static auto start=steady_clock::now();
    return duration<double>(steady_clock::now()-start).count();
}
int run(int argc,char**argv) {
    if(argc==2 && std::string(argv[1])=="--check") {
        int n,t;
        while(std::cin>>n) {
            if(!(std::cin>>t)) throw std::runtime_error("missing triple count");
            if(n<3 || n>N || t<0 || t>T) throw std::runtime_error("invalid size");
            Set s;
            int mult[N][N]{};
            Code mask=0;
            while(t--) {
                int i,j,k;
                if(!(std::cin>>i>>j>>k) || !(0<=i && i<j && j<k && k<n))
                    throw std::runtime_error("invalid triple");
                Code b=Code(1)<<index_of(i,j,k);
                if((mask&b) || ++mult[i][j]>2 || ++mult[j][k]>2 || ++mult[i][k]>2)
                    throw std::runtime_error("duplicate or overfull pair");
                mask |= b;
                s.push_back({i,j,k});
            }
            Filter f;
            if(f.pass(n,s)) print(decode(canonical(n,s))); else puts("null");
        }
        if(!std::cin.eof()) throw std::runtime_error("invalid input");
        return 0;
    }
    std::string mode=argc==5 ? argv[4] : "";
    if(argc<3 || argc>5 || (mode!="" && mode!="--pairs" && mode!="--ties")) {
        fprintf(stderr,"usage: census N MIN_T [LAST_AUDIT_N [--pairs|--ties]] > survivors.jsonl\n"
                       "       census --check < 'n t i j k ...' records\n");
        return 2;
    }
    int last=std::stoi(argv[1]), minimum[N+1]{}, audit=(argc>3 ? std::stoi(argv[3]) : 5);
    if(last<5 || last>N) throw std::runtime_error("5 <= N <= 10");
    minimum[last]=std::stoi(argv[2]);
    if(minimum[last]<0 || minimum[last]>T) throw std::runtime_error("invalid threshold");
    for(int i=last;i>5;--i) minimum[i-1]=minimum[i]-(3*minimum[i])/i;
    vector<Code> parents;
    elapsed();
    for(int n=5;n<=last;++n) {
        Level level(n,minimum[n],n<=audit);
        level.ties=(mode=="--ties");
        double begin=elapsed();
        size_t done=0;
        if(n==5) level.seed();
        else for(Code code:parents) {
            if(mode=="--pairs") level.by_subsets(code);
            else level.extend(code);
            if(++done%10000==0) fprintf(stderr,"  n=%d %zu/%zu parents  %.2fs\n",n,done,parents.size(),elapsed()-begin);
        }
        parents.clear();
        fprintf(stderr,"n=%d threshold=%d elapsed=%.3fs total=%.3fs\n",n,minimum[n],elapsed()-begin,elapsed());
        for(int t=0;t<=T;++t) if(level.raw[t]) {
            fprintf(stderr,"  t=%2d raw=%llu ",t,(unsigned long long)level.raw[t]);
            if(level.audit) fprintf(stderr,"candidates=%zu ",level.seen[t].size());
            fprintf(stderr,"accepted_before_dedup=%llu pass=%zu\n",(unsigned long long)level.positive[t],level.passed[t].size());
            if(n==9 && !level.passed[t].empty()) {
                size_t hist[N]{};
                for(Code code:level.passed[t]) {
                    int degrees[N]{};
                    for(auto p:decode(code)) for(int i:p) ++degrees[i];
                    ++hist[*std::min_element(degrees,degrees+n)];
                }
                fprintf(stderr,"    min degree: ");
                for(int j=0;j<n;++j) if(hist[j]) fprintf(stderr,"%d=>%zu ",j,hist[j]);
                fprintf(stderr,"\n");
            }
            for(Code code:level.passed[t]) {
                if(n==last) print(decode(code));
                else parents.push_back(code);
            }
        }
        fprintf(stderr,"  next parents=%zu\n",parents.size());
    }
    return 0;
}
} // namespace census
int main(int argc,char**argv) {
    try {
        int rc=census::run(argc,argv);
        if(std::fflush(stdout) || std::ferror(stdout))
            throw std::runtime_error("output stream failed");
        return rc;
    } catch(const std::exception& e) {
        std::fprintf(stderr,"census failed: %s\n",e.what());
        return 1;
    }
}
