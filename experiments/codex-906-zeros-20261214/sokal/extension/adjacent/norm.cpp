// c++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off norm.cpp -o norm
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <limits>
#include <cfenv>
#include <cfloat>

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
static Z exponential(Z z){
    require(mag(z)<4096);
    z=z/4096;
    Z v(1);
    for(int i=24;i>0;--i)v=Z(1)+z*v/i;
    v=v+Z(pm(1.e-23),pm(1.e-23));
    for(int i=0;i<12;++i)v=v*v;
    require(mag(v)<1.e60);
    return v;
}
static Z err(double r){return {pm(r),pm(r)};}
static R powi(R x,int n){R y(1);while(n-->0)y=y*x;return y;}
static Z conjz(Z z){return {z.x,-z.y};}
static Z divz(Z a,Z b){
    R d=b.x*b.x+b.y*b.y;
    require(d.l>0);
    return a*conjz(b)*R(low(1./d.h),high(1./d.l));
}
static R inv(R x){
    require(x.l>0);
    return R(low(1/x.h),high(1/x.l));
}
static double absup(Z x){
    R a=mag(x.x),b=mag(x.y),y=a*a+b*b;
    double t=high(high(std::sqrt(y.h)))+1e-40;
    require(t>0 && (R(t)*R(t)).l>=y.h);
    return t;
}
static R root(R x,int n){
    require(x.l>0);
    double t=n==2?std::sqrt(x.l):std::cbrt(x.l);
    double u=n==2?std::sqrt(x.h):std::cbrt(x.h);
    double lo=t*(1-1e-13),hi=u*(1+1e-13);
    require(lo>0 && hi>lo && powi(R(lo),n).h<x.l && powi(R(hi),n).l>x.h);
    return {lo,hi};
}
const int N=256;
static R ds[N+1];
static R pi=R(3.14159265358979,3.14159265358980);
static void zeros(){
    // Prüfer phase at the jth zero. Override six small roots by rational brackets.
    for(int j=1;j<=N;j++){
        R t=pi*R(j-.25);
        R v=t+R(5)*inv(t)/72+R(-.10,.10)*powi(inv(t),3);
        ds[j]=root(v*v*R(1.125),3);
    }
    double init[]={0,2338107410460.,4087949444131.,5520559828096.,
                     6786708090072.,7944133587121.,9022650853341.};
    for(int j=1;j<=6;j++)ds[j]=(R(init[j])/1e12+pm(1e-9))*root(R(.5),3);
    require(ds[1].l>1.84 && ds[1].h<1.87);
    require(ds[2].l-ds[1].h>1.31);
}

static Z direction;
static R fourth(R x,R& weight) {
    Z m[5],p[5];
    R center=(x.l+x.h)*.5;
    for (int j=2; j<=N; ++j) {
        R v=(ds[j]-ds[1])*center;
        if (v.l>128) { require(((ds[j]-ds[1])*x).l>127); continue; }
        double mid=.5*(v.l+v.h);
        R delta=mag(v-R(mid));
        require(delta.h<.5 && v.l>1.3);
        Z t=direction*v, w=exponential(-direction*R(mid));
        w=w+err((R(absup(w))*delta*R(2)).h);
        for (int k=0; k<=4; ++k) {
            m[k]=m[k]+w;
            Z z=direction*((ds[j]-ds[1])*x);
            R diff=(ds[j]-ds[1])*R(mag(x-center));
            require(diff.h<.15);
            Z wt=w+err((R(absup(w))*diff*R(10)).h);
            p[k]=p[k]+wt*(Z(k)-z);
            if (k<4) w=w*t;
        }
    }
    for(int k=0;k<5;k++)m[k]=m[k]+p[k]*((x-center)*inv(x))+err(1.e-7);
    Z den=Z(1)+m[0];
    Z a=divz(m[1],den), b=divz(m[2],den), c=divz(m[3],den), d=divz(m[4],den);
    Z h1=-a, h2=b-a*a, h3=-c+a*b*R(3)-a*a*a*R(2);
    Z h4=d-a*c*R(4)-b*b*R(3)+a*a*b*R(12)-a*a*a*a*R(6);
    Z T=Z(2)+(h1*R(40)-direction*x*(ds[1]*R(40))-h2*R(68)+h3*R(48)+h4*R(16))/81;
    Z V=Z(1)+(h2*R(14)+h3*R(40)+h4*R(8))/27;
    weight=R(absup(V))*inv(x*x*root(x,2));
    return R(absup(T))*powi(inv(x),4);
}
int main(){
    static_assert(std::numeric_limits<double>::is_iec559 && FLT_RADIX==2 &&
                  DBL_MANT_DIG==53 && DBL_MAX_EXP==1024 && FLT_EVAL_METHOD==0);
    require(std::fegetround()==FE_TONEAREST);
    require(std::feclearexcept(FE_ALL_EXCEPT)==0);
    direction=Z(.5,root(3,2)/2);
    zeros();
    R total=0,combo=0;
    for(int p=0;p<5;p++) {
        int count=8192>>p;
        double d=(1<<p)/(double)count;
        for(int j=0;j<count;j++){
            R x((1<<p)+j*d,(1<<p)+(j+1)*d);
            R weight;
            total=total+fourth(x,weight)*R(1.5*d);
            combo=combo+weight*R(1.5*d);
        }
        std::printf("to %d upper %.9f\n",2<<p,(total*inv(pi)).h);
    }
    total=(total+R(1.5)*(R(4)/(3*32768)+R(1)/2048))*inv(pi);
    std::printf("fourth derivative integral from one / pi <= %.10g\n",total.h);
    require(total.h<.07);
    combo=(combo+R(1)/64)*inv(pi);
    std::printf("weighted integral from one / pi <= %.10g\n",combo.h);
    require(combo.h<1);
    require(!std::fetestexcept(FE_INVALID | FE_DIVBYZERO | FE_OVERFLOW));
}
