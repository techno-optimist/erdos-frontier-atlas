// Positive witness generator for the join of one vertex and H_15.
// Build with -I pointing at certificates/erdos-743-parity.
#define PARITY_LIBRARY
#include "replay.cpp"
#include "upper.hpp"

using List = vector<int>;

Graph joint() {
    Graph root = half(17);
    root.erase(0,16);
    root.n = 16;
    return root;
}

// A parent word records incident edges. The checker reconstructs the
// trees from edge differences independently of these words.
void subtract(Graph& mid, const string& word) {
    need(word.size()==16,"wrong word length");
    for (int i=0;i<16;++i) if (word[i]!='-') {
        int j=int(find(labels,labels+16,word[i])-labels);
        need(j<16,"invalid tree label");
        if (i==j) continue;
        need(mid.a[i]&bit(j),"missing parent edge");
        mid.erase(i,j);
    }
}

struct Extra {
    struct Split {
        int index;
        Graph large;
        string image;
    };
    vector<Split> splits;
    vector<pair<Graph,List>> work[2];

    void load(istream& in, Proof& p) {
        List next;
        for (int z=0;z<int(p.levels[11].size());++z)
            if (p.levels[11][z].requested) next.push_back(z);
        string line;
        while (getline(in,line)) {
            if (line.empty() || line[0]=='#') continue;
            istringstream row(line);
            string word,token;
            need(bool(row>>word),"empty row");
            Graph mid=joint();
            Arr order;
            if (word=="D") {
                string a,b;
                need(bool(row>>a>>b) && !(row>>token),"bad direct words");
                subtract(mid,a);
                Graph large=joint();
                for (int i=0;i<16;++i) large.a[i]^=mid.a[i];
                subtract(mid,b);
                Graph child=mid.sorted(order);
                need(child.n>=13 && child.edges()==42,"invalid new endpoint");
                string image;
                for (int i=0;i<child.n;++i) image+=labels[order[i]];
                splits.push_back({int(p.levels[13].size()),large,image});
                // Append a partial level-13 block. The ordinary generator
                // will find its moves to known level-11 blocks.
                p.levels[13].emplace_back(child,false,p.db.tree[13].size());
                p.selected[13].push_back(next);
                ++p.supplied[13];
            } else {
                subtract(mid,word);
                List children;
                while (row>>token) children.push_back(number(token));
                need(!children.empty(),"missing child");
                work[mid.edges()==57].emplace_back(mid.sorted(order),children);
            }
        }
    }
};

struct Projection {
    const Catalogue& db;
    const deque<State>& lower;
    const Graph root = joint();
    Grid fwd, rev;
    Hits large, small;
    bool backwards = false;
    ostream& output;

    Projection(const Catalogue& all, const deque<State>& layer, ostream& out)
        :db(all), lower(layer), fwd(int(all.tree[16].size()),int(all.tree[15].size())),
         rev(fwd.c,fwd.r), large(fwd.r), small(fwd.c), output(out) {}

    Grid& current() { return backwards ? rev : fwd; }

    // The factors of a rectangle are all embeddings leaving a particular
    // first shape, and all available second shapes in that same midpoint.
    // As in upper.hpp we only need one witness for each factor entry.
    void offer(const Graph& mid, const List& choices) {
        int first = root.edges() - mid.edges() + 1;
        need(first==16 || first==15,"wrong intermediate size");
        int second = 31-first;
        if (backwards != (first==15)) {
            auto& old = current();
            backwards = !backwards;
            current().transpose(old);
        }
        Grid& grid = current();
        Hits& a = backwards ? small : large;
        Hits& b = backwards ? large : small;
        a.clear();
        b.clear();
        auto record = [&](int t,const Arr& image) {
            if (grid.left[t]) a.save(t,0,image,mid.n);
        };
        Embeddings(root,mid,first,db,record).run();
        if (a.active.empty()) return;

        vector<Word> columns(grid.w), kept(grid.w);
        if (choices.empty()) {
            need(mid.a==half(15).a,"invalid shortcut");
            fill(columns.begin(),columns.end(),~Word(0));
            if (grid.c%64) columns.back()=(Word(1)<<(grid.c%64))-1;
        }
        for (int z:choices) {
            const State& end = lower.at(z);
            need(end.full,"nonuniversal rectangle endpoint");
            auto save = [&](int t,const Arr& image) {
                b.save(t,end.serial,image,end.graph.n);
                columns[t/64] |= Word(1)<<(t%64);
            };
            Embeddings(mid,end.graph,second,db,save).run();
        }
        bool written=false;
        for (int i:a.active) {
            int gain=0;
            for (int j=0;j<grid.w;++j) {
                Word& done=grid.covered[i*grid.w+j];
                Word fresh=columns[j]&~done;
                kept[j]|=fresh;
                gain+=__builtin_popcountll(fresh);
                done|=fresh;
            }
            if (!gain) continue;
            grid.left[i]-=gain;
            grid.open-=gain;
            if (!written) {
                output<<(choices.empty() ? "H " : "M ")<<first;
                for (int x=0;x<mid.n;++x) output<<" "<<mid.a[x];
                output<<"\n";
                written=true;
            }
            output<<"A "<<a.arc[i].image<<"\n";
        }
        for (int i:b.active) if ((kept[i/64]>>(i%64))&1)
            output<<"B "<<b.arc[i].child<<" "<<b.arc[i].image<<"\n";
    }

    void project(istream& in) {
        string line;
        while (getline(in,line)) {
            if (line.empty() || line[0]=='#') continue;
            if (line=="H") {
                offer(half(15),{});
                continue;
            }
            istringstream row(line);
            string token;
            Graph mid;
            while (row>>token && token!=":") {
                need(mid.n<17,"oversized intermediate");
                mid.a[mid.n++]=number(token);
            }
            need(token==":","missing child list");
            List children;
            while (row>>token) children.push_back(number(token));
            need(!children.empty(),"empty child list");
            if (mid.edges()==56) {
                if (mid.n<=16) offer(mid,children);
            } else {
                need(mid.edges()==58,"unknown rectangle orientation");
                // In a reverse move the forced leaf belongs to the second
                // tree. Try stripping each leaf of the old midpoint.
                set<array<Mask,limit>> seen;
                for (int i=0;i<mid.n;++i) if (mid.degree(i)==1) {
                    Graph smaller=mid;
                    smaller.erase(i,first(smaller.a[i]));
                    Arr labels;
                    smaller=smaller.sorted(labels);
                    if (smaller.n==16 && seen.insert(smaller.a).second)
                        offer(smaller,children);
                }
            }
        }
    }

    void direct(istream& in) {
        string line;
        while (getline(in,line)) {
            if (line.empty() || line[0]=='#') continue;
            istringstream row(line);
            string id,image,token;
            need(bool(row>>id>>image),"malformed split");
            Graph large;
            while (row>>token) {
                need(large.n<17,"too many split masks");
                large.a[large.n++]=number(token);
            }
            need(large.n==17 && large.a[16]==1 && (large.a[0]&bit(16)),
                 "expected the forced pendant edge");
            large.erase(0,16);
            output<<"D "<<lower.at(number(id)).serial<<" "<<image;
            for (int i=0;i<16;++i) output<<" "<<large.a[i];
            output<<"\n";
        }
    }
};

int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    need(argc==6,"usage: projection HOSTS EXTRA RECTANGLES SPLITS SUPPLEMENT");
    ifstream base(argv[1]), routes(argv[3]), splits(argv[4]), extra(argv[5]);
    need(base && routes && splits && extra,"missing input");
    Proof p(15);
    p.load(base,{argv[2]});
    Extra add;
    add.load(extra,p);
    p.generate();
    p.check();
    p.write(cout);
    cout<<"JOINT\n";
    Catalogue db(16);
    Projection cover(db,p.levels[13],cout);
    cover.project(routes);
    for (const auto& group:add.work)
        for (const auto& request:group) cover.offer(request.first,request.second);
    cover.direct(splits);
    for (const auto& s:add.splits) {
        cout<<"D "<<p.levels[13].at(s.index).serial<<" "<<s.image;
        for (int i=0;i<16;++i) cout<<" "<<s.large.a[i];
        cout<<"\n";
    }
    return 0;
} catch (const exception& e) {
    cerr<<"Rejected: "<<e.what()<<"\n";
    return 1;
}
