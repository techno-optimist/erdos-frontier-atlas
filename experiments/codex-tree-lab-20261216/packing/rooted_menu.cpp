// Rooted tree packing through order nine. See rooted_menu.md.
// Compile with -std=c++17 -O3 -I../../../certificates/erdos-743-parity
// rooted_ten.cpp defines ROOTED_MENU_LIBRARY before including this file.
// It reuses the catalogue, word reader and half-graph tables in one translation unit.
#include "trees.hpp"
#include <set>

namespace {
using Word = uint64_t;
using MaskList = array<Word,2>;
using Request = array<int,10>;
using Gaps = vector<pair<int,int>>;

// Each token deletes the edges left of / and inserts those to its right.
// Read two consecutive decimal digits as one unordered pair of labels.
const string edits[10] = {
    "", "", "", "", "",
    "01/23",
    "02/15 05/45",
    "02/34 12/34 02/16 06/56 0206/3456",
    "05/36 13/26 34/37 07/67 02/17 16/56 02/36 0113/2627 0607/5667 0203/3545",
    "07/47 23/45 04/47 13/45 02/18 08/78 17/67 04/56 14/28 13/27 03/45 24/48 "
    "0408/5678 1317/4567 0113/2728 0307/2845 0313/2728 0626/4767 0708/6768 030708/456778"
};
constexpr int radius[] = {0,0,0,0,0,1,1,2,2,3};

// Delete a nonroot leaf to see that this produces all rooted shapes.
// The word at a root encodes its sorted list of child words.
struct CatalogueAtRoot {
    unordered_map<Code,int> id[10];
    int types[10] = {1,1};
    CatalogueAtRoot() {
        const int expected[] = {1,1,1,2,4,9,20,48,115,286};
        vector<Graph> prev(1);
        for (int k=2;k<=9;k++) {
            vector<Graph> next;
            for (const Graph& t:prev) for (int v=0;v<k-1;v++) {
                Graph h=t;
                h.add(v,k-1);
                if (id[k].emplace(rooted(h,0,0),int(next.size())).second)
                    next.push_back(h);
            }
            types[k]=int(next.size());
            need(types[k]==expected[k],"rooted catalogue");
            prev.swap(next);
        }
    }
    int count(int k) const { return k<2 ? 1 : types[k]*count(k-2); }
} db;

// Edge bits are in lexicographic order. Root sets of any one size
// have local indices 0,...,125 and hence fit in two 64-bit words.
struct Labels {
    int n;
    Word full=0,base=0,edge[9][9]{};
    vector<Mask> sets[5];
    int index[512]{};
    explicit Labels(int order):n(order) {
        int z=0;
        for (int i=0;i<n;i++) for (int j=i+1;j<n;j++) {
            Word b=Word(1)<<z++;
            edge[i][j]=edge[j][i]=b;
            full|=b;
            if (i+j<n) base|=b;
        }
        for (Mask m=0;m<bit(n);m++) if (pop(m)<=4) {
            auto& list=sets[pop(m)];
            index[m]=int(list.size());
            list.push_back(m);
        }
    }
    vector<Word> menu() const {
        vector<Word> out{base};
        istringstream input(edits[n]);
        string s;
        while (input>>s) {
            int len=int(s.size())/2;
            need(int(s.size())==2*len+1 && s[len]=='/' && len%2==0 &&
                 len<=2*radius[n],"bad edit");
            Word h=base;
            for (int side=0;side<2;side++) for (int j=0;j<len;j+=2) {
                int p=side*(len+1)+j;
                int a=s[p]-'0',b=s[p+1]-'0';
                need(0<=a && a<b && b<n,"bad label");
                Word w=edge[a][b];
                need(bool(base&w)==!side && !((h^base)&w),"invalid exchange");
                h^=w;
            }
            out.push_back(h);
        }
        return out;
    }
};

// Visit size-r subsets of a local edge mask. Stop on the first success.
template<class F>
bool choose(Mask available,int r,F visit) {
    auto go=[&](auto& self,Mask rest,int k,Mask chosen)->bool {
        if (!k) return visit(chosen);
        while (pop(rest)>=k) {
            Mask b=rest&-rest;
            rest^=b;
            if (self(self,rest,k-1,chosen|b)) return true;
        }
        return false;
    };
    return go(go,available,r,0);
}

struct Witness {
    Graph tree[10];
    int root[10]{};
};

struct Half {
    // A local subset of k-1 edges can be a k-tree or fail. Encode
    // every possible rooting in the first case. The empty mask is unseen.
    static constexpr Mask invalid=1u<<10;
    struct Move { uint16_t roots=0, type[9]{}; };
    const Labels& s;
    int top;
    vector<pair<int,int>> endpoints;
    Mask all;
    vector<Move> cache;
    vector<int> slot;
    // For two trees there are at most C(9,2) root sets and 18 requests.
    using PairTable = array<Mask,36>;
    vector<PairTable> pairs;

    Half(const Labels& labels,int k,Word edges):s(labels),top(k) {
        for (int i=0;i<s.n;i++) for (int j=i+1;j<s.n;j++)
            if (edges&s.edge[i][j]) endpoints.emplace_back(i,j);
        need(int(endpoints.size())==k*k/4,"wrong half size");
        all=below(int(endpoints.size()));
        cache.resize(all+1);
        slot.assign(all+1,-1);
    }

    Graph graph(Mask e) const {
        Graph h;
        while (e) {
            auto [u,v]=endpoints[take(e)];
            h.add(u,v);
        }
        return h;
    }

    const Move& classify(Mask e,int k) {
        Move& x=cache[e];
        if (x.roots) return x;
        x.roots=invalid;
        Graph t=graph(e);
        Mask m=t.live();
        if (pop(m)!=k) return x;
        Mask seen=m&-m,todo=seen;
        while (todo) {
            int i=take(todo);
            todo|=t.a[i]&~seen;
            seen|=todo;
        }
        if (seen!=m) return x;
        x.roots=m;
        while (m) {
            int i=take(m);
            x.type[i]=db.id[k].at(rooted(t,i,0));
        }
        return x;
    }

    const PairTable& two(Mask e,int k) {
        if (slot[e]>=0) return pairs[slot[e]];
        slot[e]=int(pairs.size());
        pairs.emplace_back();
        auto& table=pairs.back();
        choose(e,k-3,[&](Mask sub){
            const auto& a=classify(e^sub,k);
            if (a.roots==invalid) return false;
            const auto& b=classify(sub,k-2);
            if (b.roots==invalid) return false;
            for (Mask u=a.roots;u;) {
                int i=take(u);
                for (Mask v=b.roots&~bit(i);v;) {
                    int j=take(v);
                    table[s.index[bit(i)|bit(j)]]|=bit(a.type[i]*db.types[k-2]+b.type[j]);
                }
            }
            return false;
        });
        return table;
    }

    // Add a third tree. Rows are root sets. Each column fixes its type,
    // and one 32-bit mask represents all requests on the two smaller trees.
    void three(Mask e,int k,Mask* table) {
        choose(e,k-1,[&](Mask sub){
            const auto& a=classify(sub,k);
            if (a.roots==invalid) return false;
            const auto& low=two(e^sub,k-2);
            for (Mask roots:s.sets[2]) if (Mask choices=low[s.index[roots]]) {
                for (Mask u=a.roots&~roots;u;) {
                    int i=take(u);
                    table[s.index[roots|bit(i)]*db.types[k]+a.type[i]]|=choices;
                }
            }
            return false;
        });
    }

    vector<MaskList> language() {
        int r=top/2;
        int stride=r<2 ? 1 : db.count(top%2 ? 5 : 4);
        int width=db.count(top)/stride;
        int rows=int(s.sets[r].size());
        vector<Mask> table(rows*width);
        if (!r) table[0]=1;
        if (r==1) {
            const auto& a=classify(all,top);
            if (a.roots!=invalid) for (Mask u=a.roots;u;) {
                int i=take(u);
                table[s.index[bit(i)]*width+a.type[i]]=1;
            }
        }
        if (r==2) copy_n(two(all,top).begin(),rows,table.begin());
        if (r==3) three(all,top,table.data());
        if (r==4) {
            int w=db.types[top-2];
            vector<Mask> lower(s.sets[3].size()*w);
            choose(all,top-1,[&](Mask sub){
                const auto& a=classify(sub,top);
                if (a.roots==invalid) return false;
                fill(lower.begin(),lower.end(),0);
                three(all^sub,top-2,lower.data());
                for (Mask roots:s.sets[3]) {
                    const Mask* src=lower.data()+s.index[roots]*w;
                    for (Mask u=a.roots&~roots;u;) {
                        int i=take(u);
                        int offset=s.index[roots|bit(i)]*width+a.type[i]*w;
                        for (int j=0;j<w;j++) table[offset+j]|=src[j];
                    }
                }
                return false;
            });
        }
        // Transpose. For each request list all attainable root sets.
        vector<MaskList> out(db.count(top));
        for (int j=0;j<rows;j++) for (int i=0;i<width;i++) {
            for (Mask b=table[j*width+i];b;) {
                int index=i*stride+take(b);
                out[index][j/64]|=Word(1)<<(j%64);
            }
        }
        return out;
    }

    // For one specific request, recover the actual tree at every step.
    template<class F>
    bool pack(int k,Mask e,Mask used,const Request& request,Witness& w,const F& finish) {
        if (k<2) return !e && finish(used);
        return choose(e,k-1,[&](Mask sub){
            const auto& a=classify(sub,k);
            if (a.roots==invalid) return false;
            for (Mask u=a.roots&~used;u;) {
                int i=take(u);
                if (a.type[i]!=request[k]) continue;
                if (pack(k-2,e^sub,used|bit(i),request,w,finish)) {
                    w.tree[k]=graph(sub);
                    w.root[k]=i;
                    return true;
                }
            }
            return false;
        });
    }
};

// Replace each first-half list by the set of second-half root sets
// disjoint from at least one of its members.
struct Split {
    vector<MaskList> a,b;
    Split(const Labels& s,Word h) {
        a=Half(s,s.n,h).language();
        b=Half(s,s.n-1,s.full^h).language();
        vector<MaskList> allow(s.sets[s.n/2].size());
        for (Mask x:s.sets[s.n/2]) for (Mask y:s.sets[(s.n-1)/2]) if (!(x&y)) {
            int j=s.index[y];
            allow[s.index[x]][j/64]|=Word(1)<<(j%64);
        }
        for (auto& list:a) {
            MaskList dst{};
            for (int i=0;i<2;i++) for (Word v=list[i];v;v&=v-1) {
                const auto& next=allow.at(64*i+__builtin_ctzll(v));
                dst[0]|=next[0];
                dst[1]|=next[1];
            }
            list=dst;
        }
    }
    static bool meets(const MaskList& p,const MaskList& q) {
        return (p[0]&q[0]) || (p[1]&q[1]);
    }
    Gaps initial() const {
        // Equal lists have identical partners on this split only.
        map<MaskList,vector<int>> x,y;
        for (int i=0;i<int(a.size());i++) x[a[i]].push_back(i);
        for (int i=0;i<int(b.size());i++) y[b[i]].push_back(i);
        vector<pair<MaskList,vector<int>>> columns(y.begin(),y.end());
        Gaps out;
        for (const auto& [p,left]:x) for (const auto& [q,right]:columns)
            if (!meets(p,q)) for (int i:left) for (int j:right) out.emplace_back(i,j);
        return out;
    }
    void cover(Gaps& gaps) const {
        gaps.erase(remove_if(gaps.begin(),gaps.end(),[&](auto ij){
            return meets(a[ij.first],b[ij.second]);
        }),gaps.end());
    }
};

// A common permutation of both halves preserves every successful pair.
// Canonicalize by trying all orders within equal-degree classes.
Word canonical(const Labels& s,Word g) {
    int degree[9]{},order[9];
    for (int i=0;i<s.n;i++) for (int j=0;j<s.n;j++)
        degree[i]+=bool(g&s.edge[i][j]);
    iota(order,order+s.n,0);
    stable_sort(order,order+s.n,[&](int i,int j){return degree[i]>degree[j];});
    Word best=~Word(0);
    auto visit=[&](auto& self,int i)->void {
        if (i==s.n) {
            Word w=0;
            for (int j=0;j<s.n;j++) for (int k=j+1;k<s.n;k++)
                w=2*w+bool(g&s.edge[order[j]][order[k]]);
            best=min(best,w);
            return;
        }
        int end=i+1;
        while (end<s.n && degree[order[end]]==degree[order[i]]) end++;
        do self(self,end); while (next_permutation(order+i,order+end));
    };
    visit(visit,0);
    return best;
}

vector<Word> oneExchange(const Labels& s) {
    vector<Word> out{s.base};
    set<Word> seen{canonical(s,s.base)};
    for (Word x=s.base;x;x&=x-1) for (Word y=s.full^s.base;y;y&=y-1) {
        Word g=s.base^(x&-x)^(y&-y);
        if (seen.insert(canonical(s,g)).second) out.push_back(g);
    }
    return out;
}

[[maybe_unused]] void verify(int n,bool one) {
    const int baseline[]={0,0,0,0,0,3,43,826,22069,461820};
    const int missing[]={0,0,0,0,0,0,0,1,5,69};
    Labels s(n);
    auto masks=one ? oneExchange(s) : s.menu();
    auto gaps=Split(s,s.base).initial();
    Word total=Word(db.count(n))*db.count(n-1);
    cout<<"n="<<n<<" requests="<<total<<" standard_gaps="<<gaps.size()<<flush;
    need(int(gaps.size())==baseline[n],"unexpected baseline");
    for (size_t i=1;i<masks.size() && !gaps.empty();i++) Split(s,masks[i]).cover(gaps);
    cout<<" splits="<<masks.size()<<" remaining="<<gaps.size()<<"\n"<<flush;
    need(int(gaps.size())==(one?missing[n]:0),"unexpected gap count");
}

Code readWord(int k,const string& word) {
    need(int(word.size())==2*k,"wrong tree size");
    vector<int> stack;
    int n=0;
    Graph h;
    for (char c:word) {
        if (c=='(') {
            need(n<k && (n==0 || !stack.empty()),"bad opening parenthesis");
            if (n) h.add(stack.back(),n);
            stack.push_back(n++);
        } else {
            need(c==')' && !stack.empty(),"bad closing parenthesis");
            stack.pop_back();
        }
    }
    need(n==k && stack.empty(),"unbalanced parentheses");
    return rooted(h,0,0);
}

void checkAndPrint(const Labels& s,const Witness& w,const Request& q) {
    Word covered=0;
    Mask roots=0;
    for (int k=1;k<=s.n;k++) {
        const auto& g=w.tree[k];
        int r=w.root[k];
        need(0<=r && r<s.n && !(roots&bit(r)),"bad root");
        roots|=bit(r);
        need(g.edges()==k-1,"bad size");
        if (k>1) {
            need((g.live()&bit(r)) && shape(g,k),"bad tree");
            need(db.id[k].at(rooted(g,r,0))==q[k],"bad request");
        }
        cout<<"T"<<k<<" root "<<r<<" edges";
        for (int i=0;i<g.n;i++) for (Mask b=g.a[i]&below(i);b;) {
            int j=take(b);
            need(i<s.n && !(covered&s.edge[i][j]),"repeated edge");
            covered|=s.edge[i][j];
            cout<<" "<<j<<"-"<<i;
        }
        cout<<"\n";
    }
    need(covered==s.full && roots==below(s.n),"incomplete packing");
}

[[maybe_unused]] void construct(int n,const Request& q) {
    Labels s(n);
    int ordinal=0;
    for (Word h:s.menu()) {
        Half a(s,n,h),b(s,n-1,s.full^h);
        Witness w;
        bool tried[512]{};
        auto last=[&](Mask roots) {
            Mask free=below(n)^roots;
            if (pop(free)!=1) return false;
            w.root[1]=first(free);
            return true;
        };
        auto other=[&](Mask roots) {
            if (tried[roots]) return false;
            tried[roots]=true;
            return b.pack(n-1,b.all,roots,q,w,last);
        };
        if (a.pack(n,a.all,0,q,w,other)) {
            cout<<"Split "<<ordinal<<" (zero is standard)\n";
            checkAndPrint(s,w,q);
            return;
        }
        ordinal++;
    }
    throw runtime_error("no construction");
}

} // namespace

#ifndef ROOTED_MENU_LIBRARY
int main(int argc,char** argv) try {
    string mode=argc>1?argv[1]:"";
    if (argc==1 || (argc==2 && mode=="--one")) {
        for (int n=1;n<=9;n++) verify(n,mode=="--one");
    } else if (mode=="--pack") {
        need(argc<=10,"through order nine only");
        Request q{};
        for (int k=2;k<argc;k++) q[k]=db.id[k].at(readWord(k,argv[k]));
        construct(argc-1,q);
    } else if (mode=="--example" && argc==3) {
        string token=argv[2];
        need(token.size()==1 && token[0]>='1' && token[0]<='9',"bad order");
        int n=token[0]-'0';
        Request q{};
        for (int k=2;k<=n;k++) {
            Graph t;
            for (int j=1;j<k;j++) t.add(k==n ? j-1 : 0,j);
            q[k]=db.id[k].at(rooted(t,k==n ? n/2 : 1,0));
        }
        construct(n,q);
    } else throw runtime_error("usage: rooted_menu [--one | --pack WORD2 ... WORDn | --example n]");
    return 0;
} catch (const exception& e) {
    cerr<<"Rejected: "<<e.what()<<"\n";
    return 1;
}
#endif
