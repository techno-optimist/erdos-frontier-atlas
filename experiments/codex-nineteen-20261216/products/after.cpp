// Reopen only the pairs left by the full replay. The host is an explicit
// argument. Neither its identity nor the incoming gaps come from a seed.
#define ATLAS_PRODUCT_LIBRARY
#include "replay.cpp"

namespace products {
struct Tail {
    Catalogue db{19};
    Bank bank;
    Graph root=half(19);
    int workers;
    vector<vector<pair<int,int>>> adj[20]; // partner, slot
    vector<pair<int,int>> pairs;
    vector<unsigned char> open;
    Word tried=0,sent=0,outer=0,inner=0;

    Tail(const string& file,int threads,string which):bank(file),workers(threads) {
        if (which=="changed") { root.erase(0,17); root.add(2,17); }
        else if (which=="third") { root.erase(0,17); root.add(3,17); }
        else need(which=="ordinary","host");
        for (int n:{17,19}) adj[n].resize(db.tree[n].size());
    }
    void init(istream& f) {
        string line;
        int n;
        need(bool(f>>n) && n>0 && n<=500000,"number of gaps");
        for (int slot=0;slot<n;++slot) {
            int i,j;
            need(bool(f>>i>>j),"gap");
            adj[19].at(i).emplace_back(j,slot);
            adj[17].at(j).emplace_back(i,slot);
            pairs.emplace_back(i,j);
        }
        need(bool(getline(f,line)) && line.empty(),"gap delimiter");
        need(set<pair<int,int>>(pairs.begin(),pairs.end()).size()==pairs.size(),"duplicate");
        open.assign(n,1);
    }
    void find(Trial& t) const {
        int k=t.k;
        Words seen((adj[k].size()+63)/64);
        Words wanted((adj[36-k].size()+63)/64);
        auto hit=[&](int i,const Arr& p) {
            if (has(seen,i)) return;
            mark(seen,i);
            bool active=false;
            for (auto [j,slot]:adj[k].at(i)) if (open[slot]) {
                active=true;
                mark(wanted,j);
            }
            if (active) t.a.emplace_back(i,-1,p,t.g.n);
        };
        Embeddings(root,t.g,k,db,hit).run();
        if (!t.a.empty() && !t.strict)
            Inside(db,bank,t.g,36-k,std::move(wanted),t.b).run();
    }
    void credit(Trial& t) {
        ++tried;
        if (t.a.empty() || (!t.strict && t.b.empty())) return;
        Words inside((adj[36-t.k].size()+63)/64);
        for (const auto& w:t.b) {
            validate(t.g,bank.pieces.at(w.destination),w,36-t.k,db);
            mark(inside,w.id);
        }
        auto unused=[&](const Witness& w) {
            bool used=false;
            for (auto [j,slot]:adj[t.k].at(w.id))
                if (open[slot] && (t.strict || has(inside,j))) {
                    open[slot]=0;
                    used=true;
                }
            if (used) validate(root,t.g,w,t.k,db);
            return !used;
        };
        t.a.erase(remove_if(t.a.begin(),t.a.end(),unused),t.a.end());
        if (t.a.empty()) return;
        Replay::emit(t,bank);
        ++sent;
        outer+=t.a.size();
        inner+=t.b.size();
    }
    void batch(vector<Trial>& trials) {
        if (trials.empty()) return;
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
    void run(istream& f) {
        init(f);
        cout<<"N19v1\n";
        vector<Trial> v;
        string line;
        while (getline(f,line)) {
            v.emplace_back(line,root);
            if (v.size()==96) batch(v);
        }
        batch(v);
        need(f.eof() && !f.bad() && tried && cout.put('!').flush(),"incomplete stream");
        ostringstream out;
        out<<"seeds "<<tried<<" products "<<sent<<" outer "<<outer<<" inner "<<inner
           <<" missing "<<count(open.begin(),open.end(),1)<<"\nGAPS\n";
        for (size_t i=0;i<pairs.size();++i)
            if (open[i]) out<<pairs[i].first<<' '<<pairs[i].second<<'\n';
        cerr<<out.str();
    }
};
}

int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    need(argc==4,"usage: after BANK THREADS HOST");
    int threads=stoi(argv[2]);
    need(threads>0 && threads<=64,"threads");
    products::Tail(argv[1],threads,argv[3]).run(cin);
} catch (const exception& e) {
    cerr<<"REJECT "<<e.what()<<'\n';
    return 1;
}
