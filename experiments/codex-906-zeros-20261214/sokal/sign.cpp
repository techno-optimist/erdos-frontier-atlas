// c++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off sign.cpp -o sign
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
static R maxr=0;
static Z direction;
static R point(R x, R& norm){
    // Enclose the four complex moments on a whole x-interval.
    Z moment[4];
    for(int j=2;j<=N;j++){
        R y=(ds[j]-ds[1])*x;
        if(y.l>128)continue;
        double m=(y.l+y.h)*.5;
        R delta=mag(y-R(m));
        require(delta.h<.5);
        Z t=direction*y;
        Z w=exponential(-direction*R(m));
        w=w+err((R(absup(w))*delta*R(2)).h);
        for(int k=0;k<=3;k++){
            moment[k]=moment[k]+w;
            if(k<3)w=w*t;
        }
    }
    for(auto& z:moment)z=z+err(1e-8); // j>256 plus all skipped terms
    Z r=moment[0],den=Z(1)+r;
    R rho=absup(r);
    maxr.h=max(maxr.h,rho.h);
    require(rho.h<.8);
    Z a=divz(moment[1],den),b=divz(moment[2],den),c=divz(moment[3],den);
    Z h1=-a,h2=b-a*a,h3=-c+a*b*R(3)-a*a*a*R(2);
    Z mainterm=(direction*x*(ds[1]*R(10))-h1*R(10)+h2*R(24)+h3*R(8))/27;
    norm=R(absup(mainterm-Z(1)))*inv(x*x*root(x,2));
    return mainterm.x;
}
int main(){
    static_assert(std::numeric_limits<double>::is_iec559 && FLT_RADIX==2 &&
                  DBL_MANT_DIG==53 && DBL_MAX_EXP==1024 && FLT_EVAL_METHOD==0);
    require(std::fegetround()==FE_TONEAREST);
    require(std::feclearexcept(FE_ALL_EXCEPT)==0);
    direction=Z(.5,root(3,2)/2);
    zeros();
    R n3=R(35)/256,good=R(55)/64,bad=0,weighted=0;
    double min2=1,minleft=1,minright=1;
    for(int p=0;p<5;p++){
        int count=32768>>p;
        double d=(1<<p)/(double)count;
        for(int j=0;j<count;j++){
            R x((1<<p)+j*d,(1<<p)+(j+1)*d);
            R norm;
            R L=point(x,norm);
            n3=n3+norm*R(1.5*d);
            if(powi(x,3).l<=4)min2=min(min2,L.l);
            R du=root(x,2)*R(1.5*d);
            if(x.h<=2.5){
                minleft=min(minleft,L.l);
                good=good+L*du;
            }else if(x.l>=4.5){
                minright=min(minright,L.l);
            }else{
                require(x.l>=2.5 && x.h<=4.5);
                R cost=R(max(0.,-L.l))*du;
                bad=bad+cost;
                weighted=weighted+cost*inv(powi(x,3));
            }
        }
    }
    std::printf("max |r| %.8g  min L on subintervals %.8g %.8g %.8g\n",
                maxr.h,min2,minleft,minright);
    std::printf("positive integral >= %.8g  negative <= %.8g  weighted negative <= %.8g\n",
                good.l,bad.h,weighted.h);
    n3=(n3+R(1.5)*inv(root(32,2))*(R(4)/96+ds[1]*R(20)/27))*inv(pi);
    std::printf("third derivative integral / pi <= %.10g\n",n3.h);
    require(n3.h<.57);
    require(min2>.625 && minleft>0 && minright>0);
    require(good.l>2.25 && bad.h<1.4375 && weighted.h<.046875);
    require(!std::fetestexcept(FE_INVALID | FE_DIVBYZERO | FE_OVERFLOW));
    std::puts("PASS");
}
