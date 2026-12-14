// Cubic sublevel comparison for Erdos 509. See cubic.md for the proof.
#include <algorithm>
#include <cmath>
#include <complex>
#include <vector>
#include <array>
#include <iostream>
#include <string>
#include <stdexcept>
#include <cstdint>
using namespace std;
using L=int64_t;
using I=__int128_t;
using C=complex<double>;
constexpr L W=1<<17, W2=W*W, W3=W*W*W;
constexpr double PI=3.141592653589793;
struct Box { L x,y,h; }; // [x,x+h] by [y,y+h]
struct Disk { L x,y,r; };
struct Item { L r,s; };
inline L sq(L x) {return x*x;}
inline I wide(L x) {return I(x)*x;}
inline L pos(L x) {return max(x,L(0));}
void require(bool v) { if(!v) throw runtime_error("proof check failed"); }
constexpr int goal=1236;
int N=24;
bool second=false;
L floor_root(I f) {
 if(f<=0)return 0;
 require(f<(I(1)<<124));
 // Integer Newton iteration from a power-of-two upper bound.
 uint64_t hi=(uint64_t)(f>>64);
 int bits=hi?128-__builtin_clzll(hi):64-__builtin_clzll((uint64_t)f);
 L x=1LL<<((bits+1)/2);
 for(;;){
  L t=(x+(L)(f/x))/2;
  if(t>=x)break;
  x=t;
 }
 require(wide(x)<=f && wide(x+1)>f);
 return x;
}
// Second method. Bernstein coefficients for the squared distances
// on rational circular arcs. No trigonometric or derivative estimates.
L bernstein(const Disk& d,const Box& b) {
 int n=N<=16?8:N<=32?12:N<=48?16:24;
 I minimum=I(1)<<124;
 L raw=n*n*(1LL<<6); // W^2 / 2^28
 for(int rot=0;rot<4;rot++){
  L x=d.r,y=0;
  for(int k=0;k<rot;k++){ L t=x;x=-y;y=t; }
  for(int j=0;j<n;j++){
   L dn[]={n*n+j*j,n*n+j*(j+1),n*n+(j+1)*(j+1)};
   L v[3][3];
   for(int a=0;a<3;a++){
    L q0=(1LL<<60),q1=q0,q2=q0;
    auto vertex=[&](L u,L w){
     L e=d.x-u, f=d.y-w;
     L dx=f-y,dy=x-e;
     L ax=n*(e+x)+j*dx,ay=n*(f+y)+j*dy;
     L bx=ax+dx,by=ay+dy;
     q0=min(q0,ax*ax+ay*ay);
     q1=min(q1,ax*bx+ay*by);
     q2=min(q2,bx*bx+by*by);
    };
    if(a<2) vertex(a==0?W:-W,0);
    else{
     for(L u:{b.x,b.x+b.h})for(L w:{b.y,b.y+b.h})vertex(u,w);
     // Bilinear interpolation has excess <= h^2/2 times denominator.
     q0-=(dn[0]*sq(b.h)+1)/2;
     q1-=(dn[1]*sq(b.h)+1)/2;
     q2-=(dn[2]*sq(b.h)+1)/2;
    }
    if(min({q0,q1,q2})<=0)return 0;
    v[a][0]=q0/raw;v[a][1]=2*(q1/raw);v[a][2]=q2/raw;
   }
   dn[1]*=2;
   I p[7]={}; L q[7]={};
   for(int k=0;k<3;k++)for(int l=0;l<3;l++)for(int m=0;m<3;m++){
    p[k+l+m]+=I(v[0][k])*v[1][l]*v[2][m];
    q[k+l+m]+=dn[k]*dn[l]*dn[m];
   }
   for(int i=0;i<=6;i++){
    I lower=(p[i]/q[i])*raw*raw*raw;
    minimum=min(minimum,lower);
   }
  }
 }
 return floor_root(minimum);
}

// First method. Trigonometric interpolation from 4N samples.
// m[j] bounds W^3 times the magnitude of the circular coefficient j.
L lower(const Disk& d,const Box& b) {
 L x=d.x,y=d.y,r=d.r;
 L a=abs(x*x-y*y-W2)+2*abs(x*y);
 L l0=0,l1=0,l2=0;
 for(L u:{b.x,b.x+b.h})for(L v:{b.y,b.y+b.h}){
  l0=max(l0,abs(x-u)+abs(y-v));
  l1=max(l1,abs(3*(x*x-y*y)-W2-2*(x*u-y*v))+2*abs(3*x*y-x*v-y*u));
  l2=max(l2,abs(3*x-u)+abs(3*y-v));
 }
 L m[]={a*l0, r*l1,r*r*l2,r*r*r};
 // The second derivative has modulus at most 2*bound.
 I bound=0;
 for(int j=1;j<=3;j++)for(int i=0;i<j;i++)bound+=I(m[i])*m[j]*sq(j-i);
 I cost=(bound+N*N-1)/(N*N);
 I best=I(1)<<124;
 for(int i=0;i<N;i++) {
  L q=N*N+i*i;
  L u=r*(N*N-i*i)/q,v=r*(2*N*i)/q;
  for(int k=0;k<4;k++) {
   L X=x+u,Y=y+v;
   L yp=sq(pos(abs(Y)-1));
   L d1=sq(pos(abs(X+W)-1))+yp;
   L d2=sq(pos(abs(X-W)-1))+yp;
   L d3=sq(pos(max(b.x-X,X-b.x-b.h)-1))+sq(pos(max(b.y-Y,Y-b.y-b.h)-1));
   best=min(best,I(d1)*d2*d3);
   L t=-v;v=u;u=t;
  }
 }
 if(best<=cost) return 0;
 return floor_root(best-cost);
}
bool inside(const Disk& d,L x,L y){return sq(d.x-x)+sq(d.y-y)<sq(d.r);}
Item certify(const Box& b,const vector<Disk>& disks) {
 if(disks.empty()||disks.size()>3)return {0,0};
 // Require an interior disk for each fixed root and for the whole box.
 L R=0;
 int mask=0;
 for(auto d:disks){
  if(abs(d.x)>2*W||abs(d.y)>2*W||d.r<=0||d.r>3*W)return {0,0};
  R+=d.r;
  if(inside(d,-W,0))mask|=1;
  if(inside(d,W,0))mask|=2;
  if(inside(d,b.x,b.y)&&inside(d,b.x+b.h,b.y)&&inside(d,b.x,b.y+b.h)&&inside(d,b.x+b.h,b.y+b.h))mask|=4;
 }
 if(R>3*W||mask!=7)return {0,0};
 L s=32*W3;
 for(auto d:disks)s=min(s,second?bernstein(d,b):lower(d,b));
 return {R,s};
}
struct Answer {bool passed; double ratio,T;};

// Left step integral. Only the integer comparison sets the verdict.
// The two floating values report diagnostics if an interval is unresolved.
Answer integrate(vector<Item>&items){
 items.push_back({3*W,0});items.push_back({W/4,0});
 sort(items.begin(),items.end(),[](Item a,Item b){return a.r<b.r;});
 L last=0,s=0;
 I integral=0;
 double ratio=1e5,T=0;
 bool good=true;
 for(auto v:items){
  require(0<=v.r&&v.r<=3*W&&0<=v.s&&v.s<=32*W3);
  if(v.r>last){
   integral+=I(v.r-last)*s;
   last=v.r;
   if(last>=W/4){
    I poly=wide(last)*wide(last);
    if(10000*integral<I(goal)*poly)good=false;
    if((double)integral<ratio*(double)poly){ratio=(double)integral/(double)poly;T=double(last)/W;}
   }
  }
  s=max(s,v.s);
 }
 return {good,ratio,T};
}
// Untrusted floating point search
struct Circle {C a; double r;};
Circle circle(vector<C> &v){
 // incrementally enclose
 auto far=[](Circle d,C z){return norm(d.a-z)>d.r*d.r+1.e-15;};
 Circle d={v[0],0};
 for(int i=1;i<(int)v.size();i++){
  if(!far(d,v[i]))continue;
  C x=v[i];
  d={x,0};
  for(int j=0;j<i;j++){
   if(!far(d,v[j]))continue;
   C y=v[j];
   d={(x+y)/2.,abs(x-y)/2};
   for(int k=0;k<j;k++){
    if(!far(d,v[k]))continue;
    C z=(v[k]-x)/(y-x);
    if(abs(z.imag())<1e-15)continue;
    C t=x+(y-x)*C(.5,(norm(z)-z.real())/(2*z.imag()));
    d={t,abs(t-x)};
   }
  }
 }
 return d;
}
int M=28;
using Triple=array<C,3>;
using Perm=array<int,3>;
constexpr Perm pm[]={{0,1,2},{1,2,0},{2,0,1},{0,2,1},{2,1,0},{1,0,2}};
Perm order(const Triple&a,const Triple&b){
 double best=1.e100; Perm res=pm[0];
 for(auto&p:pm){
  double w=0;
  for(int i=0;i<3;i++)w+=norm(a[i]-b[p[i]]);
  if(w<best){best=w;res=p;}
 }
 return res;
}
struct Proposal {
 C t,h,g; vector<C> rays;
 Proposal(C b):t(b/3.),h(sqrt(1./3.+t*t)),g((t*t-1.)*(t-b)){
  for(int i=0;i<M;i++)rays.push_back(polar(1.,(i+.127)*2.*PI/M));
 }
 Triple roots(C w)const{
  C a=acos((w-g)/(2.*h*h*h))/3.;
  C c=h*cos(a),s=sqrt(3.)*h*sin(a);
  return {t+2.*c,t-c+s,t-c-s};
 }
 vector<Disk> make(double value)const{
  vector<C> groups[3];
  Triple start=roots(value*rays[0]),last=start;
  for(int k=0;k<M;k++){
   auto a=roots(value*rays[k]);
   auto ix=order(last,a);
   for(int i=0;i<3;i++){
    last[i]=a[ix[i]];groups[i].push_back(last[i]);
   }
  }
  auto cl=order(last,start);
  vector<Disk> disks;
  bool seen[3]={};
  for(int i=0;i<3;i++)if(!seen[i]){
   int j=i; vector<C> v;
   do{
    seen[j]=true;v.insert(v.end(),groups[j].begin(),groups[j].end());j=cl[j];
   }while(!seen[j]);
   Circle d=circle(v);
   if(!(abs(d.a)<4&&d.r>0&&d.r<4))return {};
   disks.push_back({llround(d.a.real()*W),llround(d.a.imag()*W),llround(d.r*W)});
  }
  return disks;
 }
};
int steps=110;
Answer one(Box b){
 C mid((b.x+.5*b.h)/W,(b.y+.5*b.h)/W);
 Proposal P(mid);
 vector<Item> pairs;
 auto add=[&](double z){
  auto disks=P.make(z);
  auto v=certify(b,disks);
  pairs.push_back(v);
 };
 for(int i=1;i<=steps;i++)add(double(i)/steps);
 for(int i=1;i<=steps;i++)add(pow(1+1.9*double(i)/steps,3));
 return integrate(pairs);
}
// Return to the proof. Only certify() and integrate() decide on a leaf.
long visits[20]={},passed[20]={};
double minimum=1;
void run(Box b,int depth=0){
 require(b.h>0&&b.x>=0&&b.y>=0&&b.x+b.h<=W&&b.y+b.h<=2*W);
 if(sq(W+b.x)+sq(b.y)>4*W2)return;
 steps=80; N=16; M=24;
 if(depth>=6){steps=170;N=28;M=36;}
 if(depth>=7){steps=320;N=44;M=40;}
 if(depth>=8){steps=580;N=64;M=48;}
 visits[depth]++;
 auto a=one(b);
 if(a.passed){passed[depth]++;minimum=min(minimum,a.ratio);return;}
 if(depth>=11){
  cerr<<"Failed "<<double(b.x)/W<<","<<double(b.y)/W<<" at "<<a.T<<" ratio "<<a.ratio<<endl;
  throw runtime_error("could not certify box");
 }
 require(b.h%2==0);
 L r=b.h/2;
 for(L u:{b.x,b.x+r})for(L v:{b.y,b.y+r})run({u,v,r},depth+1);
}
void controls(){
 Box b{0,0,W/4};
 require(certify(b,{{0,0,W}}).s==0); // roots only on the circle
 require(certify(b,{{-W,0,W/4},{W,0,W/4},{0,0,W/4}}).s==0); // missed corner
 require(certify(b,{{0,0,2*W}}).s>W3);
 vector<Item> strong{{W/8,4*W3}};
 require(integrate(strong).passed);
 // The endpoints T=1/4 and 3 pass, but the interior knot T=1 fails.
 vector<Item> weak{{W/8,W3/8},{W,10*W3}};
 require(!integrate(weak).passed);
 cout<<"PASS ring and integral controls"<<endl;
}

int main(int argc,char**argv){
 if(argc>2||(argc==2&&string(argv[1])!="--bernstein")){
  cerr<<"usage: cubic [--bernstein]"<<endl;
  return 2;
 }
 second=argc==2;
 controls();
 for(L y:{L(0),W})run({0,y,W});
 long count=0;
 for(int k=0;k<=11;k++)if(visits[k]){
  cout<<"depth "<<k<<"  tested "<<visits[k]<<"  accepted "<<passed[k]<<endl;
  count+=passed[k];
 }
 require(count>0);
 cout<<"PASS "<<(second?"Bernstein":"trigonometric")<<" with "<<count
     <<" boxes and beta = "<<goal<<"/10000"<<endl;
}
