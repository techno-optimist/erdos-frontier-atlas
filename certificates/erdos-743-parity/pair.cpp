// Odd half, order 17. The lower states are ordinary blocks through 15.
#define PARITY_LIBRARY
#include "replay.cpp"
#include "upper.hpp"

int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    need(argc==5,"usage: pair HOSTS EXTRA RECTANGLES SPLITS");
    ifstream base(argv[1]), routes(argv[3]), splits(argv[4]);
    need(base && routes && splits,"input file missing");
    Proof p(15);
    p.load(base,{argv[2]});
    p.generate();
    p.check();
    p.write(cout);
    cout<<"PAIRS\n";
    Catalogue db(17);
    Rectangles cover(17,db,p.levels[13]);
    cover.expand(routes,cout);
    cerr<<"rectangles "<<cover.emitted<<", A "<<cover.first
        <<", B "<<cover.second<<", exceptional pairs "<<cover.current().open<<"\n";
    string line;
    while (getline(splits,line)) {
        if (line.empty() || line[0]=='#') continue;
        istringstream row(line);
        string id,image,token;
        need(bool(row>>id>>image),"invalid split");
        int z=number(id);
        cout<<"D "<<p.levels[13].at(z).serial<<" "<<image;
        while (row>>token) cout<<" "<<number(token);
        cout<<"\n";
    }
    return 0;
} catch (const exception& e) {
    cerr<<"Rejected: "<<e.what()<<"\n";
    return 1;
}
