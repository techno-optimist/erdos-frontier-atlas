// Place an arbitrary odd packing after permuting five of its low rows
// and one spare. See fifth.md for the proof and independent checks.
#define PARITY_LIBRARY
#include "replay.cpp"
#include <algorithm>
#include <array>
#include <ctime>
#include <numeric>

using V=vector<int>;
using U=uint64_t;
constexpr int k=5;
bool emit=false;
using Rows=array<Mask,k+1>;
using Key=array<Mask,k>;
using Pair=pair<int,int>;
double elapsed(){return double(clock())/CLOCKS_PER_SEC;}

Rows initial() {
    Rows a{};
    for(int j=0;j<=k;j++) a[j]=below(j);
    return a;
}
Key columns(const Rows& rows) {
    Mask u=0;
    for(auto m:rows)u|=m;
    need(pop(u)<=k,"too many columns");
    Key result{};
    for(int j=0;u;++j) {
        int v=take(u);
        for(int r=1;r<=k;r++)if(rows[r]&bit(v))result[j]|=bit(r-1);
    }
    sort(result.begin(),result.end());
    return result;
}
struct Menus {
    map<Rows,int> ids;
    vector<Rows> signature;
    map<Key,vector<V>> by;
    void add(const Rows& a) {
        Rows rest=initial();
        for(int i=0;i<=k;i++)rest[i]^=a[i];
        sort(rest.begin(),rest.end());
        V current;
        do {
            Rows sum{};
            bool ok=true;
            for(int i=0;i<=k;i++) {
                if(rest[i]&a[i]){ok=false;break;}
                sum[i]=rest[i]|a[i];
            }
            if(!ok)continue;
            sort(sum.begin(),sum.end());
            auto [it,added]=ids.emplace(sum,int(ids.size()));
            if(added)signature.push_back(sum);
            current.push_back(it->second);
        } while(next_permutation(rest.begin(),rest.end()));
        sort(current.begin(),current.end());
        current.erase(unique(current.begin(),current.end()),current.end());
        need(!current.empty(),"empty menu");
        by[columns(a)].push_back(std::move(current));
    }
    void build(int depth,Rows& a) {
        if(depth>k){add(a);return;}
        for(Mask m=1;m<bit(depth);m++) {
            a[depth]=m;
            build(depth+1,a);
        }
    }
    Menus() { Rows a{};build(1,a); }
};
struct Filter {
    const Graph& t;
    const Menus& menus;
    Rows rows{};
    set<Key> found;
    void scan(int depth,Mask used,Mask neighborhood) {
        if(depth>k){found.insert(columns(rows));return;}
        for(Mask available=below(17)&~(used|neighborhood);available;){
            int v=take(available);
            if(t.degree(v)>depth||pop(t.a[v]|neighborhood)>k)continue;
            rows[depth]=t.a[v];
            scan(depth+1,used|bit(v),neighborhood|t.a[v]);
        }
    }
    vector<V> run(){
        scan(1,0,0);vector<V> answers;
        for(const auto& key:found) {
            auto it=menus.by.find(key);
            if(it==menus.by.end())continue;
            for(const V& menu:it->second)answers.push_back(menu);
        }
        auto cmp=[](const V& a,const V& b){
            return a.size()!=b.size()?a.size()<b.size():a<b;
        };
        sort(answers.begin(),answers.end(),cmp);
        answers.erase(unique(answers.begin(),answers.end()),answers.end());
        need(!answers.empty(),"no pattern");
        return answers;
    }
};
Graph upper(int change) {
    Graph g;
    for(int i=0;i<19;i++)for(int j=i+1;j<19;j++)if(i+j>=18)g.add(i,j);
    if(change) {
        g.erase(1,18);
        g.add(1,change);
    }
    need(g.n==19&&g.edges()==90,"upper");
    return g;
}
Graph odd(const Rows& rows,Arr& order) {
    Graph g;
    for(int i=0;i<17-k;i++)for(int j=i+1;j<17-k;j++)if(i+j<17)g.add(i,j);
    for(int r=0;r<=k;r++)for(Mask m=rows[r];m;)g.add(17-r,take(m));
    need(g.edges()==72,"odd");
    return g.sorted(order);
}
Graph subtract(const Graph& a,const Graph& b,const Arr& image) {
    Graph h=a;Mask used=0;
    for(int i=0;i<b.n;++i){
        int x=image[i];
        need(x>=0&&x<a.n&&!(used&bit(x)),"image");
        used|=bit(x);
        for(Mask m=b.a[i]&below(i);m;){
            int y=image[take(m)];
            need(h.a[x]&bit(y),"nonedge");
            h.erase(x,y);
        }
    }
    return h;
}
struct Table {
    const Catalogue& db;
    const Menus& menus;
    vector<Graph> hosts{upper(0),upper(16),upper(15)};
    vector<vector<U>> cache;
    V selected;
    int tested=0;
    Table(const Catalogue& db,const Menus& menus):db(db),menus(menus),
        cache(menus.signature.size()),selected(db.tree[19].size()){}
    bool has(int id,int t)const{return cache[id][t/64]&(U(1)<<(t%64));}
    void load(int id) {
        Arr order;
        const Graph lower=odd(menus.signature[id],order);
        cache[id].resize((selected.size()+63)/64);
        for(int index=0;index<3;index++){
            const auto& h=hosts[index];
            auto accept=[&](int t,const Arr& image){
                if(!selected[t]||has(id,t))return;
                auto g=subtract(h,lower,image);
                need(db.id[19].at(shape(g,19))==t,"tree mismatch");
                cache[id][t/64]|=U(1)<<(t%64);
                if(emit){
                    Arr pos;pos.fill(-1);
                    for(int v=0;v<lower.n;v++)pos[order[v]]=image[v];
                    cout<<"W "<<t<<" "<<index;
                    for(auto m:menus.signature[id])cout<<" "<<m;
                    for(int v=0;v<18;v++)cout<<" "<<pos[v];
                    cout<<"\n";
                }
            };
            Embeddings(h,lower,19,db,accept).run();
        }
        ++tested;
        if(tested%50==0)cerr<<"signatures "<<tested<<" t "<<elapsed()<<endl;
    }
    V pass(int t,V rows){
        auto cases=Filter{db.tree[17].at(t),menus}.run();
        V missing;
        for(const auto& menu:cases){
            missing=rows;
            for(int stage:{0,1})for(int id:menu){
                if(missing.empty())break;
                bool pending=cache[id].empty();
                if(pending!=bool(stage))continue;
                if(pending)load(id);
                missing.erase(remove_if(missing.begin(),missing.end(),
                    [&](int x){return has(id,x);}),missing.end());
                if(missing.empty())break;
            }
            if(missing.size()==rows.size())return {};
            if(!missing.empty()) {
                V remaining;
                set_difference(rows.begin(),rows.end(),missing.begin(),missing.end(),back_inserter(remaining));
                rows.swap(remaining);
            }
        }
        return rows;
    }
};
int main(int argc,char**argv)try{
    bool search=argc==2&&string(argv[1])=="--search";
    emit=argc==2&&string(argv[1])=="--emit";
    need(search||emit||argc==1,"optional --search or --emit");
    Catalogue db(19);Menus menus;Table reach(db,menus);
    cerr<<"signatures "<<menus.signature.size()<<" t "<<elapsed()<<endl;
    map<int,V> grouped;
    int x,y;set<Pair> requested;
    while(cin>>x){
        need(bool(cin>>y),"missing pair");
        need(requested.emplace(x,y).second,"duplicate request");
        grouped[y].push_back(x);
        reach.selected.at(x)=1;
        if(emit) {
            cout<<"Q "<<x<<" "<<y;
            for(int t=0;t<19;t++)cout<<" "<<db.tree[19].at(x).a[t];
            for(int t=0;t<17;t++)cout<<" "<<db.tree[17].at(y).a[t];
            cout<<"\n";
        }
    }
    need(cin.eof()&&!requested.empty(),"request list");
    V order;
    for(auto& [j,rows]:grouped){sort(rows.begin(),rows.end());order.push_back(j);}
    stable_sort(order.begin(),order.end(),[&](int a,int b){return grouped[a].size()>grouped[b].size();});
    int matched=0,seen=0;
    for(int j:order) {
        auto rows=reach.pass(j,grouped[j]);
        matched+=rows.size();
        if(search)for(int i:rows)cout<<i<<" "<<j<<"\n";
        cout.flush();++seen;
        if(search&&(seen<=20||seen%200==0))cerr<<seen<<" column "<<j<<" hits "<<rows.size()<<"/"<<grouped[j].size()<<" total "<<matched<<" signatures "<<reach.tested<<" t "<<elapsed()<<endl;
    }
    if(!search)need(matched==int(requested.size()),"uncovered pair");
    cerr<<(search?"matched ":"PASS ")<<matched<<" pairs, "<<reach.tested<<" signatures t "<<elapsed()<<endl;
}catch(const exception& e){cerr<<e.what()<<endl;return 1;}
