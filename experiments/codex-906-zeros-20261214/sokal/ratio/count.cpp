// c++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off count.cpp -o count
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <limits>
#include <cfenv>
#include <cfloat>
#include <vector>

using std::abs;
using std::min;
using std::max;
static void require(bool ok){ if(!ok){std::fprintf(stderr,"interval failure\n"); std::exit(1);} }

#ifdef __FAST_MATH__
#error This certificate requires conventional binary64 arithmetic.
#endif
// Each arithmetic endpoint gets an outward margin more than four binary64 ulps.
static double low(double x){require(std::isfinite(x));return (x-0x1p-49*abs(x))-1.e-100;}
static double high(double x){require(std::isfinite(x));return (x+0x1p-49*abs(x))+1.e-100;}
struct R{
    double l,h;
    R(double a=0):l(a),h(a){}
    R(double a,double b):l(a),h(b){}
    friend R operator+(R a,R b){return {low(a.l+b.l),high(a.h+b.h)};}
    friend R operator-(R a){return {-a.h,-a.l};}
    friend R operator-(R a,R b){return a+(-b);}
    friend R operator*(R a,R b){
        double x=a.l*b.l, y=a.l*b.h, z=a.h*b.l, w=a.h*b.h;
        return {low(min(min(x,y),min(z,w))),high(max(max(x,y),max(z,w)))};
    }
    friend R operator/(R a,double b){require(b>0);return {low(a.l/b),high(a.h/b)};}
};
static double mag(R a){return max(abs(a.l),abs(a.h));}
static double nonzero(R a){return max(0.,max(a.l,-a.h));}
static R pm(double a){return {-a,a};}
struct Z{
    R x,y;
    Z(R x=0,R y=0):x(x),y(y){}
    friend Z operator+(Z a,Z b){return {a.x+b.x,a.y+b.y};}
    friend Z operator-(Z a){return {-a.x,-a.y};}
    friend Z operator-(Z a,Z b){return a+(-b);}
    friend Z operator*(Z a,Z b){return {a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x};}
    friend Z operator*(Z a,R b){return {a.x*b,a.y*b};}
    friend Z operator/(Z a,double b){return {a.x/b,a.y/b};}
};
static double mag(Z a){
    double A=mag(a.x), B=mag(a.y);
    return high(max(A,B)+0.421875*min(A,B)); // 27/64 > sqrt(2)-1
}
static double nonzero(Z a){return max(nonzero(a.x),nonzero(a.y));}
static Z exponential(Z z){
    if(z.x.h < -140) return {pm(1.e-60),pm(1.e-60)};
    require(mag(z)<4096);
    z=z/4096;
    Z v(1);
    for(int i=24;i>0;--i)v=Z(1)+z*v/i;
    v=v+Z(pm(1.e-23),pm(1.e-23));
    for(int i=0;i<12;++i)v=v*v;
    require(mag(v)<1.e60);
    return v;
}
static R majorant(R x){ // exp(x) <= (1+x/64+x^2/4096)^64 for 0<=x<=64
    require(x.h<=64 && x.l>=-1.e-8);
    R r=R(1)+x/64+(x*x)/4096;
    for(int k=0;k<6;++k)r=r*r;
    return r;
}
const Z I(0,1);
static Z err(double r){return {pm(r),pm(r)};}
static R powi(R x,int n){R y(1);while(n-->0)y=y*x;return y;}
static Z conjz(Z z){return {z.x,-z.y};}
static Z divz(Z a,Z b){
    R d=b.x*b.x+b.y*b.y;
    require(d.l>0);
    return a*conjz(b)*R(low(1./d.h),high(1./d.l));
}
static Z mid(Z z){return {(z.x.l+z.x.h)*.5,(z.y.l+z.y.h)*.5};}
constexpr int K=64,L=5;
static double binom[2017][L+1];
static long count=0,cells=0;
static int depth=0;
static double worst=0;
static bool test(double t,double h,double r,double v,double y,double l){
    // q(t)=(t-i)/(t+i), theta in [y-l,y+l], t in [t-h,t+h].
    const double lowt=t-h,maxr=r+v;
    R d=R(2)*R(h)*R(high(1./(1+lowt*lowt)));
    R e=R(l)+R(v)/r;
    if(d.h>.15||e.h>.3)return false;
    Z q=divz(Z(t,-1),Z(t,1));
    Z z=exponential(Z(0,y))*R(r),factor=mid(z);
    R d0=mag(z-factor);
    Z s(1);
    R ds=0, lim=1, tail=0;
    Z m[L+1][L+1];
    for(int k=0;k<=K;++k){
        int b=k*(k-1)/2;
        Z w=s+err(ds.h);
        for(int i=0;i<=L&&i<=b;++i)
            for(int j=0;j+i<=L&&j<=k;++j)
                m[i][j]=m[i][j]+w*R(binom[b][i]*binom[k][j]);
        R a=d*R(b)+e*R(k);
        tail=tail+lim*powi(a,L+1)/720;
        lim=lim*R(maxr)/(k+1);
        if(k==K)break;
        Z actual=s*factor/(k+1);
        Z next=mid(actual);
        ds=(ds*R(r)+d0*R(mag(s)))/(k+1)+R(mag(actual-next));
        s=next;
        actual=factor*q;
        factor=mid(actual);
        d0=d0+R(mag(actual-factor));
    }
    R cost=tail+R(2)*lim;
    for(int i=0;i<=L;++i)
        for(int j=0;j+i<=L;++j)if(i+j>0)
            cost=cost+R(mag(m[i][j]))*powi(d,i)*powi(e,j);
    double lo=nonzero(m[0][0]);
    if(cost.h>=lo)return false;
    worst=max(worst,cost.h/lo);
    return true;
}
static void cover(double t,double h,double r,double v,double y,double l,int dep){
    require(++count<2000000&&dep<36);
    depth=max(depth,dep);
    if(test(t,h,r,v,y,l)){
        ++cells;return;
    }
    if(h*r/(1+t*t)+v/r>l){
        cover(t-h/2,h/2,r-v/2,v/2,y,l,dep+1);
        cover(t+h/2,h/2,r+v/2,v/2,y,l,dep+1);
    }else{
        cover(t,h,r,v,y-l/2,l/2,dep+1);
        cover(t,h,r,v,y+l/2,l/2,dep+1);
    }
}
int main(int argc,char**){
    static_assert(std::numeric_limits<double>::is_iec559 && FLT_RADIX==2 &&
                  DBL_MANT_DIG==53 && DBL_MAX_EXP==1024 && FLT_EVAL_METHOD==0);
    volatile double tiny=std::numeric_limits<double>::denorm_min();
    require(tiny*2>tiny&&std::fegetround()==FE_TONEAREST);
    require(std::feclearexcept(FE_ALL_EXCEPT)==0);
    for(int k=0;k<=2016;++k){
        binom[k][0]=1;
        for(int j=1;j<=L&&j<=k;++j)binom[k][j]=binom[k-1][j]+binom[k-1][j-1];
        for(int j=0;j<=L&&j<=k;++j)require(binom[k][j]<0x1p53);
    }
    for(int i=0;i<=L;++i)for(int j=0;i+j<=L;++j)
        require(binom[2016][i]*binom[K][j]<0x1p53);
    // The bad box crosses the positive root 3*pi/4 at q=-1.
    if(argc>1)require(test(0,0,603./256,1./256,0,0));
    const double radii[]={39,39,49,62,75,88,101,114,127};
    for(int i=0;i<8;++i){
        cover(4*i+2,2,(radii[i+1]+radii[i])/32,(radii[i+1]-radii[i])/32,0,4,0);
        std::printf("through %d: %ld cells, depth %d, worst %.8g\n",4*i+4,cells,depth,worst);
        std::fflush(stdout);
    }
    require(!std::fetestexcept(FE_INVALID | FE_DIVBYZERO | FE_OVERFLOW));
    return 0;
}
