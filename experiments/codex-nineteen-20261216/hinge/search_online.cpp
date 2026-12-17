// Search for a 56-edge remainder in H19 on which all smaller paths
// and stars can be played online down to the specified tail game.
// Discovery only. Send maps to a separate checker.
#define ANCHOR_LIBRARY
#include "tree_anchor.cpp"
using namespace anchor;

struct Online {
    // Remaining centers are [a,b). Center b-1 has two neighbors
    // off the center set. A path demotes b-1 and a star deletes a.
    using Rows = array<Bits,7>;
    unordered_set<string> allowed;
    int budget=0,bottom=5,limit=950;
    bool play(int a,int b,const Rows& h){
        if(a==b)return true;
        if(--budget<0)return false;
        if(pop(h[a]&~below(a)) != 2*(b-a))return false;
        if(b-a==bottom){
            int count[64]={};
            Bits active=0;
            for(int j=a;j<b;++j)active|=h[j]&~below(b);
            while(active){
                int i=take(active);
                unsigned m=0;
                for(int j=a;j<b;++j)m|=((h[j]>>i)&1)<<(j-a);
                ++count[m];
            }
            if(bottom==4){
                uint64_t code=((h[a]>>(a+1))&7)|(((h[a+1]>>(a+2))&3)<<3)|(((h[a+2]>>(a+3))&1)<<5);
                for(int m=1;m<16;++m)code+=uint64_t(count[m])<<(6+4*(m-1));
                return allowed.count(to_string(code));
            }
            for(int j=a;j<b;++j)if(pop(h[j]&below(b)&~below(a))!=bottom-1)return false;
            if(!count[(1<<bottom)-1])return false;
            string key=bottom==5?"3ff":"7fff";
            for(int i=1;i<(1<<bottom);++i)key+="0123456789abcdef"[count[i]];
            return allowed.count(key);
        }
        if(!play(a+1,b,h))return false;
        array<int,19> link;
        link.fill(-1);
        Rows next=h;
        return grow(a,b,h,next,b-1,0,0,link);
    }
    bool grow(int a,int b,const Rows& h,Rows& next,int k,Bits full,int parts,array<int,19> link){
        if(k==a-1)return parts==1&&play(a,b-1,next);
        if(--budget<0)return false;
        Bits available=h[k]&~below(b)&~full;
        for(int wanted=-1;wanted<=1;wanted++){
            for(Bits left=available;left;){
                int i=take(left);
                for(Bits right=left;right;){
                    int j=take(right),x=link[i],y=link[j];
                    int delta=1-(x>=0)-(y>=0);
                    if(delta!=wanted||x==j)continue;
                    Bits occupied=full|(x>=0?bit(i):0)|(y>=0?bit(j):0);
                    if(x<0)x=i;
                    if(y<0)y=j;
                    auto change=link;
                    change[x]=y;change[y]=x;
                    next[k]=h[k]^bit(i)^bit(j);
                    if(grow(a,b,h,next,k-1,occupied,parts+delta,change))return true;
                    if(budget<0)return false;
                }
            }
        }
        return false;
    }
    bool works(const Graph& g){
        Rows h;
        copy_n(g.a.begin(),7,h.begin());
        budget=limit;
        return play(0,7,h);
    }
};

int main(int argc,char**argv)try{
    duty=1;
    Catalogue db(19);
    vector<pair<int,int>> pairs;
    vector<int> freq(48629);
    int i,j;
    while(cin>>i){
        need(bool(cin>>j),"missing order-17 index");
        freq.at(j)++;
        pairs.emplace_back(i,j);
    }
    need(cin.eof(),"invalid pair");
    sort(pairs.begin(),pairs.end());
    map<int,unique_ptr<Tables>> pool;
    long long retained=0;
    int total=0,wins=0,prev=-1;
    unique_ptr<Tables> red;
    Online test;
    need(argc==2 || (argc==3 && string(argv[2])=="--retry"),"expected keys file and optional --retry");
    ifstream f(argv[1]);
    string word;
    while(f>>word)test.allowed.insert(word);
    auto types=test.allowed.size();
    need(f.eof()&&(types==78||types==488||types==44),"key file");
    bool retry=argc==3;
    need(!retry||types==488,"retry only for order 11");
    test.bottom=types==78?4:types==488?5:6;
    test.limit=types==78?12000:types==44?1800:retry?10500:950;
    int turns=types==78?12:types==44?10:retry?54:24;
    int keep=types==78?96:types==44?260:retry?380:136;
    int missing=types==44?1:retry?3:2;
    for(auto [r,b]:pairs){
        if(r!=prev)red=make_unique<Tables>(db.tree[19].at(r),19,missing);
        prev=r;
        unique_ptr<Tables> blue;
        if(!pool.count(b)){
            blue=make_unique<Tables>(db.tree[17].at(b),17,missing);
            if(freq[b]>=max(4,int(pairs.size()/1200))&&retained+blue->count<=480000){
                retained+=blue->count;
                pool[b]=std::move(blue);
            }
        }
        bool ok=false;
        for(int turn=0;turn<turns&&!ok;turn++){
            Search p(*red,blue?*blue:*pool.at(b));
            p.prune=true;
            if(types==78)p.protectTriples=true;
            else p.clique=test.bottom;
            p.mmax=missing;p.wanted=keep;p.top=keep;p.liveLimit=12;
            p.seed=(retry?(turn%2?-9871:23657):(turn%2?-121:87))*(turn+1);
            p.cap=retry?min(turn+1,10)*410000:(turn+1)*550000;
            p.run();
            for(auto&kv:p.best){
                auto&v=kv.second;
                if(!test.works(v.g))continue;
                cout<<r<<" "<<b<<" "<<turn<<" ";
                for(auto&a:{v.hm,v.rm,v.bm})for(int k=0;k<19;k++)cout<<char('A'+a[k]);
                for(int k=0;k<v.g.n;k++)cout<<" "<<v.g.a[k];
                cout<<"\n";
                wins++;
                ok=true;
                break;
            }
        }
        if(!ok)cout<<r<<" "<<b<<" -1\n";
        if(++total%250==0)cerr<<total<<" tried "<<wins<<" won "<<double(clock())/CLOCKS_PER_SEC<<" CPU seconds\n";
    }
    cerr<<total<<" finished "<<wins<<" won "<<double(clock())/CLOCKS_PER_SEC<<" CPU seconds\n";
    return 0;
}catch(const exception&e){cerr<<e.what()<<"\n";return 1;}
