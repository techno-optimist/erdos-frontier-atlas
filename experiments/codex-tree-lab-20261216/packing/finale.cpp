// Check the union of all supplied order-18 witnesses.
// The Python caller validates every lower graph and checks the star column.
#define PAIRED_LIBRARY
#include "crossing.cpp"
#include "after18.hpp"

namespace paired {
vector<Graph> read12(istream& in) {
    vector<Graph> graphs;
    string line;
    while (getline(in,line)) {
        istringstream row(line);
        string token;
        Graph g;
        while (row>>token) {
            need(g.n<18,"overlong graph");
            g.a[g.n++]=number(token);
        }
        graphs.push_back(g);
    }
    need(in.eof() && graphs.size()==4432,"wrong lower inventory");
    return graphs;
}

void read_file(istream& in, Generator& gen, Reviewer& checker, Further& extra) {
    int line_number=0;
    string line;
    while (getline(in,line)) {
        ++line_number;
        if (line.empty() || line[0]=='#') continue;
        try {
            if (line[0]=='X' || line[0]=='Y') {
                gen.process(line[0]=='X'?18:16,line,checker);
                if (gen.round%10000==0) checker.report(cerr);
            } else {
                istringstream row(line);
                string tag,word,token;
                need(bool(row>>tag>>word),"missing partition");
                if (tag=="C") extra.third(word,row);
                else {
                    need(tag=="D" && !(row>>token),"invalid direct row");
                    extra.direct(word);
                }
            }
        } catch (const exception& e) {
            throw runtime_error("line "+to_string(line_number)+": "+e.what());
        }
    }
    need(in.eof(),"read error");
}
}

#ifndef FINALE_LIBRARY
int main(int argc, char** argv) try {
    ios::sync_with_stdio(false);
    need(argc>=4,"supply banks at 14, 12 and at least one route file");
    ifstream bank14(argv[1]), bank12(argv[2]);
    paired::Generator gen(bank14);
    auto small=paired::read12(bank12);
    bool stream=string(argv[argc-1])=="--emit";
    if (stream) --argc;
    paired::Events proof(stream ? &cout : nullptr);
    paired::Reviewer checker(gen.trees,gen.lower,proof);
    paired::Further extra(gen.trees,gen.lower,small,proof);
    for (int j=3;j<argc;++j) {
        ifstream in(argv[j]);
        need(bool(in),"cannot open routes");
        paired::read_file(in,gen,checker,extra);
        checker.report(cerr);
    }
    extra.finish(cerr);
    // The ONLY excluded request is the 16-star. Check its actual shape.
    Graph star;
    for (int i=1;i<16;++i) star.add(0,i);
    int column=gen.trees.id[16].at(shape(star,16));
    uint64_t missing=0,stars=0;
    checker.result().gaps([&](int i,int j) {
        if (extra.handles(i,j)) return;
        if (j==column) ++stars;
        else {
            if (missing<10) cerr<<"gap "<<i<<" "<<j<<"\n";
            ++missing;
        }
    });
    proof.marker('#');
    cout<<missing<<" "<<stars<<"\n"<<flush;
    need(bool(cout),"proof output failed");
    return 0;
} catch (const exception& e) {
    cerr<<"Rejected: "<<e.what()<<"\n";
    return 1;
}
#endif
