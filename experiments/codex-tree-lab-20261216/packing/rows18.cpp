// Feed one feasible pair per rectangle to rows18.js for a browser cross-check.
// The choices use the existing unrestricted embedding routine. No pair grid.
#define PAIRED_LIBRARY
#include "crossing.cpp"

namespace {
struct Found { int label; };

int any(const Graph& a,const Graph& b,int k,const Catalogue& db) {
    auto first=[](int i,const Arr&){ throw Found{i}; };
    try { Embeddings(a,b,k,db,first).run(); }
    catch (Found hit) { return hit.label; }
    return -1;
}

int sample(const string& line,const paired::Generator& gen,int row) {
    istringstream input(line);
    string tag,word,token;
    need(bool(input>>tag>>word>>token),"short rectangle");
    int k=tag=="X"?18:16;
    auto mid=paired::middle_graph(k,word);
    int a=any(gen.root,mid,k,gen.trees),b=-1;
    if (a<0) return 1;
    if (token=="H") {
        need(k==18 && word=="-","unexpected shortcut");
        b=0;
    } else if (token=="*") {
        for (auto& g:gen.lower) {
            b=any(mid,g,34-k,gen.trees);
            if (b>=0) break;
        }
    } else {
        do {
            b=any(mid,gen.lower.at(number(token)),34-k,gen.trees);
            if (b>=0) break;
        } while (input>>token);
    }
    if (b<0) return 2;
    if (k==16) swap(a,b);
    cout<<row<<" "<<a<<" "<<b<<"\n";
    return 0;
}
}

int main() try {
    ios::sync_with_stdio(false);
    ostringstream bank;
    Graph h=half(14);
    for (int j=0;j<h.n;++j) bank<<h.a[j]<<(j+1==h.n?'\n':' ');
    ifstream in("destinations.txt");
    string line;
    while (getline(in,line)) if (line.compare(0,5,"14 U ")==0)
        bank<<line.substr(5,line.find(" : ")-5)<<'\n';
    need(in.eof(),"cannot read destinations");
    istringstream input(bank.str());
    paired::Generator gen(input);
    int n=0,counts[3]{};
    for (string stem:{"crossing","continued","deeper","harder"}) {
        ifstream file(stem+".txt");
        while (getline(file,line)) {
            if (line.empty() || (line[0]!='X' && line[0]!='Y')) continue;
            ++counts[sample(line,gen,n++)];
        }
        need(file.eof(),"cannot read rectangles");
        cerr<<"Reached "<<n<<" rectangles, "<<counts[0]<<" pairs\n";
    }
    cout.flush();
    need(bool(cout),"failed output");
    need(n==155457 && counts[0]==n,"missing sample");
    return 0;
} catch (const exception& e) {
    cerr<<"sample failed: "<<e.what()<<"\n";
    return 1;
}
