// Optional browser navigation hints. Compile next to crossing.cpp with
// c++ -O3 -std=c++17 -I../../../certificates/erdos-743-parity hints18.cpp -o /tmp/hints18
// Run here as /tmp/hints18 > /tmp/hints18.bin. No result relies on the hints.
#define PAIRED_LIBRARY
#include "crossing.cpp"

namespace {
constexpr int skip = 40000;

// Preserve the exact order of the checked order-14 bank. This only builds
// an index. The universal-property proof for this bank is in destinations.py.
string bank() {
    ostringstream rows;
    Graph h=half(14);
    for (int j=0;j<h.n;++j) rows<<h.a[j]<<(j+1==h.n?'\n':' ');
    ifstream in("destinations.txt");
    string line;
    while (getline(in,line)) if (line.compare(0,5,"14 U ")==0)
        rows<<line.substr(5,line.find(" : ")-5)<<'\n';
    need(in.eof(),"cannot read destinations");
    return rows.str();
}

// J events give verified placements in this very middle graph. Retain just
// the high byte of a multiplicative hash of each resulting second-tree word.
void encode(const string& record,const vector<Graph>& lower) {
    size_t i=0;
    auto next=[&](){return static_cast<unsigned char>(record.at(i++));};
    const int direction=next();
    need(direction=='X' || direction=='Y',"unknown rectangle type");
    Graph middle;
    middle.n=next();
    need(middle.n<=18,"bad order");
    for (int j=0;j<middle.n;++j)
        for (int m=0;m<24;m+=8) middle.a[j]|=unsigned(next())<<m;
    array<bool,256> seen{};
    while (true) {
        int tag=next();
        if (tag=='E') break;
        if (tag=='I') { i+=middle.n; continue; }
        if (tag=='H') { seen.fill(true); continue; }
        need(tag=='J',"non-rectangle event");
        int id=next();
        id+=256*next();
        const auto& child=lower.at(id);
        Arr labels{};
        for (int j=0;j<child.n;++j) labels[j]=next();
        Code word=shape(paired::subtract(middle,child,labels),direction=='X'?16:18);
        need(word!=0,"bad second tree");
        uint32_t mixed=uint32_t(word^(word>>16))*0x9e3779b1u;
        seen[mixed>>24]=true;
    }
    need(i==record.size(),"unexpected events");
    int n=count(seen.begin(),seen.end(),true);
    if (n>=128) { cout.put(char((n&127)|128)); n>>=7; }
    cout.put(char(n));
    for (int j=0;j<256;++j) if (seen[j]) cout.put(char(j));
}
}

int main() try {
    ios::sync_with_stdio(false);
    istringstream input(bank());
    paired::Generator gen(input);
    ostringstream events;
    paired::Reviewer checker(gen.trees,gen.lower,paired::Events(&events));
    for (string name:{"crossing","continued","deeper","harder"}) {
        ifstream in(name+".txt");
        string line;
        while (getline(in,line)) {
            if (line.empty() || (line[0]!='X' && line[0]!='Y')) continue;
            events.str("");
            gen.process(line[0]=='X'?18:16,line,checker);
            need(bool(events),"event write failed");
            if (gen.round>skip) encode(events.str(),gen.lower);
            if (gen.round%5000==0) checker.report(cerr);
        }
        need(in.eof(),"missing rectangle file");
    }
    checker.report(cerr);
    need(gen.round==155457 && checker.result().missing()==64376,"unexpected coverage");
    cout.flush();
    need(bool(cout),"hint write failed");
    return 0;
} catch (const exception& e) {
    cerr<<"hint build failed: "<<e.what()<<"\n";
    return 1;
}
