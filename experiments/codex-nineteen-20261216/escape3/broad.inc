struct Trie {
    struct Edge { Mask mask; int next; };
    struct Node {
        vector<Edge> edges;
        int id=-1;
        Arr perm{};
    };
    vector<Node> nodes{1};

    void add(const Graph& g, int id) {
        need(g.n>=14 && g.n<=16 && g.edges()==49,"invalid child");
        for (int i=0;i<7;++i)
            need((g.a[i]&127)==(127^bit(i)) && g.degree(i)==13-i,
                 "invalid clique");
        Arr p{};
        iota(p.begin(),p.end(),0);
        sort(p.begin()+7,p.begin()+g.n,[&](int i,int j){
            if (g.degree(i)!=g.degree(j)) return g.degree(i)>g.degree(j);
            return g.a[i]>g.a[j];
        });
        int cur=0;
        for (int i=7;i<g.n;++i) {
            Mask m=g.a[p[i]];
            need(m && m<128,"invalid independent side");
            int next=-1;
            for (auto e:nodes[cur].edges) if (e.mask==m) next=e.next;
            if (next<0) {
                next=int(nodes.size());
                nodes[cur].edges.push_back({m,next});
                nodes.emplace_back();
            }
            cur=next;
        }
        need(nodes[cur].id<0,"repeated child");
        nodes[cur].id=id;
        nodes[cur].perm=p;
    }
};

// We only need one verified placement per second shape per rectangle.
// This generator can discard candidates but cannot mark a pair covered.
class FindSecond {
    const Graph& host;
    int k;
    const Catalogue& db;
    const Trie& trie;
    Add& check;
    Graph h;
    Arr image{};
    Mask earlier[20]{},allowed[7]{},targets[128]{},neighbors[128]{};

    void offer(const Trie::Node& node, int depth) {
        auto code=shape(h,k);
        if (!code || !check.needed(db.id[k].at(code))) return;
        Arr actual{};
        for (int j=0;j<depth;++j) actual[node.perm[j]]=image[j];
        check.place_second(node.id,actual);
    }

    void rest(int depth, int index, Mask free, int slack, Mask last, int low) {
        const auto& node=trie.nodes[index];
        if (node.id>=0) offer(node,depth);
        for (const auto& e:node.edges) {
            Mask m=e.mask, choices=targets[m]&free;
            if (m==last) choices&=~below(low);
            while (choices) {
                int x=take(choices);
                if (earlier[x]&free) continue;
                int cost=host.degree(x)==pop(m);
                if (cost>slack) continue;
                image[depth]=x;
                Mask cut=neighbors[m];
                h.a[x]^=cut;
                for (Mask b=cut;b;) h.a[take(b)]^=bit(x);
                rest(depth+1,e.next,free^bit(x),slack-cost,m,x+1);
                for (Mask b=cut;b;) h.a[take(b)]^=bit(x);
                h.a[x]^=cut;
            }
        }
    }

    void clique(int j, Mask free, Mask candidates, int slack) {
        if (j==7) {
            h=host;
            targets[0]=free;
            neighbors[0]=0;
            for (int i=0;i<7;++i) {
                int v=image[i];
                h.a[v]&=free;
                for (Mask m=0;m<bit(i);++m) {
                    targets[m+bit(i)]=targets[m]&host.a[v];
                    neighbors[m+bit(i)]=neighbors[m]|bit(v);
                }
            }
            rest(7,0,free,slack,0,0);
            return;
        }
        Mask choices=candidates&allowed[j];
        while (choices) {
            int x=take(choices);
            if (earlier[x]&free) continue;
            int cost=host.degree(x)==13-j;
            if (cost>slack) continue;
            image[j]=x;
            clique(j+1,free^bit(x),candidates&host.a[x],slack-cost);
        }
    }
public:
    FindSecond(const Graph& middle, int size, const Catalogue& trees,
               const Trie& options, Add& reviewer)
        :host(middle),k(size),db(trees),trie(options),check(reviewer) {}
    void run() {
        for (int i=0;i<host.n;++i) {
            for (int j=0;j<i;++j)
                if (!((host.a[i]^host.a[j])&~(bit(i)|bit(j)))) earlier[i]|=bit(j);
            for (int j=0;j<7;++j) if (host.degree(i)>=13-j) allowed[j]|=bit(i);
        }
        clique(0,below(host.n),below(host.n),host.n-k);
    }
};
