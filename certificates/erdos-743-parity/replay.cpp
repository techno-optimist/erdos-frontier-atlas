// Positive witness generator for the parity construction. No lower-order
// theorem or graph classifier is needed. See README.md and stream.py.
#include "trees.hpp"
#include <deque>
#include <charconv>
#include <set>

constexpr char labels[]="0123456789ABCDEFGHIJ";

int number(const string& token) {
    unsigned x=0;
    auto end=token.data()+token.size();
    auto r=from_chars(token.data(),end,x);
    need(r.ec==errc{} && r.ptr==end && x<bit(limit),"invalid integer");
    return int(x);
}

struct Edge {
    int child;         // index in level k-2
    string injection;  // child labels in this graph
};

struct State {
    Graph graph;
    bool requested;    // require the whole language here
    vector<vector<Edge>> moves;
    bool full=false;
    int serial=-1;
    State(const Graph& g, bool all, int num):graph(g),requested(all),moves(num) {}
};

// Enumerate embeddings of a proposed child into a parent, labeling each
// arc by the tree LEFT OVER. Use twins only as a search optimization.
template<class Accept>
struct Embeddings {
    const Graph& parent;
    const Graph& b;
    int k;
    const unordered_map<Code,int>& index;
    Accept& accept;
    Graph h;
    Arr where{}, same{};
    array<Mask,limit> eligible{}, earlier{};
    Embeddings(const Graph& a, const Graph& g, int level, const Catalogue& db, Accept& use)
        :parent(a),b(g),k(level),index(db.id[k]),accept(use),h(a) {}

    void visit(int j, Mask used, int slack) {
        if (j==b.n) {
            Code c=shape(h,k);
            if (!c) return;
            accept(index.at(c),where);
            return;
        }
        Mask choices=eligible[j] & ~used;
        for (Mask e=b.a[j] & below(j);e;) choices &= h.a[where[take(e)]];
        if (same[j]) choices &= ~below(where[same[j]-1]+1);
        while (choices) {
            int v=take(choices);
            if (earlier[v] & ~used) continue;
            int rest=slack-(parent.degree(v)==b.degree(j));
            if (rest<0) continue;
            where[j]=v;
            for (Mask e=b.a[j] & below(j);e;) h.erase(v,where[take(e)]);
            visit(j+1,used|bit(v),rest);
            for (Mask e=b.a[j] & below(j);e;) h.add(v,where[take(e)]);
        }
    }
    void run() {
        if (h.n<b.n || h.n<k) return;
        for (int i=0;i<h.n;++i) {
            for (int j=0;j<h.n;++j)
                if (h.degree(j)>=b.degree(i)+(h.n==k)) eligible[i]|=bit(j);
            for (int j=0;j<i;++j) {
                Mask others=~(bit(i)|bit(j));
                if (!((h.a[i]^h.a[j])&others)) earlier[i]|=bit(j);
                if (!((b.a[i]^b.a[j])&others)) same[i]=j+1;
            }
        }
        visit(0,0,h.n-k);
    }
};

// A second, forward search for the small levels. Place a connected initial
// part of a tree, always adding a vertex next to its unique placed parent.
struct Forward {
    Graph h;
    const Graph& t;
    Arr order{}, parent{}, image{};
    array<Mask,limit> eligible{};
    Forward(const Graph& g,const Graph& tree):h(g),t(tree) {
        Mask used=0;
        for (int i=0;i<t.n;++i) {
            int v=-1;
            for (int j=0;j<t.n;++j)
                if (!(used&bit(j)) && (!i||(t.a[j]&used)) &&
                    (v<0 || t.degree(j)>t.degree(v))) v=j;
            order[i]=v;
            if (i) parent[i]=first(t.a[v]&used);
            for (int j=0;j<g.n;++j)
                if (g.degree(j)>=t.degree(v)) eligible[i]|=bit(j);
            used|=bit(v);
        }
    }
    template<class Callback>
    bool visit(int i,Mask used,Callback& accept) {
        if (i==t.n) return accept(h);
        Mask choices=eligible[i]&~used;
        int u=image[parent[i]];
        if (i) choices&=h.a[u];
        // Consecutive leaves with the same parent are interchangeable.
        if (i>=2 && parent[i]==parent[i-1] &&
            t.degree(order[i])==1 && t.degree(order[i-1])==1)
            choices&=~below(image[order[i-1]]+1);
        while (choices) {
            int v=take(choices);
            image[order[i]]=v;
            if (i) h.erase(u,v);
            if (visit(i+1,used|bit(v),accept)) return true;
            if (i) h.add(u,v);
        }
        return false;
    }
};

struct Proof {
    int top;
    Catalogue db;
    deque<State> levels[limit+1];
    map<array<Mask,limit>,int> ids[limit+1];
    int supplied[limit+1]{}, base[limit+1]{};
    vector<vector<int>> selected[limit+1];
    explicit Proof(int k):top(k),db(k) {}

    int add(int k,const Graph& g,bool all) {
        auto& layer=levels[k];
        auto [it,inserted]=ids[k].emplace(g.a,int(layer.size()));
        if (inserted) layer.emplace_back(g,all,int(db.tree[k].size()));
        else if (all) layer[it->second].requested=true;
        return it->second;
    }

    void load(istream& in,const vector<string>& paths) {
        add(0,Graph{},true);
        add(1,Graph{},true);
        string s;
        while (getline(in,s)) {
            if (s.empty() || s[0]=='#') continue;
            istringstream row(s);
            string level, mode;
            need(bool(row>>level>>mode),"incomplete header");
            int k=number(level);
            need(2<=k && k<=top && (mode=="U"||mode=="P"),
                 "bad state header");
            Graph g;
            string token;
            while (row>>token) {
                int v=number(token);
                need(g.n<limit && v, "graph size or isolate");
                g.a[g.n++]=v;
            }
            need(row.eof() && g.n>=k && g.edges()==k*k/4,"state size");
            Arr perm;
            add(k,g.sorted(perm),mode=="U");
        }
        for (int k=0;k<=top;++k) base[k]=int(levels[k].size());
        for (const auto& path:paths) {
            ifstream extra(path);
            need(bool(extra),"cannot open extension");
            while (getline(extra,s)) {
                if (s.empty() || s[0]=='#') continue;
                istringstream row(s);
                string level,mode,token;
                need(bool(row>>level>>mode),"bad extra state");
                int k=number(level);
                need(k>=8 && k<=top && (mode=="U"||mode=="P"),"extra state header");
                Graph g;
                while (row>>token && token!=":") {
                    int v=number(token);
                    need(g.n<limit && v,"extra vertex");
                    g.a[g.n++]=v;
                }
                need(token==":" && g.n>=k && g.edges()==k*k/4,"bad extra graph");
                Arr perm;
                levels[k].emplace_back(g.sorted(perm),mode=="U",int(db.tree[k].size()));
                vector<int> choice;
                while (row>>token) {
                    int z=number(token);
                    need(z<int(levels[k-2].size()),"invalid child");
                    choice.push_back(z);
                }
                need(!choice.empty(),"missing child list");
                selected[k].push_back(std::move(choice));
            }
        }
        for (int k=0;k<=top;++k) {
            supplied[k]=int(levels[k].size());
            need(supplied[k]>0,"empty layer");
        }
        for (int k=top-1;k<=top;++k) {
            auto& root=levels[k].back();
            need(root.requested && root.graph.a==half(k).a,"wrong root");
        }
    }

    // At k<=9 complete each missing suffix directly. Only install arcs of
    // a successful packing. The injection is sufficient to identify all
    // removed edges, including any isolated labels that cease to be used.
    bool pack(int k, const Graph& g, const Arr& word) {
        if (k<2) return g.n==0;
        // The highest host degree is bounded by the sum of the
        // requested maxima and must accommodate each of them.
        int hi=0,lo=0;
        for (int i=k;i>=2;i-=2) {
            const Graph& t=db.tree[i][word[i]];
            int d=0;
            for (int j=0;j<i;++j) d=max(d,t.degree(j));
            hi+=d;
            lo=max(lo,d);
        }
        if (g.degree(0)<lo || g.degree(0)>hi) return false;
        Forward f(g,db.tree[k][word[k]]);
        auto accept=[&](const Graph& rem) {
            Arr perm;
            Graph child=rem.sorted(perm);
            if (!pack(k-2,child,word)) return false;
            int id=add(k-2,child,false);
            auto& row=levels[k][add(k,g,false)].moves[word[k]];
            for (auto& arc:row) if (arc.child==id) return true;
            string image;
            for (int j=0;j<child.n;++j) image+=labels[perm[j]];
            row.push_back({id,image});
            return true;
        };
        return f.visit(0,0,accept);
    }

    void finish(int k,const Graph& g, Arr& word,int i) {
        if (i<2) {
            need(pack(k,g,word),"unsatisfied small packing");
            return;
        }
        for (int t=0;t<int(db.tree[i].size());++t) {
            word[i]=t;
            finish(k,g,word,i-2);
        }
    }

    void generate() {
        for (int k=2;k<=top;++k) {
            for (int j=0;j<supplied[k];++j) {
                auto& state=levels[k][j];
                if (k>=8) {
                    auto inspect=[&](int z) {
                        auto offer=[&](int t,const Arr& where) {
                            auto& row=state.moves[t];
                            if (!row.empty() && (row.back().child==z ||
                                      levels[k-2][row.front().child].requested)) return;
                            string image;
                            for (int i=0;i<levels[k-2][z].graph.n;++i) image+=labels[where[i]];
                            row.push_back({z,image});
                        };
                        Embeddings(state.graph,levels[k-2][z].graph,k,db,offer).run();
                    };
                    if (j<base[k]) {
                        for (int z=0;z<base[k-2];++z) inspect(z);
                    } else {
                        for (int z:selected[k][j-base[k]]) inspect(z);
                    }
                }
                if (k<=9 && state.requested) {
                    Arr word{};
                    for (int t=0;t<int(state.moves.size());++t) {
                        // Only the declared universal levels six and seven
                        // participate in these direct small shortcuts.
                        bool ready=false;
                        for (const auto& arc:state.moves[t])
                            if (levels[k-2][arc.child].requested) ready=true;
                        if (ready) continue;
                        word[k]=t;
                        finish(k,state.graph,word,k-2);
                    }
                }
            }
        }
    }

    // Language union. A different current state may be used for every
    // possible suffix. No independence assumption about those choices.
    bool covers(int k,const vector<int>& active) {
        if (active.empty()) return false;
        if (k<2) return true;
        for (int u:active) if (levels[k][u].full) return true;
        vector<int> next;
        for (int t=0;t<int(db.tree[k].size());++t) {
            next.clear();
            bool done=false;
            for (int u:active) {
                for (const Edge& e:levels[k][u].moves[t]) {
                    if (levels[k-2][e.child].full) { done=true; break; }
                    next.push_back(e.child);
                }
                if (done) break;
            }
            if (!done && !covers(k-2,next)) return false;
        }
        return true;
    }

    // Reduce the stream for larger instances. For each first shape, keep
    // the first continuation to a full grandchild for each second shape.
    // Where none is immediate, retain every relevant alternative. A graph
    // can be reached from many first shapes, so take the UNION of its needs.
    void trim(int k) {
        using Words=vector<uint64_t>;
        auto& layer=levels[k-2];
        int n=int(db.tree[k-2].size()), w=(n+63)/64;
        vector<Words> ready(layer.size(),Words(w)),keep=ready;
        Words all(w,~uint64_t(0));
        if (n%64) all.back()=(uint64_t(1)<<(n%64))-1;
        for (int z=0;z<int(layer.size());++z) {
            if (layer[z].requested) keep[z]=all;
            for (int t=0;t<n;++t) for (const auto& e:layer[z].moves[t]) {
                if (levels[k-4][e.child].full) {
                    ready[z][t/64]|=uint64_t(1)<<(t%64);
                    break;
                }
            }
        }
        for (auto& row:levels[k].back().moves) {
            Words left=all;
            vector<char> used(row.size());
            for (int i=0;i<int(row.size());++i) {
                int z=row[i].child;
                bool finished=true;
                for (int j=0;j<w;++j) {
                    auto hit=left[j]&ready[z][j];
                    if (hit) { used[i]=1; keep[z][j]|=hit; left[j]^=hit; }
                    if (left[j]) finished=false;
                }
                if (finished) break;
            }
            for (int j=0;j<w;++j) for (auto b=left[j];b;b&=b-1) {
                int bit=__builtin_ctzll(b);
                for (int i=0;i<int(row.size());++i) {
                    int z=row[i].child;
                    if (layer[z].moves[64*j+bit].empty()) continue;
                    keep[z][j]|=uint64_t(1)<<bit;
                    used[i]=1;
                }
            }
            int r=0;
            for (int i=0;i<int(row.size());++i) if (used[i]) {
                if (i!=r) swap(row[i],row[r]);
                ++r;
            }
            row.resize(r);
        }
        for (int z=0;z<int(layer.size());++z) for (int j=0;j<n;++j)
            if (!((keep[z][j/64]>>(j%64))&1))
                vector<Edge>().swap(layer[z].moves[j]);
    }

    void check() {
        int serial=0;
        for (int k=0;k<=top;++k) {
            if (k+2>=16 && k+2<=top && k+2>=top-1) trim(k+2);
            int full=0;
            long long arcs=0;
            for (int i=0;i<int(levels[k].size());++i) {
                auto& state=levels[k][i];
                state.serial=serial++;
                state.full=covers(k,{i});
                if (state.requested && !state.full)
                    throw runtime_error("incomplete at order "+to_string(k)+", state "+to_string(i));
                full+=state.full;
                for (auto& row:state.moves) {
                    auto it=find_if(row.begin(),row.end(),[&](const Edge& e) {
                        return levels[k-2][e.child].full;
                    });
                    if (it!=row.end()) {
                        iter_swap(row.begin(),it);
                        row.resize(1);
                    }
                    arcs+=row.size();
                }
            }
            cerr<<"k "<<k<<", shapes "<<(k>=2?db.tree[k].size():0)
                <<", graphs "<<levels[k].size()<<", full "<<full<<", arcs "<<arcs<<"\n";
        }
    }

    void write(ostream& out) {
        for (int k=0;k<=top;++k) for (auto& state:levels[k]) {
            out<<"G "<<k;
            for (int i=0;i<state.graph.n;++i) out<<" "<<state.graph.a[i];
            out<<"\n";
            for (auto& row:state.moves) for (auto& e:row) {
                int child=levels[k-2][e.child].serial;
                out<<child<<" "<<(e.injection.empty()?"-":e.injection)<<"\n";
            }
        }
    }
};

#ifndef PARITY_LIBRARY
int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    bool emit=argc>1 && string(argv[argc-1])=="--emit";
    need(argc>=3+emit,"usage: replay ORDER HOSTS.txt [EXTRA.txt ...] [--emit]");
    int k=number(argv[1]);
    need(k>=10 && k<=18,"order outside supported range");
    ifstream data(argv[2]);
    need(bool(data),"cannot read host list");
    Proof p(k);
    p.load(data,vector<string>(argv+3,argv+argc-emit));
    p.generate();
    p.check();
    if (emit) p.write(cout);
    return 0;
} catch (const exception& e) {
    cerr<<"Rejected: "<<e.what()<<"\n";
    return 1;
}
#endif
