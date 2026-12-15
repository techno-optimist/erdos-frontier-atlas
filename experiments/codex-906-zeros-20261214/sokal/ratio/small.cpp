// c++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off small.cpp -o small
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
static R sqrtbox(R a){
    require(a.l>0);
    double l=0,u=16;
    for(double v=8;v>=0x1p-45;v*=.5){
        if(high((l+v)*(l+v))<a.l)l+=v;
        if(low((u-v)*(u-v))>a.h)u-=v;
    }
    require(l>0 && high(l*l)<a.l && low(u*u)>a.h);
    return {l,u};
}
// Coefficients of (delta h)^A (delta s)^B in increasing total degree.
constexpr int K=10;
const int A[]={0,1,0,2,1,0,3,2,1,0}, B[]={0,0,1,0,1,2,0,1,2,3};
static int indexof(int a,int b){return (a+b)*(a+b+1)/2+b;}
struct J {
    Z c[K];
    Z& operator[](int j){return c[j];}
    const Z& operator[](int j)const{return c[j];}
    friend J operator+(J a,const J& b){for(int i=0;i<K;++i)a[i]=a[i]+b[i];return a;}
    friend J operator*(const J& a,const J& b){
        J c;
        for(int i=0;i<K;++i)for(int j=0;j<K && (A[i]+A[j]+B[i]+B[j]<=3);++j){
            int k=indexof(A[i]+A[j],B[i]+B[j]);
            c[k]=c[k]+a[i]*b[j];
        }
        return c;
    }
    friend J operator*(J a,Z z){for(int i=0;i<K;++i)a[i]=a[i]*z;return a;}
};
static J prefactor(J p){
    p[0]=Z(0);
    J p2=p*p, v=p+p2*Z(.5)+(p2*p)*Z(R(1)/6);
    v[0]=Z(1);
    return v;
}
static R invfact[80];
struct Coeff{
    J W,U,V;
    Coeff(R h,Z s){
        J H,S; H[0]=Z(h);H[1]=Z(1); S[0]=s;S[2]=Z(1);
        J r=H*H*S;
        J phi;phi[0]=Z(invfact[33]);
        for(int j=31;j>=0;--j){phi=phi*r;phi[0]=phi[0]+Z(invfact[j+1]);}
        for(int i=0;i<K;++i)phi[i]=phi[i]+err(1.e-25);
        U=S*phi;V=H*U*Z(-1);W=r*phi;W[0]=W[0]+Z(1);
    }
};
static Z family(int k,int a,Z z){
    require(mag(z)<9);
    Z f;
    for(int n=48;n>=0;--n){
        int choose=1;
        for(int j=1;j<=a;++j)choose=choose*(n+j)/j;
        f=f*z+Z(invfact[k+n+a]*R(choose));
    }
    return f+err(1.e-17);
}
struct Bounds{
    double h,dh,rho;
    R H; Z sc,S;
    Coeff center,box;
    Bounds(double h,double dh,Z sc,double rho):h(h),dh(dh),rho(rho),
     H(h-dh,h+dh),sc(sc),S(sc+err(rho)),center(h,sc),box(H,S){
        require(H.l>=0 && H.h<=13./32);
        require((S.x.l>.9 && S.x.h<.95 && S.y.l>1.5 && S.y.h<1.65)||(S.x.l>1.6 && S.x.h<1.63 && S.y.l>2.77 && S.y.h<2.82));
    }
};
struct Weight{J integral; Z point;};
static Weight value(const Bounds& b,Z x){
    Z ix=I*x,z=ix*R(b.h), x2=x*x, x3=x*x2;
    Z q3=family(3,0,z);
    Z p0=-x*b.center.U[0]+I*x2*b.center.V[0]/2+x3*b.center.W[0]*q3;
    J phi;Z power(1);
    for(int a=0;a<=3;++a){
        Z f=a?family(3,a,z):q3;
        phi[indexof(a,0)]=power*(f+err((R(mag(x))*R(b.dh)*R(a+1)*invfact[a+4]).h));
        power=power*ix;
    }
    J p=b.box.U*(-x)+b.box.V*(I*x2/2)+(b.box.W*phi)*x3;
    Z v=exponential(p0);
    R delta=R(mag(p[1]))*R(b.dh)+R(mag(p[2]))*R(b.rho)*R(1.5);
    Z ve=v+err((R(mag(v))*delta*majorant(delta)).h);
    return {prefactor(p)*ve,v};
}
// Cauchy upper bound for parameter Taylor coefficients, omitting exp(Re(P)).
static J cauchy(const Bounds& b,R r){
    J p;
    for(int j=1;j<K;++j){
        R d=0,pow=1;
        for(int k=0;k<=A[j];++k){
            d=d+R(mag(b.box.W[indexof(A[j]-k,B[j])]))*pow*invfact[3+k];
            pow=pow*r;
        }
        p[j]=Z(r*(R(mag(b.box.U[j]))+r*(R(mag(b.box.V[j]))/2+R(1.25)*r*d)));
    }
    return prefactor(p);
}
static J panel_error(const Bounds& b,Z x,R l){
    constexpr double R0=.5;
    R r=mag(x);
    Z z=I*x*R(b.h), x2=x*x;
    Z f3=family(3,0,z)+err((R(b.dh)*r/24).h);
    Z f2=family(2,0,z)+err((R(b.dh)*r/6).h);
    Z p=-x*b.box.U[0]+I*x2*b.box.V[0]/2+x2*x*b.box.W[0]*f3;
    Z px=-b.box.U[0]+I*x*b.box.V[0]+x2*b.box.W[0]*f2;
    R m2=R(mag(b.box.V[0]))+R(1.25)*R(mag(b.box.W[0]))*(r+R(R0));
    R bound=p.x+R(R0)*R(mag(px))+R(R0*R0/2)*m2;
    R scale=R(mag(exponential(Z(R(bound.h)))))*R(5)*l*powi(R(2)*l,8);
    require((R(2)*l).h<=.2);
    // A degree-seven rule has error <= 4*l*(l/R0)^8/(1-l/R0) times the disk maximum.
    return cauchy(b,r+R(R0))*Z(scale);
}
static R nodes[4],weights[4];
static void gauss(){
    R t=sqrtbox(R(30));
    for(int k=0;k<4;++k){
        int sign=(k&1)?1:-1;
        nodes[k]=sqrtbox((R(15)+R(2*sign)*t)/35)*R(k<2?-1:1);
        weights[k]=(R(18)-R(sign)*t)/36;
    }
}
static Weight integrate(const Bounds& b){
    constexpr int N=96;
    constexpr double d=6./N;
    Weight total;
    // Exponent <= -3.5*t in real part beyond t=12. Each prefactor grows at most like t^12.
    J error=cauchy(b,18)*Z(R(1.e-18));
    for(int ray=0;ray<2;++ray){
        Z c=ray?Z(1,1):Z(-1), jac=ray?c:Z(1);
        for(int i=0;i<N;++i){
            R center=(2*i+1)*d;
            error=error+panel_error(b,c*center,R(mag(c))*R(d));
            for(int k=0;k<4;++k){
                Z x=c*(center+R(d)*nodes[k]),w=jac*(R(d)*weights[k]);
                Weight v=value(b,x);
                total.integral=total.integral+v.integral*w;
                total.point=total.point+v.point*w;
            }
        }
    }
    for(int i=0;i<K;++i)total.integral[i]=total.integral[i]+err(mag(error[i]));
    total.point=total.point+err(mag(error[0]));
    return total;
}
struct State{Z s,f,g,l;};
static State inspect(const Bounds& b){
    Weight calc=integrate(b);
    J& j=calc.integral;
    // Rouche against slope*(s-center) on a radius-rho disk.
    Z slope=mid(j[2]);
    R rem=R(mag(calc.point))+R(mag(j[1]))*R(b.dh)+R(mag(j[2]-slope))*R(b.rho);
    R lo=R(nonzero(slope))*R(b.rho);
    if(rem.h>=lo.l)std::printf("FAIL h=%.6g s=%.6g rem=%.8g low=%.8g F=%.8g p=%.8g\n",b.h,b.sc.x.l,rem.h,lo.l,mag(calc.point),mag(j[1]));
    require(rem.h<lo.l);
    Z sp=divz(-j[1],j[2]);
    Z ss=divz(-(j[3]+j[4]*sp+j[5]*sp*sp)*R(2),j[2]);
    Z st=divz(-(j[6]+j[7]*sp+j[8]*sp*sp+j[9]*sp*sp*sp+(j[4]+j[5]*sp*R(2))*ss/2)*R(6),j[2]);
    return {b.S,sp,ss,st};
}
static double estimate(R h,State a,State b){
    Z s=a.s-b.s, sp=a.f-b.f, ss=a.g-b.g;
    Z f=s*h*h,fp=s*h*R(2)+sp*h*h;
    Z coeff=-s*R(2)+sp*h*R(2)+ss*h*h+fp*fp;
    Z value=exponential(mid(f));
    R delta=mag(f-mid(f));
    value=(value+err((R(mag(value))*delta*majorant(delta)).h))*coeff/9;
    return value.x.l;
}
static double logarithm(R h,State a,State b){
    Z value=(-(a.s-b.s)*R(2)+(a.f-b.f)*R(2)*h+(a.g-b.g)*h*h)/9;
    return value.x.l;
}
static R reciprocal(R h,State b,double k){
    Z s=b.s, sp=b.f,ss=b.g,st=b.l;
    Z f=I*h*h*h*R(k)-s*h*h;
    Z fp=I*h*h*R(3*k)-s*h*R(2)-sp*h*h;
    Z fs=I*h*R(6*k)-s*R(2)-sp*h*R(4)-ss*h*h;
    Z coeff=(s-sp*h)*R(10)-ss*h*h*R(9)-st*h*h*h+fp*fp*R(3)+(fp*fs*R(3)+fp*fp*fp)*h;
    Z value=exponential(Z(1)+mid(f));
    R delta=mag(f-mid(f));
    value=(value+err((R(mag(value))*delta*majorant(delta)).h))*coeff*R(k+.5)/27;
    return value.x;
}
static Z next(double h){
 return Z(1.62230385+h*(-.0000035+h*(-.1169102+h*(.02735528-.02831356*h))),
          2.80991265+h*(-.16666829+h*(.2026317+h*(-.01623374+.00059321*h))));
}
// The center is a guess only. Its actual computed value is certified.
static Z guess(double h){
   return Z(.92788018+h*(-.00009949+h*(-.03710145+.01130133*h)),
           1.6071327+h*(-.16666257+h*(.06623532-.00904925*h)));
}
int main(int argc,char**){
    static_assert(std::numeric_limits<double>::is_iec559 && FLT_RADIX==2 &&
                  DBL_MANT_DIG==53 && DBL_MAX_EXP==1024 && FLT_EVAL_METHOD==0);
    volatile double tiny=std::numeric_limits<double>::denorm_min();
    require(tiny*2>tiny);
    require(std::fegetround()==FE_TONEAREST);
    require(std::feclearexcept(FE_ALL_EXCEPT)==0);
    invfact[0]=1;for(int k=1;k<80;++k)invfact[k]=invfact[k-1]/k;
    gauss();
    constexpr int n=3072;
    constexpr double base=(13./64)/2048;
    double logmin=10,upperMin=100;
    double rmin=10;int ri=-1;double lower=10; int worst=-1;
    for(int k=0;k<n;++k){
        double d=k<1024?base:base/2;
        double h=k<1024?(2*k+1)*d:(2*(k+1024)+1)*d;
        State a=inspect(Bounds(h,d,guess(h),d*.5));
        Z proposed=next(h);
        if(argc>1&&k==0)proposed=proposed+Z(1./256);
        State b=inspect(Bounds(h,d,proposed,d*.5));
        require(a.s.x.h<.95 && b.s.x.l>1.6);
        double lo=estimate(R(h-d,h+d),a,b);
        require(std::isfinite(lo) && lo>9./128);
        double llo=logarithm(R(h-d,h+d),a,b);
        require(std::isfinite(llo) && llo>3./32);
        logmin=min(logmin,llo);
        R y(h-d,h+d);
        R first=reciprocal(y,a,.5), second=reciprocal(y,b,1.5);
        double rlo=(second-first*R(10)/9).l;
        double upper=(first*R(380459234)/86506785-second+R(88)*y*y*y*y).l;
        require(std::isfinite(upper) && upper>0);
        upperMin=min(upperMin,upper);
        require(std::isfinite(rlo)&&rlo>.75);
        if(rlo<rmin){rmin=rlo;ri=k;}
        if(lo<lower){lower=lo;worst=k;}
    }
    require(!std::fetestexcept(FE_INVALID | FE_DIVBYZERO | FE_OVERFLOW));
    std::printf("%d cells, lower %.8g, worst at %d\n",n,lower,worst);
    std::printf("lower reciprocal comparison %.8g at %d\n",rmin,ri);
    std::printf("lower logarithm %.8g\n",logmin);
    std::printf("upper-comparison margin %.8g\n",upperMin);
    require(lower>9./128&&rmin>.75);
    puts("PASS");
    return 0;
}
