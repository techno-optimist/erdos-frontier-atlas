// Exact postfilter for the ten-point census at threshold 25.
// All failures to complete a search within its work limits leave that
// template open. Read README.md for the geometric justification.
#define main unused_census_main
#include "../census.cpp"
#undef main
#include <sstream>
#include <map>

using namespace census;
using I = int64_t;
struct Unit {
    int a,b;  // symbol indices of a unit difference
    int v[M];
};
using Pair = std::pair<int,int>;
struct Choice {
    Pair p,q;
};
enum class Outcome { Pass, Fail, Branch };

// The incidence elimination preserves a common nonzero row sum, so
// all differences have sum zero. Omit the final coordinate.
struct Frame {
    Filter z;
    int d,q;
    Unit u[M*3];
    int budgets=0;
    std::vector<Choice> choices;
    static constexpr I high = 2 * I(Filter::LIMIT);
    static_assert(24 * high * high * high * high < INT64_MAX,
                  "integer determinant bound");
    bool extract(const Set& s) {
        int total=0;
        d=z.d-1;
        if(d<=0) return false;
        for(int j=0;j<z.d;++j) total+=z.row[0][j];
        if (!total) throw std::runtime_error("translation");
        for(int i=0;i<z.m;++i) {
            int sum=0;
            for(int h=0;h<z.d;++h) sum+=z.row[i][h];
            if(sum!=total) throw std::runtime_error("different row sums");
            for(int j=(i<z.n ? 0 : z.n); j<i; ++j) {
                if(!std::memcmp(z.row[i],z.row[j],d*sizeof(int))) return false;
            }
        }
        q=0;
        for(int i=z.n;i<z.m;++i) for(int j:s[i-z.n]) {
            Unit &w=u[q];
            w.a=i; w.b=j;
            int sign=0;
            for(int h=0;h<d;++h) {
                int x=z.row[i][h]-z.row[j][h];
                if(!sign && x) sign=x<0?-1:1;
                w.v[h]=x*sign;
            }
            if(!sign) return false;
            if(sign==-1) std::swap(w.a,w.b);
            bool duplicate=false;
            for(int k=0;k<q;++k) {
                if(!std::memcmp(w.v,u[k].v,d*sizeof(int))) {
                    duplicate=true;break;
                }
            }
            if(!duplicate) ++q;
        }
        return true;
    }
    static I det2(const Unit& a,const Unit& b,int x,int y) {
        return I(a.v[x])*b.v[y]-I(a.v[y])*b.v[x];
    }
    static I det3(const Unit& a,const Unit& b,const Unit& c,int x,int y,int z) {
        return det2(a,b,x,y)*c.v[z]+det2(a,b,y,z)*c.v[x]+det2(a,b,z,x)*c.v[y];
    }
    // A signed index is one-based.
    Pair edge(int w) const {
        const auto& v=u[std::abs(w)-1];
        return w>0 ? Pair(v.a,v.b) : Pair(v.b,v.a);
    }
    Square square(Pair pair) const {
        auto [a,b]=edge(pair.first);
        auto [c,e]=edge(pair.second);
        return {a,c,b,e};
    }
    // sum coeff[i]*u[id[i]]=0; check triangle inequality and its equality
    // cases. A four-term zero sum with equal absolute coefficients cancels
    // in pairs. Record one such relation to branch on if needed.
    bool circuit(int k,std::array<int,4> id,std::array<I,4> coeff) {
        I sum=0,largest=0;
        int first=-1;
        for(int h=0;h<k;++h) {
            id[h]=(id[h]+1)*(coeff[h]>0?1:-1);
            I value=std::abs(coeff[h]);
            if(!value) return true; // ignore this shorter relation
            sum += value;
            if(value>largest) { largest=value; first=h; }
        }
        if(2*largest>sum) return false;
        if(2*largest==sum) {
            // Each smaller signed term must be opposite the largest.
            int j=(first+1)%k;
            choices={{{id[first],id[j]},{0,0}}};
        } else if(k==4 && 4*largest==sum && choices.empty()) {
            for(int j=1;j<=3;++j) {
                choices.push_back({{id[0],id[j]},{id[j%3+1],id[(j+1)%3+1]}});
            }
        }
        return true;
    }
    Outcome analyze() {
        choices.clear();
        for(int i=0;i<q;++i) {
            const auto& a=u[i];
            int x=0;
            while(!a.v[x]) ++x;
            for(int j=i+1;j<q;++j) {
                const auto& b=u[j];
                int y=0;
                while(y<d && !det2(a,b,x,y)) ++y;
                if(y==d) return Outcome::Fail;
                for(int k=j+1;k<q;++k) {
                    const auto& c=u[k];
                    int h=0;
                    while(h<d && !det3(a,b,c,x,y,h)) ++h;
                    if(h==d) {
                        if(!circuit(3,{i,j,k,0},
                            {det2(b,c,x,y),-det2(a,c,x,y),det2(a,b,x,y),0}))
                            return Outcome::Fail;
                        continue;
                    }
                    I h3=det3(a,b,c,x,y,h);
                    for(int l=k+1;l<q;++l) {
                        const auto& w=u[l];
                        I h0=-det3(b,c,w,x,y,h);
                        I h1=det3(a,c,w,x,y,h);
                        I h2=-det3(a,b,w,x,y,h);
                        int t=0;
                        while(t<d && h0*a.v[t]+h1*b.v[t]+h2*c.v[t]+h3*w.v[t]==0) ++t;
                        if(t==d && !circuit(4,{i,j,k,l},{h0,h1,h2,h3}))
                            return Outcome::Fail;
                    }
                }
            }
        }
        return choices.empty() ? Outcome::Pass : Outcome::Branch;
    }
    template <class Checker> bool possible(const Set& s, Checker &checker, int depth=0) {
        if(!extract(s)) return false;
        if(q>30 || depth>=10 || ++budgets>60) return true; // fail open
        switch(analyze()) {
            case Outcome::Pass: return checker(*this);
            case Outcome::Fail: return false;
            case Outcome::Branch: break;
        }
        vector<std::pair<Square,Square>> cases;
        for(auto c:choices)
            cases.emplace_back(square(c.p),c.q.first ? square(c.q) : Square{-1,-1,-1,-1});
        auto old=z;
        for(auto [a,b]:cases) {
            z=old;
            if(!z.impose(a)) throw std::runtime_error("trivial branch");
            if(b.a>=0) z.impose(b);
            if(possible(s,checker,depth+1)) return true;
        }
        return false;
    }
};

Set parse(std::string line) {
    for(char& c:line) if(c==','||c=='['||c==']') c=' ';
    std::istringstream input(line);
    int a,b,c;
    Set s;
    int mult[N][N]{};
    while(input>>a) {
        if(!(input>>b>>c) || !(0<=a&&a<b&&b<c&&c<N) ||
           ++mult[a][b]>2 || ++mult[b][c]>2 || ++mult[a][c]>2)
            throw std::runtime_error("invalid triples");
        s.push_back({a,b,c});
    }
    if(s.size()<25 || s.size()>27 || !input.eof())
        throw std::runtime_error("invalid size or trailing data");
    if(std::set<Triple>(s.begin(),s.end()).size()!=s.size())
        throw std::runtime_error("duplicate triple");
    return s;
}

using Bits=uint32_t;
using Sextet=std::array<int,6>;
static inline Bits low(Bits x) {return x&-x;}
static inline int num(Bits x) {return __builtin_popcount(x);}
static inline int idx(Bits x) {return __builtin_ctz(x);}

struct RowFactory {
    const Frame &f;
    const Set &templates;
    int d,n;
    static constexpr int cap=30;
    using Vec=array<int,M>;
    bool forbidden[2*cap+1][2*cap+1]{};
    std::set<Vec> distinct;
    vector<Sextet> rows;
    bool repeated=false;
    explicit RowFactory(const Frame& frame,const Set& tpl):f(frame),templates(tpl),d(f.d),n(f.q) {}
    Vec primitive(const int *v,const int *w,int sign=-1) const {
        int g=0,s=1;
        Vec out{};
        for(int i=0;i<d;++i) {
            out[i]=v[i]+sign*w[i];
            if(g==0&&out[i]) s=out[i]<0?-1:1;
            g=std::gcd(g,out[i]);
        }
        if(g) for(int i=0;i<d;++i) out[i]/=g*s;
        return out;
    }
    void block() {
        const auto& z=f.z;
        for(int i=0;i<z.m;++i)
            for(int j=(i<z.n?0:z.n);j<i;++j)
                distinct.insert(primitive(z.row[i],z.row[j]));
        Vec zero{};
        for(int i=0;i<n;++i) distinct.insert(primitive(f.u[i].v,zero.data()));
        for(int i=1;i<=n;++i) for(int j=1;j<=n;++j) for(int s:{-1,1}) {
            bool bad=distinct.count(primitive(f.u[i-1].v,f.u[j-1].v,s));
            forbidden[cap+i][cap+j*s]=forbidden[cap-i][cap-j*s]=bad;
        }
    }
    // A row is safe only if every potential matching into three
    // antipodal pairs is impossible. Test all unblocked matchings,
    // imposing their three equations before the circuit test.
    bool matchable(const Sextet &r,Bits left,array<Pair,3> pairs={},int depth=0) const {
        if(!left) {
            Frame g{};
            g.z=f.z;
            for(auto pair:pairs) g.z.impose(f.square(pair));
            auto keep=[](const Frame&){return true;};
            return g.possible(templates,keep);
        }
        int i=idx(left);
        left^=low(left);
        for(Bits t=left;t;t^=low(t)) {
            int j=idx(t);
            pairs[depth]={r[i],r[j]};
            if(!forbidden[cap+r[i]][cap+r[j]] && matchable(r,left^low(t),pairs,depth+1)) return true;
        }
        return false;
    }
    bool zero(const Sextet &s) const {
        for(int i=0;i<d;++i) {
            int sum=0;
            for(int k:s) sum+=(k>0?1:-1)*f.u[std::abs(k)-1].v[i];
            if(sum) return false;
        }
        return true;
    }
    // Split each sorted signed row after position 3. Hashes are only for
    // matching candidate pairs; the full equation is always checked.
    void build() {
        block();
        using Half=array<int,3>;
        static constexpr size_t Buckets=16384;
        struct Entry { uint64_t hash; Half half; int next; };
        vector<Entry> table;
        int head[Buckets];
        std::fill(head,head+Buckets,-1);
        uint64_t h[2*cap+1]{};
        for(int j=1;j<=n;++j) {
            uint64_t a=0;
            for(int t=0;t<d;++t) a=a*UINT64_C(11400714819323198485)+uint64_t(f.u[j-1].v[t]);
            h[cap+j]=a; h[cap-j]=-a;
        }
        auto bucket=[](uint64_t x){return ((x*UINT64_C(16777619))>>32)&(Buckets-1);};
        for(int i=1;i<=n;++i) for(int j=i;j<=n;++j) for(int k=j;k<=n;++k)
            for(int s:{-j,j}) for(int t:{-k,k}) {
                if(i==-s || i==-t || s==-t) continue;
                uint64_t v=h[cap+i]+h[cap+s]+h[cap+t];
                auto b=bucket(v);
                table.push_back({v,{i,s,t},head[b]});
                head[b]=(int)table.size()-1;
            }
        for(int i=1;i<=n;++i) for(int j=i;j<=n;++j) for(int k=j;k<=n;++k)
            for(int p:{-i,i}) for(int s:{-j,j}) for(int t:{-k,k}) {
                if(p==-s || p==-t || s==-t) continue;
                uint64_t v=-(h[cap+p]+h[cap+s]+h[cap+t]);
                for(int a=head[bucket(v)];a>=0;a=table[a].next) {
                    if(table[a].hash!=v) continue;
                    auto [x,y,z]=table[a].half;
                    if(std::abs(z)>i || z==-p) continue;
                    Sextet r{x,y,z,p,s,t};
                    if(!zero(r) || matchable(r,63)) continue;
                    for(int l=0;l<4;++l) if(r[l]==r[l+2]) {
                        repeated=true;
                        return;
                    }
                    rows.push_back(r);
                }
            }
    }
};

struct Sweep25 {
    struct Row {
        Bits mask=0, twice=0, negative=0;
        explicit Row(const Sextet& r) {
            for(int j:r) {
                Bits b=Bits(1)<<(std::abs(j)-1);
                twice|=mask&b;mask|=b;
                if(j<0) negative|=b;
            }
        }
        int score(Bits x) const {
            return num(mask&(x^negative))+num(twice&(x^negative));
        }
    };
    int n=0;
    Bits all=0;
    vector<Row> rows;
    vector<Bits> neighbors;
    Bits index(Bits x) const { return x>all/2 ? all^x : x; }
    using Flags=__uint128_t;
    Flags positive[30]{},negative[30]{},singles[30]{};
    struct State {
        Flags odd=0,plus=0,minus=0;
    };
    // odd marks rows currently scoring 3. plus and minus are obligations
    // for the next term of such a row. A flip affecting that row must
    // continue 2,3,4 or 4,3,2, as in ORDER.md.
    State after(State r,Bits x,Bits f) const {
        int i=idx(f);
        Flags pos=x&f ? positive[i] : negative[i];
        Flags neg=x&f ? negative[i] : positive[i];
        r.odd^=singles[i];
        r.plus=(r.plus&~(pos|neg))|(r.odd&pos);
        r.minus=(r.minus&~(pos|neg))|(r.odd&neg);
        return r;
    }
    bool legal(State r,Bits x,Bits f) const {
        int i=idx(f);
        Flags pos=x&f ? positive[i] : negative[i];
        Flags neg=x&f ? negative[i] : positive[i];
        return !((r.plus&neg)|(r.minus&pos));
    }

    vector<Bits> seeds;
    vector<std::pair<Bits,Bits>> forbid[30];
    uint64_t visits=0,limit;
    size_t seedLimit=200000;
    std::string result="unknown";
    explicit Sweep25(const RowFactory& factory,uint64_t cap):limit(cap) {
        // Reindex labels by decreasing frequency and omit unused labels.
        int freq[30]{},id[30]{};
        vector<int> order;
        for(auto &r:factory.rows) for(int v:r) ++freq[std::abs(v)-1];
        for(int i=0;i<factory.n;++i) if(freq[i]) order.push_back(i);
        std::sort(order.begin(),order.end(),[&](int a,int b){
            return freq[a]!=freq[b] ? freq[a]>freq[b] : a<b;
        });
        n=order.size();
        all=(Bits(1)<<n)-1;
        for(int i=0;i<n;++i) id[order[i]]=i+1;
        for(auto r:factory.rows) {
            if(rows.size()==128) break; // retaining a subset only weakens the test
            for(auto &v:r) v=(v>0?1:-1)*id[std::abs(v)-1];
            rows.emplace_back(r);
            // No five terms all on one side. Each forbidden assignment
            // is checked once its largest-index label is assigned.
            auto row=rows.back();
            for(int k=0;k<6;++k) {
                Bits subset=0;
                for(int j=0;j<6;++j) if(k!=j) subset|=Bits(1)<<(std::abs(r[j])-1);
                forbid[31-__builtin_clz(subset)].push_back({subset,row.negative&subset});
            }
        }
    }
    void generate(Bits x,int h) {
        if(seeds.size()>seedLimit) return;
        if(h==n) {
            seeds.push_back(x);
            neighbors[index(x)]=Bits(1)<<31;
            return;
        }
        for(int s=0;s<=(h!=0);++s) {
            Bits y=x|(Bits(s)<<h);
            bool ok=true;
            for(auto [m,b]:forbid[h]) {
                Bits v=(y^b)&m;
                if(!v || v==m) {ok=false;break;}
            }
            if(ok) generate(y,h+1);
        }
    }
    bool descend(Bits x,Bits used,State r) {
        if(++visits>limit) {result="quota";return true;}
        if(used==all) {result="order";return true;}
        Bits can=neighbors[index(x)]&~used&all;
        while(can) {
            Bits f=low(can);
            can^=f;
            if(legal(r,x,f) && descend(x^f,used|f,after(r,x,f))) return true;
        }
        return false;
    }
    // Index the valid sign assignments modulo simultaneous negation.
    // Store bit 31 to mark membership, and bits 0,...,n-1 for allowed
    // single-label transitions. Complementary nodes have the same flips.
    bool possible() {
        if(n==0 || n>25 || rows.size()>128) {result="size";return true;}
        neighbors.resize((all+1)/2);
        generate(0,0);
        if(seeds.size()>seedLimit) {result="seeds";return true;}
        vector<int> counts(n);
        for(auto x:seeds) {
            auto& adj=neighbors[index(x)];
            for(int k=0;k<n;++k) {
                Bits f=Bits(1)<<k;
                if(neighbors[index(x^f)]) {
                    ++counts[k];
                    adj|=f;
                }
            }
        }
        Bits pivot=Bits(1)<<(std::min_element(counts.begin(),counts.end())-counts.begin());
        if(!counts[idx(pivot)]) {result="excluded";return false;}
        for(int k=0;k<(int)rows.size();++k) {
            auto& row=rows[k];
            for(Bits t=row.mask;t;t^=low(t)) {
                Bits f=low(t);
                Flags r=Flags(1)<<k;
                if(row.negative&f) negative[idx(f)]|=r;
                else positive[idx(f)]|=r;
                if(!(row.twice&f)) singles[idx(f)]|=r;
            }
        }
        for(auto x:seeds) if(neighbors[index(x)]&pivot) {
            State r{};
            for(int j=0;j<(int)rows.size();++j)
                if(rows[j].score(x)==3) r.odd|=Flags(1)<<j;
            if(descend(x^pivot,pivot,after(r,x,pivot))) return true;
        }
        result="excluded";
        return false;
    }
};

int main() {
    constexpr uint64_t limit=5000000;
    std::string line;
    int k=0,passed=0;
    std::map<std::string,int> totals;
    while(std::getline(std::cin,line)) {
        Frame f{};
        Set s=parse(line);
        if(!f.z.pass(N,s)) throw std::runtime_error("census record failed");
        std::string status="circuit";
        auto checker=[&](const Frame& frame) {
            RowFactory factory(frame,s);
            factory.build();
            if(factory.repeated) {status="repeat"; return false;}
            Sweep25 sweep(factory,limit);
            bool keep=sweep.possible();
            status=sweep.result;
            return keep;
        };
        if(f.possible(s,checker)) {
            // Even a budget exhausted in the outer recursion is reported.
            if(status!="order" && status!="seeds" && status!="quota" && status!="size")
                status="branchcap";
            ++passed;
            std::cout<<k<<" "<<status<<" "<<line<<"\n";
        }
        ++totals[status];
        ++k;
    }
    if(!std::cin.eof()) throw std::runtime_error("stream read failed");
    for(auto [label,num]:totals) std::cerr<<label<<"="<<num<<" ";
    std::cerr<<"input="<<k<<" open="<<passed<<"\n";
    std::cout.flush();
    if(!std::cout) throw std::runtime_error("stream write failed");
}
