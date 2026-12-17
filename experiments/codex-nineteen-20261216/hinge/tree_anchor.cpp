// Split the upper trees into four anchors, a seven-vertex cover and eight low slots.
// Search aid only. Every retained map is tested against the original labels.
// Input consists of zero-based pairs of IDs in the parity catalogue.
#include "trees.hpp"
#include <cstdlib>
#include <ctime>
#include <memory>
#include <unordered_set>
#include <set>
#include <chrono>
#include <thread>
#include <random>
#include <numeric>
namespace anchor {
using namespace std;
using Point=array<int,4>;
using Key=array<int,19>;
using Bits=unsigned;
constexpr Bits all=(1u<<19)-1;
double duty;
auto birth=chrono::steady_clock::now();
void pace(){
    if(duty>=1)return;
    double pause=double(clock())/CLOCKS_PER_SEC/duty-chrono::duration<double>(chrono::steady_clock::now()-birth).count();
    if(pause>0.001)this_thread::sleep_for(chrono::duration<double>(pause));
}
struct Shape{
    int n;
    array<Bits,19> children{};
    vector<int> sequence;
    Shape(const Graph&h,int order):n(order){
        int root=0;
        for(int i=1;i<n;++i)if(h.degree(i)>h.degree(root))root=i;
        sequence.push_back(root);
        Bits known=bit(root);
        for(int t=0;t<int(sequence.size());t++){
            int x=sequence[t];
            children[x]=h.a[x]&~known;
            known|=children[x];
            for(Bits f=children[x];f;)sequence.push_back(take(f));
        }
        need(int(sequence.size())==n,"non-tree");
    }
    string key(Bits C,Point z={-1,-1,-1,-1})const{
        char colors[19];for(int i=0;i<19;i++)colors[i]=C>>i&1?2:1;
        for(int i=0;i<4;i++)if(z[i]>=0)colors[z[i]]=i+3;
        string values[19];
        for(int t=n-1;t>=0;t--){
            int i=sequence[t];string &cur=values[i];cur+=colors[i];
            int ord[19],d=0;
            for(Bits f=children[i];f;)ord[d++]=take(f);
            sort(ord,ord+d,[&](int x,int y){return values[x]<values[y];});
            for(int j=0;j<d;j++)cur+=values[ord[j]];
            cur+='.';
        }
        sort(colors+n,colors+19);
        auto&h=values[sequence.front()];h.append(colors+n,19-n);return h;
    }
};
struct Rec{
    Bits C,L;Point x;
    int la,lb,mc;
    Bits xx;
    array<unsigned char,19> ax{};
    array<Bits,19> ban{};
    Rec(const Graph&g,Bits c,Bits l,Point a,int m,Bits e):C(c),L(l),x(a),mc(m),xx(e){
        la=pop(g.a[x[0]]&L);lb=pop(g.a[x[1]]&L);
        for(int i=0;i<19;i++){
            for(int j=0;j<4;j++)if(g.a[i]&bit(x[j]))ax[i]|=bit(j);
            for(int j=0;j<i;j++)if(!((g.a[i]^g.a[j])&~(bit(i)|bit(j))))ban[i]|=bit(j);
        }
        // A core swap can be accompanied by a permutation of indistinguishable low vertices.
        for(Bits set=C;set;){
            int i=take(set);
            for(Bits t=set;t;){
                int j=take(t);
                if(ax[i]!=ax[j]||((g.a[i]^g.a[j])&C&~(bit(i)|bit(j))))continue;
                Bits a[8],b[8];int n=0;
                for(Bits l=L;l;){
                    int k=take(l);Bits q=g.a[k];
                    a[n]=b[n]=q;
                    if(((q>>i)^(q>>j))&1)b[n]^=bit(i)|bit(j);
                    n++;
                }
                sort(a,a+8);sort(b,b+8);
                if(equal(a,a+8,b))ban[j]|=bit(i);
            }
        }
    }
};
struct Tables{
    Graph g;
    vector<Rec> by[64];
    size_t count=0;
    // Colour the vertices of each rooted subtree by membership in the centre set.
    // Then try the four ordered anchor colours and keep one representative.
    Tables(const Graph&h,int order,int mmax):g(h){
        Shape spider(g,order);
        unordered_set<string> seen,ordered;
        for(Bits C=127;C<=all;){
            Bits t=C&-C,y=C+t;
            Bits mask=C;C=y+(((y^C)/t)>>2);
            int m=0;
            for(Bits f=mask;f;){int j=take(f);m+=pop(g.a[j]&f);}
            if(m>mmax||!seen.insert(spider.key(mask)).second)continue;
            Bits D=all^mask;
            for(Bits vs=D;vs;){
                int i=take(vs);
                for(Bits us=D^bit(i);us;){
                    int j=take(us);
                    Bits rest=D^bit(i)^bit(j);
                    int e=0;Bits active=0;
                    for(Bits r=rest;r;){
                        int u=take(r);Bits z=g.a[u]&r;
                        if(z){e+=pop(z);active|=bit(u)|z;}
                        if(e>1)break;
                    }
                    if(e>1)continue;
                    for(Bits r=e?active:rest;r;){
                        int a=take(r);
                        for(Bits s=(e?active:rest)^bit(a);s;){
                            int b=take(s);
                            Point x={i,j,a,b};
                            Bits X=bit(i)|bit(j)|bit(a)|bit(b),L=D^X;
                            if(order==17&&!(L&~below(17)))continue;
                            Bits edges=0;
                            for(int u=0,idx=0;u<4;u++)for(int v=u+1;v<4;v++,idx++)if(g.a[x[u]]&bit(x[v]))edges|=bit(idx);
                            if(pop(edges)>3||pop(edges)<2+e)continue;
                            if(!ordered.insert(spider.key(mask,x)).second)continue;
                            by[edges].emplace_back(g,mask,L,x,m,edges);count++;
                        }
                    }
                }
            }
        }
    }
};
}
namespace anchor {
struct Choice{int cost; long long serial;Arr hm,rm,bm;Graph g;};
struct Search{
    const Tables&R,&B;const Graph&r,&b;
    const Rec*u,*v;
    int mmax=2,wanted,top,seed,liveLimit=10;
    bool prune=false,protectTriples=false;
    int clique=0;
    Bits permit[9][19]{};
    long long cap,steps=0,total=0,matches=0,seen=0;
    long long pairLimit=0,pairStart=0;
    bool end=false;
    // In a sampled pass, limit work on any one pair of anchor colourings.
    bool finished()const{return end||(seed&&(steps-pairStart>=3300||seen-pairLimit>=27));}
    Point X;
    Arr rm{},bm{};
    array<Bits,19> low{};
    Bits centres;
    map<pair<int,long long>,Choice> best;
    set<Key> unique;
    Search(const Tables&a,const Tables&d):R(a),B(d),r(a.g),b(d.g){}
    Bits freeX[4];
    int rc[7],bc[7],slots[7];
    int fixed[19];
    bool check(){
        if(finished())return false;
        if(++steps>cap){end=true;return false;}
        if(!(steps&16383))pace();
        return true;
    }
    void emit(){
        ++total;
        Key key{};
        Graph g;
        Arr h{};
        Bits D=all^centres;
        int n=7;
        for(int i=0;i<7;i++){
            h[slots[i]]=i;
            for(int j=0;j<i;j++)if(!((r.a[rc[i]]&bit(rc[j]))||(b.a[bc[i]]&bit(bc[j])))){
                key[i]|=bit(j);g.add(i,j);
            }
        }
        for(Bits f=D;f;){int x=take(f);key[n++]=low[x];}
        sort(key.begin()+7,key.end(),[](int x,int y){return pop(x)==pop(y)?x>y:pop(x)>pop(y);});
        if(!key[14]||(liveLimit<12&&key[7+liveLimit])||!unique.insert(key).second)return;
        ++seen;
        // Reward concentrated degrees and penalize holes among the early
        // centres. This heuristic orders candidates and has no proof role.
        int cost=0;
        for(int i=7;i<19;i++){
            for(Bits f=D;f;){
                int x=take(f);
                if(low[x]!=key[i])continue;
                h[x]=i;D^=bit(x);break;
            }
            int d=pop(key[i]);cost+=5*int(d>0)-d*(d-1);
            for(int k=1;k<7;k++)for(int l=k+1;l<7;l++)if((key[i]>>l&1)&&!(key[i]>>k&1))cost+=k;
        }
        if(seen>=wanted)end=true;
        if(int(best.size())>=top&&best.rbegin()->first.first<=cost)return;
        for(int i=7;i<19;i++)for(Bits s=key[i];s;){int j=take(s);g.add(i,j);}
        for(Arr map:{rm,bm,h}){
            Bits used=0;for(int i=0;i<19;i++)used|=bit(map[i]);
            need(used==all,"mapping");
        }
        need(g.edges()==56,"edge count");
        for(int i=0;i<19;i++)for(int j=0;j<i;j++){
            int x=bool(g.a[h[i]]&bit(h[j]))+bool(r.a[rm[i]]&bit(rm[j]))+bool(b.a[bm[i]]&bit(bm[j]));
            need(x==int(i+j<19),"upper partition");
        }
        best[{cost,total}]={cost,total,h,rm,bm,g};
        if(int(best.size())>top)best.erase(prev(best.end()));
    }
    Bits cr[19]{},cb[19]{};
    void fillLow(int k,Bits rs,Bits bs,int live){
        if(!check())return;
        if(k==9){emit();return;}
        // Label 19-k has k neighbours. Among the anchors only X[0], X[1]
        // can be present, and those edges must be divided between the trees.
        int mask=(k>X[0])+2*(k>X[1]);
        Bits available=fixed[k];
        int label=19-k;
        for(Bits ra=rs;ra;){
            int i=take(ra);
            if((u->ban[i]&rs)||(u->ax[i]&~mask)||(cr[i]&~available))continue;
            for(Bits ba=bs;ba;){
                int j=take(ba);
                if((v->ban[j]&bs)||v->ax[j]!=(mask^u->ax[i])||(cb[j]&~available)||(cb[j]&cr[i]))continue;
                Bits left=available^cr[i]^cb[j];
                if(live+int(bool(left))>liveLimit)continue;
                rm[label]=i;bm[label]=j;low[label]=left;
                fillLow(k+1,rs^bit(i),bs^bit(j),live+bool(left));
                if(finished())return;
            }
        }
    }
    void fillC(int depth,Bits rs,Bits bs,Bits unused){
        if(!check())return;
        if(depth==7){
            for(int i=0;i<4;i++)low[X[i]]=freeX[i];
            for(int j=1;j<=8;j++){
                fixed[j]=0;for(int q=0;q<7;q++)if(slots[q]<j)fixed[j]|=bit(q);
            }
            for(Bits f=u->L;f;){
                int x=take(f);cr[x]=0;
                for(int q=0;q<7;q++)if(r.a[x]&bit(rc[q]))cr[x]|=bit(q);
            }
            for(Bits f=v->L;f;){
                int x=take(f);cb[x]=0;
                for(int q=0;q<7;q++)if(b.a[x]&bit(bc[q]))cb[x]|=bit(q);
            }
            int live=0;for(auto x:X)live+=bool(low[x]);
            fillLow(1,u->L,v->L,live);
            return;
        }
        bool reverse=seed<0;
        int k=reverse?6-depth:depth;
        for(Bits ra=rs;ra;){
            int i=take(ra);if(u->ban[i]&rs)continue;
            Bits s=r.a[i]&u->C&~rs;int rd=r.degree(i)-pop(reverse?r.a[i]&rs:s);
            if(rd>4+k)continue;
            Bits conflicts=0;
            for(int h=0;h<depth;h++){int j=reverse?6-h:h;if(s&bit(rc[j]))conflicts|=bit(bc[j]);}
            for(Bits ba=bs;ba;){
                int j=take(ba);
                if(v->ban[j]&bs||u->ax[i]&v->ax[j]||b.a[j]&conflicts)continue;
                // When all remaining requests from order nine down are
                // arbitrary, each of the four surviving center intervals
                // must start with a triangle in our online strategy.
                if(protectTriples||clique){
                    bool covered=true;
                    for(int h=0;h<depth;h++){
                        int prev=reverse?6-h:h;
                        if(((protectTriples && max(prev,k)<6 && abs(prev-k)<=2) || abs(prev-k)<clique) &&
                           ((r.a[i]&bit(rc[prev]))||(b.a[j]&bit(bc[prev])))){
                            covered=false;
                            break;
                        }
                    }
                    if(!covered)continue;
                }
                // Omit edges to earlier centres when computing each degree.
                int where=4+k-rd-b.degree(j)+pop(b.a[j]&(reverse?bs:v->C&~bs));
                if(where<0||where>9)continue;
                if(where==9&&!(unused&bit(9)))where=10;
                if(!(unused&bit(where)))continue;
                if((reverse||prune) && pop(r.a[i]&u->L)+pop(b.a[j]&v->L)>max(0,8-where))continue;
                int allowed=0;
                for(int a=0;a<4;a++)if(X[a]+where<19)allowed|=bit(a);
                if((u->ax[i]|v->ax[j])&~allowed)continue;
                Bits z=allowed^u->ax[i]^v->ax[j];
                for(int a=0;a<4;a++){
                    freeX[a]&=~bit(k);
                    if(z&bit(a))freeX[a]|=bit(k);
                }
                if(prune){
                    // Each low slot must retain a possible pair of occupants
                    // after this center is placed. Check edges to this center.
                    bool ok=true;
                    for(int s=1;s<=8&&ok;s++){
                        Bits ns=where<s ? ~Bits(0) : 0;
                        ok=false;
                        for(Bits rr=u->L;rr;){
                            int h=take(rr);
                            Bits blue=permit[s][h];
                            if(r.a[i]&bit(h))blue=ns & blue & ~b.a[j];
                            else blue&=ns|~b.a[j];
                            if(blue){ok=true;break;}
                        }
                    }
                    if(!ok)continue;
                }
                slots[k]=where;rc[k]=i;bc[k]=j;
                rm[where]=i;bm[where]=j;
                fillC(depth+1,rs^bit(i),bs^bit(j),unused^bit(where));
                if(finished())return;
            }
        }
    }
    void pair(const Rec&a,const Rec&d,int shape){
        if(a.mc+d.mc>mmax)return;
        int i=8-a.la-d.la,j=8-a.lb-d.lb;
        if(i<0||j<=i||j>=(shape==63?8:9))return;
        X=shape==63?Point{i,j,8,9}:Point{i,j,9,10};
        centres=below(11);
        for(int z=0;z<4;z++){
            int x=X[z],left=18-min(x,9)-r.degree(a.x[z])-b.degree(d.x[z]);
            if(left<0||left>7||(shape==63&&z==3&&left==7))return;
            centres^=bit(x);
            rm[x]=a.x[z];bm[x]=d.x[z];freeX[z]=0;
        }
        if(prune){
            // Every low slot needs two vertices with disjoint anchor masks
            // and a combined degree at most the number of its neighbors.
            Bits redAll=0,blueAll=0;
            for(int k=1;k<=8;k++){
                int mask=(k>i)+2*(k>j);
                Bits any=0;
                for(Bits ra=a.L;ra;){
                    int x=take(ra);
                    Bits possible=0;
                    for(Bits ba=d.L;ba;){
                        int y=take(ba);
                        if((a.ax[x]^d.ax[y])!=mask||(a.ax[x]&d.ax[y])||r.degree(x)+b.degree(y)>k)continue;
                        possible|=bit(y);
                    }
                    permit[k][x]=possible;
                    if(possible){redAll|=bit(x);blueAll|=possible;any|=possible;}
                }
                if(!any||pop(redAll)<k||pop(blueAll)<k)return;
            }
        }
        ++matches;
        pairLimit=seen;pairStart=steps;u=&a;v=&d;
        fillC(0,a.C,d.C,centres);
    }
    void run(){
        if(!seed){
            for(int shape:{63,31})for(int e=0;e<=shape;e++){
                for(auto&aa:R.by[e])for(auto&bb:B.by[shape^e]){
                    pair(aa,bb,shape);
                    if(end)return;
                }
            }
            return;
        }
        // Traverse compatible anchor patterns by a coprime stride, without
        // materialising the product of the two arrays of colourings.
        vector<std::pair<long long,int>> where;
        long long size=0;
        for(int shape:{63,31})for(int e=0;e<=shape;e++){
            long long weight=R.by[e].size()*B.by[shape^e].size();
            if(weight)where.push_back({size+=weight,shape*64+e});
        }
        if(!size)return;
        mt19937_64 rng(seed);
        long long pos=rng()%size,step=rng()%size;
        while(gcd(step,size)!=1)step=rng()%size;
        for(long long round=0;round<size&&!end;round++,pos=(pos+step)%size){
            if(!(round&32767))pace();
            auto i=upper_bound(where.begin(),where.end(),make_pair(pos,10000));
            long long x=pos-(i==where.begin()?0:prev(i)->first);
            int shape=i->second/64,e=i->second%64;
            auto&pool=B.by[shape^e];
            pair(R.by[e][x/pool.size()],pool[x%pool.size()],shape);
        }
    }
};
}
#ifndef ANCHOR_LIBRARY
int main(int argc,char**argv)try{
    using namespace anchor;
    need(argc==7,"usage: tree_anchor NODECAP TARGET TOP MAXGAPS SEED DUTY");
    long long cap=atoll(argv[1]);
    int wanted=atoi(argv[2]),top=atoi(argv[3]),mmax=atoi(argv[4]),seed=atoi(argv[5]);duty=atof(argv[6]);
    need(cap>0&&wanted>0&&top>0&&mmax>=0&&mmax<=6&&duty>0&&duty<=1,"bad search limits");
    Catalogue db(19);
    int i,j,prev=-1;
    unique_ptr<Tables> red;
    while(cin>>i>>j){
        pace();
        if(i!=prev)red=make_unique<Tables>(db.tree[19].at(i),19,mmax);
        prev=i;
        auto blue=make_unique<Tables>(db.tree[17].at(j),17,mmax);
        Search p(*red,*blue);
        p.top=top;p.mmax=mmax;p.cap=cap;p.wanted=wanted;p.seed=seed;
        p.run();
        for(auto&kv:p.best){
            auto&v=kv.second;
            cout<<i<<" "<<j<<" "<<v.cost<<" :";
            for(int k=0;k<v.g.n;k++)cout<<" "<<v.g.a[k];
            cout<<" :";
            for(auto&a:{v.hm,v.rm,v.bm})for(int k=0;k<19;k++)cout<<" "<<a[k];
            cout<<"\n";
        }
        cout.flush();pace();
        cerr<<i<<" "<<j<<" records "<<red->count<<" "<<blue->count<<" matched "<<p.matches<<" steps "<<p.steps<<" all "<<p.total<<" distinct "<<p.seen<<" kept "<<p.best.size()<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
}catch(const std::exception&e){cerr<<e.what()<<"\n";return 1;}
#endif
