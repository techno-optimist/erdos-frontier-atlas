// Reuse only the intervals for s1,s2 and their derivatives.
#define main baseline_main
#include "../ratio/small.cpp"
#undef main

int main(int argc, char**) {
    volatile double tiny=std::numeric_limits<double>::denorm_min();
    require(tiny*2>tiny && std::fegetround()==FE_TONEAREST);
    require(std::feclearexcept(FE_ALL_EXCEPT)==0);
    invfact[0]=1;
    for(int k=1;k<80;++k)invfact[k]=invfact[k-1]/k;
    gauss();
    constexpr int n=2048;
    constexpr double d=(13./64)/n;
    double minimum=10;
    for(int k=0;k<n;++k){
        double h=(2*k+1)*d;
        State a=inspect(Bounds(h,d,guess(h),d*.5));
        Z proposed=next(h);
        if(argc>1 && k==0) proposed=proposed+Z(1./256);
        State b=inspect(Bounds(h,d,proposed,d*.5));
        require(a.s.x.h<.95 && b.s.x.l>1.6);
        R y(h-d,h+d);
        Z g=Z(2)+((b.s*R(3)-a.s)*R(-2)+(b.f*R(3)-a.f)*R(2)*y+(b.g*R(3)-a.g)*y*y)*y*y/9;
        require(std::isfinite(g.x.l) && g.x.l>1.);
        minimum=min(minimum,g.x.l);
    }
    require(!std::fetestexcept(FE_INVALID | FE_DIVBYZERO | FE_OVERFLOW));
    std::printf("%d log derivative boxes, min %.10g\n",n,minimum);
    require(minimum>1);
    return 0;
}
