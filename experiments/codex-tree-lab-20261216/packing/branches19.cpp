// Find packing witnesses after moving three edges of a star. See branches19.md.
#define PARITY_LIBRARY
#include "replay.cpp"
// An invariant narrows the search. Every match still needs a bijection.
using Sig=uint64_t;
struct Index {
    unordered_map<Sig,vector<int>> bin;
    vector<Graph> graphs;
    static Sig color(const Graph& g,int i) {
        Sig x=g.degree(i);
        for(auto e=g.a[i];e;) x+=1ULL<<(4*g.degree(take(e)));
        return x;
    }
    static Sig sig(const Graph& g) {
        Sig h=0;
        for (int i=0;i<g.n;i++) if(g.a[i]) {
            Sig x=color(g,i);
            h+=x*(x+433);
        }
        return h;
    }
    int add(const Graph& g) {
        int z=graphs.size();
        bin[sig(g)].push_back(z);
        graphs.push_back(g);
        return z;
    }
    static bool visit(int j,const Graph&h,const Graph&g,Mask used,const array<Mask,limit>&eligible,Arr&pos) {
        if(j==g.n)return true;
        Mask opts=eligible[j]&~used;
        for(Mask m=g.a[j]&below(j);m;) opts&=h.a[pos[take(m)]];
        while(opts) {
            pos[j]=take(opts);
            if(visit(j+1,h,g,used|bit(pos[j]),eligible,pos))return true;
        }
        return false;
    }
    int find(const Graph&h,Arr&pos)const {
        auto it=bin.find(sig(h));if(it==bin.end())return -1;
        for(int z:it->second) {
            const auto&g=graphs[z];
            if(g.n!=pop(h.live()))continue;
            array<Mask,limit> eligible{};
            for(int i=0;i<g.n;i++)for(int j=0;j<h.n;j++)
                if(color(g,i)==color(h,j))eligible[i]|=bit(j);
            if(visit(0,h,g,0,eligible,pos))return z;
        }
        return -1;
    }
};

Proof p(15);
Index known;

using Bits=uint64_t;
constexpr Bits all=(1ULL<<47)-1;
int easy=0,hits=0,direct=0,operations=0,missing=0;

struct Option {
    Graph h;
    Mask marks;
    string exchange;

    // Image of an earlier graph in the 20 remaining edges.
    string image(const Arr& pos,int n)const{
        string s;
        for(int i=0;i<n;++i)s+=labels[pos[i]];
        return s;
    }
    bool lookup(int z)const{
        Arr image9;
        int id=known.find(h,image9);
        if(id<0)return false;
        cout<<z<<" "<<exchange<<" U "<<id<<" "<<image(image9,known.graphs[id].n)<<"\n";
        easy++;return true;
    }
    Bits sevens(int z,Bits needed)const{
        Bits done=0;
        operations++;
        for(int id=0;id<int(p.levels[7].size());++id){
            const auto&small=p.levels[7][id].graph;
            auto add=[&](int k,const Arr&pos){
                Bits b=1ULL<<k;
                if(needed&~done&b){
                    done|=b;
                    hits++;
                    cout<<z<<" "<<exchange<<" S "<<id<<" "<<image(pos,small.n)<<"\n";
                }
            };
            Embeddings(h,small,9,p.db,add).run();
            if(done==needed)break;
        }
        return done;
    }
    bool complete(int z,int t,int i,int j)const{
        Arr word{};
        word[9]=t;word[7]=i;word[5]=j;
        array<Arr,10> maps;
        auto solve=[&](auto self,int n,const Graph&g)->bool{
            if(n==3)return pop(g.live())==3;
            Forward f(g,p.db.tree[n][word[n]]);
            auto next=[&](const Graph&rem){maps[n]=f.image;return self(self,n-2,rem);};
            return f.visit(0,0,next);
        };
        if(!solve(solve,9,h))return false;
        cout<<z<<" "<<exchange<<" D";
        for(int n:{9,7,5}){
            auto&t=p.db.tree[n][word[n]];
            cout<<" ";
            for(int v=0;v<n;v++)for(auto b=t.a[v]&below(v);b;)
                cout<<labels[maps[n][v]]<<labels[maps[n][take(b)]];
        }
        cout<<"\n";
        direct++;return true;
    }
};

// Direct three old edges away from their roots. A head loses its
// spoke. If it is the missing label we borrow an outside spoke instead.
map<Code,vector<Option>> options(const Graph&g) {
    int r=g.n,x=r+1;
    map<Code,vector<Option>> result;
    vector<pair<int,int>> edge;
    for(int i=0;i<r;i++)for(auto a=g.a[i]&below(i);a;)edge.emplace_back(i,take(a));
    for(int i=0;i<20;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++) {
        for(int o=0;o<8;o++) {
            Mask heads=0,tails=0;
            Graph tree,h=g;
            string name;
            int b=o;
            for(int e:{i,j,k}) {
                auto [u,v]=edge[e];
                if(b&1)swap(u,v);
                b>>=1;
                heads|=bit(v);tails|=bit(u);
                h.erase(u,v);tree.add(u,v);
                name+=labels[u];name+=labels[v];
            }
            if(pop(heads)!=3)continue;
            // Two or three components are possible as well.
            for(auto m=tails&~heads;m;)tree.add(x,take(m));
            if(!shape(tree,1+pop(tails|heads)))continue;
            Code type=rooted(tree,x,0);
            auto offer=[&](Mask give,Mask marks){
                string s=name;
                Graph left=h;
                for(auto m=give;m;){
                    int v=take(m);
                    s+=labels[v];left.add(v,x);
                }
                if(pop(left.live())>=9)result[type].push_back({left,marks,s});
            };
            offer(heads,below(r+1)&~(heads|tails));
            for(auto m=heads;m;){
                int v=take(m);
                offer((heads^bit(v))|bit(r),bit(v));
            }
        }
    }
    return result;
}

using Tail=array<int,4>;
map<int,map<Tail,Mask>> bad;
int moved=0,replaced=0,leftovers=0,rows=0,cases=0;

void cover(int z,int r,Code type,const vector<Option>& row){
    Mask todo=below(r+1);
    for(const auto& a:row)if((todo&a.marks)&&a.lookup(z)){
        todo&=~a.marks;
        if(!todo)return;
    }
    array<Mask,47> open;
    open.fill(todo);
    for(const auto& a:row)if(todo&a.marks){
        Bits needed=0;
        for(int k=0;k<47;k++)if(a.marks&open[k])needed|=1ULL<<k;
        if(!needed)continue;
        Bits done=a.sevens(z,needed);
        if(done){
            todo=0;
            for(int k=0;k<47;k++){
                if(done&(1ULL<<k))open[k]&=~a.marks;
                todo|=open[k];
            }
            if(!todo)return;
        }
    }
    for(int k=0;k<47;k++)if(open[k]){
        for(int i=0;i<11;i++)for(int j=0;j<3;j++){
            Mask left=open[k];
            for(const auto& a:row)if((left&a.marks)&&a.complete(z,k,i,j)){
                left&=~a.marks;
                if(!left)break;
            }
            if(left){
                bad[z][{int(type),k,i,j}]=left;
                missing++;
            }
        }
    }
}



// For each edge of the lower proof at order 11, transport
// any gaps from the child back through that injection.
using Trouble=map<Tail,Mask>;
Mask pull(int z,const string&image,int n,const Tail&t){
    if(!bad.count(z)||!bad.at(z).count(t))return 0;
    Mask m=bad.at(z).at(t),ans=0,other=below(n+1);
    for(int a=0;a<int(image.size());a++){
        Mask b=bit(int(string(labels).find(image[a])));
        if(m&bit(a))ans|=b;
        other^=b;
    }
    if(m&bit(image.size()))ans|=other;
    return ans;
}

int solved=0;
long long calls=0;
bool place(int id,const Graph&g,int k,Tail t,int w,int top=11) {
    Arr word{};
    word[top]=k; word[9]=t[1]; word[7]=t[2]; word[5]=t[3];
    array<Arr,14> maps;
    vector<int> order={11,9,7,5};
    if(top==13)order.insert(order.begin(),13);
    int count=int(order.size());
    auto degree=[&](int n){
        const auto&tree=p.db.tree[n][word[n]];
        int m=0;
        for(int i=0;i<n;i++)m=max(m,tree.degree(i));
        return m;
    };
    stable_sort(order.begin(),order.end()-1,[&](int a,int b){return degree(a)>degree(b);});
    auto solve=[&](auto self,int rank,const Graph&h)->bool{
        if(rank==count)return pop(h.live())==3;
        calls++;
        int n=order[rank];
        for(int l=rank;l<count;l++)if(pop(h.live())<order[l])return false;
        Forward f(h,p.db.tree[n][word[n]]);
        auto next=[&](const Graph&rem){
            maps[n]=f.image;
            return self(self,rank+1,rem);
        };
        return f.visit(0,0,next);
    };
    int r=g.n, x=r+1;
    // Rooted binary words 1111010000 and 1110101000 for the two
    // remaining patterns. The three new edges form a three-star
    // attached by one of its leaves or by its center, respectively.
    need(t[0]==976||t[0]==936,"unexpected case");
    for(int c=0;c<r;c++)for(Mask a=g.a[c];a;a&=a-1)
      for(Mask b=a&(a-1);b;b&=b-1)for(Mask d=b&(b-1);d;d&=d-1){
        Mask leaves=bit(first(a))|bit(first(b))|bit(first(d));
        Mask roots=t[0]==976?leaves:bit(c);
        roots&=~bit(w);
        while(roots){
            int root=take(roots);
            Mask heads=(bit(c)|leaves)^bit(root);
            Graph h=g;
            string edit;
            for(Mask m=leaves;m;){
                int v=take(m);
                h.erase(c,v);
                if(v==root){edit+=labels[v];edit+=labels[c];}
                else{edit+=labels[c];edit+=labels[v];}
            }
            for(Mask m=heads;m;){
                int v=take(m);
                if(v==w)v=r;
                h.add(v,x);edit+=labels[v];
            }
            if(solve(solve,0,h)){
                cout<<(top==11?"F ":"R ")<<id<<" "<<edit;
                for(int n=top;n>=5;n-=2){
                    auto&u=p.db.tree[n][word[n]];
                    cout<<" ";
                    for(int v=0;v<n;v++)for(auto m=u.a[v]&below(v);m;)
                        cout<<labels[maps[n][v]]<<labels[maps[n][take(m)]];
                }
                cout<<"\n";
                solved++;
                return true;
            }
        }
    }
    return false;
}

void lift(int id){
    auto&s=p.levels[11][id];
    const Graph&g=s.graph;
    map<int,Trouble> pending;
    for(int t=0;t<235;t++)for(const auto&e:s.moves[t]){
        rows++;
        cout<<"P "<<id<<" "<<e.child<<" "<<e.injection<<"\n";
        if(!bad.count(e.child))continue;
        for(const auto&[tail,marks]:bad.at(e.child)){
            moved++;
            pending[t][tail]|=pull(e.child,e.injection,g.n,tail);
        }
    }
    if(pending.empty())return;
    cases+=pending.size();
    for(int z=0;z<int(p.levels[9].size());z++){
        const auto&small=p.levels[9][z].graph;
        auto offer=[&](int k,const Arr&pos){
            auto it=pending.find(k);
            if(it==pending.end())return;
            string w;
            for(int j=0;j<small.n;j++)w+=labels[pos[j]];
            bool helped=false;
            auto&row=it->second;
            for(auto i=row.begin();i!=row.end();){
                auto keep=pull(z,w,g.n,i->first);
                if(i->second&~keep)helped=true;
                i->second&=keep;
                if(!i->second)i=row.erase(i);else ++i;
            }
            if(helped){
                cout<<"A "<<id<<" "<<z<<" "<<w<<"\n";
                replaced++;
            }
            if(row.empty())pending.erase(it);
        };
        Embeddings(g,small,11,p.db,offer).run();
        if(pending.empty())return;
    }
    for(auto&[k,r]:pending)for(auto&[t,m]:r){
        for(auto left=m;left;)if(!place(id,g,k,t,take(left))){
            need(id==1318 && k==0 && t==Tail{976,0,0,0} && m==8,"unexpected exception");
            leftovers++;
        }
    }
}
void repair(){
    for(int i=0;i<int(p.levels[11].size());i++){
        lift(i);
    }
    cerr<<"direct "<<solved<<" visits "<<calls<<" rows "<<rows<<" cases "<<cases<<" moved "<<moved<<" replaced "<<replaced<<" left "<<leftovers<<endl;
}

int main(){
    ios::sync_with_stdio(false);
    ifstream data("hosts15.txt");
    p.load(data,{"extra17.txt"});
    for(auto&s:p.levels[9])known.add(s.graph);
    int z=0;
    for(auto&s:p.levels[9]){
        auto rows=options(s.graph);
        need(rows.size()==7,"missing branch pattern");
        for(auto&[type,row]:rows)cover(z,s.graph.n,type,row);
        ++z;
        if(z%100==0||z==572)cerr<<z<<" gaps "<<missing<<" U "<<easy<<" S "<<hits<<" D "<<direct<<" searches "<<operations<<endl;
    }
    cout<<"LIFT\n";
    p.generate();p.check();
    repair();
    need(leftovers==1,"expected one exception");
    cout<<"LAST\n";
    for(int id=0;id<int(p.levels[13].size());id++){
        auto&s=p.levels[13][id];
        for(int k=0;k<int(s.moves.size());k++)
            for(const auto&e:s.moves[k])if(e.child==1318){
                int w=int(string(labels).find(e.injection[3]));
                need(place(id,s.graph,k,{976,0,0,0},w,13),"failed last placement");
            }
    }
    cout<<"END\n";
}
