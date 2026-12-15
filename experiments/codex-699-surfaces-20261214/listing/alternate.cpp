// Independent corner audit, using columns rather than rows for pivot selection.
// c++ -O3 -std=c++17 -fno-modules alternate.cpp -o alternate && ./alternate
#include <algorithm>
#include <array>
#include <cassert>
#include <utility>
#ifdef NDEBUG
#error Enable assertions for this audit
#endif
#include <cstdio>
#include <vector>
using namespace std;
using I=long long;
#if defined(LOW_STRIP) && defined(MEAN_STRIP)
#error select one parameter set
#elif defined(LOW_STRIP)
constexpr I unit=3000000, x0=20200*30, top=20198*30, p0=15780*30;
constexpr int lo=742*300, hi=860*300;
constexpr bool fixed_width=true;
#elif defined(MEAN_STRIP)
constexpr I unit=3000000, x0=19900*30, top=19898*30, p0=15880*30;
constexpr int lo=838*300, hi=1240*300;
constexpr bool fixed_width=true;
#else
constexpr I unit=1500000, x0=19999*15, top=19998*15, p0=19994*15;
constexpr int lo=82*1500, hi=114*1500;
constexpr bool fixed_width=false;
#endif
constexpr int base=(lo+hi)/2;
constexpr I scale= fixed_width?40:20;
constexpr unsigned prime=8191;
struct Point {
    I x,u,b,s,a,p,t;
    Point(I c, int corner=0){
        I e=unit-3*x0-top-c;
        assert(e>0 && e%15==0);
        x=x0+(corner==1?2*e/5:0);
        I d=corner==2?e/3:0;
        u=c-(x-x0)/2;
        b=2*x+u+d;
        s=unit-3*x-2*u-3*d;
        a=unit+x-b;
        p=fixed_width?p0:p0-c/2;
        t=unit+x-d;
    }
    I col(int m,int z,int h,int i,int j) const {
        return (m-h)*u+h*s+i*a+(z-j)*b+j*x;
    }
    I row(int r,int i,int j) const {return p*r+(i+j)*t;}
    I full2(int m,int i,int k) const {
        return ((m+1)*(i+1)*(k+1))*(m*(u+s)+i*a+k*(x+b));
    }
};
using Key=array<I,4>;
using Data=vector<unsigned>;
unsigned choose0[96][96],inverse[prime];
struct Matrix {
    vector<Key> cols, rows;
    vector<int> pivots;
    Matrix(int m,int i,int k,int c){
        Point o(c);
        for(int l=0;l<=i;l++)for(int j=0;j<=k;j++){
            for(int h=0;h<=m;h++)
                cols.push_back({o.col(m,k,h,l,j),h,l,j});
            for(int r=0;r<=3*m+i+k-l-j;r++)
                rows.push_back({o.row(r,l,j),r,l,j});
        }
        sort(cols.begin(),cols.end());
        sort(rows.begin(),rows.end());
        vector<Data> basis;
        for(Key key:cols){
            auto [unused,h,l,j]=key;
            Data v(rows.size());
            for(int q=0;q<int(rows.size());q++){
                auto [cost,r,e,f]=rows[q];
                if(e<=l&&f<=j)
                    v[q]=(I(choose0[l][e])*choose0[j][f]*choose0[3*h+l+j-e-f][r])%prime;
            }
            for(int u=0;u<int(pivots.size());u++){
                int b=pivots[u];
                if(v[b]){
                    const Data &w=basis[u];
                    unsigned multiplier=prime-v[b];
                    for(int q=b;q<int(v.size());q++)
                        v[q]=(v[q]+multiplier*w[q])%prime;
                }
            }
            int q=0;
            while(q<int(v.size())&&v[q]==0)q++;
            assert(q<int(v.size()));
            unsigned norm=inverse[v[q]];
            for(int z=q;z<int(v.size());z++)v[z]=v[z]*norm%prime;
            pivots.push_back(q);
            basis.emplace_back(std::move(v));
        }
    }
};
struct Jet {I sum=0,mx=0,lower=0;};
Jet jets[25][23][9];
vector<Point> points;
void init(){
    for(unsigned q=1;q<prime;q++){
        unsigned z=1,a=q;
        for(int m=prime-2;m;m>>=1){
            if(m&1)z=z*a%prime;
            a=a*a%prime;
        }
        inverse[q]=z;
        assert(z*q%prime==1);
    }
    for(int n=0;n<96;n++){
        choose0[n][0]=1;
        for(int k=1;k<=n;k++)choose0[n][k]=(choose0[n-1][k]+choose0[n-1][k-1])%prime;
    }
    for(int c:{lo,base,hi})for(int d=0;d<3;d++)
        points.emplace_back(c,d);
    for(int m=0;m<=24;m++)for(int l=0;l<=22;l++){
        Matrix M(m,l,0,base);
        for(int k=0;k<9;k++){
            Jet &J=jets[m][l][k];
            vector<I> vals;
            for(auto [unused,r,e,f]:M.rows)
                vals.push_back(points[k].row(r,e,f));
            for(int u:M.pivots){
                J.sum+=vals[u];
                J.mx=max(J.mx,vals[u]);
            }
            sort(vals.begin(),vals.end());
            for(int z=0;z<int(M.cols.size());z++)J.lower+=vals[z];
        }
    }
}
Jet angular(int m, int i,int k,int v){
    Jet out;
    for(int r=0;r<=min(i,k);r++){
        const auto &J=jets[m][i+k-2*r][v];
        I add=points[v].t*r;
        out.sum+=J.sum+add*(m+1)*(i+k-2*r+1);
        out.lower+=J.lower+add*(m+1)*(i+k-2*r+1);
        out.mx=max(out.mx,J.mx+add);
    }
    return out;
}
I diff(int m,int i,int k,int v){
    const Point &a=points[v];
    I full=a.full2(24,11,11)-2*angular(24,11,11,v).lower;
    I mult=a.full2(24-m,11-i,11-k)-2*angular(24-m,11-i,11-k,v).sum;
    return full-mult;
}
I crude=-(I(1)<<60), refined=-(I(1)<<60);
int count0=0,count1=0,count2=0;
void test(int m,int i,int k){
    int n=(25-m)*(12-i)*(12-k);
    const Point &o=points[3];
    I w=max({m*(o.s-o.u),i*o.a,k*(o.b-o.x)});
    I bad=-(I(1)<<60);
    for(int v:{0,1,2,6,7,8}){
        const Point &a=points[v];
        I wt=w==m*(o.s-o.u)?a.col(m,k,m,0,k)
            :(w==i*o.a?a.col(m,k,0,i,k):a.col(m,k,0,0,0))+min(I(0),m*(a.s-a.u));
        bad=max(bad,diff(m,i,k,v)-2*n*(wt-angular(m,i,k,v).mx));
    }
    if(bad<0){count0++;crude=max(crude,bad);return;}
    for(int pass=0;pass<=2;pass++){
        int center=pass==0?base:pass==1?(lo+base)/2:(hi+base)/2;
        Matrix M(m,i,k,center);
        bad=-(I(1)<<60);
        for(int v=0;v<9;v++){
            if((pass==0&&v>=3&&v<6)||(pass==1&&v>=6)||(pass==2&&v<3))continue;
            I maxcost=0;
            bool f=false,g=false,h=false,j=false;
            const Point &a=points[v];
            for(int z=0;z<int(M.cols.size());z++){
                auto [unused,b,l,t]=M.cols[z];
                auto [dummy,R,E,F]=M.rows[M.pivots[z]];
                maxcost=max(maxcost,a.row(R,E,F));
                f|=b==m; g|=l==i; h|=t==0; j|=t==k;
                if(f&&g&&h&&j){
                    I value=diff(m,i,k,v)-2*n*(a.col(m,k,b,l,t)-maxcost);
                    bad=max(bad,value);
                }
            }
        }
        if(pass==0&&bad<0){count1++;refined=max(refined,bad);break;}
        if(pass>0){
            count2++;refined=max(refined,bad);
            if(bad>=0)printf("FAIL %d %d %d %d : %lld\n",m,i,k,pass,bad);
            assert(bad<0);
        }
    }
}
int main(){
    init();
    for(int v=0;v<9;v++){
        Jet J=angular(24,11,11,v);
        I a=points[v].full2(24,11,11)-2*J.lower;
        assert(a<0);
        printf("Vertex %d full %lld gap %lld\n",v,a*scale,(J.sum-J.lower)*scale);
    }
    fflush(stdout);
    for(int m=0;m<=24;m++)for(int i=0;i<=11;i++)for(int k=0;k<=11;k++)
        if(i||k)test(m,i,k);
    assert(count0+count1+count2/2==3575 && count2%2==0);
    printf("PASS count %d coarse, %d direct, %d split children, worst %lld %lld\n",count0,count1,count2,crude*scale,refined*scale*32);
}
