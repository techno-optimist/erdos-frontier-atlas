// Exercise the second H18 reader with small synthetic events.
// Beside second18.cpp, run c++ -O2 -std=c++17 event_controls.cpp -o /tmp/events18
// and execute /tmp/events18. One real coverage grid uses about 300 MB.
#define SECOND_CONTROLS
#include "second18.cpp"

namespace {
string graph_bytes(const Host& h) {
    string s(1,char(h.n));
    for (int i=0;i<h.n;++i)
        for (int j:{0,8,16}) s+=char(h.g[i]>>j);
    return s;
}
string image(int n,int shift) {
    string s;
    for (int i=0;i<n;++i) s+=char(i+shift);
    return s;
}
void toggle(Host& g,int i,int j) {
    g.g[i]^=1<<j;
    g.g[j]^=1<<i;
}

// Keep synthetic verdicts private and verify the precise reason for rejection.
template<class F> void test(string input,F call,string expected="",string output="") {
    istringstream in(input);
    ostringstream out,log;
    auto a=cin.rdbuf(in.rdbuf()), b=cout.rdbuf(out.rdbuf()), c=cerr.rdbuf(log.rdbuf());
    string error;
    try { call(); }
    catch (const out_of_range&) { error="index"; }
    catch (const exception& e) { error=e.what(); }
    cin.rdbuf(a);
    cout.rdbuf(b);
    cerr.rdbuf(c);
    if (error!=expected || out.str()!=output)
        throw runtime_error("expected ["+expected+"], got ["+error+"] and ["+out.str()+"]");
}
}

int main() try {
    vector<Host> upper{half_graph(14)},lower{half_graph(12)};
    Reader r(upper,lower);
    auto x=[&]{r.rectangle(18);};
    Host mid=half_graph(16),fake=mid;
    toggle(fake,0,1);
    toggle(fake,13,15);
    string start=graph_bytes(mid)+"I"+image(16,1),zero(2,0);
    // Y removes a 16-tree with one length-two arm. Its centroid rank is 1.
    // The remaining 18-star has rank 0. Check the order of the two indices.
    Host wide=mid;
    wide.n=18;
    toggle(wide,0,16);
    toggle(wide,0,17);
    auto y=[&]{r.rectangle(16);};
    string first=image(2,0)+image(13,3)+char(2)+image(2,16);
    test(graph_bytes(wide)+"I"+first+"J"+zero+image(14,1)+"E",y);
    check(r.grid.bits[0]==2,"reversed indices");
    test(graph_bytes(wide)+"HE",y,"invalid H16 shortcut");
    test(start+"HE",x);
    test(graph_bytes(fake)+"HE",x,"invalid H16 shortcut");
    test(graph_bytes(mid)+"HE",[&]{r.rectangle(16);},"wrong edge count");
    test(start+"J"+zero+image(14,1)+"E",x);
    test(start+"J"+string(2,1)+image(14,1)+"E",x,"index");
    test(start+"J"+zero+image(14,1),x,"truncated proof stream");

    // Two stars leave H14, including its degree-seven twins.
    Host red,blue;
    red.n=18;
    blue.n=17;
    for (int i=1;i<18;++i) toggle(red,0,i);
    for (int i=2;i<17;++i) toggle(blue,1,i);
    auto pair_bytes=[&](const Host& b){return graph_bytes(red)+graph_bytes(b);};
    auto direct=[&]{r.split(false);};
    test(pair_bytes(blue),direct);
    Host overlap=blue,nonedge=blue,other=blue;
    toggle(overlap,1,15); toggle(overlap,0,1);
    toggle(nonedge,1,15); toggle(nonedge,15,16);
    toggle(other,1,14); toggle(other,2,14);
    test(pair_bytes(overlap),direct,"overlap or nonedge");
    test(pair_bytes(nonedge),direct,"overlap or nonedge");
    test(pair_bytes(other),direct,"low edge");
    r.destinations.clear();
    test(pair_bytes(blue),direct,"unknown destination");

    // Repeated T records count once. A different blue tree starts a new group.
    auto conditional=[&]{r.split(true);};
    string t="T"+zero+image(12,3);
    test(pair_bytes(blue)+t+t+"E",conditional);
    check(r.options.size()==1,"missing group");
    const auto& seen=r.options.begin()->second;
    check(count(seen.begin(),seen.end(),true)==1,"duplicate third shape");
    test(pair_bytes(other)+"E",conditional);
    check(r.options.size()==2,"groups pooled");
    auto run=[&]{r.run();};
    test("#0 0\n",run,"missing third shape");
    r.options.clear();
    test("#0 0\n",run,"uncovered nonstar");

    // Synthetic full grid for trailer parsing only.
    fill(r.grid.bits.begin(),r.grid.bits.end(),~uint64_t(0));
    test("#0 0\n",run,"","0 0\n");
    for (string s:{"#0 0\ntrailer","#0 1\n","#1 0\n","#0 0\n\n","#0 "})
        test(s,run,"trailer mismatch");
    r.grid.bits[0]&=~uint64_t(1); // Missing (star, star).
    test("#0 1\n",run,"","0 1\n");
    test("#0 0\n",run,"trailer mismatch");
    test("?",run,"unrecognized event");
    cout<<"PASS second reader event controls\n";
    return 0;
} catch (const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
