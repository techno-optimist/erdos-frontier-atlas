// Rooted packings at order ten. Compile as for rooted_menu.cpp.
// Reuse the smaller rooted catalogue and the exact language of a half.
#define ROOTED_MENU_LIBRARY
#include "rooted_menu.cpp"

namespace {
using List = MaskList;
constexpr int na=719*9200, nb=286*864, masks=126;
constexpr int chunks=(9200+63)/64;
using Row = array<Word,chunks>;

bool intersects(const List& a,const List& b) {
    return (a[0]&b[0]) || (a[1]&b[1]);
}

struct Position {
    array<int,9> image; // representative of the residual graph into the ten labels
    array<int,10> type; // rooted order-ten type at each of the ten labels
};

// The top tree is spanning. Removing it leaves sixteen edges.
// Share searches among isomorphic remainders, retaining the actual map.
Word represent(const Labels& s,Word g,array<int,9>& image) {
    int degree[9]{};
    array<int,9> order;
    for (int i=0;i<9;i++) for (int j=0;j<9;j++) degree[i]+=bool(s.edge[i][j]&g);
    iota(order.begin(),order.end(),0);
    stable_sort(order.begin(),order.end(),[&](int i,int j){return degree[i]>degree[j];});
    Word best=~Word(0);
    auto visit=[&](auto& self,int i)->void {
        if (i==9) {
            Word w=0;
            for (int j=0;j<9;j++) for (int k=j+1;k<9;k++)
                if (g&s.edge[order[j]][order[k]]) w|=s.edge[j][k];
            if (w<best) { best=w; image=order; }
            return;
        }
        int end=i+1;
        while (end<9 && degree[order[i]]==degree[order[end]]) end++;
        do self(self,end); while (next_permutation(order.begin()+i,order.begin()+end));
    };
    visit(visit,0);
    return best;
}

struct Ten {
    Labels s{9};
    Word edge[10][10]{};
    int index[1024]{};
    vector<int> compatible[252];
    unordered_map<Code,int> top;

    Ten() {
        Catalogue trees(10);
        for (const auto& g:trees.tree[10]) for (int i=0;i<10;i++)
            top.emplace(rooted(g,i,0),int(top.size()));
        need(top.size()==719 && db.count(8)==9200 && db.count(9)==nb,"catalogue size");
        int z=0;
        for (int i=0;i<10;i++) for (int j=i+1;j<10;j++)
            edge[i][j]=edge[j][i]=Word(1)<<z++;
        int count=0;
        for (Mask m=0;m<bit(10);m++) if (pop(m)==5) {
            index[m]=count;
            for (Mask r:s.sets[4]) {
                Mask actual=0;
                for (Mask b=r;b;) actual|=bit(9-take(b));
                if (!(m&actual)) compatible[count].push_back(s.index[r]);
            }
            count++;
        }
    }

    // A chosen 20-edge split on nine vertices carries T9,T7,T5,T3.
    // Relabel by i -> 9-i and take the complementary 25 edges.
    Word even(Word odd) const {
        Word h=(Word(1)<<45)-1;
        for (int i=0;i<9;i++) for (int j=i+1;j<9;j++)
            if (odd&s.edge[i][j]) h^=edge[9-i][9-j];
        return h;
    }

    map<Word,vector<Position>> group(Word host) const {
        vector<pair<int,int>> labels;
        for (int i=0;i<10;i++) for (int j=i+1;j<10;j++)
            if (host&edge[i][j]) labels.emplace_back(i,j);
        need(labels.size()==25,"wrong even half");
        map<Word,vector<Position>> out;
        choose(below(25),9,[&](Mask e){
            Graph tree;
            Word rest=host;
            for (Mask b=e;b;) {
                auto [u,v]=labels[take(b)];
                tree.add(u,v);
                rest^=edge[u][v];
            }
            if (!shape(tree,10)) return false;
            Mask live=0;
            for (Mask b=below(25)^e;b;) {
                auto [u,v]=labels[take(b)];
                live|=bit(u)|bit(v);
            }
            if (live==below(10)) return false;
            // Omit an isolate to use the nine-label table.
            int omit=31-__builtin_clz(live^below(10));
            Word g=0;
            for (Mask b=below(25)^e;b;) {
                auto [u,v]=labels[take(b)];
                g|=s.edge[u][v==9?omit:v];
            }
            Position p;
            Word h=represent(s,g,p.image);
            Mask used=0;
            for (int& v:p.image) {
                if (v==omit) v=9;
                need(!(used&bit(v)),"repeated label");
                used|=bit(v);
            }
            Word mapped=0;
            for (int i=0;i<9;i++) for (int j=i+1;j<9;j++)
                if (h&s.edge[i][j]) mapped|=edge[p.image[i]][p.image[j]];
            need(mapped==rest,"incorrect representative");
            for (int i=0;i<10;i++) p.type[i]=top.at(rooted(tree,i,0));
            out[h].push_back(p);
            return false;
        });
        return out;
    }

    // Each row of the table is indexed by a T10 type and a five-set of roots.
    // Its 9200 bits select lower requests on T8,T6,T4,T2.
    void append(Word h,const vector<Position>& positions,vector<Row>& table) const {
        auto language=Half(s,8,h).language();
        vector<Row> rows(masks);
        for (int i=0;i<9200;i++) for (int j=0;j<2;j++)
            for (Word b=language[i][j];b;b&=b-1)
                rows[64*j+__builtin_ctzll(b)][i/64]|=Word(1)<<(i%64);
        for (const auto& p:positions) for (Mask roots:s.sets[4]) {
            Mask used=0;
            for (Mask b=roots;b;) used|=bit(p.image[take(b)]);
            const auto& src=rows[s.index[roots]];
            for (Mask b=below(10)^used;b;) {
                int v=take(b);
                auto& dst=table[252*p.type[v]+index[used|bit(v)]];
                for (int j=0;j<chunks;j++) dst[j]|=src[j];
            }
        }
    }

    vector<List> project(Word odd,int limit) const {
        auto forms=group(even(odd));
        vector<pair<int,Word>> order;
        for (auto& item:forms) order.emplace_back(int(item.second.size()),item.first);
        sort(order.rbegin(),order.rend());
        // Truncation can only lose witnesses. Later passes must cover every gap.
        vector<Row> table(719*252);
        need(int(order.size())>=limit,"too few classes");
        for (int i=0;i<limit;i++) {
            Word h=order[i].second;
            append(h,forms.at(h),table);
        }
        // Express an even request by the odd root sets with which it can coexist.
        vector<List> out(na);
        for (int t=0;t<719;t++) {
            Row temp[masks]{};
            for (int m=0;m<252;m++) for (int i:compatible[m]) {
                const auto& src=table[252*t+m];
                for (int j=0;j<chunks;j++) temp[i][j]|=src[j];
            }
            for (int i=0;i<masks;i++) for (int j=0;j<chunks;j++)
                for (Word b=temp[i][j];b;b&=b-1)
                    out[9200*t+64*j+__builtin_ctzll(b)][i/64]|=Word(1)<<(i%64);
        }
        return out;
    }
};

// Find every pair of disjoint lists without scanning the full product.
// A node contains a contiguous slice of the nonempty odd lists. It records
// their union and intersection. Each split tests membership of one bit.
struct Index {
    struct Node {
        List common{},any{},pivot{};
        int start=0,end=0,no=0,yes=0;
    };
    vector<Node> nodes;
    vector<pair<List,int>> rows;
    int order[masks]{};

    explicit Index(const vector<List>& odd) {
        int freq[masks]{};
        for (int j=0;j<nb;j++) {
            const auto& r=odd[j];
            if (!(r[0]|r[1])) continue;
            rows.emplace_back(r,j);
            for (int i=0;i<masks;i++) freq[i]+=(r[i/64]>>(i%64))&1;
        }
        iota(order,order+masks,0);
        stable_sort(order,order+masks,[&](int i,int j){return freq[i]>freq[j];});
        need(!rows.empty(),"empty starting table");
        build(0,int(rows.size()),0);
    }

    int build(int start,int end,int from) {
        int id=int(nodes.size());
        nodes.emplace_back();
        Node a;
        a.start=start;
        a.end=end;
        a.common=rows[start].first;
        for (int i=start;i<end;i++) for (int j=0;j<2;j++) {
            a.common[j]&=rows[i].first[j];
            a.any[j]|=rows[i].first[j];
        }
        for (int i=from;i<masks;i++) {
            int q=order[i];
            if (!(((a.common[q/64]^a.any[q/64])>>(q%64))&1)) continue;
            a.pivot[q/64]=Word(1)<<(q%64);
            auto it=partition(rows.begin()+start,rows.begin()+end,
                [&](const auto& row){return !intersects(a.pivot,row.first);});
            int mid=int(it-rows.begin());
            need(start<mid && mid<end,"empty branch");
            a.no=build(start,mid,i+1);
            a.yes=build(mid,end,i+1);
            break;
        }
        nodes[id]=a;
        return id;
    }

    void gaps(const List& even,int i,vector<vector<int>>& out,int id=0) const {
        const Node& a=nodes[id];
        if (intersects(even,a.common)) return;
        if (!intersects(even,a.any)) {
            for (int p=a.start;p<a.end;p++) out[rows[p].second].push_back(i);
            return;
        }
        gaps(even,i,out,a.no);
        if (!intersects(even,a.pivot)) gaps(even,i,out,a.yes);
    }
};

struct Remaining {
    vector<vector<int>> cells;
    vector<bool> full;
    Remaining():cells(nb),full(nb) {}

    void split(const Ten& t,int entry,int limit) {
        auto odd=t.s.menu().at(entry);
        auto b=Half(t.s,9,odd).language();
        auto a=t.project(odd,limit);
        if (!entry) {
            Index index(b);
            for (int j=0;j<nb;j++) full[j]=!(b[j][0]|b[j][1]);
            for (int i=0;i<na;i++) index.gaps(a[i],i,cells);
        } else {
            for (int j=0;j<nb;j++) {
                if (!(b[j][0]|b[j][1])) continue;
                auto& row=cells[j];
                if (full[j]) {
                    full[j]=false;
                    for (int i=0;i<na;i++) if (!intersects(a[i],b[j])) row.push_back(i);
                } else {
                    row.erase(remove_if(row.begin(),row.end(),
                        [&](int i){return intersects(a[i],b[j]);}),row.end());
                }
            }
        }
    }

    Word size() const {
        Word n=0;
        for (int j=0;j<nb;j++) n+=full[j]?na:cells[j].size();
        return n;
    }

    void explicitRows() {
        need(count(full.begin(),full.end(),true)==0,"whole rows still pending");
        for (auto& row:cells) row.shrink_to_fit();
    }
};

// Extend an order-k top tree by attaching vertex 9 at a chosen parent.
// The four old root labels are unchanged. For each extended request and
// old root set retain the possible parent labels, never a mixture of splits.
struct Extensions {
    struct Marks { uint16_t at[masks]{}; };
    int width,words;
    vector<Word> data;
    vector<int> slot;
    vector<Marks> cache;

    Extensions(const Labels& s,int k,Word host,const unordered_map<Code,int>& larger) {
        Half half(s,k,host);
        width=db.count(k-2);
        words=(width+63)/64;
        data.resize(larger.size()*masks*9*words);
        slot.assign(larger.size()*width,-1);
        int w=db.types[k-2],stride=db.count(k-4);
        vector<Mask> low(84*w);
        vector<Word> packed(84*words);
        choose(half.all,k-1,[&](Mask sub){
            const auto& move=half.classify(sub,k);
            if (move.roots==Half::invalid) return false;
            fill(low.begin(),low.end(),0);
            half.three(half.all^sub,k-2,low.data());

            // Pack each three-root row into a bitset on all lower requests.
            fill(packed.begin(),packed.end(),0);
            int used[84],count=0;
            for (int j=0;j<84;j++) {
                bool any=false;
                for (int i=0;i<w;i++) if (Mask val=low[j*w+i]) {
                    int p=i*stride;
                    packed[j*words+p/64]|=Word(val)<<(p%64);
                    if (p%64+stride>64) packed[j*words+p/64+1]|=val>>(64-p%64);
                    any=true;
                }
                if (any) used[count++]=j;
            }

            Graph t=half.graph(sub);
            for (Mask b=move.roots;b;) {
                int parent=take(b);
                t.add(parent,9);
                for (Mask u=move.roots;u;) {
                    int v=take(u);
                    int type=larger.at(rooted(t,v,0));
                    for (int l=0;l<count;l++) {
                        int j=used[l];
                        Mask m=s.sets[3][j];
                        if (m&bit(v)) continue;
                        int index=(type*masks+s.index[m|bit(v)])*9+parent;
                        auto src=packed.data()+j*words;
                        auto dst=data.data()+index*words;
                        for (int z=0;z<words;z++) dst[z]|=src[z];
                    }
                }
                t.erase(parent,9);
            }
            return false;
        });
    }

    const Marks& get(int type,int lower) {
        int& index=slot.at(type*width+lower);
        if (index<0) {
            index=int(cache.size());
            cache.emplace_back();
            auto& out=cache.back();
            auto src=data.data()+type*masks*9*words;
            for (int i=0;i<masks;i++) for (int v=0;v<9;v++)
                if ((src[(i*9+v)*words+lower/64]>>(lower%64))&1) out.at[i]|=bit(v);
        }
        return cache[index];
    }
};

int star(int k,int root) {
    Graph t;
    for (int i=1;i<k;i++) t.add(0,i);
    return db.id[k].at(rooted(t,root,0));
}

void attach(const Ten& t,int entry,Remaining& remaining) {
    Word h=t.s.menu().at(entry);
    Extensions big(t.s,9,h,t.top);
    Extensions small(t.s,8,t.s.full^h,db.id[9]);
    auto usual=Half(t.s,8,t.s.full^h).language();
    const int center9=star(9,0),leaf9=star(9,1),center8=star(8,0),leaf8=star(8,1);
    auto accepts=[&](int a,int b) {
        int v=b/864,x=a/80%115;
        bool s9=v==center9 || v==leaf9;
        bool s8=x==center8 || x==leaf8;
        if (!s9 && !s8) return false;
        const auto& upper=big.get(a/9200,b%864);
        const auto& lower=usual[a%9200];
        const auto* extra=s8?&small.get(v,a%80):nullptr;
        for (int i=0;i<masks;i++) {
            Mask q=upper.at[i];
            if (!q) continue;
            Mask free=below(9)^t.s.sets[4][i];
            for (Mask z=free;z;z&=z-1) {
                Mask y=z&-z; // the old singleton
                int j=t.s.index[free^y];
                if (s9 && ((lower[j/64]>>(j%64))&1) && (v==center9 || (q&~y)))
                    return true;
                if (s8) {
                    Mask avoid=x==leaf8?y:0;
                    Mask p=q&~avoid,r=extra->at[j]&~avoid;
                    if (p && r && pop(p|r)>=2) return true;
                }
            }
        }
        return false;
    };
    for (int j=0;j<nb;j++) {
        auto& row=remaining.cells[j];
        row.erase(remove_if(row.begin(),row.end(),[&](int i){return accepts(i,j);}),row.end());
    }
}

// The last requests use ordinary root-preserving backtracking on K10.
// Vertex i-1 is reserved as the root of Ti, up to a common permutation.
// No unsuccessful search is ever accepted.
struct Type {
    int parent[10]{},previous[10]{},degree[10]{};
    bool star=false;
};
struct Types {
    vector<Type> kind[11];
    explicit Types(const Ten& t) {
        Catalogue trees(10);
        for (int k=2;k<=10;k++) {
            const auto& index=k==10?t.top:db.id[k];
            kind[k].resize(index.size());
            for (const auto& g:trees.tree[k]) for (int root=0;root<k;root++) {
                int id=index.at(rooted(g,root,0));
                Type type;
                int order[10]{root},length=1;
                for (int j=0;j<k;j++) {
                    int v=order[j];
                    type.degree[j]=g.degree(v);
                    if (type.degree[j]==k-1) type.star=true;
                    vector<pair<Code,int>> children;
                    Mask b=g.a[v];
                    if (j) b^=bit(order[type.parent[j]]);
                    while (b) {
                        int u=take(b);
                        children.emplace_back(rooted(g,u,bit(v)),u);
                    }
                    sort(children.rbegin(),children.rend());
                    Code prev=0;
                    for (auto [word,u]:children) {
                        order[length]=u;
                        type.parent[length]=j;
                        if (prev==word) type.previous[length]=length-1;
                        prev=word;
                        length++;
                    }
                }
                need(length==k,"bad traversal");
                kind[k][id]=type;
            }
        }
    }
};

using Choice = array<int,11>;

Choice decode(int even,int odd) {
    Choice q{};
    for (int k=2;k<=9;k++) {
        auto& v=k%2?odd:even;
        q[k]=v%db.types[k];
        v/=db.types[k];
    }
    q[10]=even;
    return q;
}

struct Search {
    const Type* tree[11]{};
    Graph host;
    int image[11][10]{},order[9]{},reserve[9][10]{},largest[9]{},perm[10]{};
    uint64_t budget;

    Search(const Types& types,const Choice& q,int firstStar,int seed,uint64_t cap):budget(cap) {
        iota(perm,perm+10,0);
        if (seed==1) reverse(perm,perm+10);
        else if (seed) {
            uint32_t state=seed;
            for (int i=9;i>0;i--) {
                state=state*1103515245u+12345u;
                swap(perm[i],perm[(state>>13)%(i+1)]);
            }
        }
        host.n=10;
        for (int i=0;i<10;i++) host.a[i]=below(10)^bit(i);
        for (int k=2;k<=10;k++) tree[k]=&types.kind[k].at(q[k]);
        int next=0;
        for (int k=10;k>=2;k--) if (k>=firstStar && tree[k]->star) order[next++]=k;
        for (int k=10;k>=2;k--) if (k<firstStar || !tree[k]->star) order[next++]=k;
        for (int d=0;d<9;d++) {
            for (int j=d+1;j<9;j++) {
                int k=order[j];
                reserve[d][perm[k-1]]=tree[k]->degree[0];
                largest[d]=max(largest[d],k);
            }
            // A future spanning tree needs a positive degree at every label.
            if (largest[d]==10) for (int i=0;i<9;i++) reserve[d][perm[i]]++;
        }
    }

    bool visit(int d,int j,Mask used) {
        if (d==9) return true;
        if (!budget) return false;
        budget--;
        int k=order[d];
        const auto& t=*tree[k];
        int parent=image[k][t.parent[j]];
        Mask choices=j?(host.a[parent]&~used):bit(perm[k-1]);
        if (t.previous[j]) choices&=~below(image[k][t.previous[j]]+1);
        while (choices && budget) {
            int v=take(choices);
            if (host.degree(v)<t.degree[j]+reserve[d][v]) continue;
            image[k][j]=v;
            if (j) host.erase(parent,v);
            if (j+1<k) {
                if (visit(d,j+1,used|bit(v))) return true;
            } else if (pop(host.live())>=largest[d] && visit(d+1,0,0)) return true;
            if (j) host.add(parent,v);
        }
        return false;
    }

    // Reconstruct all ten rooted trees from the returned labels.
    void check(const Ten& t,const Choice& q,bool print) const {
        Word covered=0;
        Mask roots=bit(perm[0]);
        if (print) cout<<"T1 root "<<perm[0]<<" edges\n";
        for (int k=2;k<=10;k++) {
            int root=image[k][0];
            need(!(roots&bit(root)),"repeated root");
            roots|=bit(root);
            if (print) cout<<"T"<<k<<" root "<<root<<" edges";
            Mask seen=bit(root);
            Graph g;
            for (int j=1;j<k;j++) {
                int u=image[k][tree[k]->parent[j]],v=image[k][j];
                need((seen&bit(u)) && !(seen&bit(v)),"bad injection");
                seen|=bit(v);
                need(!(covered&t.edge[u][v]),"edge overlap");
                covered|=t.edge[u][v];
                g.add(u,v);
                if (print) cout<<" "<<u<<"-"<<v;
            }
            need((k==10?t.top:db.id[k]).at(rooted(g,root,0))==q[k],"wrong type");
            if (print) cout<<"\n";
        }
        need(covered==(Word(1)<<45)-1 && roots==below(10),"incomplete packing");
    }
};

bool direct(const Ten& t,const Types& types,const Choice& q,bool print) {
    for (int cap:{5000,30000,300000}) {
        for (int seed=0;seed<(cap==5000?6:32);seed++) for (int first:{8,11,7}) {
            Search search(types,q,first,seed,cap);
            if (!search.visit(0,0,0)) continue;
            search.check(t,q,print);
            return true;
        }
    }
    return false;
}

void verifyTen() {
    Ten t;
    Remaining pending;
    for (int index:{0,1,2,4}) {
        pending.split(t,index,index?50:300);
        cout<<"Split "<<index<<" leaves "<<pending.size()<<"\n"<<flush;
    }
    pending.explicitRows();
    for (int index:{0,1,7}) {
        attach(t,index,pending);
        cout<<"Extension "<<index<<" leaves "<<pending.size()<<"\n"<<flush;
    }
    Word count=pending.size();
    Types types(t);
    for (int j=0;j<nb;j++) for (int i:pending.cells[j])
        need(direct(t,types,decode(i,j),false),"missing direct packing");
    cout<<"Checked "<<count<<" direct packings\n";
    cout<<"PASS all "<<Word(na)*nb<<" rooted requests at order ten\n";
}
} // namespace

int main(int argc,char** argv) try {
    if (argc==1) {
        verifyTen();
        return 0;
    }
    Ten t;
    Types types(t);
    Choice q{};
    string mode=argv[1];
    if (argc==11 && mode=="--pack") {
        for (int k=2;k<=10;k++)
            q[k]=(k==10?t.top:db.id[k]).at(readWord(k,argv[k]));
    } else if (argc==2 && mode=="--example") {
        for (int k=2;k<=10;k++) {
            Graph g;
            for (int j=1;j<k;j++) g.add(k==9?j-1:0,j);
            int root=k==10?0:k==9?4:1;
            q[k]=(k==10?t.top:db.id[k]).at(rooted(g,root,0));
        }
    } else throw runtime_error("usage: rooted_ten [--pack WORD2 ... WORD10 | --example]");
    if (!direct(t,types,q,true)) {
        // The interactive query may be outside the last finite list.
        Search search(types,q,11,0,~uint64_t(0));
        need(search.visit(0,0,0),"missing packing");
        search.check(t,q,true);
    }
    return 0;
} catch (const exception& e) {
    cerr<<"Rejected: "<<e.what()<<"\n";
    return 1;
}
