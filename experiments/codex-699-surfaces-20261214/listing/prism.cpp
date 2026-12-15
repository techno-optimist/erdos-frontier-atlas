// c++ -std=c++17 -O3 prism.cpp -o prism && ./prism
#include <algorithm>
#include <array>
#include <cstdio>
#include <climits>
static_assert(sizeof(unsigned int)*CHAR_BIT>=32);
#include <cstdlib>
#include <numeric>
#include <vector>

namespace {
using std::sort;
using std::array;
using std::vector;
using Z = long long;
using Key = array<Z, 4>;
using Row = vector<unsigned int>;

constexpr int D=24, I=11, K=11;
constexpr int P=65521, L=3*D+I+K+1;
#if defined(LOW_STRIP) && defined(MEAN_STRIP)
#error select one parameter set
#elif defined(LOW_STRIP)
constexpr Z H=120000000, x0=20200*H/100000, cut=20198*H/100000, p0=15780*H/100000;
constexpr Z c1=742*H/10000, c2=86*H/1000;
constexpr bool fixed_width=true;
#elif defined(MEAN_STRIP)
constexpr Z H=120000000, x0=19900*H/100000, cut=19898*H/100000, p0=15880*H/100000;
constexpr Z c1=838*H/10000, c2=124*H/1000;
constexpr bool fixed_width=true;
#else
constexpr Z H=30000000, x0=19999*H/100000, cut=19998*H/100000, p0=19994*H/100000;
constexpr Z c1=82*H/1000, c2=114*H/1000;
constexpr bool fixed_width=false;
#endif
unsigned int bin[L][L], inv[P];

void require(bool flag) {
    if(!flag){ std::fprintf(stderr,"arithmetic check failed\n"); std::exit(1); }
}
void prepare() {
    for (int d=2; d*d<=P; ++d) require(P%d != 0);
    inv[1]=1;
    for (int d=2; d<P; ++d) inv[d]=P-(P/d)*inv[P%d]%P;
    for (int i=0; i<L; ++i) {
        bin[i][0]=1;
        for (int j=1; j<=i; ++j) bin[i][j]=(bin[i-1][j-1]+bin[i-1][j])%P;
    }
}
struct Box {
    Z c, x, u, b, p, A, B, C, chi;
    Box(Z z,Z dx=0,Z delta=0) {
        c=z; x=x0+dx; u=c-dx/2; b=2*x+u+delta;
        p=fixed_width?p0:p0-c/2; A=H+x-b; B=H-3*x-u-3*delta; C=b+x; chi=H+x-delta;
    }
    Z wt(int h,int i,int j) const {return h*(B-2*u)+i*A+j*(b-x);}
    Z cost(int a,int s,int t) const {return p*a+chi*(s+t);}
    Z columns2(int m,int i,int k) const {
        return (m+1)*(i+1)*(k+1)*(m*B+i*A+k*C);
    }
};
constexpr int count=6;
using Six=array<Z,count>;
const Box base((c1+c2)/2);
vector<Box> corners(Z left=c1,Z right=c2){
    vector<Box> vertices;
    for(Z c:{left,right}){
        Z e=H-3*x0-c-cut;
        require(e>0 && e%15==0);
        vertices.emplace_back(c);
        vertices.emplace_back(c,2*e/5);
        vertices.emplace_back(c,0,e/3);
    }
    return vertices;
}
const vector<Box> vertices=corners();
// Entries of C below use exponents (h,i,j) for q^h A^i z^j.
// In wt the last argument is k-j.
struct Basis {
    vector<Key> col,row;
    vector<int> pivot;
    Basis(int m,int i0,int k0,const Box &anchor=base){
        for(int i=0;i<=i0;i++)for(int j=0;j<=k0;j++){
            for(int h=0;h<=m;h++)col.push_back({anchor.wt(h,i,k0-j),h,i,j});
            for(int a=0;a<=3*m+i0+k0-i-j;a++)
                row.push_back({anchor.cost(a,i,j),a,i,j});
        }
        sort(col.begin(),col.end());sort(row.begin(),row.end());
        int n=col.size(), done=0;
        vector<Row> echelon(n);
        pivot.assign(n,-1);
        Row r(n);
        for(int e=0;e<(int)row.size() && done<n;e++){
            auto [w,a,s,t]=row[e];
            for(int u=0;u<n;u++){
                auto [v,h,i,j]=col[u];
                r[u]=i>=s&&j>=t?Z(bin[i][s])*bin[j][t]*bin[3*h+i+j-s-t][a]%P:0;
            }
            for(int u=0;u<n;u++)if(r[u]){
                auto &b=echelon[u];
                if(b.empty()){
                    unsigned f=inv[r[u]];
                    for(int l=u;l<n;l++) r[l]=r[l]*f%P;
                    b=r; pivot[u]=e; ++done; break;
                }
                unsigned f=P-r[u];
                for(int l=u;l<n;l++) r[l]=(r[l]+f*b[l])%P;
            }
        }
        require(done==n);
    }
};
struct Jet {
    Six sum{},mx{},low{};
    void compute(int m,int i){
        Basis B(m,i,0);
        for(int h=0;h<count;h++){
            const Box &v=vertices[h];
            vector<Z> l;
            for(auto [w,a,s,t]:B.row)l.push_back(v.cost(a,s,t));
            for(int e:B.pivot){ sum[h]+=l[e]; mx[h]=std::max(mx[h],l[e]); }
            sort(l.begin(),l.end());
            low[h]=std::accumulate(l.begin(),l.begin()+B.col.size(),Z(0));
        }
    }
};
Jet jets[D+1][I+K+1];
Jet angular(int m,int i,int k){
    Jet out;
    for(int t=0;t<=std::min(i,k);t++){
        int r=i+k-2*t;
        const Jet &J=jets[m][r];
        for(int h=0;h<count;h++){
            Z a=t*vertices[h].chi, cost=a*(m+1)*(r+1);
            out.sum[h]+=cost+J.sum[h];out.low[h]+=cost+J.low[h];
            out.mx[h]=std::max(out.mx[h],a+J.mx[h]);
        }
    }
    return out;
}
// Bound from support. Only invoked when crude projection fails.
Six lower(int m,int j,int k,Z c,const vector<Box> &vtx){
    Basis M(m,j,k,Box(c));
    Six hi{},res;res.fill(Z(1)<<50);
    bool gotm=false,gotj=false,gotk=false,got0=false;
    for(int e=0;e<(int)M.col.size();e++){
        auto [a,b,i,l]=M.col[e];
        auto [w,y,s,t]=M.row[M.pivot[e]];
        gotm|=b==m; gotj|=i==j; gotk|=l==k; got0|=l==0;
        for(int h=0;h<count;h++){
            const Box &v=vtx[h];
            hi[h]=std::max(hi[h],v.cost(y,s,t));
            if(gotm&&gotj&&gotk&&got0){
                Z wt=v.wt(b,i,k-l)+m*v.u+k*v.x;
                res[h]=std::min(res[h],wt-hi[h]);
            }
        }
    }
    return res;
}


int calls[7]{};
Z worst=-(Z(1)<<55);
array<Z,6> record{};
int fail=0;

bool verify(int m,int j,int k,Z n,const Six &diff,int a,int b,int depth){
    ++calls[depth];
    Z c=c1+(c2-c1)*a/32,e=c1+(c2-c1)*b/32;
    require((e-c)%4==0);
    Six low=lower(m,j,k,(c+e)/2,corners(c,e));
    Z maxgap=-(Z(1)<<55);
    int wh=0;
    for(int h=0;h<count;h++){
        int l=h%3,x=h<3?a:b;
        Z value=(32-x)*diff[l]+x*diff[l+3]-64*n*low[h];
        if(value>maxgap){maxgap=value;wh=h;}
    }
    if(maxgap>=0&&b-a>1){
        int mid=(a+b)/2;
        bool left=verify(m,j,k,n,diff,a,mid,depth+1);
        bool right=verify(m,j,k,n,diff,mid,b,depth+1);
        return left&&right;
    }
    if(maxgap>worst){worst=maxgap;record={m,j,k,a,b,wh};}
    if(maxgap>=0&&fail++<15)
        std::printf("Failed %d %d %d in %d-%d vertex %d by %.7f\n",m,j,k,a,b,wh,double(maxgap)/(64*n*H));
    return maxgap<0;
}
void negative_control(){
    // The full-volume upper bound loses its saving at this coarser partition.
    const Box &v=vertices[0];
    Z s=0;
    for(int l=0;l<=std::min(I,K);l++){
        int d=I+K-2*l;
        vector<Z> w;
        for(int r=0;r<=d;r++)for(int a=0;a<=3*D+d-r;a++)
            w.push_back(v.cost(a,r,l)-a*(H/100));
        sort(w.begin(),w.end());
        s+=std::accumulate(w.begin(),w.begin()+(D+1)*(d+1),Z(0));
    }
    Z value=v.columns2(D,I,K)-2*s;
    require(value>0);
    std::printf("Rejected p-0.01, first vertex %lld\n",value);
}
int test(){
    for(int m=0;m<=D;m++)for(int i=0;i<=I+K;i++)jets[m][i].compute(m,i);
    Jet main=angular(D,I,K);
    Six V{};
    int crude=0; Z coarse=-(Z(1)<<55);
    for(int h=0;h<count;h++){
        V[h]=vertices[h].columns2(D,I,K)-2*main.low[h];
        require(V[h]<0); std::printf("Vertex %d full %lld gap %lld\n",h,V[h],main.sum[h]-main.low[h]);
    }
    std::fflush(stdout);
    for(int m=0;m<=D;m++)for(int j=0;j<=I;j++)for(int k=0;k<=K;k++){
        if(!j&&!k)continue;
        int d=D-m,i=I-j,r=K-k;
        Z n=(d+1)*(i+1)*(r+1);
        Jet mult=angular(d,i,r),fact=angular(m,j,k);
        Six diff{},low{};
        bool refine=false;
        Z score=-(Z(1)<<55);
        Z top=std::max({base.wt(m,0,0),base.wt(0,j,0),base.wt(0,0,k)});
        for(int h=0;h<count;h++){
            const Box &v=vertices[h];
            diff[h]=V[h]-v.columns2(d,i,r)+2*mult.sum[h];
            Z best=top==base.wt(m,0,0)?v.wt(m,0,0):
                (top==base.wt(0,j,0)?v.wt(0,j,0):v.wt(0,0,k))+std::min(Z(0),m*(v.B-2*v.u));
            low[h]=best+m*v.u+k*v.x-fact.mx[h];
            score=std::max(score,diff[h]-2*n*low[h]);
            if(diff[h]>=2*n*low[h])refine=true;
        }
        if(refine)verify(m,j,k,n,diff,0,32,0);
        else {coarse=std::max(coarse,score);++crude;}
    }
    std::printf("Coarse %d worst %lld\n",crude,coarse);
    std::printf("Refinement calls by depth");
    for (int a:calls) std::printf(" %d",a);
    std::printf("\nWorst refined gap %lld for",worst);
    for (auto a:record)std::printf(" %lld",a);
    std::printf("\n%d failures\n",fail);
    require(crude+calls[0]==3575);
#ifdef LOW_STRIP
    require(calls[1]==0);
#else
    // The failed certificates on the undivided interval are part of the check.
    require(calls[1]>0 && calls[1]%2==0);
#endif
    require(coarse<0 && worst<0);
    return fail;
}
}
int main(){
    prepare();negative_control();
    return test()!=0;
}
