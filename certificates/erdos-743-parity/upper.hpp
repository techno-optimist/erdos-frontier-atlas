// Grouped witnesses for the two largest requested trees. Each intermediate
// graph certifies a Cartesian product. Reversing the order is allowed.
#pragma once
using Word = uint64_t;

struct Hits {
    struct Entry { int child=-1; string image; };
    vector<Entry> arc;
    vector<int> active;
    explicit Hits(int size):arc(size) {}
    void save(int t,int child,const Arr& where,int n) {
        auto& e=arc[t];
        if (e.child>=0) return;
        e.child=child;
        for (int i=0;i<n;++i) e.image+=labels[where[i]];
        active.push_back(t);
    }
    void clear() {
        for (int t:active) {
            arc[t].child=-1;
            arc[t].image.clear();
        }
        active.clear();
    }
};

struct Grid {
    int r,c,w;
    vector<Word> covered;
    vector<int> left;
    long long open;
    Grid(int nr,int nc):r(nr),c(nc),w((c+63)/64),covered(r*w),left(r,c),open(1LL*r*c) {}
    void transpose(const Grid& other) {
        need(r==other.c && c==other.r,"incompatible grid");
        fill(covered.begin(),covered.end(),~Word(0));
        fill(left.begin(),left.end(),0);
        open=0;
        for (int i=0;i<other.r;++i) if (other.left[i])
            for (int k=0;k<other.w;++k)
                for (auto m=~other.covered[i*other.w+k];m;m&=m-1) {
                    int j=64*k+__builtin_ctzll(m);
                    if (j>=r) continue;
                    covered[j*w+i/64]&=~(Word(1)<<(i%64));
                    ++left[j];
                    ++open;
                }
        need(open==other.open,"transpose count");
    }
};

struct Rectangles {
    int top;
    const Catalogue& db;
    const deque<State>& lower;
    Graph root;
    Grid fwd,rev;
    Hits large,small;
    bool backwards=false;
    long long emitted=0,first=0,second=0;
    Rectangles(int k,const Catalogue& cat,const deque<State>& states)
        :top(k),db(cat),lower(states),root(half(k)),
         fwd(int(db.tree[k].size()),int(db.tree[k-2].size())),rev(fwd.c,fwd.r),
         large(fwd.r),small(fwd.c) {}
    Grid& current() { return backwards?rev:fwd; }
    // k is the order of the tree removed first, j of the tree removed second.
    void visit(const Graph& middle,const vector<int>& choices,ostream& out) {
        int size=middle.edges();
        int k=root.edges()-size+1,j=size-(top-4)*(top-4)/4+1;
        need((k==top && j==top-2)||(k==top-2 && j==top),"wrong intermediate size");
        if ((k!=top)!=backwards) {
            auto& old=current();
            backwards=!backwards;
            current().transpose(old);
        }
        Grid& grid=current();
        Hits& a=backwards?small:large;
        Hits& b=backwards?large:small;
        a.clear();
        b.clear();
        auto offer=[&](int t,const Arr& image) {
            if (grid.left[t]) a.save(t,0,image,middle.n);
        };
        Embeddings(root,middle,k,db,offer).run();
        if (a.active.empty()) return;

        // The base H_(top-2) has already been certified as a root.
        bool base=choices.empty();
        vector<Word> cols(grid.w);
        if (base) {
            need(k==top && middle.a==half(j).a,"invalid base shortcut");
            fill(cols.begin(),cols.end(),~Word(0));
            if (grid.c%64) cols.back()=(Word(1)<<(grid.c%64))-1;
        }
        for (int z:choices) {
            const State& child=lower.at(z);
            need(child.full,"expected universal lower state");
            auto collect=[&](int t,const Arr& image) {
                if (b.arc[t].child>=0) return;
                b.save(t,child.serial,image,child.graph.n);
                cols[t/64]|=Word(1)<<(t%64);
            };
            Embeddings(middle,child.graph,j,db,collect).run();
        }
        vector<Word> kept(grid.w);
        bool written=false;
        for (int i:a.active) {
            int gain=0;
            for (int l=0;l<grid.w;++l) {
                Word& v=grid.covered[i*grid.w+l];
                auto fresh=cols[l]&~v;
                kept[l]|=fresh;
                gain+=__builtin_popcountll(fresh);
                v|=fresh;
            }
            if (!gain) continue;
            grid.left[i]-=gain;
            grid.open-=gain;
            if (!written) {
                out<<(base?"H ":"M ")<<k;
                for (int v=0;v<middle.n;++v) out<<" "<<middle.a[v];
                out<<"\n";
                written=true;
                ++emitted;
            }
            out<<"A "<<a.arc[i].image<<"\n";
            ++first;
        }
        for (int i:b.active) if ((kept[i/64]>>(i%64))&1) {
            out<<"B "<<b.arc[i].child<<" "<<b.arc[i].image<<"\n";
            ++second;
        }
    }
    void expand(istream& in,ostream& out) {
        string line;
        while (getline(in,line)) {
            if (line.empty() || line[0]=='#') continue;
            if (line=="H") { visit(half(top-2),{},out); continue; }
            istringstream row(line);
            string token;
            Graph middle;
            while (row>>token && token!=":") {
                int v=number(token);
                need(middle.n<top && v,"invalid middle label");
                middle.a[middle.n++]=v;
            }
            need(token==":","missing separator");
            vector<int> children;
            while (row>>token) children.push_back(number(token));
            need(!children.empty(),"missing targets");
            visit(middle,children,out);
        }
    }
};
