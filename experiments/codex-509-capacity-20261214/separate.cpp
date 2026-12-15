#include <cstdint>
#include <cmath>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
using namespace std;
using U=uint64_t;
using W=__uint128_t;
constexpr int P=28;
constexpr U M=U(1)<<P, MAX=U(1)<<45;
inline U cap(U n){return min(n,MAX);}
inline U sub(U x,U y){return x<=y ? 0 : x-y;}
inline U mult(U x,U y,U a){
  if(a&&(x==MAX||y==MAX))return MAX;
  return min<W>(MAX,(W(x)*y+a)>>P);
}
inline U divi(U x,U y,U a,bool upper=false){
  if(y==MAX)return upper?MAX:0;
  if(!y)return upper?MAX:0;
  if(upper&&x==MAX)return MAX;
  if(x>=(y<<(45-P)))return MAX;
  return ((W(x)<<P)+a)/y;
}
inline U rs(U n){
  U x=U(sqrt(double(n)*double(M)));
  W t=W(n)*M;
  while(W(x)*x>t)--x;
  while(W(x+1)*(x+1)<=t)++x;
  return x;
}
struct I{
 U l,r;
 I():l(0),r(M){}
 I(U a,U b):l(a),r(b){if(a>b||b>MAX){puts("Bad interval");std::abort();}}
 I(int a):l(M*a),r(l){}
};
inline I operator+(I a,I b){return I(cap(a.l+b.l),cap(a.r+b.r));}
inline I operator-(I a,I b){return I(sub(a.l,b.r),a.r==MAX?MAX:sub(a.r,b.l));}
inline I operator*(I a,I b){return I(mult(a.l,b.l,0),mult(a.r,b.r,M-1));}
inline I operator/(I a,I b){return I(divi(a.l,b.r,0),divi(a.r,b.l,b.l-1,true));}
inline I operator&(I a,I b){return I(max(a.l,b.l),min(a.r,b.r));}
inline I mi(I a,I b){return I(min(a.l,b.l),min(a.r,b.r));}
inline I ma(I a,I b){return I(max(a.l,b.l),max(a.r,b.r));}
inline I sq(I x){return x*x;}
inline I rt(I x){return I(rs(x.l),x.r==MAX?MAX:rs(x.r)+1);}
inline I opp(I a){return I(M-min(a.r,M),M-min(a.l,M));}
inline double s(U n){return double(n)/M;}
void show(const char*name,I x){printf("%s[%.7g,%.7g] ",name,s(x.l),s(x.r));}
#define sh(x) show(#x,x);
struct Box{I K,r,x,y;};
void sho(Box &q){sh(q.K);sh(q.r);sh(q.x);sh(q.y);puts("");}
inline I L(I A,I B,I C,I D,bool upper){
 // A=sqrt(x), B=sqrt(x+z), C=sqrt(x+y), D=sqrt(x+y+z)
 I m=((B+C)*(A+D)+2*A*D-sq(ma(B-C,C-B)))/6;
 m=m&I(sq(A).l,sq(D).r);
 I correction=upper ? mi(I(17)/10,mi(rt(1+3*m), (1095+642*m)/1000)) : 1+(D.r<=M?I(69):I(55))*m/100;
 return correction*(1/(A+C)+1/(B+D))/(C+D);
}
I mix(I w,I x,I y){
 // w*x + (1-w)*y
 auto z=[&](U t){return I(t,t)*x+I(M-t,M-t)*y;};
 I a=z(w.l),b=z(w.r);
 return I(min(a.l,b.l),max(a.r,b.r));
}
struct result{
 U z=0,p0=0,p1=0;
 U grade() const{return max(2*z,max(p0,p1));}
};
int chart;
result test(Box q,bool loud=false){
 I K=q.K, r=q.r, x=q.x, y=q.y;
 I P=opp(sq(K)), B=rt(P)&I();
 I E=rt(1+sq(r)+2*r*K);
 I u=(chart?r:I(1))/E, v=(chart?I(1):r)/E;
 I h=(v+u*K)&rt(1-P*sq(u))&I();
 I k=(u+v*K)&rt(1-P*sq(v))&I();
 if(h.r<=M/262144||k.r<=M/2048)return {};
 I t=(K/h)&I(0,k.r);
 I n=(v/h)&opp(t*u);
 I c0=y/(1+h),a0=x/(1+k);
 I C=(sq(u)*c0)&I(), A=(sq(v)*a0)&I();
 I c=(C*P)&(y*(1-h)),a=(A*P)&(x*(1-k));
 I b=(1-a-c)&I((2*h*k/(1+h+k)).l,M);
 I onec=(1-c)&I(h.l,M), onea=(1-a)&I(k.l,M);
 I sc=rt(onec),sa=rt(onea);
 I rc=rt(C),ra=rt(A);
 I dC=L(B*rt(1-C),B,sc,1,true)/(1+rt(1-C));
 I dA=L(B*rt(1-A),B,sa,1,true)/(1+rt(1-A));
 I scp=rt(u*k*c0);
 I D=rt(1+P*u*v*K*c0);
 I LS=L(B*rc,B*scp,1,D,false);
 I J1=u*c0, J2=k*n*a0,J=J1+J2;
 I z=(J1/J)&opp(J2/J);

 // Tighten monotone ratio
 z=z&I(divi(J1.l,cap(J1.l+J2.r),0),divi(J1.r,cap(J1.r+J2.l),J1.r+J2.l-1,true));
 I delta=t*sq(h)*(rc+scp)*dA/(k*onec*LS);
 delta=delta& (t*sq(h)*(rt((u/k)&I())+(u/k&I()))*rt(c0)*dA/(onec*LS));
 if(loud){sh(k);sh(h);sh(u);sh(v);sh(t);sh(n);sh(c);sh(a);sh(b);sh(J);sh(z);sh(dC);sh(dA);sh(LS);sh(delta);puts("");}
 result result;
 for(int j=0;j<=1;j++){
  I Z=j?mi(C/sq(v),opp(a0)):I(0);
  I V=mi(C,sq(v)*opp(a0));
  I m=t*J+n*Z;
  I N=(sq(h)*(u/k&I())*m)&I(0,(sq(h)-A).r);
  I S=rt(A+N)&I(0,h.r);
  I U=rt(onec+P*N);
  I LP=L(B*ra,B*S,sc,U,false);
  I fac=t*k*(ra+S)*dC/(b*LP);
  if(!j)result.z=(z*fac).r;
  I W=fac*mix(z,1,delta);
  if(loud){sh(Z);sh(V);sh(N);sh(S);sh(LP);sh(fac);sh(W);puts("");}
  if(!j){result.p0=W.r;continue;}
  I X=(C-V)&(C-sq(v)*opp(a0));
  I g=rt(onea-P*V)&I(k.l,sa.r);
  I LG=L(B*rt(X),B*rc,g,sa,true);
  I theta=(n*Z/m)&opp(t*J/m);
  I W3=fac*b*LG*(1+rt(k/u))/(onec*LS*(1+rt(X/C)));
  I alt=fac*b*LG*(theta+rt(k*u)/(K*v))/(onec*LS*(1+rt(X/C)));
  result.p1=mi(mix(theta,W3,W),opp(theta)*W+alt).r;
  if(loud){sh(X);sh(g);sh(LG);sh(theta);sh(W3);printf("%.8g %.8g %.8g\n",s(result.z),s(result.p0),s(result.p1));}
 }
 return result;
}
U threshold=M;
size_t nodes=0;
int dep=0;
bool check(Box q,int d){
 nodes++;dep=max(dep,d);
 auto z=test(q);
 if(z.grade()<=threshold)return true;
 if(d>=96||nodes>250000){sho(q);test(q,true);return false;}
 I *pa[4]={&q.K,&q.r,&q.x,&q.y};
 int idx=-1;U score=U(1)<<60;
 for(int i=0;i<4;i++){
  I &x=*pa[i],y=x;
  U mid=(y.l+y.r)>>1;
  if(mid==y.l)continue;
  x.r=mid;auto s0=test(q).grade();x.l=mid;x.r=y.r;auto s1=test(q).grade();x=y;
  U cost=4*max(s0,s1)+min(s0,s1);
  if(cost>=40000*M)cost-=400*(y.r-y.l);
  if(cost<score){score=cost;idx=i;}
 }
 if(idx<0)return false;
 I &x=*pa[idx],y=x;U mid=(y.l+y.r)>>1;
 x.r=mid;if(!check(q,d+1))return false;
 x.l=mid;x.r=y.r;return check(q,d+1);
}
int main(int argc,char**){
 if(argc>1){
  // On this equilateral instance an alleged bound of 0.01 must fail.
  Box q; q.K=q.x=q.y=I(M/2,M/2); q.r=I(M,M);
  threshold=M/100;
  if(check(q,0))return 0;
  puts("Rejected overtight comparison on equilateral support");
  return 1;
 }
 for(chart=0;chart<2;++chart){bool ok=check({},0);printf("%s nodes %zu depth %d\n",ok?"OK":"FAIL",nodes,dep);if(!ok)return 1;}
}
