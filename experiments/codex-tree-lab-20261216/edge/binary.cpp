// Uniform parameter-derivative bounds for the binary branching law.
// C++17 with a signed 128-bit integer type. See binary.md.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>

using i64 = std::int64_t;
using Wide = __int128_t;
constexpr i64 S = i64{1} << 46;
constexpr i64 limit = i64{1} << 60;

void require(bool ok, const char *why) {
    if (!ok) throw std::runtime_error(why);
}

i64 mag(i64 x) { return x < 0 ? -x : x; }

// Closed real interval (m +/- w)/S.
struct Ball {
    i64 m,w;
    explicit Ball(Wide a=0, Wide r=0) {
        require(-limit<a && a<limit && 0<=r && r<limit, "range");
        m=i64(a); w=i64(r);
    }
    static Ball span(i64 a, i64 b, i64 n) {
        require(0<=a && a<=b && n>0,"ordered endpoints");
        return Ball(Wide(S)*(a+b)/(2*n), Wide(S)*(b-a)/(2*n)+2);
    }
    Ball operator-() const { return Ball(-m,w); }
    Ball operator+(Ball y) const { return Ball(m+y.m,w+y.w); }
    Ball operator-(Ball y) const { return *this+(-y); }
    Ball operator*(Ball y) const {
        Wide e=Wide(mag(m))*y.w+Wide(mag(y.m)+y.w)*w;
        return Ball(Wide(m)*y.m/S,e/S+2);
    }
    Ball times(i64 a,i64 n=1) const {
        require(n>0,"denominator");
        return Ball(Wide(m)*a/n,Wide(w)*mag(a)/n+2);
    }
    Ball inverse() const {
        require(m>w,"positive inverse");
        Wide lo=Wide(S)*S/(m+w),hi=Wide(S)*S/(m-w)+1;
        return Ball((lo+hi)/2,(hi-lo)/2+1);
    }
    i64 maxabs() const { return mag(m)+w; }
};

const Ball one(S),zero(0);
struct Rect {
    Ball x,y;
    Rect operator-() const { return {-x,-y}; }
    Rect operator+(Rect z) const { return {x+z.x,y+z.y}; }
    Rect operator-(Rect z) const { return *this+(-z); }
    Rect operator*(Rect z) const { return {x*z.x-y*z.y,x*z.y+y*z.x}; }
    Rect operator*(Ball a) const { return {x*a,y*a}; }
    Rect rot() const { return {-y,x}; }
    Wide norm_bound() const {
        return Wide(x.maxabs())*x.maxabs()+Wide(y.maxabs())*y.maxabs();
    }
};
const Rect unit{one,zero},nil{zero,zero};
struct Dual {
    Rect f,d;  // value and derivative with respect to p
    Dual operator-() const { return {-f,-d}; }
    Dual operator+(Dual z) const { return {f+z.f,d+z.d}; }
    Dual operator-(Dual z) const { return *this+(-z); }
    Dual operator*(Dual z) const { return {f*z.f,d*z.f+f*z.d}; }
    Dual rot() const { return {f.rot(),d.rot()}; }
    Dual square() const { return {f*f,(f+f)*d}; }
    Dual cube() const {
        Rect g=f*f;
        return {g*f,(g+g+g)*d};
    }
};
Dual real_pair(Ball a,Ball b) { return {{a,zero},{b,zero}}; }
const Dual identity{unit,nil};

using Pair = std::array<Dual,2>;
constexpr int cells=128;
std::array<Ball,3> check(int p0) {
    Ball p=Ball::span(p0,p0+40,100000);
    Ball ip=p.inverse(),iq=(one+p).inverse(),r=ip.times(1,2);
    Dual P=real_pair(p,one),Q=real_pair(p*iq,iq*iq);
    Dual scale=real_pair(r*r,(ip*r*r).times(-2));
    std::array<Ball,65> freq;
    freq[0]=one;
    for(int j=1;j<=64;++j) freq[j]=freq[j-1]*(-r);
    auto arg=[&](Ball t,int j) {
        Ball x=t*freq[j];
        return real_pair(x,(x*ip).times(-j));
    };
    auto reduce=[&](Pair Z,int j,Ball t) {
        Dual v=arg(t,j);
        auto step=[&](Dual u,Dual m) {
            return (u+u+(m.rot()+u*v).square())*scale;
        };
        return Pair{step(Z[0]*(identity-P)+Z[1]*P,P-Q),step(Z[0],-Q)};
    };
    Ball a(0,S),b(0,32*S);
    Dual unknown{{a,a},{b,b}};
    Pair start{unknown,unknown};
    for(int j=64;j>17;--j) start=reduce(start,j,Ball::span(0,12,1));

    Ball F,G,H;
    for(int k=0;k<12*cells;++k) {
        Ball t=Ball::span(k,k+1,cells);
        Pair Z=start;
        for(int j=17;j>3;--j) Z=reduce(Z,j,t);
        Dual v=arg(t,3);
        Dual X=identity+((-Q).rot()+Z[0]*v)*v;
        Dual Y=identity+((identity-Q).rot()+Z[1]*v)*v;
        for(int j=3;j>0;--j) {
            Dual tmp=(X*(identity-P)+Y*P).square();
            Y=X.square();
            X=tmp;
        }
        if(k*8>=35*cells) {
            Wide bound=std::max(X.f.norm_bound(),Y.f.norm_bound());
            require(bound<Wide(S)*S*16/625,"seed modulus");
        }
        Dual V=X*(identity-P)+Y*P;
        Rect derivative=(V.cube()*(identity-Q)+X.cube()*Q).d;
        Rect phase=unit;
        for(int j=20;j>0;--j)
            phase=unit+phase.rot()*t.times(11,250*j);
        phase=phase+Rect{Ball(0,2),Ball(0,2)};
        Rect z=derivative*phase;
        F=F+z.x;
        G=G+z.y*t;
        H=H-z.x*t*t;
    }
    return {F.times(1,cells),G.times(1,cells),H.times(1,cells)};
}

int main() {
    i64 maxF=0,maxG=0,minH=limit;
    int count=0;
    for(int p=77970;p<81450;p+=40) {
        auto vals=check(p);
        maxF=std::max(maxF,vals[0].maxabs());
        maxG=std::max(maxG,vals[1].maxabs());
        minH=std::min(minH,vals[2].m-vals[2].w);
        ++count;
    }
    std::cout<<"p cells "<<count<<", rectangles "<<count*12*cells
             <<", derivative bounds * "<<S<<": "
             <<maxF<<" "<<maxG<<" "<<minH<<std::endl;
    require(count==87 && maxF<5*S && maxG<4*S && minH>2*S,
            "integral derivative bounds");
}
