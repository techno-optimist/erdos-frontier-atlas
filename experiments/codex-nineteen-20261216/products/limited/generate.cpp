// Emit the same positive injections as the large product replay.
// Keep a matrix only on the two specified families.
#define ATLAS_PRODUCT_LIBRARY
#include "../replay.cpp"
#include <memory>

namespace products {
struct Section {
    Catalogue db{19};
    Bank bank;
    Graph root=half(19);
    // rank maps a full catalogue id into the restricted catalogue.
    vector<int> rank[20],ids[20];
    int orientation=19;
    unique_ptr<Grid> grid;
    int workers;
    Word outer=0,inner=0,sent=0,tried=0;

    Section(const string& path,int bound,int threads):bank(path),workers(threads) {
        for (int k:{19,17}) {
            for (int i=0;i<int(db.tree[k].size());++i) {
                int leaves=0,degree=0,hubs=0;
                for (int v=0;v<k;++v) {
                    int d=db.tree[k][i].degree(v);
                    degree=max(degree,d);
                    leaves+=d==1;
                    hubs+=d>=3;
                }
                bool spider=hubs<=1 && (k==19 || degree<13);
                if (bound<0 ? spider : bound==0 ? degree<=3 : leaves<=bound) {
                    rank[k].push_back(int(ids[k].size()));
                    ids[k].push_back(i);
                } else rank[k].push_back(-1);
            }
        }
        grid=make_unique<Grid>(ids[19].size(),ids[17].size());
        cerr<<"dimensions "<<ids[19].size()<<" "<<ids[17].size()<<endl;
    }

    void find(Trial& t) const {
        const int k=t.k;
        Words seen((grid->height()+63)/64);
        auto hit=[&](int i,const Arr& p) {
            int j=rank[k].at(i);
            if (j<0 || has(seen,j) || !grid->active(j)) return;
            mark(seen,j);
            t.a.emplace_back(i,-1,p,t.g.n);
        };
        Embeddings(root,t.g,k,db,hit).run();
        if (t.a.empty() || t.strict) return;
        Words requests(grid->count());
        for (const auto& w:t.a) grid->ask(rank[k].at(w.id),requests);
        Words full((db.tree[36-k].size()+63)/64);
        for (int i=0;i<int(ids[36-k].size());++i)
            if (has(requests,i)) mark(full,ids[36-k][i]);
        Inside(db,bank,t.g,36-k,std::move(full),t.b).run();
    }

    void credit(Trial& t) {
        ++tried;
        if (t.a.empty() || (!t.strict && t.b.empty())) return;
        int k=t.k;
        Words requested(grid->count()),covered(grid->count());
        for (const auto& w:t.a) grid->ask(rank[k].at(w.id),requested);
        if (t.strict) covered=requested;
        else {
            auto omit=[&](const Witness& w) {
                int j=rank[36-k].at(w.id);
                need(j>=0,"outside the selected family");
                if (!has(requested,j)) return true;
                validate(t.g,bank.pieces.at(w.destination),w,36-k,db);
                mark(covered,j);
                return false;
            };
            t.b.erase(remove_if(t.b.begin(),t.b.end(),omit),t.b.end());
            if (t.b.empty()) return;
        }
        auto unused=[&](const Witness& w) {
            if (!grid->add(rank[k].at(w.id),covered)) return true;
            validate(root,t.g,w,k,db);
            return false;
        };
        t.a.erase(remove_if(t.a.begin(),t.a.end(),unused),t.a.end());
        if (t.a.empty()) return;
        Replay::emit(t,bank);
        outer+=t.a.size();
        inner+=t.b.size();
        ++sent;
    }

    void batch(vector<Trial>& trials) {
        if (trials.empty()) return;
        int k=trials.front().k;
        if (k!=orientation) { grid->flip(); orientation=k; }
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
    void run(istream& f,bool report) {
        cout<<"N19v1\n";
        vector<Trial> batch_data;
        string line;
        while (getline(f,line)) {
            Trial t(line);
            if (!batch_data.empty() &&
                (batch_data.front().k!=t.k || batch_data.size()>=96)) batch(batch_data);
            batch_data.push_back(std::move(t));
        }
        batch(batch_data);
        need(f.eof() && !f.bad() && tried,"bad seed file");
        need(bool(cout.put('!').flush()),"proof output");
        cerr<<"seeds "<<tried<<" products "<<sent<<" outer "<<outer
            <<" inner "<<inner<<" missing "<<grid->missing()<<endl;
        if (!report) {
            need(!grid->missing(),"not all pairs were covered");
            return;
        }
        need(grid->missing()<=25000,"large gap set");
        ostringstream out;
        out<<"GAPS\n";
        gaps_of(*grid,orientation,[&](int i,int j) {
            out<<ids[19].at(i)<<' '<<ids[17].at(j)<<'\n';
        });
        cerr<<out.str();
    }
};
}

int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    need(argc==4,"usage: generate BANK FAMILY THREADS < SEEDS");
    bool cubic=string(argv[2])=="subcubic";
    bool spiders=string(argv[2])=="spiders";
    int bound=spiders?-1:cubic?0:stoi(argv[2]),workers=stoi(argv[3]);
    need((cubic || spiders || (2<=bound && bound<=6)) && 1<=workers && workers<=64,"invalid parameters");
    products::Section section(argv[1],bound,workers);
    section.run(cin,cubic || spiders);
} catch (const exception& e) {
    cerr<<"REJECT "<<e.what()<<'\n';
    return 1;
}
