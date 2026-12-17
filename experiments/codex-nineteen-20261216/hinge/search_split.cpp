// Search aid only. Replay any discoveries with double15.py.
#define ANCHOR_LIBRARY
#include "split_anchor.hpp"
using namespace anchor;

extern "C" void init_double(const char *);
extern "C" int judge(const unsigned *,int,int);

int main(int argc,char**argv)try{
    duty=1;
    Catalogue db(19);
    vector<pair<int,int>> pairs;
    vector<int> freq(48629);
    int i,j,k;
    map<pair<int,int>,int> needBits;
    while(cin>>i>>j>>k){
        need(k>0 && k<=126 && !(k&1),"bad split flag");
        needBits[{i,j}]=k;
        freq.at(j)++;
        pairs.emplace_back(i,j);
    }
    need(cin.eof(),"invalid pair");
    sort(pairs.begin(),pairs.end());
    map<int,unique_ptr<Tables>> pool;
    long long retained=0;
    int total=0,wins=0,prev=-1;
    unique_ptr<Tables> red;
    need(argc==4,"expected keys11.txt move mode");
    init_double(argv[1]);
    moved=atoi(argv[2]);
    need(moved==0||moved==2||moved==3,"bad move");
    if(!moved)moved=-1;
    bool wide=string(argv[3])=="W";
    need(wide||string(argv[3])=="S","bad mode");
    int m=wide?5:2;
    for(auto [r,b]:pairs){
        if(r!=prev)red=make_unique<Tables>(db.tree[19].at(r),19,m);
        prev=r;
        unique_ptr<Tables> blue;
        if(!pool.count(b)){
            blue=make_unique<Tables>(db.tree[17].at(b),17,m);
            if(freq[b]>=max(4,int(pairs.size()/1200))&&retained+blue->count<=480000){
                retained+=blue->count;
                pool[b]=std::move(blue);
            }
        }
        bool ok=false;
        for(int turn=0;turn<(wide?122:19)&&!ok;turn++){
            Search p(*red,blue?*blue:*pool.at(b));
            p.prune=true;p.clique=wide?0:5;p.demand=0;
            p.mmax=m;p.wanted=p.top=wide?435:115;p.liveLimit=12;
            p.seed=(wide?(turn%2?-189977:145579):(turn%2?-17551:9059))*(turn+1);
            p.cap=min(turn+1,6)*420000;
            p.run();
            for(auto&kv:p.best){
                auto&v=kv.second;
                unsigned rows[19]={};
                copy_n(v.g.a.begin(),v.g.n,rows);
                if(!judge(rows,needBits.at({r,b}),wide))continue;
                cout<<r<<" "<<b<<" "<<turn<<" ";
                for(auto&a:{v.hm,v.rm,v.bm})for(int k=0;k<19;k++)cout<<char('A'+a[k]);
                for(int k=0;k<v.g.n;k++)cout<<" "<<v.g.a[k];
                cout<<"\n";
                wins++;
                ok=true;
                break;
            }
        }
        cout.flush();
        if(!ok)cout<<r<<" "<<b<<" -1\n";
        if(++total%50==0)cerr<<total<<" tried "<<wins<<" won "<<double(clock())/CLOCKS_PER_SEC<<" CPU seconds\n";
    }
    cerr<<total<<" finished "<<wins<<" won "<<double(clock())/CLOCKS_PER_SEC<<" CPU seconds\n";
    return 0;
}catch(const exception&e){cerr<<e.what()<<"\n";return 1;}
