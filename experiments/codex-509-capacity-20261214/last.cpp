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
struct Empty{}; inline I operator&(I a,I b){if(max(a.l,b.l)>min(a.r,b.r))throw Empty{};return I(max(a.l,b.l),min(a.r,b.r));}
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
inline I corr(I A,I B,I C,I D,bool upper){
 I m=((B+C)*(A+D)+2*A*D-sq(ma(B-C,C-B)))/6;
 m=m&I(sq(A).l,sq(D).r);
 return upper ? mi(I(17)/10,mi(rt(1+3*m), (1095+642*m)/1000)) : 1+(D.r<=M?I(69):I(55))*m/100;
}
inline I L(I A,I B,I C,I D,bool upper){
 return corr(A,B,C,D,upper)*(1/(A+C)+1/(B+D))/(C+D);
}
I mix(I w,I x,I y){
 // w*x + (1-w)*y
 auto z=[&](U t){return I(t,t)*x+I(M-t,M-t)*y;};
 I a=z(w.l),b=z(w.r);
 return I(min(a.l,b.l),max(a.r,b.r));
}
struct result{
 U z=0,p0=0,p1=0;
 U grade() const{return max(z,max(p0,p1));}
};
int chart,paired;
I mixratio(I a,I b){ // a/(a+b)
 return I(divi(a.l,cap(a.l+b.r),0),min(M,divi(a.r,cap(a.r+b.l),a.r+b.l-1,true)));
}
I Q(I w){return 8/(5+rt(25-16*w));}
I Dcoef(I B,I s,I qB,I R,I x,I y){
 // x=sqrt(1-c), y=K/x. r=c/p, R=sqrt(s-r)
 I g=rt(1-qB*sq(y))&I();
 I t=rt(s);
 I m=corr(B*R,B*t,x,1,true);
 return m*(1/(1+g)+x/(1+B*t))/((R+t)*(1+x));
}
I Pcoef(I B,I q,I x,I y,I l,I w,bool loud){
 // arguments with q=sqrt(1-c), x=A/q^2, y=N/q^2, l=b/q^2
 I a=rt(x), b=rt(x+y), U=rt(1+sq(B)*y);
 I m=corr(q*B*a,q*B*b,q,q*U,false);
 I LP=m*(1/(1+B*a)+1/(U+B*b))/(1+U);
 I ans=w*(a+b)/(l*LP);
 if(loud){sh(q);sh(x);sh(y);sh(l);sh(a);sh(b);sh(U);sh(m);sh(LP);sh(ans);puts("");}
 return ans;
}
result evalbox(Box q,bool loud=false){
 I m=q.K, f=q.r, a0=q.x, c0=q.y;
 I w=(chart&2)?1:f, r=(chart&2)?f:1;
 I K=m*w, g=m*r;
 I P=opp(sq(K)), B=rt(P)&I();
 I E=rt(1+sq(g)+2*g*K);
 I u=((chart&1)?g:I(1))/E,v=((chart&1)?I(1):g)/E;
 I h=(v+u*K)&rt(1-P*sq(u))&I();
 I k=(u+v*K)&rt(1-P*sq(v))&I();
 I t=(K/h)&I(0,k.r),n=(v/h)&opp(t*u);
 I tt=(K/k)&I(0,h.r),nn=(u/k)&opp(tt*v);
 if(chart&1){tt=tt&(E*w/(1+f));nn=nn&(r/(1+f));}
 else{t=t&(E*w/(1+f));n=n&(r/(1+f));}
 I qA=Q(P*sq(v)),qC=Q(P*sq(u)),qB=Q(sq(K));
 I WA=P*sq(v)*qA, WB=sq(K)*qB, WC=P*sq(u)*qC;
 I s=4/(4-WB),sA=4/(4-WA),sC=4/(4-WC);
 I Hr=I(),Jr=I(0,2*M);
 if((chart&4)&&(chart&1)){
  Jr=q.x;
  a0=opp(sq(k/Jr))/(P*sq(v));
 }
 if((chart&4)&&!(chart&1)){
  Hr=q.y;
  c0=opp(sq(h/Hr))/(P*sq(u));
 }
 I cmax=paired?1/(1+h):qC;
 if(c0.l>cmax.r)return {};
 c0=c0&I(0,cmax.r);
 if(paired&&a0.r<=(1/(1+k)).l)return {};
 I C=sq(u)*c0;
 I Amax=(s-C+sq(v)*qA)/2;
 if(a0.l>(Amax/sq(v)).r)return {};
 a0=a0&I(0,(Amax/sq(v)).r);
 I A=(sq(v)*a0)&I(0,Amax.r);
 I a=A*P,c=C*P;
 if(a0.l>=qA.r && ((a0-qA)*(s-C-A)).l>=(qA*WB/P).r)return {};
 I b=(1-a-c)&I(WB.l,M);
 I onec=opp(c)&I((paired?h:sq(h)*sC).l,M);
 I onea=opp(a)&I(((sq(k)*sA+WB+c)/2).l,M);
 I sc=rt(onec),sa=rt(onea);
 I H=(h/sc)&I(0,(1/rt(sC)).r);
 if(paired)H=H&I(0,rt(h).r);
 H=H&Hr;
 I Q2=P*sq(nn)*c0;
 I J=(k/sa)&I(0,rt(2/(sA+qB*sq(tt)+Q2)).r);
 J=J&Jr;
 I Ahat=sq(H*n)*a0,Chat=sq(J*nn)*c0;
 I bA=(b/onec)&opp(P*Ahat)&I(((1+sq(H)*(qB*sq(t)-P*sq(n)*qA)-sq(H)*(P*sq(n)*qA-qB*sq(t)))/2).l,M);
 I bC=(b/onea)&opp(P*Chat)&I(((sA+qB*sq(tt)-Q2)/(sA+qB*sq(tt)+Q2)).l,M);
 if(a0.l>=qA.r&&((a0-qA)*(bA-qB*sq(t*H))).l>=(qA*qB*sq(t*H)).r)return {};
 I dC=Dcoef(B,s,qB,rt(s-C),sc,t*H);
 I dA=Dcoef(B,s,qB,rt(s-A),sa,tt*J);
 I L1=u*c0,L2=k*n*a0,L0=L1+L2;
 I z=mixratio(nn*c0,n*a0);
 I Nhat=mi(sq(H)*nn*t*L0,1/onec);
 I Nhat2=mi(sq(J)*tt*v*(nn*c0+n*a0),1/onea);
 I facC=(t*k/bA)&(tt*sq(J)*onec/(h*bC));
 I fC=Pcoef(B,sc,Ahat,Nhat,1,facC*qB*dC,loud);
 I facA=(tt*h/bC)&(t*sq(H)*onea/(k*bA));
 I fA=Pcoef(B,sa,Chat,Nhat2,1,facA*qB*dA,loud);
 I ccap=K*h*nn*u*c0, acap=K*k*n*v*a0;
 I w1=ma(z,ccap),w2=ma(opp(z),acap);
 result out;
 out.z=(w1*fC+w2*fA).r;
 if(z.l>=ccap.r && M-z.r>=acap.r)out.z=min(out.z,mix(z,fC,fA).r);
 if(loud){sh(K);sh(u);sh(v);sh(h);sh(k);sh(t);sh(tt);sh(n);sh(nn);sh(A);sh(C);sh(s);sh(a);sh(c);sh(b);puts("");sh(sc);sh(sa);sh(H);sh(J);sh(dC);sh(dA);sh(z);sh(w1);sh(w2);sh(fC);sh(fA);printf("%.7g\n",::s(out.z));}
 if(a0.l>qA.r){
    I W=Pcoef(B,sa,Chat,sq(J*v/k)*(a0-qA),1,mi(WB/bC,qB*sq(t*H)*onea/bA)*dA*a0/(a0-qA),loud);
    if(W.r<=M)return {};
 }
 if(!paired)return out;
 I rc=rt(C),scp=rt(u*k*c0);
 I LS=L(B*rc,B*scp,1,rt(1+P*u*v*K*c0),false);
 I delta=t*sq(H)*(rt(nn)+nn)*rt(c0)*qB*dA/(sa*LS);
 delta=delta&(tt*J*H/sc*(rt(nn)+nn)*rt(c0)*qB*dA/LS);
 I pmax=K*u*v*a0;
 out.p0=(fC*ma(mix(z,1,delta),ccap+pmax*delta)).r;
 if(loud){sh(delta);sh(LS);sh(pmax);printf("p0 %.7g\n",::s(out.p0));}
 if(a0.l>=qA.r)return out;
 try {
 I Z=mi(C/sq(v),qA-a0);
 I V=mi(C,sq(v)*(qA-a0));
 I N1=sq(H)*nn*(t*L0+n*Z);
 I fac=Pcoef(B,sc,Ahat,N1,1,facC*qB*dC,loud);
 I W=fac*mix(z,1,delta);
 I X=(C-V)&(C-sq(v)*(qA-a0));
 I G=rt(onea-P*V)&I(k.l,sa.r);
 I LG=L(B*rt(X),B*rc,G,sa,true);
 I theta=mixratio(n*Z,t*L0)&I(0,mixratio(sq(nn)*c0,tt*v*(nn*c0+n*a0)).r);
 I bLG=mi(bA*LG,I(17)/10/onec);
 I W3=fac*bLG*(1+1/rt(nn))/(LS*(1+rt(X/C)));
 I alt=fac*bLG*(theta+mi(rt(k*u)/(K*v),rt(nn)/(tt*v)))/(LS*(1+rt(X/C)));
 out.p1=mi(mix(theta,W3,W),opp(theta)*W+alt).r;
 if(loud){sh(X);sh(G);sh(LG);sh(fac);sh(W);sh(theta);sh(W3);printf("%.8g %.8g %.8g\n",::s(out.z),::s(out.p0),::s(out.p1));}
 } catch(Empty&){return out;}
 return out;
}
result test(Box q,bool loud=false){try{return evalbox(q,loud);}catch(Empty&){return {};}}
U threshold=M;
size_t nodes=0;
int dep=0;
bool check(Box q,int d){
 nodes++;dep=max(dep,d);
 auto z=test(q);
 if(z.grade()<=threshold)return true;
 if(d>=96||nodes>1000000){sho(q);test(q,true);return false;}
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
  Box q; q.K=I(M,M); q.r=I(M/2,M/2); q.x=q.y=I(3*M/8,3*M/8);
  threshold=M/100;
  if(check(q,0))return 0;
  puts("Rejected overtight comparison on equilateral support");
  return 1;
 }
 for(paired=0;paired<2;paired++) for(chart=0;chart<8;++chart){nodes=0;dep=0;Box Q;Q.x.r=((chart&4)&&(chart&1)?2:64)*M; if(chart&4)Q.K.r=M/64;else Q.K.l=M/64;printf("chart %d pair %d\n",chart,paired);bool ok=check(Q,0);printf("%s nodes %zu depth %d\n",ok?"OK":"FAIL",nodes,dep);if(!ok)return 1;}
}
