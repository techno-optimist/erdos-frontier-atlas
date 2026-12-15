// Separate 11-point 9-regular probe. Only use the 120-bit canonical code
// through the nine-point level. No 11-point code is truncated.
#define main embedded_census_main
#include "census.cpp"
#undef main
#include "scratch/filter11.hpp"
using namespace census;
struct Search {
    Filter ten;
    expanded::Filter eleven;
    Set s;
    int degree[10],d10[10],need[2][10];

    int mult[10][10];
    u64 avail[2][10];
    bool simple;
    int type;
    long long n9[3]{}, n10[3]{}, tested[3]{}, pass10[3]{}, n11[3]{}, pass11[3]{};
    void report() {
        for(int i=0;i<3;i++) fprintf(stderr,"case %d n9=%lld n10=%lld tested=%lld pass10=%lld n11=%lld pass11=%lld\n",i,n9[i],n10[i],tested[i],pass10[i],n11[i],pass11[i]);
    }
    // need[k][v] is the prescribed residual degree of v in link k.
    template<int k> void walk(u64 active) {
        if(!active) {
            if constexpr(k==0) after_y();
            else {
                ++n11[type];
                if(eleven.pass(11,s)) {
                    ++pass11[type];
                    if(pass11[type]<=1000) { print(s); fflush(stdout); }
                }
            }
            return;
        }
        int* needk=need[k];
        int v=-1,best=100;
        for(u64 mask=active;mask;) {
            int x=pop(mask),left=count(avail[k][x]&active),a=needk[x];
            if(left<a) return;
            int choices=a==1 ? left : left*(left-1)/2;
            if(choices<best) {best=choices; v=x;}
        }
        active^=bit(v);
        u64 js=avail[k][v]&active;
        while(js) {
            int j=pop(js);
            u64 left=active;
            if(!--needk[j]) left^=bit(j);
            append<k>(v,j);
            if(needk[v]==1) walk<k>(left);
            else for(u64 ls=js;ls;) {
                int l=pop(ls);
                u64 next=left;
                if(!--needk[l]) next^=bit(l);
                append<k>(v,l);
                walk<k>(next);
                remove<k>(v,l);
                ++needk[l];
            }
            remove<k>(v,j);
            ++needk[j];
        }
    }
    template<int k> void append(int i,int j) {
        if constexpr(k==0) {
            ++mult[i][j]; ++mult[j][i];
            ++mult[9][i]; ++mult[i][9]; ++mult[9][j]; ++mult[j][9];
        }
        s.push_back({std::min(i,j),std::max(i,j),9+k});
    }
    template<int k> void remove(int i,int j) {
        if constexpr(k==0) {
            --mult[i][j]; --mult[j][i];
            --mult[9][i]; --mult[i][9]; --mult[9][j]; --mult[j][9];
        }
        s.pop_back();
    }
    // Pick an invariant minimum among eligible y deletions in the
    // ten-point restriction. Equal scores never break ties.
    bool selected() {
        int zero[10], high[10];
        unsigned weight[10];
        for(int i=0;i<10;++i) {
            int z=-1,h=0;
            for(int j=0;j<10;++j) {
                z += mult[i][j]==0;
                h += mult[i][j]==2 && d10[j]>7;
            }
            zero[i]=z; high[i]=h;
            unsigned c=unsigned(z*30+h*5+d10[i]);
            weight[i]=(c*c*c+113u*c+1u)*2654435761u;
        }
        auto score=[&](int i) {
            unsigned v=0;
            for(int j=0;j<10;++j) v+=mult[i][j]*weight[j];
            return v;
        };
        int missing=0;
        for(int z:zero) missing+=z;
        missing/=2;
        if(simple && missing>1) return false; // x can lose at most one previously single pair
        unsigned target=score(9);
        int eligibleCount=1;
        for(int i=0;i<9;++i) if(d10[i]==7) {
            bool eligible=simple ? (zero[i]==0 && high[i]==2) : zero[i]<=1;
            if(eligible) {
                ++eligibleCount;
                if(score(i)<target) return false;
            }
        }
        if(simple && eligibleCount<(missing?2:4)) return false;
        return true;
    }
    void after_y() {
        ++n10[type];
        if(!selected()) return;
        ++tested[type];
        if(!ten.pass(10,s)) return;
        ++pass10[type];
        for(int i=0;i<10;++i) {
            need[1][i]=9-d10[i];
            avail[1][i]=0;
        }
        for(int i=0;i<10;++i) for(int j=0;j<i;++j) {
            if(mult[i][j]>=2) continue;
            if(simple && mult[i][j]==0) {
                if(--need[1][i]<0 || --need[1][j]<0) { s.resize(24); return; }
                s.push_back({j,i,10});
            } else {
                avail[1][i]|=bit(j); avail[1][j]|=bit(i);
            }
        }
        u64 active=0;
        for(int i=0;i<10;++i) if(need[1][i]) active|=bit(i);
        walk<1>(active);
        s.resize(24);
    }
    void assignment(int i,int j) {
        u64 active=0;
        for(int k=0;k<9;++k) {
            d10[k]=7+(k==i)+(k==j);
            need[0][k]=d10[k]-degree[k];
            if(need[0][k]>2 || need[0][k]<0) return;
            if(need[0][k]) active|=bit(k);
        }
        d10[9]=7;
        walk<0>(active);
    }
    void start(Code p) {
        s=decode(p);
        std::fill(degree,degree+10,0);
        std::memset(mult,0,sizeof(mult));
        for(auto row:s) for(int k=0;k<3;++k) {
            int i=row[k],j=row[(k+1)%3];
            ++degree[i]; ++mult[i][j]; ++mult[j][i];
        }
        type=0;
        for(int i=0;i<9;++i) {
            if(degree[i]>7) return;
            type+=degree[i]==7;
            avail[0][i]=0;
            for(int j=0;j<9;++j) if(i!=j && mult[i][j]<2) avail[0][i]|=bit(j);
        }
        if(type>2) return;
        ++n9[type];
        simple=type==0;
        if(simple) {
            for(int i=0;i<9;++i) if(degree[i]==6)
                for(int j=0;j<i;++j) if(degree[j]==6) assignment(i,j);
        } else {
            for(int i=0;i<9;++i) if(degree[i]==7) assignment(i,i);
        }
    }
};
int main(int argc,char**argv) {
    int stride=(argc>1?std::stoi(argv[1]):1);
    if(stride<1 || stride>500) return 2;
    int threshold[9]={0,0,0,0,0,3,5,8,12};
    vector<Code> parents;
    elapsed();
    for(int n=5;n<=8;++n) {
        Level l(n,threshold[n],true);
        if(n==5) l.seed(); else for(Code p:parents) l.extend(p);
        parents.clear();
        for(int t=threshold[n];t<=T;++t) {
            if(n==8 && t!=12) break;
            parents.insert(parents.end(),l.passed[t].begin(),l.passed[t].end());
        }
    }
    fprintf(stderr,"stride %d parents 8x12 %zu %.3f\n",stride,parents.size(),elapsed());
    Search job;
    for(int begin=0;begin<int(parents.size());begin+=stride*200) {
        Level nine(9,17,false); nine.ties=true;
        for(int i=begin;i<std::min(int(parents.size()),begin+stride*200);i+=stride) nine.extend(parents[i]);
        for(Code p:nine.passed[17]) job.start(p);
        if(begin%(stride*2000)==0) {
            fprintf(stderr,"offset %d seconds %.3f\n",begin,elapsed());
            job.report();
        }
    }
    fprintf(stderr,"finished seconds %.3f\n",elapsed());
    job.report();
}
