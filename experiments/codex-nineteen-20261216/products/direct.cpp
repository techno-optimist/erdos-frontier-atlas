// Joint search for a specified pair at orders 19 and 17.
// The numerical coverage proofs only require the words this can emit.
// A search cutoff or an empty answer has no negative force.
#include "../../../certificates/erdos-743-parity/trees.hpp"
#include <memory>
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <random>
#include <sstream>
#include <stdexcept>
#include <vector>
namespace joint {
constexpr int N=20;
using P=array<int,N>;
constexpr int n=19,all=(1<<19)-1;
inline int bit(int i){return 1<<i;}
inline int ct(int m){return __builtin_popcount(unsigned(m));}
inline int first(int m){return __builtin_ctz(unsigned(m));}
struct G{
    P a{};
    void add(int u,int v){a[u]|=bit(v);a[v]|=bit(u);}
    int d(int v)const{return ct(a[v]);}
    bool adj(int i,int j)const{return a[i]&bit(j);}
    int rem(int i)const{return ~a[i]&all&~bit(i);}
};
G convert(const Graph& g) {
    G r;
    for(int i=0;i<n;++i)r.a[i]=g.a[i];
    return r;
}

// Collapse the leaves to one role and all omitted labels to another.
// A nonleaf gets a unique role. Pendant counts track compulsory leaf
// edges. Only at the end do we assign original names to the leaves.
struct Vtx{int shape,mask,degree,pendant;};
vector<Vtx> compress(const G&g,int lim){
    vector<Vtx> out;
    int zero=0,one=0;
    for(int i=0;i<n;i++){
        int d=g.d(i);
        if(!d)zero|=bit(i);
        else if(d==1&&lim)one|=bit(i);
        else {
            int pend=0;
            for(int m=g.a[i];m;m&=m-1)if(g.d(first(m))==1)++pend;
            out.push_back({i,bit(i),d,pend});
        }
    }
    if(zero)out.push_back({first(zero),zero,0,0});
    if(one)out.push_back({first(one),one,1,1});
    return out;
}
struct State{
    Vtx v,r,b;
};
long long nodes,leaves,budget;


constexpr int MAXC=512;
using BankMask=bitset<MAXC>;
// A bit set over whole destinations and a second one over low masks.
// The count index in the inventory enforces the multiplicity of each
// possible low mask, including zero for unused labels.
struct Family{
    const vector<G>& bank;
    int ref;
    array<array<BankMask,13>,128> inventory{};
    BankMask allc;
    vector<Vtx> roles;
    explicit Family(const vector<G>&host,int start):bank(host),ref(start){
       const auto &base=bank.at(ref);
       if(bank.size()>MAXC)throw runtime_error("bank overflow");
       for(int i=0;i<7;i++)roles.push_back({i,bit(i),base.d(i),0});
       for(int j=0;j<int(bank.size());j++){
          auto &h=bank[j];bool ok=true;
          for(int i=0;i<7;i++)if((h.a[i]&127)!=(base.a[i]&127)||h.d(i)!=base.d(i))ok=false;
          for(int i=7;i<n;i++)if(h.a[i]>=128)ok=false;
          if(!ok)throw runtime_error("destination format");
          allc[j]=true;int count[128]{};
          for(int i=7;i<n;i++){
             int x=h.a[i];inventory[x][++count[x]][j]=true;
          }
       }
       for(int x=0;x<128;x++)if(inventory[x][1].any())roles.push_back({x+7,0,ct(x),0});
       sort(roles.begin()+7,roles.end(),[&](Vtx v,Vtx w){
           auto p=inventory[v.shape-7][1].count(),q=inventory[w.shape-7][1].count();
           if(p!=q)return p>q;
           return v.shape<w.shape;
       });
    }
    bool adj(int u,int v)const{
        if(u>=7&&v>=7)return false;
        if(u>=7)return (u-7)&bit(v);
        if(v>=7)return (v-7)&bit(u);
        return bank[ref].adj(u,v);
    }
};
int shuffle_seed=0;
struct Solver{
    const G &a,&red,&blue;
    const Family &v;
    array<int,128> used{};
    int winner=-1;
    Solver(const G&g,const Family&h,const G&r,const G&b):a(g),red(r),blue(b),v(h){}
    P hmap,rmap,bmap;
    State placed[20];

    struct Edge{int x,y;};
    vector<Edge> free;
    P rg{},bg{},needs{},left{};
    // Assign unforced edges between leaves and internal vertices so
    // every requested red degree holds. Blue degrees follow by subtraction.
    bool flow(int i){
        if(i==int(free.size()))return true;
        auto e=free[i];
        int u=e.x,w=e.y;
        left[u]--;left[w]--;
        if(needs[u]>0&&needs[w]>0){
            rg[u]|=bit(w);rg[w]|=bit(u);
            needs[u]--;needs[w]--;
            if(flow(i+1))return true;
            needs[u]++;needs[w]++;
            rg[u]^=bit(w);rg[w]^=bit(u);
        }
        if(needs[u]<=left[u]&&needs[w]<=left[w]){
            bg[u]|=bit(w);bg[w]|=bit(u);
            if(flow(i+1))return true;
            bg[u]^=bit(w);bg[w]^=bit(u);
        }
        left[u]++;left[w]++;
        return false;
    }
    // Return possible colors as bits. A mandatory core-to-core edge has
    // priority. Two mandatory colors or a mandatory nonedge are impossible.
    int relation(const State&s,const State&t,bool edge) const{
        bool m0=v.adj(s.v.shape,t.v.shape);
        bool m1=s.r.degree>1&&t.r.degree>1&&red.adj(s.r.shape,t.r.shape);
        bool m2=s.b.degree>1&&t.b.degree>1&&blue.adj(s.b.shape,t.b.shape);
        int count=int(m0)+int(m1)+int(m2);
        if(!edge)return count?0:4;
        if(count>1)return 0;
        if(count==1)return m0?4:m1?1:2;
        bool r=(s.r.pendant&&t.r.pendant&&((s.r.degree==1)!=(t.r.degree==1)));
        bool b=(s.b.pendant&&t.b.pendant&&((s.b.degree==1)!=(t.b.degree==1)));
        return r+2*b;
    }
    bool complete(){
        leaves++;
        free.clear();
        rg.fill(0);bg.fill(0);left.fill(0);
        for(int x=0;x<n;x++)for(int y=0;y<x;y++){
            if(a.adj(x,y)||v.adj(hmap[x],hmap[y]))continue;
            int i=rmap[x],j=rmap[y],k=bmap[x],l=bmap[y];
            bool R=red.d(i)>1&&red.d(j)>1&&red.adj(i,j);
            bool B=blue.d(k)>1&&blue.d(l)>1&&blue.adj(k,l);
            bool rp=(red.d(i)==1&&red.d(j)>1)||(red.d(j)==1&&red.d(i)>1);
            bool bp=(blue.d(k)==1&&blue.d(l)>1)||(blue.d(l)==1&&blue.d(k)>1);
            if(R||(!B&&rp&&!bp)){rg[x]|=bit(y);rg[y]|=bit(x);}
            else if(B||(!R&&!rp&&bp)){bg[x]|=bit(y);bg[y]|=bit(x);}
            else if(rp&&bp){free.push_back({x,y});left[x]++;left[y]++;}
            else throw runtime_error("impossible edge");
        }
        for(int x=0;x<n;x++){
            int d=red.d(rmap[x])-ct(rg[x]);
            if(d<0||d>left[x])return false;
            needs[x]=d;
        }
        return flow(0);
    }
    P Rleft[N]{},Bleft[N]{};
    // Equal rooted subtrees can be visited in a fixed order. This
    // reduction is only for discovery. All successes are checked.
    struct Sym {
        struct Pair { int a,b; };
        vector<Pair> order;
        using Name=pair<uint64_t,int>;
        void group(const Name& a,const Name& b){
            if(a.first==b.first && a.second && b.second)order.push_back({a.second,b.second});
        }
        Name build(const G& tree,int x,int parent){
            vector<Name> subs;
            int m=tree.d(x)>1?bit(x):0;
            for(int rest=tree.a[x]&~bit(parent);rest;rest&=rest-1)
               subs.push_back(build(tree,first(rest),x));
            sort(subs.begin(),subs.end());
            uint64_t code=1;
            for(unsigned i=0;i<subs.size();++i){
                if(i)group(subs[i-1],subs[i]);
                auto pair=subs[i];
                code=(code<<(64-__builtin_clzll(pair.first)))|pair.first;
                m|=pair.second;
            }
            return {code<<1,m};
        }
        void init(const G& tree){
            int live=0;
            for(int i=0;i<n;i++)if(tree.a[i])live|=bit(i);
            while(ct(live)>2){
                int cut=0;
                for(int w=live;w;w&=w-1)if(ct(tree.a[first(w)]&live)==1)cut|=bit(first(w));
                live^=cut;
            }
            if(ct(live)==2){
                int x=first(live),y=first(live^bit(x));
                Name a=build(tree,x,y),b=build(tree,y,x);
                group(a,b);
            }else build(tree,first(live),first(live));
        }
        int barred(int missing)const{
            int z=0;
            for(auto p:order)if(!(p.a&~missing))z|=p.b;
            return z;
        }
    } rsym,bsym;
    using Mask=uint64_t;
    struct Case{ int i,j; Mask options; }; // options ==0 for a high vertex
    struct Domain {Case a[360];int n,weight;};
    Domain domains[20][19];
    Vtx roles[64]; Mask lowd[8]{},role[7]{};
    int m=0;
    Vtx redroles[20],blueroles[20];
    unsigned char codeR[20][20]{},codeB[20][20]{};
    int degree[20];
    void codes(Vtx *p,int entries,unsigned char c[20][20],const G& tree){
      for(int i=0;i<entries;++i)for(int j=0;j<entries;++j){
        auto &a=p[i],&b=p[j];
        c[i][j]=(a.degree>=2&&b.degree>=2&&tree.adj(a.shape,b.shape))?1:
                (a.pendant&&b.pendant&&((a.degree==1)!=(b.degree==1)))?2:0;
      }
    }
    static int ones(Mask x){return __builtin_popcountll(x);}
    int rleaf=0,bleaf=0,bnone=0;
    // Assign the host slot with the fewest options. A slot bundles
    // one role in each tree and a compatible destination role. For
    // degree at least eight the last role is fixed by the other two.
    bool search(int k,int unmapped,int uv,int ur,int ub,const BankMask&group,Mask allowed){
        if(++nodes>budget)return false;
        if(!unmapped){
            if(uv||group.none()||!complete())return false;
            for(int q=0;q<int(v.bank.size());q++)if(group[q]){
                winner=q;
                int free=all^127;
                for(int j=0;j<n;j++)if(hmap[j]>=7){
                    bool matched=false;
                    for(int m=free;m;m&=m-1)if(v.bank[q].a[first(m)]+7==hmap[j]){
                       matched=true;hmap[j]=first(m);free^=bit(hmap[j]);break;
                    }
                    if(!matched)throw runtime_error("low map");
                }
                return true;
            }
            throw runtime_error("bad family");
        }
        int x=-1,score=999999;
        for(int m=unmapped;m;m&=m-1){
            int y=first(m),d=domains[k][y].weight*20+18-degree[y];
            if(d<score){score=d;x=y;}
        }
        auto&dom=domains[k][x];int rest=unmapped^bit(x);
        int rb=rsym.barred(ur),bb=bsym.barred(ub);
        for(int z=0;z<dom.n;z++){
            auto entry=dom.a[z];
            Vtx R=redroles[entry.i],B=blueroles[entry.j];
            if((rb&R.mask)||(bb&B.mask))continue;
            int r=first(R.mask&ur),b=first(B.mask&ub);
            int nr=ur^bit(r),nb=ub^bit(b);
            int d=degree[x]-R.degree-B.degree;
            Mask choices=entry.options;
            do {
                int id=choices?__builtin_ctzll(choices):-1;
                Vtx Q=choices?roles[id]:v.roles[14-d];
                choices&=choices-1;
                int h=Q.shape,nv=uv^Q.mask;
                BankMask next=group;
                Mask nn=allowed;
                if(h>=7){
                    next &= v.inventory[h-7][used[h-7]+1];
                    if(next.none())continue;
                    if(next!=group){
                       Mask q=allowed;
                       for(;q;q&=q-1){
                           int label=__builtin_ctzll(q),pos=roles[label].shape-7;
                           if((next&v.inventory[pos][used[pos]+1+(pos==h-7)]).none())
                              nn^=Mask(1)<<label;
                       }
                    }else if((next&v.inventory[h-7][used[h-7]+2]).none())nn&=~(Mask(1)<<id);
                }
                auto&s=placed[x];s={Q,R,B};
                hmap[x]=h;rmap[x]=r;bmap[x]=b;
                int freeR=R.pendant,freeB=B.pendant;
                int capR=R.degree,capB=B.degree,capQ=Q.degree;
                int maybeR=0,maybeB=0,maybeQ=0;
                auto&rc=Rleft[k+1];auto&bc=Bleft[k+1];
                rc=Rleft[k];bc=Bleft[k];
                for(int m=(all^unmapped)&a.rem(x);m;m&=m-1){
                    int y=first(m);
                    auto&t=placed[y];
                    int q=relation(s,t,true);
                    bool rp=R.degree==1||t.r.degree==1,bp=B.degree==1||t.b.degree==1;
                    if(rp&&(!rc[y]||!freeR))q&=~1;
                    if(bp&&(!bc[y]||!freeB))q&=~2;
                    if(!q){freeR=-1;break;}
                    if(q==1&&rp){freeR--;rc[y]--;}
                    if(q==2&&bp){freeB--;bc[y]--;}
                    capR-=q==1;capB-=q==2;capQ-=q==4;
                    maybeR+=bool(q&1);maybeB+=bool(q&2);maybeQ+=bool(q&4);
                }
                if(freeR<0||freeB<0||capR<0||capB<0||capQ<0)continue;
                rc[x]=freeR;bc[x]=freeB;
                int mv=0,mr=0,mb=0,rv=0,rr=0,br=0;
                int seatsR=0,seatsB=0,seatsN=0;int seatsV[19],seatsX[19],seatsY[19];
                bool ok=true;
                Mask bitAt=h<7?role[h]:0;
                for(int m=rest;m;m&=m-1){
                    int y=first(m);
                    auto&src=domains[k][y];auto&dst=domains[k+1][y];
                    int count=0,weight=0,colors=0;
                    int xv=0,xr=0,xb=0;
                    bool edge=!a.adj(x,y);
                    for(int j=0;j<src.n;j++){
                        auto f=src.a[j];auto A=redroles[f.i],C=blueroles[f.j];
                        if(!(A.mask&nr)||!(C.mask&nb))continue;
                        auto pr=codeR[entry.i][f.i],pb=codeB[entry.j][f.j];
                        if(pr==1&&pb==1)continue;
                        int need=pr==1?1:pb==1?2:0;
                        int opt=(pr==2&&freeR)+2*(pb==2&&freeB);
                        int q=need?need:opt;
                        if(need&&!edge)continue;
                        if(!f.options){
                            int l=14-degree[y]+A.degree+C.degree;
                            if(!(nv&bit(l)))continue;
                            if(h<7||((h-7)&bit(l))){
                                if(!edge||need)continue;
                                q=4;
                            }else if(edge&&!q)continue;
                            xv|=bit(l);weight++;
                        }else{
                            Mask choices=f.options&nn;
                            if(!edge||need)choices&=~bitAt;
                            else if(!opt)choices&=bitAt;
                            if(!choices)continue;
                            if(choices&bitAt){
                               if(choices&~bitAt)q|=4;
                               else q=4;
                            }
                            weight+=ones(choices);f.options=choices;
                        }
                        dst.a[count++]=f;xr|=A.mask;xb|=C.mask;colors|=q;
                    }
                    if(!count){ok=false;break;}
                    dst.n=count;dst.weight=weight;
                    rv|=mv&xv;rr|=mr&xr;br|=mb&xb;
                    mv|=xv;mr|=xr;mb|=xb;
                    seatsV[y]=xv;seatsX[y]=xr;seatsY[y]=xb;
                    seatsR+=bool(xr&rleaf);seatsB+=bool(xb&bleaf);seatsN+=bool(xb&bnone);
                    if(edge){
                        capR-=colors==1;capB-=colors==2;capQ-=colors==4;
                        maybeR+=bool(colors&1);maybeB+=bool(colors&2);maybeQ+=bool(colors&4);
                        if(capR<0||capB<0||capQ<0){ok=false;break;}
                    }
                }
                if(maybeR<R.degree||maybeB<B.degree||maybeQ<Q.degree)continue;
                if(!ok||(nv&~mv)||(nr&~mr)||(nb&~mb))continue;
                // A role still required at exactly one host slot must
                // go there. Apply the analogous test to entire leaf sets.
                int needR=ct(nr&rleaf),needB=ct(nb&bleaf),needN=ct(nb&bnone);
                if(seatsR<needR||seatsB<needB||seatsN<needN)continue;
                int mustV=nv&~rv,mustR=nr&~rr&~rleaf,mustB=nb&~br&~bleaf&~bnone;
                if(mustV||mustR||mustB||seatsR==needR||seatsB==needB||seatsN==needN){
                   for(int p=rest;p;p&=p-1){
                     int y=first(p);auto&c=domains[k+1][y];
                     int a=mustV&seatsV[y],r=mustR&seatsX[y],b=mustB&seatsY[y];
                     if((r&(r-1))||(b&(b-1))||(a&(a-1))){ok=false;break;}
                     if(seatsR==needR&&(seatsX[y]&rleaf)){if(r){ok=false;break;}r=rleaf;}
                     if(seatsB==needB&&(seatsY[y]&bleaf)){if(b){ok=false;break;}b=bleaf;}
                     if(seatsN==needN&&(seatsY[y]&bnone)){if(b){ok=false;break;}b=bnone;}
                     if(!(a|r|b)||c.n==1)continue;
                     int count=0,weight=0;
                     for(int i=0;i<c.n;++i){
                        auto f=c.a[i];auto A=redroles[f.i],C=blueroles[f.j];
                        if((r&&!(A.mask&r))||(b&&!(C.mask&b))||(a&&(f.options||bit(14-degree[y]+A.degree+C.degree)!=a)))continue;
                        c.a[count++]=f;weight+=f.options?ones(f.options):1;
                     }
                     if(!count){ok=false;break;}
                     c.n=count;c.weight=weight;
                   }
                   if(!ok)continue;
                }
                if(h>=7)used[h-7]++;
                if(search(k+1,rest,nv,nr,nb,next,nn))return true;
                if(h>=7)used[h-7]--;
                if(nodes>budget)return false;
            }while(choices);
        }
        return false;
    }
    bool solve(){
        rsym.init(red);bsym.init(blue);
        auto rs=compress(red,1),bs=compress(blue,1);
        if(shuffle_seed){
           mt19937 rng(shuffle_seed);
           shuffle(rs.begin(),rs.end(),rng);shuffle(bs.begin(),bs.end(),rng);
        }
        for(auto& x:rs)if(x.degree==1)rleaf=x.mask;
        for(auto& x:bs)if(x.degree==1)bleaf=x.mask;else if(!x.degree)bnone=x.mask;
        copy(rs.begin(),rs.end(),redroles);copy(bs.begin(),bs.end(),blueroles);
        codes(redroles,rs.size(),codeR,red);codes(blueroles,bs.size(),codeB,blue);
        for(int j=7;j<int(v.roles.size());j++){
            if(m>=63)throw runtime_error("too many masks");
            Vtx z=v.roles[j];roles[m]=z;
            lowd[z.degree]|=Mask(1)<<m;
            for(int i=0;i<7;++i)if((z.shape-7)&bit(i))role[i]|=Mask(1)<<m;
            ++m;
        }
        for(int x=0;x<n;x++){
            degree[x]=n-1-a.d(x);
            auto &dom=domains[0][x];dom.n=dom.weight=0;
            for(int i=0;i<int(rs.size());++i)for(int j=0;j<int(bs.size());++j){
                int d=degree[x]-rs[i].degree-bs[j].degree;
                if(d<0||d>14)continue;
                Mask choices=d<8?lowd[d]:0;
                if(d<8&&!choices)continue;
                dom.a[dom.n++]={i,j,choices};
                dom.weight+=choices?ones(choices):1;
            }
            sort(dom.a,dom.a+dom.n,[&](Case a,Case b){
                  int i=rs[a.i].degree+bs[a.j].degree,j=rs[b.i].degree+bs[b.j].degree;
                  bool p=degree[x]-i>=8,q=degree[x]-j>=8;
                  if(p!=q)return p;
                  if(p)return i<j;
                  return __builtin_ctzll(a.options)<__builtin_ctzll(b.options);
            });
        }
        return search(0,all,127,all,all,v.allc,(Mask(1)<<m)-1);
    }
    void fixLeaves(P &map, const G &tree, const P &placed){
        for(int x=0;x<n;x++)if(tree.d(map[x])>1){
            int f=tree.a[map[x]];
            for(int e=placed[x];e;e&=e-1){
                int y=first(e);if(tree.d(map[y])!=1)continue;
                while(f&&tree.d(first(f))!=1)f&=f-1;
                if(!f)throw runtime_error("no leaf");
                map[y]=first(f);f&=f-1;
            }
        }
    }
    void check(){
        fixLeaves(rmap,red,rg);fixLeaves(bmap,blue,bg);
        for(P p:{hmap,rmap,bmap}){int m=0;for(int i=0;i<n;i++)m|=bit(p[i]);if(m!=all)throw runtime_error("bad permutation");}
        for(int x=0;x<n;x++)for(int y=0;y<x;y++){
            int count=int(a.adj(x,y))+int(v.bank[winner].adj(hmap[x],hmap[y]))
                      +int(red.adj(rmap[x],rmap[y]))+int(blue.adj(bmap[x],bmap[y]));
            if(count!=1)throw runtime_error("bad partition");
        }
    }
};
}

// A successful joint placement gives two seeds, one per order of removal.
string seed_word(const joint::P& slot, const Graph& t){
    Graph placed;
    for(int i=0;i<19;++i)for(int j=0;j<i;++j)
        if(t.a[slot[i]]&bit(slot[j]))placed.add(i,j);
    need(shape(placed,t.n)==shape(t,t.n),"seed changed shape");
    string alphabet="0123456789ABCDEFGHI",word(19,'-');
    int root=first(placed.live());
    word[root]=alphabet[root];
    Mask seen=bit(root),todo=seen;
    while(todo){
        int x=take(todo);
        for(Mask m=placed.a[x]&~seen;m;){
            int y=take(m);
            seen|=bit(y);todo|=bit(y);
            word[y]=alphabet[x];
        }
    }
    return word;
}

vector<joint::G> load_bank(string file){
    ifstream in(file);
    vector<joint::G> rows;
    string line;
    while(getline(in,line)){
        Graph g;
        istringstream s(line);
        for(long long v;(s>>ws) && !s.eof();){
            need(bool(s>>v),"invalid adjacency mask");
            need(g.n<19 && v>=0 && v<bit(19),"mask out of range");
            g.a[g.n++]=v;
        }
        need(s.eof() && g.n>=15 && g.edges()==56 && g.live()==below(g.n),"bad destination");
        for(int i=0;i<7;++i)
            need(g.degree(i)==14-i && (g.a[i]&127)==(127^bit(i)),"wrong clique");
        for(int i=7;i<g.n;++i)need(g.a[i]<128,"wrong low mask");
        rows.push_back(joint::convert(g));
    }
    need(in.eof() && !in.bad() && !rows.empty(),"bad bank");
    return rows;
}

int main(int argc, char **argv) try {
    need(argc==3 || argc==4,"usage: direct BANK NODE_LIMIT [SHUFFLE_SEED] < PAIRS");
    size_t end=0;
    joint::budget=stoll(argv[2],&end);
    need(!argv[2][end] && joint::budget>0,"bad limit");
    if(argc==4){
        joint::shuffle_seed=stoi(argv[3],&end);
        need(!argv[3][end],"bad random seed");
    }
    auto bank=load_bank(argv[1]);
    joint::Family family(bank,0);
    Catalogue trees(19);
    joint::G excluded;
    for(int i=0;i<19;++i)for(int j=0;j<i;++j)if(i+j>=19)excluded.add(i,j);
    int count=0,wins=0;
    string line;
    while(getline(cin,line)){
        ++count;
        int i,j;
        istringstream s(line);
        string extra;
        need(bool(s>>i>>j) && !(s>>extra),"expected two integers");
        const auto& r=trees.tree[19].at(i);
        const auto& b=trees.tree[17].at(j);
        auto red=joint::convert(r),blue=joint::convert(b);
        auto solver=make_unique<joint::Solver>(excluded,family,red,blue);
        joint::nodes=joint::leaves=0;
        if(solver->solve()){
            solver->check();
            cout<<seed_word(solver->rmap,r)<<'\n'<<seed_word(solver->bmap,b)<<'\n';
            ++wins;
            cerr<<i<<" "<<j<<" reached destination "<<solver->winner;
        }else cerr<<i<<" "<<j<<" undecided";
        cerr<<" after "<<joint::nodes<<" nodes\n";
    }
    need(cin.eof() && count && !cin.bad() && cout.flush(),"I/O failure");
    cerr<<wins<<" / "<<count<<" pairs found\n";
    return 0;
} catch(const exception& e) {
    cerr<<"ERROR "<<e.what()<<'\n';
    return 1;
}
