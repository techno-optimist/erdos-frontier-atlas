// c++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off arc.cpp -o arc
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
struct Series{R v,d;};
static Series sum_from(R *c,int n,int start,R h){
    R v=c[n],d=0;
    for(int k=n-1;k>=start;--k){d=d*h+v; v=v*h+c[k];}
    return {v+pm(1.e-18),d+pm(1.e-18)};
}
struct Coeff{
    Series W,U,V;
    explicit Coeff(double a,R h,double m=1.25){
        R c[49]={1,-a};
        for(int k=2;k<=48;++k)c[k]=(c[k-1]*R(-a)+c[k-2]*R(2*m))/k;
        W=sum_from(c,48,0,h); U=sum_from(c,48,2,h); V=sum_from(c,48,1,h);
        V.v=-V.v;V.d=-V.d;
    }
};
static R invfact[70];
static Z phi(int k,Z z,bool deriv=false){
    require(mag(z)<=9);
    Z v;
    for(int j=64;j>=0;--j)
        v=v*z+Z(deriv ? invfact[j+k+1]*R(j+1) : invfact[j+k]);
    return v+Z(pm(1.e-25),pm(1.e-25));
}
struct Node {
    Z p, ph, px, pxx, x, jac;
    R radius, Mhh, Mhx, Mhxx;
};
static Node node(const Coeff& c,R h,Z x,Z jac){
    Z x2=x*x,x3=x2*x,z=I*x*h,p3=phi(3,z),p3d=phi(3,z,true);
    Z p=-x*c.U.v+I*x2*c.V.v/2+x3*p3*c.W.v;
    Z ph=-x*c.U.d+I*x2*c.V.d/2+x3*(p3*c.W.d+I*x*p3d*c.W.v);
    Z px=-Z(c.U.v)+I*x*c.V.v+x2*phi(2,z)*c.W.v;
    Z pxx=I*c.V.v+x*phi(1,z)*c.W.v;
    R r=mag(x);
    R mhxx=R(3)+r*(R(2)+r*R(.75));
    R mhx=R(4)+r*(R(3)+r*(R(1)+r*R(.25)));
    R mhh=r*(R(7)+r*(R(4)+r*(R(1)+r*(R(0.171875)+r*R(.03125)))));
    return {exponential(p),ph,px,pxx,x,jac,r,mhh,mhx,mhxx};
}
// Composite Simpson in t on each ray. T=12 and panel half-width step.
constexpr int POWER=5;
constexpr int N=12<<POWER;
constexpr double step=1./(1<<POWER);
struct Part{
    Z value,ph,py,px;
    R rem, S1, S2, S3;
};
static Part part(const Node &n,int j,R dh,R dy,R dm=0){
    R eh=n.Mhh*dh*dh/2+R(1.5)*n.radius*dm;
    R e=R(mag(n.ph))*dh+n.radius*dy+eh;
    R w=R(step)*R((j==0||j==N)?1:((j&1)?4:2))/3;
    R ow=w*R(mag(n.jac));
    R rem=ow*(eh+e*e*majorant(e)/2);
    Z value=n.p*n.jac*w;
    R S1=0,S2=0,S3=0;
    if(j&1){
        R J=mag(n.jac), r=J*R(step);
        R m2=R(mag(n.pxx))+n.Mhxx*dh+R(.75)*dm+R(1.5)*r;
        S1=n.Mhx*dh+R(1.5)*dm+dy+m2*r;
        S2=m2;
        S3=r*r*r*r*r*majorant(e)/90;
    }
    return {value,n.ph,-I*n.x,n.px,rem,S1,S2,S3};
}
struct Sample { Z b; };
static double worst=0;
static long long countCells=0;
static int failures=0;
static void cell(const std::vector<Node>& nodes,const std::vector<Part>& parts,const Sample* samples,
                 double h,double y,double dh,double dy){
    Z s,sh,sy;R param=0,quad=0;
    for(int k=0;k<2*(N+1);++k){
        const Part &p=parts[k];
        Z b=samples[k].b, val=p.value*b;
        s=s+val; sh=sh+val*p.ph; sy=sy+val*p.py;
        R amp=mag(nodes[k].p*b);
        param=param+amp*p.rem;
        if((k%(N+1))&1){
            R m1=R(mag(p.px-Z(0,y)))+p.S1, m2=p.S2;
            R q=m1*m1*(m1*m1+R(6)*m2)+R(3)*m2*m2+R(6)*m1+R(1);
            R rr=R(step)*R(mag(nodes[k].jac));
            quad=quad+amp*p.S3*q*majorant(rr*m1);
        }
    }
    R lin=R(mag(sh))*R(dh)+R(mag(sy))*R(dy);
    R err=lin+param+quad+R(.03125);
    double lo=nonzero(s);
    require(err.h<1.e100 && lo<1.e100);
    worst=max(worst,err.h/max(1.e-99,lo)); ++countCells;
    if(lo<=err.h){
        if(++failures<=10)std::printf("fail h %.6g y %.6g |S| %.5g lin %.4g rem %.4g quad %.4g\n",h,y,lo,lin.h,param.h,quad.h);
    }
}
static void region(double a,double ymin,double ymax,int hh,int yy){
    const int M=2*(N+1), count=int((ymax-ymin)*yy);
    double dy=.5/yy,dh=(15./64)/hh;
    std::vector<Sample> samples(M*count);
    for(int j=0;j<count;++j){
        double y=ymin+(2*j+1)*dy;
        for(int k=0;k<M;++k){
            Z dir=k<=N?Z(-1):Z(1,1);
            Z x=dir*R(step*(k%(N+1)));
            samples[M*j+k].b=exponential(-I*x*R(y));
        }
    }
    for(int i=0;i<hh;++i){
        double h=(2*i+1)*dh;Coeff c(a,h);
        std::vector<Node> nodes(M);
        std::vector<Part> parts(M);
        for(int k=0;k<M;++k){
            Z dir=k<=N?Z(-1):Z(1,1), jac=k<=N?Z(1):Z(1,1);
            Z x=dir*R(step*(k%(N+1)));
            nodes[k]=node(c,h,x,jac);
            parts[k]=part(nodes[k],k%(N+1),dh,dy);
        }
        for(int j=0;j<count;++j)cell(nodes,parts,samples.data()+M*j,h,ymin+(2*j+1)*dy,dh,dy);
    }
    std::printf("through y=%g, cells %lld, failures %d, worst %.8g\n",ymax,countCells,failures,worst);std::fflush(stdout);
}

// For the cutoff A=(5/2)h prove arg(w)-Im(w)<8 h^2.
// The case h<=1/64 is bounded analytically.
static int leaves=0;
static void angle(double lo,double hi,int depth){
    require(depth<32);
    R h(lo,hi),b=R(1)-R(2.5)*h, D=R(1)-b-R(1.25)*h*h;
    R vv=exponential(Z(-D*R(2))).x-b*b;
    if(vv.l>0){
        double v=0;
        for(double d=.5;d>=0x1p-36;d*=.5)
            if(high((v+d)*(v+d))<vv.l)v+=d;
        R cosine=exponential(I*(R(v)+R(8)*h*h)).x;
        if((b*exponential(Z(D)).x-cosine).l>0){++leaves;return;}
    }
    double mid=(lo+hi)*.5;
    angle(lo,mid,depth+1);angle(mid,hi,depth+1);
}

// Extra check at y=1 with variable m. The change in exponent from m
// is fully charged to param, using |P_m| <= 1.5 |x|.
static void radial(){
    constexpr int M=2*(N+1), nh=32, nm=16;
    constexpr double dh=(13./64)/nh, dm=.625/nm;
    std::vector<Sample> samples(M);
    std::vector<Node> nodes(M);
    std::vector<Part> parts(M);
    for(int k=0;k<M;++k){
        Z dir=k<=N?Z(-1):Z(1,1);
        samples[k].b=exponential(-I*dir*R(step*(k%(N+1))));
    }
    for(int i=0;i<nh;++i)for(int j=0;j<nm;++j){
        double h=(2*i+1)*dh,m=(2*j+1)*dm;
        Coeff c(0,h,m);
        for(int k=0;k<M;++k){
            Z dir=k<=N?Z(-1):Z(1,1), jac=k<=N?Z(1):Z(1,1);
            Z x=dir*R(step*(k%(N+1)));
            nodes[k]=node(c,h,x,jac);
            parts[k]=part(nodes[k],k%(N+1),dh,0,dm);
        }
        cell(nodes,parts,samples.data(),h,1,dh,0);
    }
    std::printf("radial cells %lld, failures %d, worst %.8g\n",countCells,failures,worst);
    require(countCells==nh*nm && failures==0 && worst<0.95);
}
int main(){
    static_assert(std::numeric_limits<double>::is_iec559 && FLT_RADIX==2 &&
                  DBL_MANT_DIG==53 && DBL_MAX_EXP==1024 && FLT_EVAL_METHOD==0);
    volatile double tiny=std::numeric_limits<double>::denorm_min();
    require(tiny*2>tiny);
    require(std::fegetround()==FE_TONEAREST);
    invfact[0]=1;
    require(std::feclearexcept(FE_ALL_EXCEPT)==0);
    for(int k=1;k<70;++k)invfact[k]=invfact[k-1]/k;
    angle(1./64,15./32,0);
    std::printf("angle intervals %d\n",leaves);
    region(1.75,-8,-1,128,16);
    region(0,-1,8,128,16);
    require(!std::fetestexcept(FE_INVALID | FE_DIVBYZERO | FE_OVERFLOW));
    require(countCells==32768 && failures==0 && worst<0.55);
    countCells=0;worst=0;
    radial();
    require(!std::fetestexcept(FE_INVALID | FE_DIVBYZERO | FE_OVERFLOW));
    std::puts("PASS");
}
