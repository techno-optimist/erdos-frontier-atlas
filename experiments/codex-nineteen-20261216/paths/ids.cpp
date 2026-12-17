// Compare the names in starts.txt with the public leaf-extension catalogue.
#include "../../../certificates/erdos-743-parity/trees.hpp"
#include <string_view>
#include <set>

int main(int argc,char** argv) try {
    need(argc==2,"usage: ids starts.txt");
    Catalogue db(19);
    ifstream file(argv[1]);
    string line;
    set<pair<int,int>> pairs;
    set<int> rows,cols;
    while (getline(file,line)) {
        istringstream in(line);
        string r,b,x;
        int i,j;
        need(bool(in>>i>>j>>r>>b) && !(in>>x),"row");
        auto identify=[&](const string& word,int k) {
            need(word.size()==19,"length");
            Graph graph;
            for (int v=0;v<19;++v) if (word[v]!='-') {
                size_t w=string_view("0123456789ABCDEFGHI").find(word[v]);
                need(w<19,"label");
                if (int(w)!=v) graph.add(v,int(w));
            }
            need(graph.edges()==k-1,"size");
            return db.id[k].at(shape(graph,k));
        };
        need(identify(r,19)==i && identify(b,17)==j,"catalogue name");
        need(pairs.insert({i,j}).second,"repeated pair");
        rows.insert(i);
        cols.insert(j);
    }
    need(file.eof() && rows.size()==10 && cols.size()==10 && pairs.size()==100,"grid");
    cout<<"PASS 100 catalogue pairs\n";
} catch (const exception& e) {
    cerr<<"REJECT "<<e.what()<<"\n";
    return 1;
}
