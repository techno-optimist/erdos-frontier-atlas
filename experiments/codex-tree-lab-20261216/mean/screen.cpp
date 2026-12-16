// Strict domination on (0,infinity) by a collection of eligible trees.
// Build with the tree catalogue for problem 743 in the include path.
#include "trees.hpp"
#include <cmath>

static_assert(limit==20);
struct Polynomial {
    array<int64_t,21> c{};
    int d=0;
    void multiply(const Polynomial& b) {
        array<int64_t,21> v{};
        for (int i=0;i<=d;++i) for (int j=0;j<=b.d;++j)
            v[i+j]+=c[i]*b.c[j];
        d+=b.d;
        c=v;
    }
    void add(const Polynomial& b) {
        for (int j=0;j<=b.d;++j) c[j]+=b.c[j];
        d=max(d,b.d);
    }
    // This score only proposes competitors. Never prune by its value.
    double score(double x) const {
        double z=0,m=0;
        for (int j=d;j>=0;--j) {
            z=z*x+c[j];
            m=m*x+j*c[j];
        }
        return m/(d*z);
    }
};

Polynomial polynomial(const Graph& g,int n) {
    Polynomial yes[20],no[20];
    for (int i=0;i<n;++i) {
        yes[i].c[1]=1;
        yes[i].d=1;
        no[i].c[0]=1;
    }
    for (int i=n-1;i>0;--i) {
        unsigned lower=g.a[i]&below(i);
        if (pop(lower)!=1) throw runtime_error("expected one parent");
        int p=first(lower);
        yes[p].multiply(no[i]);
        yes[i].add(no[i]);
        no[p].multiply(yes[i]);
    }
    yes[0].add(no[0]);
    return yes[0];
}

using Difference=array<int64_t,40>;
Difference compare(const Polynomial& a,const Polynomial& b) {
    Difference d{};
    for (int i=0;i<=a.d;++i) for (int j=0;j<=b.d;++j)
        d[i+j]+=(i*b.d-j*a.d)*a.c[i]*b.c[j];
    return d;
}

constexpr int bits=18, one=1<<bits;
using Wide=__int128;
constexpr Wide scale=Wide(1)<<50;

// If rev is true, evaluate the reversed coefficients at 1/x.
// Zero powers at either end have no effect on the sign at positive x.
bool positive(const Difference& d,int l,int h,bool rev) {
    int start=rev?0:39, last=rev?39:0, step=rev?1:-1;
    while (start!=last && !d[start]) start+=step;
    if (!d[start]) return false;
    while (!d[last]) last-=step;
    Wide low=0;
    for (int j=start;j!=last+step;j+=step) {
        Wide p=low*(low<0?h:l);
        low=p/one-(p%one<0)+Wide(d[j])*scale;
    }
    return low>0;
}

struct Pass {
    vector<Polynomial> seed;
    vector<int> hint[2],last_used;
    vector<Difference> differences;
    int tested=0;

    int competitor(int mid,bool rev) {
        int& index=hint[rev][mid];
        if (index<0) {
            double x=(mid+.5)/one;
            if (rev) x=1/x;
            index=0;
            double best=seed[0].score(x);
            for (int i=1;i<int(seed.size());++i) {
                double f=seed[i].score(x);
                if (f<best) {
                    best=f;
                    index=i;
                }
            }
        }
        return index;
    }
    bool dominated(const Polynomial& trial,int l,int h,bool rev) {
        int z=competitor((l+h)/2,rev);
        if (last_used[z]!=tested) {
            last_used[z]=tested;
            differences[z]=compare(trial,seed[z]);
        }
        if (positive(differences[z],l,h,rev)) return true;
        if (h==l+1) return false;
        int m=(l+h)/2;
        return dominated(trial,l,m,rev) && dominated(trial,m,h,rev);
    }
    void init() {
        need(!seed.empty(),"no eligible trees");
        hint[0].assign(one,-1);
        hint[1]=hint[0];
        differences.resize(seed.size());
        last_used.resize(seed.size());
    }
    bool exclude(const Polynomial& q) {
        ++tested;
        return dominated(q,0,one,false) && dominated(q,0,one,true);
    }
};

template<class F>
void each(const Catalogue& db,int top,int cap,F visit) {
    for (int n=1;n<=top;++n) for (int j=0;j<int(db.tree[n].size());++j) {
        const Graph& g=db.tree[n][j];
        int degree=0;
        for (int v=0;v<n;++v) degree=max(degree,g.degree(v));
        if (degree<=cap) visit(n,j,g,polynomial(g,n));
    }
}

int main() try {
    Catalogue db(limit);
    for (int top=3;top<=limit;++top) for (int cap:{20,3}) {
        vector<double> xs;
        for (int j=-24;j<=40;++j) xs.push_back(exp2(j/4.));
        vector<double> scores(xs.size(),2);
        vector<pair<int,int>> best(xs.size(),{1,0});
        each(db,top,cap,[&](int n,int j,const Graph&,const Polynomial& p) {
            for (size_t u=0;u<xs.size();++u) {
                double score=p.score(xs[u]);
                if (score<scores[u]-1e-12) {
                    scores[u]=score;
                    best[u]={n,j};
                }
            }
        });
        sort(best.begin(),best.end());
        best.erase(unique(best.begin(),best.end()),best.end());
        Pass screen;
        for (auto [n,j]:best) screen.seed.push_back(polynomial(db.tree[n][j],n));
        screen.init();
        each(db,top,cap,[&](int n,int j,const Graph& g,const Polynomial& p) {
            if (screen.exclude(p)) return;
            cout<<top<<" "<<cap<<" "<<n<<" "<<j<<" ";
            for (int u=1;u<n;u++) cout<<"0123456789ABCDEFGHIJ"[first(g.a[u])];
            cout<<" :";
            for (int k=0;k<=p.d;k++) cout<<" "<<p.c[k];
            cout<<"\n";
        });
        cout<<"total "<<top<<" "<<cap<<" "<<screen.tested<<"\n";
    }
    return 0;
} catch (const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
