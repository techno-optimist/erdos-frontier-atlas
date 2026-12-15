#define main baseline_main
#include "../ratio/small.cpp"
#undef main
const int trig[]={-31093,-42842,-47397,-44253,-40374,-15166,-55850,12652,-41526,8156,-54153,55250,-54873,300,8205,-3671,-5283,-9128,8040,-12434,28837,-37145,29563,-30786,40846,-35439,29796,-28214,29873,-26401,26491,-16937,14543,-13387,15986,-10652,10058,-1619,463,3684,-2406,6878,-5475,10337,-9285,12650,-10678,12673,-10934,12762,-10480,11055,-9206,8969,-7154,6062,-4557,3180,-2123,532,-22,-1777,1776,-3210,2550,-3670,2776,-3570,2401,-2692,1327,-1223,};
int main(int argc, char**){
    volatile double tiny=std::numeric_limits<double>::denorm_min();
    require(tiny*2>tiny && std::fegetround()==FE_TONEAREST);
    require(std::feclearexcept(FE_ALL_EXCEPT)==0);
    invfact[0]=1;
    for(int k=1;k<80;++k)invfact[k]=invfact[k-1]/k;
    gauss();
    constexpr int n=9216;
    constexpr double base=(13./64)/2048;
    double sharpMin=10; int worst=0;
    double minimum[6]={1000,1000,1000,1000,1000,1000};
    for(int k=0;k<n;++k){
        double d=k<1024?base:base/8;
        double h=k<1024?(2*k+1)*d:(2*(k+7168)+1)*d;
        State a=inspect(Bounds(h,d,guess(h),max(d*.5,base*.25)));
        Z proposed=next(h);
        if(argc>1 && k==0) proposed=proposed+Z(1./256);
        State b=inspect(Bounds(h,d,proposed,max(d*.5,base*.25)));
        require(a.s.x.h<.95 && b.s.x.l>1.6);
        R y(h-d,h+d),g=reciprocal(y,a,.5),f=reciprocal(y,b,1.5);
        R ang=y*y*y;
        double theta=h*h*h;
        R phase(theta);
        Z ref=exponential(I*phase);
        Z z(1);
        R v(0),w(0),u2(0);
        int j=0;
        for(int r:trig){
           ++j;
           z=z*ref;
           v=v+z.x*R(r);
           w=w-z.y*R(j*r);
           u2=u2+R(j)*R(j)*R(abs(r));
        }
        R T=(v+(ang-phase)*w+pm((u2*(ang-phase)*(ang-phase)/2).h))/10000;
        R mark=f-g*R(3)+T*y*y*y*y;
        require(std::isfinite(mark.l) && mark.l>.11);
        if(mark.l<sharpMin){sharpMin=mark.l;worst=k;}
        for(int u=0;u<6;u++){
           R val=f-g*R(8+u)/4;
           require(std::isfinite(val.l));
           minimum[u]=min(minimum[u],val.l);
        }
    }
    require(!std::fetestexcept(FE_INVALID | FE_DIVBYZERO | FE_OVERFLOW));
    for(int u=0;u<6;u++)printf("lambda %.2f min %.8g\n",(8+u)/4.,minimum[u]);
    require(minimum[2]>.4);
    printf("sharp %.8g at %d\n",sharpMin,worst);
    require(sharpMin>0);
    return 0;
}
