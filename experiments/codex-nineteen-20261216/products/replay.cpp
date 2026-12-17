// Positive product replay. Build as C++17 with threads.
// An optional binary stream carries actual injections to independent.cpp.
#define PARITY_LIBRARY
#include "../../../certificates/erdos-743-parity/replay.cpp"
#include "images.hpp"
#include <atomic>
#include <thread>
#include <string_view>

namespace products {
struct Trial {
    string word;
    Graph g;
    int k;
    List a,b;
    bool strict;
    explicit Trial(const string& s,Graph h=half(19)):word(s) {
        need(s.size()==19,"wrong seed length");
        Graph tree;
        int roots=0;
        k=0;
        for (int i=0;i<19;++i) if (s[i]!='-') {
            ++k;
            auto j=string_view(labels,19).find(s[i]);
            need(j<19 && s[j]!='-',"bad parent");
            if (i==int(j)) { ++roots; continue; }
            need(h.a[i]&bit(j),"unavailable edge");
            h.erase(i,j);
            tree.add(i,j);
        }
        need((k==19 || k==17) && roots==1 && tree.edges()==k-1 && shape(tree,k),
             "bad seed tree");
        Arr p;
        g=h.sorted(p);
        strict=g.a==half(17).a;
    }
};

// The trie prunes witness discovery only. Subtract the proposed image
// from a fresh copy and recover the remainder shape before crediting it.
void validate(const Graph& parent,const Graph& child,const Witness& w,int k,const Catalogue& db) {
    Graph h=parent;
    Mask used=0;
    for (int i=0;i<child.n;++i) {
        int v=w.image[i];
        if (v>=parent.n || (used&bit(v))) throw runtime_error("bad injection");
        used|=bit(v);
        for (Mask m=child.a[i]&below(i);m;) {
            int u=w.image[take(m)];
            if (!(h.a[v]&bit(u))) throw runtime_error("image not a subgraph");
            h.erase(v,u);
        }
    }
    Code c=shape(h,k);
    if (!c || db.id[k].at(c)!=w.id) throw runtime_error("wrong tree");
}

struct Replay {
    Catalogue db{19};
    Bank bank;
    Grid grid{317955,48629};
    Graph root=half(19);
    int orientation=19,workers;
    bool trace,prefixes;
    Word mark1=278269,mark2=515165;
    Word products=0,firsts=0,seconds=0,tried=0;
    Replay(string path,int workers,bool trace,bool prefixes):
        bank(path),workers(workers),trace(trace),prefixes(prefixes) {
        need(db.tree[19].size()==317955 && db.tree[17].size()==48629,"catalogue size");
        // Separate proof of the twelve high-degree columns.
        Words preset(grid.count());
        for (int i=0;i<48629;++i)
            for (int j=0;j<17;++j) if (db.tree[17][i].degree(j)>=13) mark(preset,i);
        for (int i=0;i<317955;++i) grid.add(i,preset);
        need(grid.missing()==Word(317955)*(48629-12),"preset count");
        if (trace) cout<<(prefixes?"N19v2\n":"N19v1\n");
    }

    void find(Trial& r) const {
        Words seen((grid.height()+63)/64);
        auto hit=[&](int i,const Arr& p) {
            if (has(seen,i) || !grid.active(i)) return;
            mark(seen,i);
            r.a.emplace_back(i,-1,p,r.g.n);
        };
        Embeddings(root,r.g,r.k,db,hit).run();
        if (r.a.empty() || r.strict) return;
        Words wanted(grid.count());
        for (const auto& w:r.a) grid.ask(w.id,wanted);
        Inside(db,bank,r.g,36-r.k,std::move(wanted),r.b).run();
    }

    static void emit(const Trial& r,const Bank& bank) {
        cout.put(r.strict?'H':r.k==19?'X':'Y');
        if (!r.strict) {
            cout.put(char(r.g.n));
            for (int i=0;i<r.g.n;++i)
                for (int shift=0;shift<24;shift+=8) cout.put(char(r.g.a[i]>>shift));
        }
        for (const auto& w:r.a) {
            cout.put('A');
            cout.write(reinterpret_cast<const char*>(w.image.data()),r.g.n);
        }
        for (const auto& w:r.b) {
            cout.put('B');
            cout.put(char(w.destination));
            cout.put(char(w.destination>>8));
            cout.write(reinterpret_cast<const char*>(w.image.data()),bank.pieces[w.destination].n);
        }
        cout.put('.');
        if (!cout) throw runtime_error("stream write");
    }

    void credit(Trial& r) {
        ++tried;
        if (r.a.empty() || (!r.strict && r.b.empty())) return;
        Words wanted(grid.count()),covered(grid.count());
        for (const auto& w:r.a) grid.ask(w.id,wanted);
        if (r.strict) covered=wanted;
        else {
            auto already_covered=[&](const Witness& w){return !has(wanted,w.id);};
            r.b.erase(remove_if(r.b.begin(),r.b.end(),already_covered),r.b.end());
            if (r.b.empty()) return;
            for (const auto& w:r.b) {
                validate(r.g,bank.pieces.at(w.destination),w,36-r.k,db);
                mark(covered,w.id);
            }
        }
        auto redundant=[&](const Witness& w) {
            if (!grid.add(w.id,covered)) return true;
            validate(root,r.g,w,r.k,db);
            return false;
        };
        r.a.erase(remove_if(r.a.begin(),r.a.end(),redundant),r.a.end());
        if (r.a.empty()) return;
        ++products;
        firsts+=r.a.size();
        seconds+=r.b.size();
        if (trace) emit(r,bank);
    }

    void batch(vector<Trial>& trials) {
        if (trials.empty()) return;
        int k=trials.front().k;
        if (k!=orientation) { grid.flip(); orientation=k; }
        // All workers read the same snapshot. Only the main thread commits
        // the results, in file order, and filters any overlap inside the batch.
        atomic<size_t> next{0};
        vector<exception_ptr> errors(workers);
        auto work=[&](int j) {
            try {
                for (size_t i=next++;i<trials.size();i=next++) find(trials[i]);
            } catch (...) { errors[j]=current_exception(); }
        };
        vector<thread> threads;
        for (int i=1;i<workers;++i) threads.emplace_back(work,i);
        work(0);
        for (auto& worker:threads) worker.join();
        for (auto error:errors) if (error) rethrow_exception(error);
        for (auto& r:trials) credit(r);
        trials.clear();
    }
    void stats() const {
        cerr<<"seeds "<<tried<<" products "<<products<<" outer "<<firsts<<" inner "<<seconds
            <<" missing "<<grid.missing()<<endl;
    }
    void run(istream& f) {
        string line;
        vector<Trial> trials;
        while (getline(f,line)) {
            Trial r(line);
            if (!trials.empty() && (trials.front().k!=r.k || trials.size()>=128)) batch(trials);
            trials.push_back(std::move(r));
            Word size=tried+trials.size();
            bool snapshot=prefixes && (size==mark1 || size==mark2);
            if (snapshot || size%10000==0) {
                batch(trials);
                stats();
                if (snapshot && trace) cout.put('|');
            }
        }
        batch(trials);
        need(f.eof() && !f.bad() && tried,"bad seed file");
        need(!prefixes || tried>=mark2,"missing checkpoint");
        if (trace) need(bool(cout.put('!').flush()),"proof output");
        stats();
        int rows=grid.full_rows(),cols=grid.full_cols();
        if (orientation==17) swap(rows,cols);
        cerr<<"complete rows "<<rows<<" columns "<<cols
            <<" certified pairs "<<Word(317955)*48629-grid.missing()<<endl;
    }
};

template<class F>
void gaps_of(const Grid& grid,int k,F emit) {
    for (int i=0;i<grid.height();++i) if (grid.active(i)) {
        Words mask(grid.count());
        grid.ask(i,mask);
        for (int j=0;j<int(mask.size());++j) for (auto b=mask[j];b;b&=b-1) {
            int t=64*j+__builtin_ctzll(b);
            emit(k==19?i:t,k==19?t:i);
        }
    }
}

void tests() {
    Grid grid(193,129);
    for (int i=0;i<193;++i) {
        Words need(3);
        for (int j=0;j<129;++j) if ((13*i+7*j)%11<4) mark(need,j);
        grid.add(i,need);
        if (grid.add(i,need)) throw runtime_error("double count");
    }
    for (int pass=0;pass<2;++pass) {
        grid.flip();
        vector<bool> seen(193*129);
        gaps_of(grid,pass?19:17,[&](int i,int j) {
            need(i>=0 && i<193 && j>=0 && j<129 && !seen[129*i+j],"invalid gap");
            seen[129*i+j]=true;
        });
        for (int i=0;i<193;++i) for (int j=0;j<129;++j)
            need(seen[129*i+j]==((13*i+7*j)%11>=4),"gap test");
        for (int i=0;i<193;++i) for (int j=0;j<129;++j)
            need(grid.missing(pass?i:j,pass?j:i)==((13*i+7*j)%11>=4),"transpose test");
    }
    string s="0HGFEDCBA8765432100";
    need(Trial(s).strict,"strict seed");
    for (auto bad:{s.substr(1),s+"A","-"+s.substr(1),"0I"+s.substr(2),"1"+s.substr(1)}) {
        bool rejected=false;
        try { Trial test(bad); }
        catch (const runtime_error&) { rejected=true; }
        need(rejected,"bad seed accepted");
    }
    cerr<<"PASS seed and overlap controls"<<endl;
}
}

#ifndef ATLAS_PRODUCT_LIBRARY
int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    products::tests();
    if (argc==2 && string(argv[1])=="--controls") return 0;
    if (argc==3 && string(argv[1])=="--words") {
        products::Bank bank(argv[2]);
        string line;
        size_t a=0,b=0;
        while (getline(cin,line)) {
            products::Trial trial(line);
            if (trial.k==19) ++a;
            else ++b;
        }
        need(cin.eof() && !cin.bad() && a+b,"bad input");
        cerr<<"PASS "<<bank.pieces.size()<<" destinations, "<<a<<" 19-first, "
            <<b<<" 17-first seed trees"<<endl;
        return 0;
    }
    need(argc>=4,"usage: replay BANK SEEDS THREADS [--stream] [--gaps] [--prefixes | --marks A B]");
    bool stream=false,prefixes=false,gaps=false;
    int a=0,b=0;
    for (int i=4;i<argc;++i) {
        if (string(argv[i])=="--stream") stream=true;
        else if (string(argv[i])=="--gaps") gaps=true;
        else if (!prefixes && string(argv[i])=="--prefixes") prefixes=true;
        else if (!prefixes && string(argv[i])=="--marks" && i+2<argc) {
            a=number(argv[++i]);
            b=number(argv[++i]);
            need(a>0 && b>a,"invalid checkpoint order");
            prefixes=true;
        }
        else throw runtime_error("unknown argument");
    }
    int workers=number(argv[3]);
    need(workers>0 && workers<=64,"thread count");
    products::Replay replay(argv[1],workers,stream,prefixes);
    if (a) { replay.mark1=a; replay.mark2=b; }
    if (string(argv[2])=="-") replay.run(cin);
    else {
        ifstream file(argv[2]);
        need(bool(file),"missing seed file");
        replay.run(file);
    }
    if (gaps) {
        auto& grid=replay.grid;
        need(grid.missing()<=500000,"too many gaps for a sparse report");
        ostringstream out;
        out<<"GAPS\n";
        products::gaps_of(grid,replay.orientation,[&](int x,int y) {
            out<<x<<' '<<y<<'\n';
        });
        cerr<<out.str();
    }
} catch (const exception& e) {
    cerr<<"REJECT "<<e.what()<<'\n';
    return 1;
}
#endif
