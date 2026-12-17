// Generate optional order-11 reference lists for the compact mixed replay.
// The normal witness stream checks every injection that actually earns credit.
#include "trees.hpp"
#include <chrono>
#include <ctime>
#include <memory>
#include <thread>
namespace extension {
using namespace std;
struct Edge{Mask mask; int degree,to;};
struct Node{vector<Edge> children; int id=-1;};
struct Bank{
    vector<Node> tree{1};
    vector<int> ids;
    void add(int id,const Graph& h){
        need(h.n>=11 && h.n<=13 && h.edges()==30,"invalid order-11 graph");
        int pos=0;
        for(int i=0;i<h.n;++i){
            auto mask=h.a[i]&below(i);
            need(mask<32,"not an order-11 cover");
            int d=h.degree(i);
            int next=-1;
            for(auto e:tree[pos].children)
                if(e.mask==mask && e.degree==d){next=e.to;break;}
            if(next<0){
                next=int(tree.size());
                tree[pos].children.push_back({mask,d,next});
                tree.emplace_back();
            }
            pos=next;
        }
        need(tree[pos].id<0,"duplicate order-11 label");
        tree[pos].id=int(ids.size());
        ids.push_back(id);
    }
};
Graph read_graph(istream& input){
    int n=0;
    need(bool(input>>n) && n>=11 && n<=17,"bad graph width");
    Graph g;
    g.n=n;
    for(int j=0;j<n;++j)need(bool(input>>g.a[j]),"missing adjacency");
    need(g.live()==below(n),"non-contiguous graph");
    return g;
}
struct Search{
    const Bank& bank;
    const Catalogue& catalogue;
    Graph host;
    Mask twin[limit]{},high[limit]{},jump[32]{},cut[32]{};
    vector<vector<int>> choices;
    Search(const Bank& b,const Catalogue& c,Graph g):
        bank(b),catalogue(c),host(g),choices(c.tree[13].size()){
        need(host.n>=13 && host.edges()==42,"bad order-13 graph");
        for(int i=0;i<host.n;++i){
            for(int j=0;j<i;++j)
                if(!((host.a[i]^host.a[j])&~(bit(i)|bit(j))))twin[i]|=bit(j);
            for(int d=1;d<=host.degree(i);++d)high[d]|=bit(i);
        }
        jump[0]=below(host.n);
    }
    // Each trie path is one lower graph. A candidate vertex must be
    // adjacent to the images of all its already placed neighbours.
    void visit(int j,int pos,Mask free,int isolates,Mask last,int minimum){
        auto&node=bank.tree[pos];
        if(node.id>=0 && !isolates){
            Code t=shape(host,13);
            if(t){
                auto& list=choices[catalogue.id[13].at(t)];
                if(list.size()<80 && (list.empty()||list.back()!=node.id))list.push_back(node.id);
            }
        }
        for(const Edge&e:node.children){
            Mask where=jump[e.mask]&free&high[e.degree+(!isolates)];
            if(j>=5 && last==e.mask)where&=~below(minimum);
            for(;where;){
                int x=take(where);
                if(twin[x]&free)continue;
                Mask edges=cut[e.mask];
                int next=isolates-!(high[e.degree+1]&bit(x));
                host.a[x]^=edges;
                for(Mask a=edges;a;)host.a[take(a)]^=bit(x);
                if(j<5)for(Mask s=0;s<bit(j);++s){
                    jump[s+bit(j)]=jump[s]&host.a[x];
                    cut[s+bit(j)]=cut[s]|bit(x);
                }
                visit(j+1,e.to,free^bit(x),next,j>=5?e.mask:0,x+1);
                for(Mask a=edges;a;)host.a[take(a)]^=bit(x);
                host.a[x]^=edges;
            }
        }
    }
    vector<int> cover(){
        visit(0,0,below(host.n),host.n-13,0,0);
        vector<vector<int>> which(bank.ids.size());
        vector<int> score(bank.ids.size());
        vector<bool> done(choices.size());
        int left=0;
        for(int t=0;t<int(choices.size());++t){
            auto& list=choices[t];
            sort(list.begin(),list.end());
            list.erase(unique(list.begin(),list.end()),list.end());
            if(!list.empty())++left;
            for(int i:list){which[i].push_back(t);++score[i];}
        }
        vector<int> answer;
        while(left){
            int best=int(max_element(score.begin(),score.end())-score.begin());
            need(score[best]>0,"empty child set");
            answer.push_back(bank.ids[best]);
            for(int t:which[best])if(!done[t]){
                done[t]=true;--left;
                for(int i:choices[t])--score[i];
            }
        }
        sort(answer.begin(),answer.end());
        return answer;
    }
};
}

int main(int argc,char**argv)try{
    using namespace extension;
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    double duty=argc==2?atof(argv[1]):1;
    need(duty>0 && duty<=1,"invalid CPU fraction");
    auto start=chrono::steady_clock::now();
    Catalogue db(13);
    Bank bank;
    int n=0,count=0;
    need(bool(cin>>n) && n==3130,"order-11 catalogue required");
    for(int j=0;j<n;++j){
        int id;
        need(bool(cin>>id) && id>=0 && id<9257,"invalid child label");
        bank.add(id,read_graph(cin));
    }
    need(bool(cin>>count)&&count>=0,"invalid request count");
    long long links=0;
    for(int i=0;i<count;++i){
        auto v=Search(bank,db,read_graph(cin)).cover();
        need(!v.empty(),"missing continuation");
        for(int x:v)cout<<x<<" ";
        cout<<"\n";links+=v.size();
        if(duty<1){
            double rest=double(clock())/CLOCKS_PER_SEC/duty-chrono::duration<double>(chrono::steady_clock::now()-start).count();
            if(rest>0.002)this_thread::sleep_for(chrono::duration<double>(rest));
        }
    }
    cerr<<count<<" automatic order-13 rows, "<<links<<" references, CPU "<<double(clock())/CLOCKS_PER_SEC<<"\n";
    return 0;
}catch(const exception&e){
    cerr<<e.what()<<"\n";
    return 1;
}
